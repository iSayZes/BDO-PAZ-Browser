//! Walks a game file by a layout plan and adds up its bytes. It follows
//! `handlers/_common/layout/walker.py`, the reference, rule by rule. A file
//! that does not fit is only reported as such: Python walks it for the reason.

use std::collections::HashMap;

use crate::layout_plan::{
    Amount, Clause, Count, Encoding, Head, Kind, Literal, Number, Plan, Row, Size, Skip, Step,
    Structure,
};

/// Structures inside structures, past any layout: a deeper walk is left to Python.
const MAX_DEPTH: usize = 128;
/// `first_read` of a row no bytes were read by.
const NEVER: usize = usize::MAX;

pub enum Stop {
    /// The bytes do not follow the layout.
    Break,
    /// The walk needs something this version does not do; Python walks the file.
    Unsupported,
}

type Walk<T> = Result<T, Stop>;

/// Count, smallest, largest and total bytes of a structure.
pub type RowSizes = (u64, u64, u64, u64);

/// Where a structure starts and ends, by its index in the plan.
pub type Place = (usize, usize, usize);

pub struct Totals {
    /// (row ID, bytes), in the order the rows were first read.
    pub rows: Vec<(usize, u64)>,
    /// (structure, its sizes) for each one read.
    pub structures: Vec<(usize, RowSizes)>,
    /// The offset and size pairs of an offset file's rows.
    pub sizes: HashMap<u64, u64>,
}

#[derive(Clone, Copy)]
enum Value {
    Unread,
    Int(i128),
    Float(f64),
    Text {
        start: usize,
        size: usize,
        encoding: Encoding,
    },
}

#[derive(Clone, Copy)]
struct Covered {
    size: u64,
    first_read: usize,
}

struct Walker<'a> {
    data: &'a [u8],
    structures: &'a [Structure],
    externals: &'a [HashMap<u64, u64>],
    /// The slots of the open structures, innermost last.
    values: Vec<Value>,
    covered: Vec<Covered>,
    rows_read: usize,
    skip_counts: Vec<u64>,
    row_sizes: Vec<Option<RowSizes>>,
    found_sizes: HashMap<u64, u64>,
    depth: usize,
    /// The depth of the structures `places` lists, 0 to list none.
    place_depth: usize,
    /// One list per structure around them.
    places: Vec<Vec<Place>>,
}

/// Walks `data` from the plan's first structure to its last byte.
pub fn walk(
    data: &[u8],
    plan: &Plan,
    externals: &[HashMap<u64, u64>],
    row_count: usize,
) -> Walk<Totals> {
    Ok(walk_file(data, plan, externals, row_count, 0)?.totals())
}

/// Where the structures `depth` levels below the file start and end, in one
/// list per structure around them: 1 for the rows of the file itself.
pub fn places(data: &[u8], plan: &Plan, row_count: usize, depth: usize) -> Walk<Vec<Vec<Place>>> {
    Ok(walk_file(data, plan, &[], row_count, depth)?.places)
}

fn walk_file<'a>(
    data: &'a [u8],
    plan: &'a Plan,
    externals: &'a [HashMap<u64, u64>],
    row_count: usize,
    place_depth: usize,
) -> Walk<Walker<'a>> {
    let structures = &plan.structures;
    let mut walker = Walker {
        data,
        structures,
        externals,
        values: vec![Value::Unread; structures[0].slots],
        covered: vec![
            Covered {
                size: 0,
                first_read: NEVER
            };
            row_count
        ],
        rows_read: 0,
        skip_counts: vec![0; plan.skips],
        row_sizes: vec![None; structures.len()],
        found_sizes: HashMap::new(),
        depth: 0,
        place_depth,
        places: if place_depth == 1 {
            vec![Vec::new()]
        } else {
            Vec::new()
        },
    };
    let body_end = walker.read_end_rows(&structures[0], data.len(), 0)?;
    if walker.walk_steps(&structures[0], 0, Some(body_end), 0)? != body_end {
        return Err(Stop::Break);
    }
    Ok(walker)
}

impl<'a> Walker<'a> {
    fn totals(mut self) -> Totals {
        let structures = self.structures;
        for step in structures.iter().flat_map(|structure| &structure.steps) {
            if let Step::Skip(skip) = step {
                for &(id, size) in &skip.rows {
                    self.covered[id].size += size as u64 * self.skip_counts[skip.index];
                }
            }
        }
        let mut read: Vec<(usize, Covered)> = self
            .covered
            .into_iter()
            .enumerate()
            .filter(|(_, covered)| covered.first_read != NEVER)
            .collect();
        read.sort_by_key(|(_, covered)| covered.first_read);
        Totals {
            rows: read
                .into_iter()
                .map(|(id, covered)| (id, covered.size))
                .collect(),
            structures: self
                .row_sizes
                .into_iter()
                .enumerate()
                .filter_map(|(index, sizes)| sizes.map(|sizes| (index, sizes)))
                .collect(),
            sizes: self.found_sizes,
        }
    }

    /// Walks structure `index` at `start`; its slots stay on `values` for the caller to drop.
    fn walk_structure(
        &mut self,
        index: usize,
        start: usize,
        outer_end: Option<usize>,
    ) -> Walk<usize> {
        if self.depth == MAX_DEPTH {
            return Err(Stop::Unsupported);
        }
        self.depth += 1;
        if self.depth + 1 == self.place_depth {
            self.places.push(Vec::new());
        }
        let structures = self.structures;
        let structure = &structures[index];
        let base = self.values.len();
        self.values.resize(base + structure.slots, Value::Unread);
        let end = self.fixed_end(structure, start, base)?;
        if let (Some(end), Some(outer)) = (end, outer_end)
            && end > outer
            && outer < self.data.len()
        {
            return Err(Stop::Break);
        }
        let body_end = match end {
            Some(end) => Some(self.read_end_rows(structure, end, base)?),
            None => outer_end,
        };
        let walked = self.walk_steps(structure, start, body_end, base)?;
        if end.is_some() && Some(walked) != body_end {
            return Err(Stop::Break);
        }
        let last = end.unwrap_or(walked);
        self.count_row(index, (last - start) as u64);
        self.note_sizes(structure, base)?;
        if self.depth == self.place_depth
            && let Some(group) = self.places.last_mut()
        {
            group.push((index, start, last));
        }
        self.depth -= 1;
        Ok(last)
    }

    fn fixed_end(
        &mut self,
        structure: &Structure,
        start: usize,
        base: usize,
    ) -> Walk<Option<usize>> {
        match structure.size {
            Size::Open => Ok(None),
            Size::Fixed(size) => Ok(Some(start.checked_add(size).ok_or(Stop::Break)?)),
            Size::External(file) => {
                let sizes = &self.externals[file.ok_or(Stop::Break)?];
                let size = *sizes.get(&(start as u64)).ok_or(Stop::Break)?;
                self.values[base + structure.size_slot] = Value::Int(size.into());
                let end = usize::try_from(size)
                    .ok()
                    .and_then(|size| start.checked_add(size));
                match end {
                    Some(end) if end <= self.data.len() => Ok(Some(end)),
                    _ => Err(Stop::Break),
                }
            }
        }
    }

    /// Reads the rows counted back from `end`; returns where they start.
    fn read_end_rows(&mut self, structure: &'a Structure, end: usize, base: usize) -> Walk<usize> {
        if structure.from_end.is_empty() {
            return Ok(end);
        }
        let start = end.checked_sub(structure.trailer).ok_or(Stop::Break)?;
        for row in &structure.from_end {
            self.read(structure, row, end - row.back, Some(end), base)?;
        }
        Ok(start)
    }

    fn walk_steps(
        &mut self,
        structure: &'a Structure,
        mut pos: usize,
        end: Option<usize>,
        base: usize,
    ) -> Walk<usize> {
        for step in &structure.steps {
            pos = match step {
                Step::Skip(skip) => self.skip(skip, pos, end)?,
                Step::Read(row) => self.read(structure, row, pos, end, base)?,
            };
        }
        Ok(pos)
    }

    fn skip(&mut self, skip: &Skip, pos: usize, end: Option<usize>) -> Walk<usize> {
        let after = self.need(pos, skip.size, end)?;
        if self.skip_counts[skip.index] == 0 {
            // The bytes are added at the end, by the count; this keeps the order of the rows.
            for &(id, _) in &skip.rows {
                self.cover(id, 0);
            }
        }
        self.skip_counts[skip.index] += 1;
        Ok(after)
    }

    fn read(
        &mut self,
        structure: &'a Structure,
        row: &'a Row,
        pos: usize,
        end: Option<usize>,
        base: usize,
    ) -> Walk<usize> {
        if !row.condition.is_empty() && !self.holds(&row.condition, base)? {
            return Ok(pos);
        }
        match row.kind {
            Kind::Number(number) => self.read_number(row, number, pos, end, base),
            Kind::Units(unit, encoding) => {
                let after = self.read_array(row, unit, pos, end, base)?;
                if let Some(slot) = row.slot {
                    self.values[base + slot] = Value::Text {
                        start: pos,
                        size: after - pos,
                        encoding,
                    };
                }
                Ok(after)
            }
            Kind::Text(head) => self.read_strings(row, head, pos, end, base),
            Kind::Structure(element) => {
                let element = element.ok_or(Stop::Break)?;
                self.read_structures(structure, row, element, pos, end, base)
            }
        }
    }

    fn read_number(
        &mut self,
        row: &Row,
        number: Number,
        pos: usize,
        end: Option<usize>,
        base: usize,
    ) -> Walk<usize> {
        if !matches!(row.count, Count::One) {
            return self.read_array(row, number.size(), pos, end, base);
        }
        let after = self.need(pos, number.size(), end)?;
        let value = self.number(number, pos);
        if let Some(constant) = row.constant
            && !matches!(value, Value::Int(found) if found == constant)
        {
            return Err(Stop::Break);
        }
        if let Some(slot) = row.slot {
            self.values[base + slot] = value;
        }
        self.cover(row.id, number.size());
        Ok(after)
    }

    fn read_array(
        &mut self,
        row: &Row,
        unit: usize,
        pos: usize,
        end: Option<usize>,
        base: usize,
    ) -> Walk<usize> {
        let size = match row.count {
            Count::End | Count::Until(_) => {
                let size = self
                    .target(row, end, base)?
                    .checked_sub(pos)
                    .ok_or(Stop::Break)?;
                if size % unit != 0 {
                    return Err(Stop::Break);
                }
                size
            }
            _ => self
                .element_count(row, base)?
                .checked_mul(unit)
                .ok_or(Stop::Break)?,
        };
        let after = self.need(pos, size, end)?;
        self.cover(row.id, size);
        Ok(after)
    }

    fn read_strings(
        &mut self,
        row: &Row,
        head: Head,
        start: usize,
        end: Option<usize>,
        base: usize,
    ) -> Walk<usize> {
        let is_single = matches!(row.count, Count::One);
        let count = if is_single {
            1
        } else {
            self.element_count(row, base)?
        };
        let mut pos = start;
        for _ in 0..count {
            let (text, size, encoding) = self.string_head(head, pos, end)?;
            pos = self.need(text, size, end)?;
            if let (true, Some(slot)) = (is_single, row.slot) {
                self.values[base + slot] = Value::Text {
                    start: text,
                    size,
                    encoding,
                };
            }
        }
        self.cover(row.id, pos - start);
        Ok(pos)
    }

    /// Where the text of the string at `pos` starts, its bytes and its encoding.
    fn string_head(
        &self,
        head: Head,
        pos: usize,
        end: Option<usize>,
    ) -> Walk<(usize, usize, Encoding)> {
        match head {
            Head::Flagged => {
                let text = self.need(pos, 5, end)?;
                let encoding = match self.data[pos] {
                    0 => Encoding::Utf8,
                    1 => Encoding::Utf16,
                    _ => return Err(Stop::Break),
                };
                Ok((
                    text,
                    u32::from_le_bytes(self.bytes(pos + 1)) as usize,
                    encoding,
                ))
            }
            Head::Units(encoding) => {
                let text = self.need(pos, 8, end)?;
                let count = u32::try_from(u64::from_le_bytes(self.bytes(pos)))
                    .map_err(|_| Stop::Break)? as usize;
                let unit = if matches!(encoding, Encoding::Utf16) {
                    2
                } else {
                    1
                };
                Ok((text, count.checked_mul(unit).ok_or(Stop::Break)?, encoding))
            }
        }
    }

    fn read_structures(
        &mut self,
        structure: &Structure,
        row: &Row,
        element: usize,
        mut pos: usize,
        end: Option<usize>,
        base: usize,
    ) -> Walk<usize> {
        let top = self.values.len();
        match &row.count {
            Count::One => {
                pos = self.walk_structure(element, pos, end)?;
                self.values.truncate(top);
            }
            Count::Fixed(_) | Count::Field { .. } | Count::Sum(_) => {
                for _ in 0..self.element_count(row, base)? {
                    pos = self.walk_structure(element, pos, end)?;
                    self.add_sums(structure, element, top, base)?;
                    self.values.truncate(top);
                }
            }
            Count::While {
                offset,
                number,
                stop,
            } => loop {
                let at = pos.checked_add(*offset).ok_or(Stop::Break)?;
                self.need(at, number.size(), end)?;
                if self.equals(self.number(*number, at), stop) {
                    break;
                }
                pos = self.next_structure(element, pos, end)?;
            },
            Count::End | Count::Until(_) => {
                let target = self.target(row, end, base)?;
                while pos < target {
                    pos = self.next_structure(element, pos, Some(target))?;
                }
                if pos != target {
                    return Err(Stop::Break);
                }
            }
        }
        Ok(pos)
    }

    /// One element of a repeat that runs to an end; one that takes no bytes would repeat forever.
    fn next_structure(&mut self, element: usize, pos: usize, end: Option<usize>) -> Walk<usize> {
        let top = self.values.len();
        let after = self.walk_structure(element, pos, end)?;
        self.values.truncate(top);
        if after == pos {
            Err(Stop::Break)
        } else {
            Ok(after)
        }
    }

    /// Adds the summed fields the element at `top` holds to the running totals at `base`.
    fn add_sums(
        &mut self,
        structure: &Structure,
        element: usize,
        top: usize,
        base: usize,
    ) -> Walk<()> {
        for &(field, total_slot) in &structure.summed {
            let Some(slot) = self.structures[element].sum_slots[field] else {
                continue;
            };
            let value = match self.values[top + slot] {
                Value::Unread => continue,
                Value::Int(value) => value,
                Value::Float(_) | Value::Text { .. } => return Err(Stop::Break),
            };
            let total = match self.values[base + total_slot] {
                Value::Int(total) => total,
                _ => 0,
            };
            self.values[base + total_slot] = Value::Int(total + value);
        }
        Ok(())
    }

    /// Where a row with an `End` or `Until` count stops.
    fn target(&self, row: &Row, end: Option<usize>, base: usize) -> Walk<usize> {
        match row.count {
            Count::Until(slot) => self.count_in(slot, base),
            _ => end.ok_or(Stop::Unsupported),
        }
    }

    fn element_count(&self, row: &Row, base: usize) -> Walk<usize> {
        let outer = match row.count {
            Count::Fixed(count) => count,
            Count::Field { slot, tied } => {
                let count = self.count_in(slot, base)?;
                if let Some(tied) = tied
                    && self.count_in(tied, base)? != count
                {
                    return Err(Stop::Break);
                }
                count
            }
            Count::Sum(slot) => match self.values[base + slot] {
                Value::Unread => 0,
                Value::Int(total) => usize::try_from(total).map_err(|_| Stop::Unsupported)?,
                Value::Float(_) | Value::Text { .. } => return Err(Stop::Unsupported),
            },
            Count::One | Count::End | Count::Until(_) | Count::While { .. } => {
                return Err(Stop::Unsupported);
            }
        };
        let inner = match row.inner {
            Amount::Fixed(count) => count,
            Amount::Slot(slot) => self.count_in(slot, base)?,
        };
        // The Python walk reads an inner count of 0 as 1.
        outer.checked_mul(inner.max(1)).ok_or(Stop::Unsupported)
    }

    /// The count or offset a slot holds: a whole number that is not negative.
    fn count_in(&self, slot: Option<usize>, base: usize) -> Walk<usize> {
        match self.values[base + slot.ok_or(Stop::Break)?] {
            Value::Int(value) => usize::try_from(value).map_err(|_| Stop::Break),
            _ => Err(Stop::Break),
        }
    }

    fn holds(&self, groups: &[Vec<Clause>], base: usize) -> Walk<bool> {
        for group in groups {
            let mut is_met = true;
            for clause in group {
                if !self.clause_holds(clause, base)? {
                    is_met = false;
                    break;
                }
            }
            if is_met {
                return Ok(true);
            }
        }
        Ok(false)
    }

    fn clause_holds(&self, clause: &Clause, base: usize) -> Walk<bool> {
        let value = self.values[base + clause.slot.ok_or(Stop::Break)?];
        if matches!(value, Value::Unread) {
            return Err(Stop::Break);
        }
        let is_match = if clause.is_prefix {
            match (value, &clause.literal) {
                (
                    Value::Text {
                        start,
                        size,
                        encoding,
                    },
                    Literal::Text(prefix),
                ) => self
                    .text(start, size, encoding)
                    .starts_with(prefix.as_str()),
                _ => false,
            }
        } else {
            self.equals(value, &clause.literal)
        };
        Ok(is_match != clause.is_negated)
    }

    fn equals(&self, value: Value, literal: &Literal) -> bool {
        match (value, literal) {
            (Value::Int(value), Literal::Int(literal)) => value == *literal,
            (Value::Int(value), Literal::Float(literal)) => is_same_number(value, *literal),
            (Value::Float(value), Literal::Int(literal)) => is_same_number(*literal, value),
            (Value::Float(value), Literal::Float(literal)) => value == *literal,
            (
                Value::Text {
                    start,
                    size,
                    encoding,
                },
                Literal::Text(literal),
            ) => self.text(start, size, encoding) == *literal,
            _ => false,
        }
    }

    /// The text as Python's `decode(errors="replace")` gives it.
    fn text(&self, start: usize, size: usize, encoding: Encoding) -> String {
        let bytes = &self.data[start..start + size];
        match encoding {
            Encoding::Ascii => bytes
                .iter()
                .map(|&byte| {
                    if byte.is_ascii() {
                        byte.into()
                    } else {
                        char::REPLACEMENT_CHARACTER
                    }
                })
                .collect(),
            Encoding::Utf8 => String::from_utf8_lossy(bytes).into_owned(),
            Encoding::Utf16 => {
                let (units, cut) = bytes.as_chunks::<2>();
                let mut text: String =
                    char::decode_utf16(units.iter().map(|unit| u16::from_le_bytes(*unit)))
                        .map(|unit| unit.unwrap_or(char::REPLACEMENT_CHARACTER))
                        .collect();
                if !cut.is_empty() {
                    text.push(char::REPLACEMENT_CHARACTER);
                }
                text
            }
        }
    }

    fn number(&self, number: Number, at: usize) -> Value {
        match number {
            Number::U8 => Value::Int(self.data[at].into()),
            Number::I8 => Value::Int(i8::from_le_bytes(self.bytes(at)).into()),
            Number::U16 => Value::Int(u16::from_le_bytes(self.bytes(at)).into()),
            Number::I16 => Value::Int(i16::from_le_bytes(self.bytes(at)).into()),
            Number::U32 => Value::Int(u32::from_le_bytes(self.bytes(at)).into()),
            Number::I32 => Value::Int(i32::from_le_bytes(self.bytes(at)).into()),
            Number::U64 => Value::Int(u64::from_le_bytes(self.bytes(at)).into()),
            Number::I64 => Value::Int(i64::from_le_bytes(self.bytes(at)).into()),
            Number::F16 => Value::Float(half(u16::from_le_bytes(self.bytes(at)))),
            Number::F32 => Value::Float(f32::from_le_bytes(self.bytes(at)).into()),
            Number::F64 => Value::Float(f64::from_le_bytes(self.bytes(at))),
        }
    }

    /// `N` bytes at `at`, which the caller has checked with `need`.
    fn bytes<const N: usize>(&self, at: usize) -> [u8; N] {
        let mut bytes = [0; N];
        bytes.copy_from_slice(&self.data[at..at + N]);
        bytes
    }

    /// The position after `size` bytes at `pos`, when they end inside `end` and the file.
    fn need(&self, pos: usize, size: usize, end: Option<usize>) -> Walk<usize> {
        let limit = end.map_or(self.data.len(), |end| end.min(self.data.len()));
        match pos.checked_add(size) {
            Some(after) if after <= limit => Ok(after),
            _ => Err(Stop::Break),
        }
    }

    fn cover(&mut self, id: usize, size: usize) {
        let covered = &mut self.covered[id];
        covered.size += size as u64;
        if covered.first_read == NEVER {
            covered.first_read = self.rows_read;
            self.rows_read += 1;
        }
    }

    fn count_row(&mut self, index: usize, size: u64) {
        let sizes = &mut self.row_sizes[index];
        *sizes = Some(match *sizes {
            None => (1, size, size, size),
            Some((count, smallest, largest, total)) => (
                count + 1,
                smallest.min(size),
                largest.max(size),
                total + size,
            ),
        });
    }

    /// Keeps the offset and size of an offset file's row, when it holds one of each.
    fn note_sizes(&mut self, structure: &Structure, base: usize) -> Walk<()> {
        let offset = self.only_int(&structure.offset_slots, base);
        let size = self.only_int(&structure.size_slots, base);
        if let (Some(offset), Some(size)) = (offset, size) {
            let offset = u64::try_from(offset).map_err(|_| Stop::Unsupported)?;
            let size = u64::try_from(size).map_err(|_| Stop::Unsupported)?;
            self.found_sizes.insert(offset, size);
        }
        Ok(())
    }

    fn only_int(&self, slots: &[usize], base: usize) -> Option<i128> {
        let mut found = slots
            .iter()
            .filter_map(|slot| match self.values[base + slot] {
                Value::Int(value) => Some(value),
                _ => None,
            });
        let first = found.next();
        if found.next().is_some() { None } else { first }
    }
}

/// `value == float` as Python compares them, without rounding `value`.
fn is_same_number(value: i128, float: f64) -> bool {
    value as f64 == float && float as i128 == value
}

/// The value of an IEEE half.
fn half(bits: u16) -> f64 {
    let sign = if bits >> 15 == 1 { -1.0 } else { 1.0 };
    let exponent = i32::from(bits >> 10 & 0x1F);
    let fraction = f64::from(bits & 0x3FF);
    sign * match exponent {
        0 => fraction * 2f64.powi(-24),
        0x1F if fraction == 0.0 => f64::INFINITY,
        0x1F => f64::NAN,
        _ => (1.0 + fraction / 1024.0) * 2f64.powi(exponent - 15),
    }
}

//! The layout plan `handlers/_common/layout/native_plan.py` builds, and the
//! operations `layout_walk.rs` runs it by.

use pyo3::exceptions::PyValueError;
use pyo3::prelude::*;

#[derive(FromPyObject, Clone)]
pub enum Literal {
    Int(i128),
    Float(f64),
    Text(String),
}

/// (value slot, operator, literal). No slot: the structure has no such field.
type PlanClause = (Option<usize>, String, Literal);

#[derive(FromPyObject)]
struct PlanCount {
    kind: String,
    value: Option<usize>,
    tied: Option<usize>,
    is_tied: bool,
    stop: Option<Literal>,
    stop_type: Option<String>,
}

#[derive(FromPyObject)]
struct PlanRow {
    id: usize,
    type_name: String,
    element: Option<usize>,
    slot: Option<usize>,
    constant: Option<i128>,
    count: Option<PlanCount>,
    inner: Option<usize>,
    is_inner_slot: bool,
    condition: Vec<Vec<PlanClause>>,
    back: usize,
}

#[derive(FromPyObject)]
pub struct PlanStructure {
    size_kind: String,
    size: usize,
    slots: usize,
    size_slot: usize,
    trailer: usize,
    offset_slots: Vec<usize>,
    size_slots: Vec<usize>,
    summed: Vec<(usize, usize)>,
    sum_slots: Vec<Option<usize>>,
    forward: Vec<PlanRow>,
    from_end: Vec<PlanRow>,
}

#[derive(Clone, Copy)]
pub enum Number {
    U8,
    I8,
    U16,
    I16,
    U32,
    I32,
    U64,
    I64,
    F16,
    F32,
    F64,
}

impl Number {
    fn parse(name: &str) -> Option<Number> {
        Some(match name {
            "u8" => Number::U8,
            "i8" => Number::I8,
            "u16" => Number::U16,
            "i16" => Number::I16,
            "u32" => Number::U32,
            "i32" => Number::I32,
            "u64" => Number::U64,
            "i64" => Number::I64,
            "f16" => Number::F16,
            "f32" => Number::F32,
            "f64" => Number::F64,
            _ => return None,
        })
    }

    pub fn size(self) -> usize {
        match self {
            Number::U8 | Number::I8 => 1,
            Number::U16 | Number::I16 | Number::F16 => 2,
            Number::U32 | Number::I32 | Number::F32 => 4,
            Number::U64 | Number::I64 | Number::F64 => 8,
        }
    }
}

#[derive(Clone, Copy)]
pub enum Encoding {
    Ascii,
    Utf8,
    Utf16,
}

/// A string type: its count head, then text.
#[derive(Clone, Copy)]
pub enum Head {
    /// `str8` and `str16`: a u64 count of units.
    Units(Encoding),
    /// `pstr`: u8 `is_wide`, then a u32 count of bytes.
    Flagged,
}

pub enum Kind {
    Number(Number),
    /// `bytes`, `char` and `char16`, by the bytes of one unit.
    Units(usize, Encoding),
    Text(Head),
    /// The element's index, None when the layout has no such heading.
    Structure(Option<usize>),
}

/// A count or an inner count: written in the layout, or read from a slot.
pub enum Amount {
    Fixed(usize),
    Slot(Option<usize>),
}

pub enum Count {
    One,
    Fixed(usize),
    /// `[a]`, or `[a = b]` with the slot of `b` in `tied`.
    Field {
        slot: Option<usize>,
        tied: Option<Option<usize>>,
    },
    Sum(usize),
    /// Up to the end of what holds the row.
    End,
    Until(Option<usize>),
    /// Up to the element whose number at `offset` equals `stop`.
    While {
        offset: usize,
        number: Number,
        stop: Literal,
    },
}

pub struct Clause {
    pub slot: Option<usize>,
    pub is_prefix: bool,
    pub is_negated: bool,
    pub literal: Literal,
}

pub struct Row {
    pub id: usize,
    pub kind: Kind,
    pub slot: Option<usize>,
    pub constant: Option<i128>,
    pub count: Count,
    pub inner: Amount,
    /// Groups joined by `or`, the clauses of each joined by `and`; empty without a condition.
    pub condition: Vec<Vec<Clause>>,
    /// How far back from the end a trailer row starts.
    pub back: usize,
}

/// Rows of a fixed size whose values nothing reads, passed over in one step.
pub struct Skip {
    pub index: usize,
    pub size: usize,
    /// (row ID, its bytes)
    pub rows: Vec<(usize, usize)>,
}

pub enum Step {
    Skip(Skip),
    Read(Row),
}

pub enum Size {
    Open,
    Fixed(usize),
    /// From the offset file at this index; None when that file was not read.
    External(Option<usize>),
}

pub struct Structure {
    pub size: Size,
    pub slots: usize,
    pub size_slot: usize,
    pub trailer: usize,
    pub offset_slots: Vec<usize>,
    pub size_slots: Vec<usize>,
    /// (summed field, the slot of its running total here)
    pub summed: Vec<(usize, usize)>,
    /// Per summed field of the layout, its slot in this structure.
    pub sum_slots: Vec<Option<usize>>,
    pub steps: Vec<Step>,
    pub from_end: Vec<Row>,
}

pub struct Plan {
    pub structures: Vec<Structure>,
    pub skips: usize,
}

impl Plan {
    pub fn new(structures: Vec<PlanStructure>) -> PyResult<Plan> {
        if structures.is_empty() {
            return Err(PyValueError::new_err("a plan needs a top structure"));
        }
        let mut skips = 0;
        let structures = structures
            .into_iter()
            .map(|structure| structure.parse(&mut skips))
            .collect::<PyResult<_>>()?;
        Ok(Plan { structures, skips })
    }
}

impl PlanStructure {
    fn parse(self, skips: &mut usize) -> PyResult<Structure> {
        let size = match self.size_kind.as_str() {
            "open" => Size::Open,
            "fixed" => Size::Fixed(self.size),
            "external" => Size::External(Some(self.size)),
            "missing" => Size::External(None),
            other => return Err(unknown("size", other)),
        };
        let mut steps = Vec::new();
        let mut skipped = Vec::new();
        for row in self.forward {
            let row = row.parse()?;
            if let Some(bytes) = row.skipped_bytes() {
                skipped.push((row.id, bytes));
                continue;
            }
            push_skip(&mut steps, &mut skipped, skips);
            steps.push(Step::Read(row));
        }
        push_skip(&mut steps, &mut skipped, skips);
        Ok(Structure {
            size,
            slots: self.slots,
            size_slot: self.size_slot,
            trailer: self.trailer,
            offset_slots: self.offset_slots,
            size_slots: self.size_slots,
            summed: self.summed,
            sum_slots: self.sum_slots,
            steps,
            from_end: self
                .from_end
                .into_iter()
                .map(PlanRow::parse)
                .collect::<PyResult<_>>()?,
        })
    }
}

fn push_skip(steps: &mut Vec<Step>, skipped: &mut Vec<(usize, usize)>, skips: &mut usize) {
    if skipped.is_empty() {
        return;
    }
    let rows = std::mem::take(skipped);
    let size = rows.iter().map(|(_, bytes)| bytes).sum();
    steps.push(Step::Skip(Skip {
        index: *skips,
        size,
        rows,
    }));
    *skips += 1;
}

impl PlanRow {
    fn parse(self) -> PyResult<Row> {
        let kind = match self.type_name.as_str() {
            "structure" => Kind::Structure(self.element),
            "bytes" => Kind::Units(1, Encoding::Ascii),
            "char" => Kind::Units(1, Encoding::Ascii),
            "char16" => Kind::Units(2, Encoding::Utf16),
            "str8" => Kind::Text(Head::Units(Encoding::Ascii)),
            "str16" => Kind::Text(Head::Units(Encoding::Utf16)),
            "pstr" => Kind::Text(Head::Flagged),
            name => Kind::Number(Number::parse(name).ok_or_else(|| unknown("type", name))?),
        };
        let inner = match (self.inner, self.is_inner_slot) {
            (slot, true) => Amount::Slot(slot),
            (Some(count), false) => Amount::Fixed(count),
            (None, false) => Amount::Fixed(1),
        };
        let condition = self
            .condition
            .into_iter()
            .map(|group| group.into_iter().map(clause).collect::<PyResult<_>>())
            .collect::<PyResult<_>>()?;
        Ok(Row {
            id: self.id,
            kind,
            slot: self.slot,
            constant: self.constant,
            count: self.count.map_or(Ok(Count::One), PlanCount::parse)?,
            inner,
            condition,
            back: self.back,
        })
    }
}

impl Row {
    /// The bytes of a row that always takes the same size and whose value nothing reads.
    fn skipped_bytes(&self) -> Option<usize> {
        if self.slot.is_some() || self.constant.is_some() || !self.condition.is_empty() {
            return None;
        }
        let unit = match self.kind {
            Kind::Number(number) => number.size(),
            Kind::Units(size, _) => size,
            Kind::Text(_) | Kind::Structure(_) => return None,
        };
        match (&self.count, &self.inner) {
            (Count::One, _) => Some(unit),
            (Count::Fixed(outer), Amount::Fixed(inner)) => {
                outer.checked_mul((*inner).max(1))?.checked_mul(unit)
            }
            _ => None,
        }
    }
}

impl PlanCount {
    fn parse(self) -> PyResult<Count> {
        let value = self.value;
        let number = || value.ok_or_else(|| PyValueError::new_err("a count needs a value"));
        Ok(match self.kind.as_str() {
            "fixed" => Count::Fixed(number()?),
            "field" => Count::Field {
                slot: value,
                tied: self.is_tied.then_some(self.tied),
            },
            "sum" => Count::Sum(number()?),
            "end" => Count::End,
            "until" => Count::Until(value),
            "while" => {
                let name = self.stop_type.unwrap_or_default();
                Count::While {
                    offset: number()?,
                    number: Number::parse(&name).ok_or_else(|| unknown("type", &name))?,
                    stop: self
                        .stop
                        .ok_or_else(|| PyValueError::new_err("a while count needs a stop value"))?,
                }
            }
            other => return Err(unknown("count", other)),
        })
    }
}

fn clause((slot, operator, literal): PlanClause) -> PyResult<Clause> {
    let (is_prefix, is_negated) = match operator.as_str() {
        "=" => (false, false),
        "!=" => (false, true),
        "^=" => (true, false),
        "!^=" => (true, true),
        other => return Err(unknown("operator", other)),
    };
    Ok(Clause {
        slot,
        is_prefix,
        is_negated,
        literal,
    })
}

fn unknown(what: &str, name: &str) -> PyErr {
    PyValueError::new_err(format!("unknown {what} in a layout plan: {name:?}"))
}

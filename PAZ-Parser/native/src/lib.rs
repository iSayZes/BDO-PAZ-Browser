//! `_bdo_native`, the compiled BDO payload decoders, archive writer and layout walk.
//! `paz/native_backend.py` imports it when it is installed;
//! `paz/bdo_decompress.py`, `paz/bdo_ice.py`, `paz/bdo_checksum.py`,
//! `paz/writer/splice.py`, `format_docs/native_walk.py` and
//! `handlers/_common/layout/row_places.py` fall back to Python otherwise.

mod archive;
mod decoder;
mod ice;
mod layout_plan;
mod layout_walk;

use std::collections::HashMap;

use pyo3::exceptions::{PyMemoryError, PyNotImplementedError, PyValueError};
use pyo3::prelude::*;
use pyo3::types::PyBytes;

use archive::Part;
use decoder::UnpackError;
use ice::{CryptError, Subkey};
use layout_plan::{Plan, PlanStructure};
use layout_walk::{Place, RowSizes, Stop};

/// (row ID, bytes), (structure index, its sizes) and the offset -> size pairs.
type WalkTotals = (Vec<(usize, u64)>, Vec<(usize, RowSizes)>, HashMap<u64, u64>);

/// The decompressed bytes of `data[input_start:input_end]`. Raises
/// ValueError with the Python version's error code for a bad stream.
#[pyfunction]
fn unpack<'py>(
    py: Python<'py>,
    data: &[u8],
    input_start: usize,
    input_end: usize,
    decompressed_length: usize,
) -> PyResult<Bound<'py, PyBytes>> {
    // `bytes` cannot change, so the borrow is safe without the GIL, and
    // other threads can decode at the same time.
    let result = py.detach(|| decoder::unpack(data, input_start, input_end, decompressed_length));
    match result {
        Ok(output) => Ok(PyBytes::new(py, &output)),
        Err(UnpackError::Code(code)) => Err(PyValueError::new_err(format!(
            "BDO decompression failed with error code {code}."
        ))),
        Err(UnpackError::OutOfMemory) => Err(out_of_memory(decompressed_length)),
    }
}

/// `data` run through the ICE rounds, one `(k0, k1, k2)` subkey per round.
/// `sbox` is the four S-boxes as 4096 little-endian u32.
#[pyfunction]
fn ice_crypt<'py>(
    py: Python<'py>,
    data: &[u8],
    subkeys: Vec<Subkey>,
    sbox: &[u8],
) -> PyResult<Bound<'py, PyBytes>> {
    let result = py.detach(|| ice::crypt(data, &subkeys, sbox));
    match result {
        Ok(output) => Ok(PyBytes::new(py, &output)),
        Err(CryptError::Invalid(message)) => Err(PyValueError::new_err(message)),
        Err(CryptError::OutOfMemory) => Err(out_of_memory(data.len())),
    }
}

/// The Pearl Abyss checksum of `data`; 0 for empty input.
#[pyfunction]
fn pa_checksum(py: Python<'_>, data: &[u8]) -> u32 {
    py.detach(|| archive::checksum(data))
}

/// Writes an archive to `target`: checksum, `head`, then `parts`, each new
/// bytes or an (offset, length) run copied from `source`. Returns
/// (checksum, size). Raises OSError when a file cannot be read or written.
#[pyfunction]
fn splice_archive(
    py: Python<'_>,
    source: &str,
    target: &str,
    head: &[u8],
    parts: Vec<Part>,
) -> PyResult<(u32, u64)> {
    Ok(py.detach(|| archive::splice(source, target, head, &parts))?)
}

/// What `data` holds by the layout plan `structures`, or None when its bytes
/// break the layout. `externals` are the sizes per offset the offset files
/// give. Raises NotImplementedError for a walk only the Python version does.
#[pyfunction]
fn walk_layout(
    py: Python<'_>,
    data: &[u8],
    structures: Vec<PlanStructure>,
    externals: Vec<HashMap<u64, u64>>,
    row_count: usize,
) -> PyResult<Option<WalkTotals>> {
    let plan = Plan::new(structures)?;
    match py.detach(|| layout_walk::walk(data, &plan, &externals, row_count)) {
        Ok(totals) => Ok(Some((totals.rows, totals.structures, totals.sizes))),
        Err(stop) => broken(stop),
    }
}

/// Where the structures `depth` levels below the file start and end, as
/// (structure index, start, end) in one list per structure around them, or
/// None when the bytes break the layout. Raises NotImplementedError for a
/// walk only the Python version does.
#[pyfunction]
fn layout_places(
    py: Python<'_>,
    data: &[u8],
    structures: Vec<PlanStructure>,
    row_count: usize,
    depth: usize,
) -> PyResult<Option<Vec<Vec<Place>>>> {
    let plan = Plan::new(structures)?;
    match py.detach(|| layout_walk::places(data, &plan, row_count, depth)) {
        Ok(places) => Ok(Some(places)),
        Err(stop) => broken(stop),
    }
}

/// What a walk that stopped gives Python.
fn broken<T>(stop: Stop) -> PyResult<Option<T>> {
    match stop {
        Stop::Break => Ok(None),
        Stop::Unsupported => Err(PyNotImplementedError::new_err(
            "the native walk cannot follow this layout",
        )),
    }
}

fn out_of_memory(size: usize) -> PyErr {
    PyMemoryError::new_err(format!(
        "cannot allocate {size} bytes for a decoded payload"
    ))
}

#[pymodule]
fn _bdo_native(module: &Bound<'_, PyModule>) -> PyResult<()> {
    module.add_function(wrap_pyfunction!(unpack, module)?)?;
    module.add_function(wrap_pyfunction!(ice_crypt, module)?)?;
    module.add_function(wrap_pyfunction!(pa_checksum, module)?)?;
    module.add_function(wrap_pyfunction!(splice_archive, module)?)?;
    module.add_function(wrap_pyfunction!(walk_layout, module)?)?;
    module.add_function(wrap_pyfunction!(layout_places, module)?)
}

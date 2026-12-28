//! Writes PAZ archives: the Pearl Abyss checksum and the splice of kept and
//! replaced payloads. `paz/bdo_checksum.py` and `paz/writer/splice.py` hold
//! the Python versions, the reference.

use std::fs::File;
use std::io::{self, Read, Seek, SeekFrom, Write};

use pyo3::FromPyObject;

const START: u32 = 0x2145_E233;
const BLOCK: usize = 12;
/// The archive's own checksum, in front of the bytes it covers.
const CHECKSUM_SIZE: usize = 4;

/// One run of payload bytes of the new archive.
#[derive(FromPyObject)]
pub enum Part {
    /// Offset and length of a run copied from the source archive.
    Kept((u64, u64)),
    New(Vec<u8>),
}

impl Part {
    fn size(&self) -> u64 {
        match self {
            Part::Kept((_, length)) => *length,
            Part::New(bytes) => bytes.len() as u64,
        }
    }
}

fn word(bytes: &[u8], at: usize) -> u32 {
    u32::from_le_bytes([bytes[at], bytes[at + 1], bytes[at + 2], bytes[at + 3]])
}

/// lookup3's `hashlittle` with Pearl Abyss's start value and final mix; 0 for empty input.
pub fn checksum(data: &[u8]) -> u32 {
    if data.is_empty() {
        return 0;
    }
    let start = (data.len() as u32).wrapping_sub(START);
    let (mut a, mut b, mut c) = (start, start, start);
    // The last 1 to 12 bytes are the tail, so a full last block is not mixed here.
    let body = (data.len() - 1) / BLOCK * BLOCK;
    for block in data[..body].as_chunks::<BLOCK>().0 {
        a = a.wrapping_add(word(block, 0));
        b = b.wrapping_add(word(block, 4));
        c = c.wrapping_add(word(block, 8));
        a = a.wrapping_sub(c) ^ c.rotate_left(4);
        c = c.wrapping_add(b);
        b = b.wrapping_sub(a) ^ a.rotate_left(6);
        a = a.wrapping_add(c);
        c = c.wrapping_sub(b) ^ b.rotate_left(8);
        b = b.wrapping_add(a);
        a = a.wrapping_sub(c) ^ c.rotate_left(16);
        c = c.wrapping_add(b);
        b = b.wrapping_sub(a) ^ a.rotate_left(19);
        a = a.wrapping_add(c);
        c = c.wrapping_sub(b) ^ b.rotate_left(4);
        b = b.wrapping_add(a);
    }
    let mut tail = [0u8; BLOCK];
    tail[..data.len() - body].copy_from_slice(&data[body..]);
    finish(
        a.wrapping_add(word(&tail, 0)),
        b.wrapping_add(word(&tail, 4)),
        c.wrapping_add(word(&tail, 8)),
    )
}

fn finish(a: u32, b: u32, c: u32) -> u32 {
    let p = (b ^ c).wrapping_sub(b.rotate_left(14));
    let q = (a ^ p).wrapping_sub(p.rotate_left(11));
    let r = (q ^ b).wrapping_sub(q.rotate_right(7));
    let s = (r ^ p).wrapping_sub(r.rotate_left(16));
    let t = (q ^ s).wrapping_sub(s.rotate_left(4));
    let u = (t ^ r).wrapping_sub(t.rotate_left(14));
    (u ^ s).wrapping_sub(u.rotate_right(8))
}

/// Writes checksum, `head` and `parts` to `target` and flushes it to the disk.
/// Kept parts come from `source`. Returns the checksum and the archive's size.
pub fn splice(source: &str, target: &str, head: &[u8], parts: &[Part]) -> io::Result<(u32, u64)> {
    let size = CHECKSUM_SIZE as u64 + head.len() as u64 + parts.iter().map(Part::size).sum::<u64>();
    let mut out: Vec<u8> = Vec::new();
    out.try_reserve_exact(size as usize)
        .map_err(|_| io::Error::from(io::ErrorKind::OutOfMemory))?;
    out.extend_from_slice(&[0; CHECKSUM_SIZE]);
    out.extend_from_slice(head);

    let mut input: Option<File> = None;
    for part in parts {
        match part {
            Part::New(bytes) => out.extend_from_slice(bytes),
            Part::Kept((offset, length)) => {
                let file = match &mut input {
                    Some(file) => file,
                    None => input.insert(File::open(source)?),
                };
                file.seek(SeekFrom::Start(*offset))?;
                if file.take(*length).read_to_end(&mut out)? as u64 != *length {
                    return Err(io::Error::new(
                        io::ErrorKind::UnexpectedEof,
                        format!("{source} ends inside the payloads at {offset:#x}"),
                    ));
                }
            }
        }
    }

    let sum = checksum(&out[CHECKSUM_SIZE..]);
    out[..CHECKSUM_SIZE].copy_from_slice(&sum.to_le_bytes());
    let mut file = File::create(target)?;
    file.write_all(&out)?;
    file.sync_all()?;
    Ok((sum, size))
}

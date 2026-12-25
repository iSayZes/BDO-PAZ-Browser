# `*.pcm` Simple Mesh Format

## Purpose

A triangle mesh with positions only: no materials, texture names or UVs. On client 3483, 14,281 of the 14,319 `.pcm` files sit next to a [`*.pam`](mesh_pam.md) of the same path under `object/`, and 14,156 of 14,280 of those hold fewer triangles than their `.pam`. sibercat/PAZ-Unpacker reads them as collision hulls; that use is not confirmed here. The Model tab of the browser draws them untextured (`PAZ-Parser/par_mesh.py`). Byte `0x04` of the `PAR ` header is `0x11`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records | Row bytes |
| ------ | -------------- | -------------------- | ----- | ------- | --------- |
| 1      | 3483 and later | `ex_ogremine_01.pcm` | 2,004 | -       | -         |

| Layout | File                 | Known           | Unknown     |
| ------ | -------------------- | --------------- | ----------- |
| 1      | `ex_ogremine_01.pcm` | 1,994 B (99.5%) | 10 B (0.5%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 1 | `6d252fa3b696`  |
| 3483   | Layout 1 | `6d252fa3b696`  |

<!-- versions:end -->

## Companion Files

None.

## Layout 1

### File Layout

| Offset           | Type                      | Field        | Notes |
| ---------------- | ------------------------- | ------------ | ----- |
| `+0x00`          | char[4]                   | magic        | ASCII `PAR ` |
| `+0x04`          | u8                        | kind         | `0x11` on every `.pcm` |
| `+0x05`          | u8                        | version      | `2` on all 14,319 files (client 3483) |
| `+0x06`          | bytes[10]                 | unknown_06   | `00 01 02 03 04 05 06 07 08 09` on 998 of 1,000 sampled files; `00 00 01 02 03 04 05 06 07 08` on 2 |
| `+0x10`          | u32                       | vertex_count |  |
| `+0x14`          | f32[vertex_count][3]      | positions    | x, y, z in centimetres per vertex, y up |
| `positions+0x00` | u32                       | index_count  | A multiple of 3 |
| `positions+0x04` | u16[index_count]          | indices      | Three per triangle, each below `vertex_count` |

## Notes

- Every `.pcm` on client 3483 walks to its last byte by this layout (14,319 files, checked with `par_mesh.py`).
- 11,979 of the 14,280 `.pcm` files with a non-empty `.pam` next to them lie inside that mesh's box widened by 5 cm on each side.

## Open Questions

### What the Game Uses `.pcm` For

The geometry is a reduced copy of the `.pam` beside it in most files, which fits a collision or occlusion hull. The client Lua or the files that place objects (`.ipam`, `.object`) may name the `.pcm` and its role.

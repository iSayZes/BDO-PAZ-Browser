# `*.pac` Character Mesh Format

## Purpose

Skinned meshes of player classes, NPCs, monsters, mounts and their gear under `character/model/`. A file holds submeshes, each with three levels of detail; a vertex names up to four bones through the file's bone palette. A submesh's texture is its name plus `.dds` (546 of 548 sampled submeshes find one, in `character/texture/` or `object/texture/`). The Model tab of the browser draws LOD 0 of every submesh (`PAZ-Parser/par_mesh.py`) and poses it on its `.pab` skeleton with the vertex bone indices and weights. Byte `0x04` of the `PAR ` header is `0x03`. On client 3483 there are 97,645 `.pac` files: 18,117 of version 1, 12,077 of version 2, 67,450 of version 3, and one that is not a `PAR ` file (see Notes).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                         | Bytes   | Records                                            | Row bytes |
| ------ | -------------- | -------------------------------------------- | ------- | -------------------------------------------------- | --------- |
| 1      | 3483 and later | `pem_00_gtb_0033_01.pac`                     | 51,931  | 8 Bone, 1,304 Vertex, 3 Lod                        | 32        |
| 1      | 3483 and later | `pew_ew_hel_0031_haircut.pac`                | 125     | 4 Entry, 4 Group                                   | 16        |
| 1      | 3483 and later | `pfw_00_customizing_lip_left_down_pick.pac`  | 2,002   | 47 Vertex, 3 Lod                                   | 32        |
| 1      | 3483 and later | `psw_00_cts_0033.pac`                        | 586,120 | 128 Bone, 19 Constraint Axis, 13,939 Vertex, 3 Lod | 32        |
| 1      | 3483 and later | `psw_00_customizing_eye_right_down_pick.pac` | 2,014   | 47 Vertex, 3 Lod                                   | 32        |
| 1      | 3483 and later | `psw_10_lb_0057.pac`                         | 73,812  | 1,784 Vertex, 3 Lod, 5 Entry                       | 32        |
| 1      | 3483 and later | `pvw_00_customizing_body_rfinger4_pick.pac`  | 2,002   | 49 Vertex, 3 Lod                                   | 32        |

| Layout | File                                         | Known             | Unknown           |
| ------ | -------------------------------------------- | ----------------- | ----------------- |
| 1      | `pem_00_gtb_0033_01.pac`                     | 41,478 B (79.9%)  | 10,453 B (20.1%)  |
| 1      | `pew_ew_hel_0031_haircut.pac`                | 42 B (33.6%)      | 83 B (66.4%)      |
| 1      | `pfw_00_customizing_lip_left_down_pick.pac`  | 1,605 B (80.2%)   | 397 B (19.8%)     |
| 1      | `psw_00_cts_0033.pac`                        | 474,571 B (81.0%) | 111,549 B (19.0%) |
| 1      | `psw_00_customizing_eye_right_down_pick.pac` | 1,617 B (80.3%)   | 397 B (19.7%)     |
| 1      | `psw_10_lb_0057.pac`                         | 59,430 B (80.5%)  | 14,382 B (19.5%)  |
| 1      | `pvw_00_customizing_body_rfinger4_pick.pac`  | 1,589 B (79.4%)   | 413 B (20.6%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 1 | `a46514ea19bf`  |
| 3483   | Layout 1 | `a46514ea19bf`  |

<!-- versions:end -->

## Companion Files

None read. The skeleton the bone ids belong to is a separate [`.pab`](skeleton_pab.md) file; a mesh does not name it, and its Finding a Mesh's Skeleton section has the folder rule that finds it.

## Layout 1

### File Layout

| Offset                       | Type                          | Field                      | Notes |
| ---------------------------- | ----------------------------- | -------------------------- | ----- |
| `+0x00`                      | char[4]                       | magic                      | ASCII `PAR ` |
| `+0x04`                      | u8                            | kind                       | `0x03` on every `PAR` `.pac` |
| `+0x05`                      | u8                            | version                    | `1`, `2` or `3`; version 1 has no Own Bones |
| `+0x06`                      | bytes[10]                     | unknown_06                 | `00 01 02 03 04 05 06 07 08 09` on 2,497 of 2,500 sampled files (client 3483); `00 00 01 02 03 04 05 06 07 08` on 3 |
| `+0x10`                      | Own Bones if version != 1     | own_bones                  |  |
| `own_bones+0x00`             | u8                            | palette_count              |  |
| `own_bones+0x01`             | u32[palette_count]            | bone_palette               | Bone ids; a vertex's `bone_indices` index this list |
| `bone_palette+0x00`          | u8                            | unknown_list_count         | `0` on 1,508 of 2,500 sampled files |
| `bone_palette+0x01`          | u8[unknown_list_count]        | unknown_list               | `0, 1, 2, ...` counting up from 0 in the most frequent sampled values |
| `unknown_list+0x00`          | bytes[8]                      | unknown_after_unknown_list | Two equal u32 values in the most frequent sampled values (`06 00 00 00 06 00 00 00`) |
| `unknown_list+0x08`          | u16                           | submesh_count              | `0` on the 493 placeholder files |
| `unknown_list+0x0A`          | Submesh[submesh_count]        | submeshes                  |  |
| `submeshes+0x00`             | f32[3]                        | bounds_min                 | Equals the smallest LOD 0 vertex x, y, z on 79,514 of 97,151 meshes with vertices |
| `submeshes+0x0C`             | f32[3]                        | bounds_max                 | Equals the largest LOD 0 vertex x, y, z on the same meshes |
| `submeshes+0x18`             | u8                            | group_count                | `0` on 72,540 of 97,644 files (client 3483) |
| `submeshes+0x19`             | Group[group_count]            | groups                     |  |

### Own Bones (variable: 4 bytes + bones)

Versions 2 and 3.

| Offset             | Type                               | Field         | Notes |
| ------------------ | ---------------------------------- | ------------- | ----- |
| `+0x00`            | u32                                | has_own_bones | `1` on 144 files (client 3483), among them `_0033` weapons (`pem_00_gtb_0033_01.pac`); `0` on the rest |
| `+0x04`            | u32 if has_own_bones = 1           | bone_count    |  |
| `bone_count+0x00`  | Bone[bone_count] if has_own_bones = 1 | bones      |  |

### Bone (variable: 306 bytes + constraint axes)

The Bone of a [`.pab` skeleton](skeleton_pab.md) without the name. The 9,027 bones of the 144 files on client 3483 back each reading below.

| Offset   | Type                                   | Field                 | Notes |
| -------- | -------------------------------------- | --------------------- | ----- |
| `+0x00`  | u32                                    | bone_id               | Unique within the file; `bone_palette` holds only these ids in 141 of the 144 files |
| `+0x04`  | i32                                    | parent_index          | `-1` on the first bone; below the bone's own index on every other |
| `+0x08`  | f32[16]                                | world_matrix          | `local_matrix` times the parent's `world_matrix` on all 9,027 bones |
| `+0x48`  | f32[16]                                | inverse_world_matrix  | The inverse of `world_matrix` on all 9,027 bones |
| `+0x88`  | f32[16]                                | local_matrix          | Built from `scale`, `rotation` and `translation` on all 9,027 bones |
| `+0xC8`  | f32[16]                                | inverse_local_matrix  | The inverse of `local_matrix` on all 9,027 bones |
| `+0x108` | f32[3]                                 | scale                 |  |
| `+0x114` | f32[4]                                 | rotation              | Unit quaternion x, y, z, w on all 9,027 bones |
| `+0x124` | f32[3]                                 | translation           | The last row of `local_matrix` |
| `+0x130` | u8                                     | dynamic_shape_count   | `0` on all 9,027 bones; in a `.pab` the shapes follow it |
| `+0x131` | u8                                     | constraint_axis_count | `1` on 38 bones (`psw_00_cts_0033.pac`), `0` on the rest |
| `+0x132` | Constraint Axis[constraint_axis_count] | constraint_axes       |  |

### Constraint Axis (36 bytes)

As in [`skeleton_pab.md`](skeleton_pab.md).

| Offset  | Type   | Field               | Notes |
| ------- | ------ | ------------------- | ----- |
| `+0x00` | f32[3] | position_in_world   | Metres |
| `+0x0C` | f32[3] | twist_axis_in_world | A unit vector |
| `+0x18` | f32[3] | plane_axis_in_world | A unit vector at right angles to `twist_axis_in_world` |

### Submesh (variable: 3 bytes + name and LODs)

| Offset       | Type              | Field          | Notes |
| ------------ | ----------------- | -------------- | ----- |
| `+0x00`      | u8                | name_length    | `0` allowed: the submesh then has no texture |
| `+0x01`      | char[name_length] | name           | Also the texture name without `.dds` (`PHM_00_UW_LB_0017`) |
| `name+0x00`  | u16               | unknown_name_00 | `1` on all 4,690 sampled submeshes |
| `name+0x02`  | Lod[3]            | lods           | Most detailed first; LOD 1 is empty on 34 and LOD 2 on 450 of 4,690 sampled submeshes |

### Lod (variable: 6 bytes + vertices and indices)

| Offset          | Type                 | Field        | Notes |
| --------------- | -------------------- | ------------ | ----- |
| `+0x00`         | u16                  | vertex_count |  |
| `+0x02`         | Vertex[vertex_count] | vertices     |  |
| `vertices+0x00` | u32                  | index_count  | A multiple of 3 |
| `vertices+0x04` | u16[index_count]     | indices      | Three per triangle, each below `vertex_count` |

### Vertex (32 bytes)

| Offset  | Type     | Field        | Notes |
| ------- | -------- | ------------ | ----- |
| `+0x00` | f32[3]   | position     | x, y, z in centimetres, y up |
| `+0x0C` | bytes[4] | unknown_0c   | Not a normal as four u8 scaled to -1 to 1: no byte order matches the face normals |
| `+0x10` | f16[2]   | uv           | Texture u, v; the Model tab maps the texture with them |
| `+0x14` | bytes[4] | unknown_14   | Not a normal by the same test |
| `+0x18` | u8[4]    | bone_indices | Index into `bone_palette`; below `palette_count` wherever the weight is not `0`, on all 4,690 sampled LOD 0 lists |
| `+0x1C` | u8[4]    | bone_weights | Add up to 254 to 257; sorted largest first on 4,685 of 4,690 sampled lists |

### Group (variable: 1 byte + entries)

| Offset  | Type               | Field       | Notes |
| ------- | ------------------ | ----------- | ----- |
| `+0x00` | u8                 | entry_count | 1 to 6 on client 3483 |
| `+0x01` | Entry[entry_count] | entries     |  |

### Entry (16 bytes)

| Offset  | Type   | Field      | Notes |
| ------- | ------ | ---------- | ----- |
| `+0x00` | f32    | unknown_00 |  |
| `+0x04` | f32[3] | unknown_04 | A unit vector on 226,683 of 226,908 entries (client 3483) |

## Notes

- Every `PAR` `.pac` on client 3483 walks to its last byte by this layout (97,644 files, checked with a walk of the groups after the submeshes). `character/model/1_pc/5_pbw/armor/38_underwear/pbw_99_uw_0000.pac` is a 178-byte file with no `PAR ` magic that starts with a `Combination` name and holds a 3-vertex stub.
- 493 files have `submesh_count` `0`: the bounds and groups follow the palette directly (`pew_ew_hel_0031_haircut.pac`).
- The sampled counts come from 2,500 random `.pac` files of client 3483.
- sibercat/PAZ-Unpacker (MIT) gave the first reading of the header versions, the bone records, the palette and the vertex position, UV, bone indices and weights. It reads the bone matrices as local, inverse local, bind and inverse bind transforms; the matrix chain puts the world (bind) matrices first (see Bone).

## Open Questions

### What the Trailer Bounds Cover

`bounds_min` and `bounds_max` equal the LOD 0 vertex box on 79,514 of 97,151 meshes. On the other 17,637 they differ; a box over all LODs, the bind pose or a fixed margin are the first things to compare.

### The Groups of 16-Byte Entries

Each entry is a float and a unit vector, so a plane is the likely reading. `character/partcutdesc.xml` names the parts a worn piece hides, and comparing its entries with the files that have groups may show whether these planes cut a mesh where another piece covers it.

### `unknown_list` and the Eight Bytes After It

A u8-counted list that counts up from 0 on most files, then 8 bytes that hold two equal u32 values in the most frequent sampled values. Their link to `palette_count` or `submesh_count` is not checked yet.

### Palette Ids Outside the Own Bones

On 3 of the 144 files with their own bones, `bone_palette` holds an id that none of the file's bones has (`pcw_00_mgt_0033.pac`, `pcw_00_mgt_0033_in.pac` and `pkow_tail_01.pac`, 2 to 4 ids each). No `.pab` on client 3483 holds them either.

### Vertex Bytes `0x0C` and `0x14`

Four bytes each that change per vertex but are not a plain u8 normal. A decode that matches the face normals would name them.

# `*.pab` Skeleton Format

## Purpose

Bone hierarchies of the skinned meshes under `character/model/`: per bone its name, parent, bind pose matrices and local scale, rotation and translation, then optional collision shapes and constraint axes, and after the bones a list of bone volumes. A `.pac` mesh names bones by `bone_id` in its `bone_palette` (see [`mesh_pac.md`](mesh_pac.md)); the skeleton holding those ids is a `.pab` file in the mesh's folder or a folder above it (see Finding a Mesh's Skeleton). The Model tab of the browser draws the bones and poses `.pac` meshes on them (`PAZ-Parser/par_skeleton.py`). Byte `0x04` of the `PAR ` header is `0x01`. On client 3483 there are 2,007 `.pab` files: 1 of version 2, 970 of version 3 and 1,036 of version 4, with 1 to 256 bones each.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                               | Bytes   | Records                                                           | Row bytes                    |
| ------ | -------------- | -------------------------------------------------- | ------- | ----------------------------------------------------------------- | ---------------------------- |
| 1      | 3483 and later | `c0008_01.pab`                                     | 334     | 1 Bone                                                            | 314                          |
| 1      | 3483 and later | `character/model/4_riding/r0009_wagons/prw_01.pab` | 20,930  | 58 Bone, 3 Dynamic Shape, 5 Constraint Axis                       | 312 to 535, 329 on average   |
| 1      | 3483 and later | `character/model/4_riding/r0010_wagonm/prw_01.pab` | 116,186 | 221 Bone V4, 19 Dynamic Shape, 22 Typed Shape, 23 Constraint Axis | 312 to 4,827, 517 on average |
| 1      | 3483 and later | `m0065_01.pab`                                     | 9,219   | 26 Bone V4, 14 Typed Shape, 14 Constraint Axis                    | 313 to 385, 354 on average   |
| 1      | 3483 and later | `m0099_01.pab`                                     | 38,106  | 121 Bone                                                          | 314 to 333, 315 on average   |
| 1      | 3483 and later | `m0428_01.pab`                                     | 58,919  | 186 Bone V4                                                       | 312 to 323, 316 on average   |
| 1      | 3483 and later | `pdw_01.pab`                                       | 74,474  | 230 Bone V4, 4 Typed Shape, 4 Constraint Axis                     | 312 to 373, 324 on average   |
| 1      | 3483 and later | `t0002_05.pab`                                     | 414     | 1 Bone, 1 Bone Volume                                             | 312                          |
| 1      | 3483 and later | `t0303_event_xmas_bigsnowman_0001.pab`             | 1,247   | 1 Bone V4, 1 Dynamic Shape, 1 Bone Volume                         | 313                          |
| 1      | 3483 and later | `t0311_01.pab`                                     | 526     | 1 Bone V4, 1 Dynamic Shape, 1 Bone Volume                         | 312                          |

| Layout | File                                               | Known              | Unknown     |
| ------ | -------------------------------------------------- | ------------------ | ----------- |
| 1      | `c0008_01.pab`                                     | 324 B (97.0%)      | 10 B (3.0%) |
| 1      | `character/model/4_riding/r0009_wagons/prw_01.pab` | 20,920 B (100.0%)  | 10 B (0.0%) |
| 1      | `character/model/4_riding/r0010_wagonm/prw_01.pab` | 116,140 B (100.0%) | 46 B (0.0%) |
| 1      | `m0065_01.pab`                                     | 9,209 B (99.9%)    | 10 B (0.1%) |
| 1      | `m0099_01.pab`                                     | 38,096 B (100.0%)  | 10 B (0.0%) |
| 1      | `m0428_01.pab`                                     | 58,909 B (100.0%)  | 10 B (0.0%) |
| 1      | `pdw_01.pab`                                       | 74,448 B (100.0%)  | 26 B (0.0%) |
| 1      | `t0002_05.pab`                                     | 404 B (97.6%)      | 10 B (2.4%) |
| 1      | `t0303_event_xmas_bigsnowman_0001.pab`             | 1,237 B (99.2%)    | 10 B (0.8%) |
| 1      | `t0311_01.pab`                                     | 516 B (98.1%)      | 10 B (1.9%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 1 | `4b97b1b4989a`  |
| 3483   | Layout 1 | `4b97b1b4989a`  |

<!-- versions:end -->

## Companion Files

None read. The `.pac` meshes that use the skeleton do not name it, and it does not name them.

## Layout 1

### File Layout

| Offset            | Type                              | Field         | Notes |
| ----------------- | --------------------------------- | ------------- | ----- |
| `+0x00`           | char[4]                           | magic         | ASCII `PAR ` |
| `+0x04`           | u8                                | kind          | `0x01` on every `.pab` |
| `+0x05`           | u8                                | version       | `2`, `3` or `4`; version 4 picks Bone V4 |
| `+0x06`           | bytes[10]                         | unknown_06    | `00 01 02 03 04 05 06 07 08 09` on 2,001 of 2,007 files (client 3483); `FF 00 01 02 03 04 05 06 07 08` on 6 |
| `+0x10`           | u16                               | bone_count    | `1` to `256` on client 3483 |
| `+0x12`           | Bone[bone_count] if version != 4  | bones         |  |
| `bones+0x00`      | Bone V4[bone_count] if version = 4 | bones_v4     |  |
| `bones_v4+0x00`   | u16                               | volume_count  | `0` on 1,619 of 2,007 files (client 3483), up to `17` |
| `bones_v4+0x02`   | Bone Volume[volume_count]         | volumes       |  |

### Bone (variable: 307 bytes + name, shapes and constraint axes)

Versions 2 and 3. The 2016 `PACharacterBoneNode` names the fields (see Field Names).

| Offset                    | Type                                     | Field                 | Notes |
| ------------------------- | ---------------------------------------- | --------------------- | ----- |
| `+0x00`                   | u32                                      | bone_id               | lookup3 `hashlittle` of the name bytes with seed `0xC5EDE` on all 97,038 bones (client 3483); the id a `.pac` `bone_palette` lists |
| `+0x04`                   | u8                                       | name_length           |  |
| `+0x05`                   | char[name_length]                        | name                  | ASCII, except 11 CP949 names in 9 files (`소매`) |
| `name+0x00`               | i32                                      | parent_index          | `-1` on the first bone and only there; below the bone's own index on every other |
| `name+0x04`               | f32[16]                                  | world_matrix          | Bind pose in model space, row-major with the translation in the last row: `local_matrix` times the parent's `world_matrix` on all 97,038 bones; `local_matrix` on the root |
| `name+0x44`               | f32[16]                                  | inverse_world_matrix  | The inverse of `world_matrix` on 96,987 of 97,038 bones |
| `name+0x84`               | f32[16]                                  | local_matrix          | Relative to the parent; built from `scale`, `rotation` and `translation` on 96,882 of 97,038 bones |
| `name+0xC4`               | f32[16]                                  | inverse_local_matrix  | The inverse of `local_matrix` on 97,021 of 97,038 bones |
| `name+0x104`              | f32[3]                                   | scale                 | `1, 1, 1` on 95,504 of 97,038 bones |
| `name+0x110`              | f32[4]                                   | rotation              | Unit quaternion x, y, z, w |
| `name+0x120`              | f32[3]                                   | translation           | Centimetres; the last row of `local_matrix` |
| `name+0x12C`              | u8                                       | dynamic_shape_count   | `0` or `1`; `1` on 126 bones in 15 version 3 wagon skeletons (client 3483) |
| `name+0x12D`              | Dynamic Shape[dynamic_shape_count]       | dynamic_shapes        |  |
| `dynamic_shapes+0x00`     | u8                                       | constraint_axis_count | `0` or `1` |
| `dynamic_shapes+0x01`     | Constraint Axis[constraint_axis_count]   | constraint_axes       |  |

### Bone V4 (variable: 307 bytes + name, shapes and constraint axes)

Version 4: each dynamic shape starts with a shape type.

| Offset                    | Type                                     | Field                 | Notes |
| ------------------------- | ---------------------------------------- | --------------------- | ----- |
| `+0x00`                   | u32                                      | bone_id               | As in Bone |
| `+0x04`                   | u8                                       | name_length           |  |
| `+0x05`                   | char[name_length]                        | name                  | As in Bone |
| `name+0x00`               | i32                                      | parent_index          | As in Bone |
| `name+0x04`               | f32[16]                                  | world_matrix          | As in Bone |
| `name+0x44`               | f32[16]                                  | inverse_world_matrix  | As in Bone |
| `name+0x84`               | f32[16]                                  | local_matrix          | As in Bone |
| `name+0xC4`               | f32[16]                                  | inverse_local_matrix  | As in Bone |
| `name+0x104`              | f32[3]                                   | scale                 | As in Bone |
| `name+0x110`              | f32[4]                                   | rotation              | As in Bone |
| `name+0x120`              | f32[3]                                   | translation           | As in Bone |
| `name+0x12C`              | u8                                       | dynamic_shape_count   | `0` or `1`; `1` on 2,009 bones (client 3483) |
| `name+0x12D`              | Typed Shape[dynamic_shape_count]         | dynamic_shapes        |  |
| `dynamic_shapes+0x00`     | u8                                       | constraint_axis_count | `0` or `1` |
| `dynamic_shapes+0x01`     | Constraint Axis[constraint_axis_count]   | constraint_axes       |  |

### Typed Shape (variable: 16 bytes + shape body)

Version 4 is newer than the 2016 loader, so the fields here are read from the client 3483 files against the `.pac` meshes of the same skeleton (see Typed Shapes Against the Mesh).

| Offset                 | Type                       | Field             | Notes |
| ---------------------- | -------------------------- | ----------------- | ----- |
| `+0x00`                | u32                        | shape             | See Shape Values; `1` on 1,930 of 2,009 shapes (client 3483), `2` on 58, `4` on 12, `0` on 9 |
| `+0x04`                | f32[3]                     | position_in_world | Where the shape sits, in model space and metres as in Constraint Axis; on the bone's local x axis within 1 mm on 1,606 of 2,009 shapes (client 3483) |
| `+0x10`                | f32[3] if shape = 0        | unknown_box       | `-0.04, 0.332, 0.356` on all 9 (client 3483) |
| `unknown_box+0x00`     | f32 if shape = 1           | cylinder_length   | Along the bone's local x axis |
| `cylinder_length+0x00` | f32 if shape = 1           | cylinder_radius   |  |
| `cylinder_radius+0x00` | Dynamic Shape if shape = 2 | mesh              | Points in the bone's local space, in metres |
| `mesh+0x00`            | f32 if shape = 4           | unknown_shape_4   | `0.04` to `0.081` on client 3483 |

### Dynamic Shape (variable: 4 bytes + vertices and indices)

The 2016 `PADynamicShape`: `_vertexArr` and `_indexArr`.

| Offset          | Type                     | Field        | Notes |
| --------------- | ------------------------ | ------------ | ----- |
| `+0x00`         | u16                      | vertex_count |  |
| `+0x02`         | f32[vertex_count][3]     | vertices     | x, y, z |
| `vertices+0x00` | u16                      | index_count  | A multiple of 3 |
| `vertices+0x02` | u16[index_count]         | indices      | Three per triangle, each below `vertex_count` on every shape and volume of client 3483 |

### Constraint Axis (36 bytes)

The 2016 `PAConstraintAxisInfo`.

| Offset  | Type   | Field               | Notes |
| ------- | ------ | ------------------- | ----- |
| `+0x00` | f32[3] | position_in_world   | Metres: times 100 it is within 0.1 cm of the bone's `world_matrix` translation on 1,987 of 2,181 axes (client 3483) |
| `+0x0C` | f32[3] | twist_axis_in_world | A unit vector on all 2,181 |
| `+0x18` | f32[3] | plane_axis_in_world | A unit vector at right angles to `twist_axis_in_world` on all 2,181 |

### Bone Volume (variable: 70 bytes + shape body)

The 2016 `PABoneVolumeInfo`, in another member order; the Notes cells name the member the 2016 loader writes each field to.

| Offset                  | Type                       | Field             | Notes |
| ----------------------- | -------------------------- | ----------------- | ----- |
| `+0x00`                 | u32                        | parent_bone_index | Index into `bones`; below `bone_count` on all 497 volumes (client 3483) |
| `+0x04`                 | f32[16]                    | local_matrix      | `_localTM` |
| `+0x44`                 | u8                         | volume_type       | See Volume Type Values; `0` on 460 of 497 volumes (client 3483), `2` on 37 |
| `+0x45`                 | u8                         | shape             | See Shape Values; `2` on 480, `0` on 15, `1` on 2 |
| `+0x46`                 | f32 if shape = 0           | box_length        | `_length` |
| `box_length+0x00`       | f32 if shape = 0           | box_width         | `_width` |
| `box_width+0x00`        | f32 if shape = 0           | box_height        | `_height` |
| `box_height+0x00`       | f32 if shape = 1           | cylinder_radius   | `_radius` |
| `cylinder_radius+0x00`  | f32 if shape = 1           | cylinder_height   | `_height` |
| `cylinder_height+0x00`  | Dynamic Shape if shape = 2 | mesh              | `_mesh` |

## Shape Values

The 2016 `EBvShape` names `0` to `3`; `4` came later and holds one float.

| Value | Name                 | Body |
| ----- | -------------------- | ---- |
| 0     | `eBvS_Box`           | Length, width, height |
| 1     | `eBvS_Cylinder`      | Radius, height |
| 2     | `eBvS_Mesh`          | Dynamic Shape |
| 3     | `eBvS_None`          | Not seen; the 2016 loader fails the file at a volume of this shape, as at a wrong header |
| 4     | Not in the 2016 enum | `f32` |

## Volume Type Values

The 2016 `EBvType`.

| Value | Name             |
| ----- | ---------------- |
| 0     | `eBvT_Carrier`   |
| 1     | `eBvT_Reserve1`  |
| 2     | `eBvT_Collision` |
| 3     | `eBvT_None`      |

## Field Names

The 2016 `PACharacterBoneNode` holds `_worldNodeTM`, `_invWorldNodeTM`, `_localNodeTM`, `_invLocalNodeTM`, `_s_local`, `_r_local` (x, y, z, w), `_t_local`, `_nameHash`, `_parentBoneIdx`, `_name`, `_dynamicShapeArr` and `_constraintAxisInfoArr`. The 2016 loader, `PACharacterBone::loadSkeletonResource`, reads each Bone field into its member in file order: the first matrix into `_worldNodeTM`, the second into `_invWorldNodeTM` (the struct lists the inverse first), `dynamic_shape_count` as the size of `_dynamicShapeArr` and `constraint_axis_count` as the size of `_constraintAxisInfoArr`. The client 3483 files agree: the matrix chain and the inverses in the Bone notes, the name hash over all 97,038 bones. `PACharacterBone` keeps the skeleton file name (`_skeletonFilename`) and a list of `PABoneVolumeInfo` (`_boneVolumeInfoArr`), the Bone Volume records.

## Typed Shapes Against the Mesh

For each Typed Shape, the vertices of the `.pac` meshes in the skeleton's folder whose largest weight is on the shape's bone were taken in model space (client 3483; 1,695 cylinders found such vertices, the other shapes none in the same folder).

| Reading | Result |
| ------- | ------ |
| `position_in_world` of a cylinder is its centre | Moved into the bone's space, it lies on the local x axis on 1,549 of 1,930 cylinders, at x = half the first float on 521 |
| First float is the length, second the radius | A median 66% of the bone's vertices fall inside the cylinder (with 25% slack); read the other way round, 36% |
| `position_in_world` of a mesh shape is the bone | Within 1 mm of the bone's position on 48 of 58 |
| Mesh points are in the bone's local space, in metres | Moved by `world_matrix`, their box overlaps the bone's vertex box best on 38 of 45 mesh shapes (version 3 and 4) with vertices, ahead of centimetres or model space |

The version 3 Dynamic Shape points read the same way.

## Finding a Mesh's Skeleton

For a `.pac` with a non-empty `bone_palette`, walk from the mesh's folder up the tree and take the nearest folder with a `.pab` that holds every palette id that is not one of the mesh's own bones. On client 3483 that finds a skeleton for 96,352 of the 97,151 meshes with a palette; for 98 of them the nearest such folder holds more than one fitting `.pab`. Of the other 799, 527 miss 1 to more than 5 ids against the nearest `.pab` and 272 have no `.pab` above them (109 under `character/model/2_mon/m0127_sd_head`). The ids are name hashes, so a palette id also matches a bone of that name in an unrelated skeleton.

## Notes

- Every `.pab` on client 3483 walks to its last byte by this layout (2,007 files).
- The 2016 loader accepts `kind` `1` with `version` `3` only and reads every version 3 structure as this layout does. It also sets bit `volume_type` of `_boneVolumeTypeBitFlag` for each volume.
- The `.pac` Bone record is this Bone with no name: the same matrices, scale, rotation and translation, then the two counts; the `dynamic_shape_count` of all 9,027 `.pac` bones is `0`.
- sibercat/PAZ-Unpacker (MIT) gave the first reading of the header, the bone name, parent and matrices. It reads the matrices as local, inverse local, bind and inverse bind; the chain check puts the world (bind) matrices first. It guesses the block after `translation` from the record after it (0, 24, 36, 56 or 60 bytes); the two counts and the shape type give its size.

## Open Questions

### Box and Shape 4 Bodies of a Typed Shape

The 9 box bodies on client 3483 are one value, `-0.04, 0.332, 0.356`, on the flag bones of three train and wagon skeletons; a negative first float does not fit a length, and one value gives nothing to compare. The 12 shape `4` bodies are four values on the `B_Add_b_00` to `B_Add_b_03` bones of `pdw_01.pab` and two monster skeletons. Each `position_in_world` sits about that float out along the bone's local x axis (`0.0436` for `0.0399`), and the `pdw` mesh vertices of those bones lie a median `0.043` to `0.068` from it, so a sphere radius is the lead; four shapes are too few to name it.

### `unknown_06`

The same ten bytes as `unknown_06` of [`mesh_pac.md`](mesh_pac.md). Six skeletons start them with `FF`. The 2016 loader fills its header buffer with `0` to `9` before it reads the file and never checks these bytes, so they are likely a header default the exporter writes.

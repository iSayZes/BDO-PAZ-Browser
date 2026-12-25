# `*.paa` Animation Format

## Purpose

Animation clips under `character/motion/`: per bone a list of scale, rotation and translation keys with millisecond times. A clip names its bones by the `bone_id` name hashes of a [`.pab` skeleton](skeleton_pab.md); the keys are local transforms in that skeleton's frame. The Model tab of the browser plays a clip on its skeleton (`PAZ-Parser/par_animation.py`). Byte `0x04` of the `PAR ` header is `0x02`. On client 3483 there are 71,286 `.paa` files: 71,285 of version 2 and one of version 1, with 0 to 254 bones and 0.033 to 65.33 seconds each.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                                                                     | Bytes     | Records                                                               | Row bytes |
| ------ | -------------- | ---------------------------------------------------------------------------------------- | --------- | --------------------------------------------------------------------- | --------- |
| 1      | 3483 and later | `character/motion/6_object/t0093_the_outside_sink_0001/t0093_00_00_00_stand_idle_00.paa` | 88        | 2 Scale Key V1, 2 Rotation Key V1, 2 Translation Key V1               | 8         |
| 1      | 3483 and later | `character/motion/7_montower/m0130_redgoblinbuff_0003/m0130_00_00_00_stand_idle_00.paa`  | 26        | -                                                                     | -         |
| 1      | 3483 and later | `cs_calpheon_01_cob0003_effect_0138_004.paa`                                             | 662       | 76 Translation Key                                                    | 8         |
| 1      | 3483 and later | `cs_pedu2_4f_01_pdkl_00.paa`                                                             | 2,362,322 | 271 Scale Key, 189,998 Rotation Key, 57,301 Translation Key, 174 Node | 10        |
| 1      | 3483 and later | `pmyf_00_00_rh_riding_run_l_drift_dash_00.paa`                                           | 77,510    | 305 Scale Key, 6,067 Rotation Key, 1,543 Translation Key, 203 Node    | 10        |

| Layout | File                                                                                     | Known                | Unknown      |
| ------ | ---------------------------------------------------------------------------------------- | -------------------- | ------------ |
| 1      | `character/motion/6_object/t0093_the_outside_sink_0001/t0093_00_00_00_stand_idle_00.paa` | 78 B (88.6%)         | 10 B (11.4%) |
| 1      | `character/motion/7_montower/m0130_redgoblinbuff_0003/m0130_00_00_00_stand_idle_00.paa`  | 16 B (61.5%)         | 10 B (38.5%) |
| 1      | `cs_calpheon_01_cob0003_effect_0138_004.paa`                                             | 652 B (98.5%)        | 10 B (1.5%)  |
| 1      | `cs_pedu2_4f_01_pdkl_00.paa`                                                             | 2,362,312 B (100.0%) | 10 B (0.0%)  |
| 1      | `pmyf_00_00_rh_riding_run_l_drift_dash_00.paa`                                           | 77,500 B (100.0%)    | 10 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 1 | `bfa09d643c7d`  |
| 3483   | Layout 1 | `bfa09d643c7d`  |

<!-- versions:end -->

## Companion Files

None read. The skeleton the bone ids belong to is a `.pab` file that the clip does not name.

## Layout 1

### File Layout

| Offset          | Type                              | Field         | Notes |
| --------------- | --------------------------------- | ------------- | ----- |
| `+0x00`         | char[4]                           | magic         | ASCII `PAR ` |
| `+0x04`         | u8                                | kind          | `0x02` on every `.paa` |
| `+0x05`         | u8                                | version       | `2` on 71,285 of 71,286 files (client 3483), `1` on one; version 1 picks Node V1 |
| `+0x06`         | bytes[10]                         | unknown_06    | `00 01 02 03 04 05 06 07 08 09` on 71,078 files (client 3483); `00 00 01 02 03 04 05 06 07 08` on 208 |
| `+0x10`         | u16                               | node_count    | `0` on 913 files (client 3483), up to `254` |
| `+0x12`         | f32                               | duration      | `_animationTime`, seconds; the last key's `time` in seconds on 69,633 of the 70,373 clips with nodes (client 3483), later than it on the rest |
| `+0x16`         | u32                               | key_data_size | `_dataSizeInByte`: the bytes of every key in the file, ids and counts left out, on all 71,286 files |
| `+0x1A`         | Node[node_count] if version != 1  | nodes         |  |
| `nodes+0x00`    | Node V1[node_count] if version = 1 | nodes_v1     |  |

### Node (variable: 10 bytes + keys)

The 2016 `PACharacterAnimationNode`.

| Offset                | Type                                     | Field                 | Notes |
| --------------------- | ---------------------------------------- | --------------------- | ----- |
| `+0x00`               | u32                                      | bone_id               | `_hash`: a `.pab` `bone_id` on 262,385 of 263,395 nodes in 2,000 sampled clips (client 3483) |
| `+0x04`               | u16                                      | scale_key_count       | `_num_s_keys` |
| `+0x06`               | Scale Key[scale_key_count]               | scale_keys            |  |
| `scale_keys+0x00`     | u16                                      | rotation_key_count    | `_num_r_keys` |
| `scale_keys+0x02`     | Rotation Key[rotation_key_count]         | rotation_keys         |  |
| `rotation_keys+0x00`  | u16                                      | translation_key_count | `_num_t_keys` |
| `rotation_keys+0x02`  | Translation Key[translation_key_count]   | translation_keys      |  |

### Scale Key (8 bytes)

The 2016 `s_key`.

| Offset  | Type   | Field | Notes |
| ------- | ------ | ----- | ----- |
| `+0x00` | u16    | time  | `_t`, milliseconds; the first key of every list is `0` and the times rise in every list of the 2,000 sampled clips |
| `+0x02` | f16[3] | scale | `_v`; `1.0` on 97.6% of the sampled values |

### Rotation Key (10 bytes)

The 2016 `r_key`.

| Offset  | Type   | Field    | Notes |
| ------- | ------ | -------- | ----- |
| `+0x00` | u16    | time     | As in Scale Key |
| `+0x02` | f16[4] | rotation | `_v`, a unit quaternion x, y, z, w relative to the parent bone |

### Translation Key (8 bytes)

The 2016 `t_key`.

| Offset  | Type   | Field       | Notes |
| ------- | ------ | ----------- | ----- |
| `+0x00` | u16    | time        | As in Scale Key |
| `+0x02` | f16[3] | translation | `_v`, centimetres relative to the parent bone |

### Node V1 (variable: 10 bytes + keys)

Version 1: the same sizes with i16 values.

| Offset                | Type                                      | Field                 | Notes |
| --------------------- | ----------------------------------------- | --------------------- | ----- |
| `+0x00`               | u32                                       | bone_id               | As in Node |
| `+0x04`               | u16                                       | scale_key_count       | As in Node |
| `+0x06`               | Scale Key V1[scale_key_count]             | scale_keys            |  |
| `scale_keys+0x00`     | u16                                       | rotation_key_count    | As in Node |
| `scale_keys+0x02`     | Rotation Key V1[rotation_key_count]       | rotation_keys         |  |
| `rotation_keys+0x00`  | u16                                       | translation_key_count | As in Node |
| `rotation_keys+0x02`  | Translation Key V1[translation_key_count] | translation_keys      |  |

### Scale Key V1 (8 bytes)

| Offset  | Type   | Field | Notes |
| ------- | ------ | ----- | ----- |
| `+0x00` | u16    | time  | As in Scale Key |
| `+0x02` | i16[3] | scale | `1000` where version 2 holds `1.0` |

### Rotation Key V1 (10 bytes)

| Offset  | Type   | Field    | Notes |
| ------- | ------ | -------- | ----- |
| `+0x00` | u16    | time     | As in Scale Key |
| `+0x02` | i16[4] | rotation | `16384, -16384, 16384, -16384` in the one file: a unit quaternion over 32,768 |

### Translation Key V1 (8 bytes)

| Offset  | Type   | Field       | Notes |
| ------- | ------ | ----------- | ----- |
| `+0x00` | u16    | time        | As in Scale Key |
| `+0x02` | i16[3] | translation | `0` in the one file, so its scale does not show |

## Finding a Clip's Skeleton

A clip names no skeleton. The motion folders mirror the model folders by their first two levels: the clips under `character/motion/1_pc/17_psw/` belong with the skeletons under `character/model/1_pc/17_psw/`. In 2,000 sampled clips (client 3483), 1,845 have a `.pab` that holds every bone id they name, and for 1,650 of them such a skeleton sits under the mirrored model folder. A mirrored folder also holds clips of other skeletons (pets, mounts, gear), so the browser takes the `.pab` under it that holds the most of the clip's ids.

## Notes

- Every `.paa` on client 3483 walks to its last byte by this layout (71,286 files). The version 1 file is `character/motion/6_object/t0093_the_outside_sink_0001/t0093_00_00_00_stand_idle_00.paa`.
- The 2016 loader, `PACharacterAnimation::loadAnimationData`, accepts `kind` `2` with `version` `2` only. It reads `node_count`, `duration` into `_animationTime` (a negative value becomes `0`), `key_data_size` into `_dataSizeInByte` (the size of the key buffer it allocates), then per node `bone_id` and the three counted lists, each key copied as is.
- The keys are local transforms of the skeleton's bones: in 500 sampled clips, matched to the `.pab` holding most of their bone ids, the first rotation key equals the bone's `rotation` on 20,690 of 65,454 nodes (309 when read w first) and the first translation key its `translation` in centimetres on 39,501.
- sibercat/PAZ-Unpacker (MIT) gave the first reading of the node and key layout.

## Open Questions

### `unknown_06`

The same ten bytes as `unknown_06` of [`skeleton_pab.md`](skeleton_pab.md), where the 2016 loader fills its header buffer with `0` to `9` before it reads the file. 208 clips hold `00 00 01 02 03 04 05 06 07 08`.

# `*.pam` Static Mesh Format

## Purpose

Static meshes: world objects, houses, furniture, decals and the sector LOD meshes of `mapdata_real/`. A file holds one triangle list split into materials, each with the file name of its texture (`wood_66.dds`), which sits in the mesh's own folder or in `object/texture/`. The Model tab of the browser draws them (`PAZ-Parser/par_mesh.py`). It is one of the `PAR ` files, with [`*.pcm`](mesh_pcm.md) and [`*.pac`](mesh_pac.md); byte `0x04` names the kind (`0x06` here). On client 3483 there are 61,175 files: 2,739 of version 4, 49,515 of version 5 and 8,921 of version 6.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                              | Bytes     | Records                        | Row bytes |
| ------ | -------------- | --------------------------------- | --------- | ------------------------------ | --------- |
| 1      | 3483 and later | `52_10_0_lod.pam`                 | 3,267,132 | 90,802 Vertex                  | 28        |
| 1      | 3483 and later | `barricade_metal_01_hh_nr.pam`    | 2,056     | 24 Vertex                      | 28        |
| 1      | 3483 and later | `devildom_lava_08a.pam`           | 2,008     | 18 Vertex V6                   | 32        |
| 1      | 3483 and later | `inhouse_camping_ori_camp_01.pam` | 5,927,188 | 26 Material, 145,769 Vertex V6 | 32        |
| 1      | 3483 and later | `ori_obj_bamboo_basket_01.pam`    | 1,040     | -                              | -         |
| 1      | 3483 and later | `sectorhlod_-19_-1_-6_2_9.pam`    | 2,004     | 22 Vertex                      | 28        |

| Layout | File                              | Known               | Unknown             |
| ------ | --------------------------------- | ------------------- | ------------------- |
| 1      | `52_10_0_lod.pam`                 | 2,176,499 B (66.6%) | 1,090,633 B (33.4%) |
| 1      | `barricade_metal_01_hh_nr.pam`    | 763 B (37.1%)       | 1,293 B (62.9%)     |
| 1      | `devildom_lava_08a.pam`           | 715 B (35.6%)       | 1,293 B (64.4%)     |
| 1      | `inhouse_camping_ori_camp_01.pam` | 3,593,879 B (60.6%) | 2,333,309 B (39.4%) |
| 1      | `ori_obj_bamboo_basket_01.pam`    | 35 B (3.4%)         | 1,005 B (96.6%)     |
| 1      | `sectorhlod_-19_-1_-6_2_9.pam`    | 731 B (36.5%)       | 1,273 B (63.5%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 1 | `dec78e49bfee`  |
| 3483   | Layout 1 | `dec78e49bfee`  |

<!-- versions:end -->

## Companion Files

None. The textures the materials name are separate `.dds` files the Model tab loads; a sector LOD mesh names a texture the client does not ship (`52_0_10_LOD.dds` in `52_10_0_lod.pam`) and has a `.dds` of its own name next to it (`52_10_0_lod.dds`).

## Layout 1

### File Layout

Materials come first, then the vertices of every material, then the indices of every material. A material's indices count from its own first vertex (`base_vertex`).

| Offset              | Type                                              | Field           | Notes |
| ------------------- | ------------------------------------------------- | --------------- | ----- |
| `+0x00`             | char[4]                                           | magic           | ASCII `PAR ` |
| `+0x04`             | u8                                                | kind            | `0x06` on every `.pam` |
| `+0x05`             | u8                                                | version         | `4`, `5` or `6`; picks the material and vertex records |
| `+0x06`             | bytes[10]                                         | unknown_06      | `00 01 02 03 04 05 06 07 08 09` on 2,457 of 2,500 sampled files (client 3483); `00 01 02 03 04 05 06 07 08 FF` on 40, `00 00 01 02 03 04 05 06 07 08` on 3 |
| `+0x10`             | u32                                               | material_count  | `0` on 1 file (`ori_obj_bamboo_basket_01.pam`) |
| `+0x14`             | f32[3]                                            | bounds_min      | Equals the smallest vertex x, y, z on 2,497 of 2,500 sampled files |
| `+0x20`             | f32[3]                                            | bounds_max      | Equals the largest vertex x, y, z on the same files |
| `+0x2C`             | u32                                               | unknown_2c      | `0` on 1,966 of 2,500 sampled files, `1` on 517, up to `6` |
| `+0x30`             | f32                                               | unknown_30      | `0.0` on 2,449 of 2,500 sampled files, else `1.0` or `1.5` |
| `+0x34`             | u8                                                | unknown_34      | `0` or `1` |
| `+0x35`             | u8                                                | unknown_35      | `1` on every sampled file |
| `+0x36`             | u8                                                | has_u32_indices | `1` on 5 of 61,175 files (client 3483), each with a material of more than 65,535 vertices; `0` on the rest |
| `+0x37`             | bytes[985]                                        | unknown_37      | All `0` on every sampled file |
| `+0x410`            | Material[material_count] if version != 5          | materials       |  |
| `materials+0x00`    | Material V5[material_count] if version = 5        | materials_v5    |  |
| `materials_v5+0x00` | Vertex[sum vertex_count] if version != 6          | vertices        |  |
| `vertices+0x00`     | Vertex V6[sum vertex_count] if version = 6        | vertices_v6     |  |
| `vertices_v6+0x00`  | u16[sum index_count] if has_u32_indices = 0       | indices         | Three per triangle |
| `indices+0x00`      | u32[sum index_count] if has_u32_indices = 1       | indices_u32     | Three per triangle |

### Material (272 bytes)

Versions 4 and 6.

| Offset  | Type      | Field        | Notes |
| ------- | --------- | ------------ | ----- |
| `+0x00` | u32       | vertex_count | Vertices of this material |
| `+0x04` | u32       | index_count  | Indices of this material, a multiple of 3 |
| `+0x08` | u32       | base_vertex  | The `vertex_count` of the materials before it, added up, on all 2,500 sampled files |
| `+0x0C` | u32       | base_index   | The `index_count` of the materials before it, added up, on the same files |
| `+0x10` | char[256] | texture_name | File name of the texture, `0`-padded (`Wood_66.dds`) |

### Material V5 (276 bytes)

Version 5: a u32 before the texture name.

| Offset  | Type      | Field        | Notes |
| ------- | --------- | ------------ | ----- |
| `+0x00` | u32       | vertex_count | As in Material |
| `+0x04` | u32       | index_count  | As in Material |
| `+0x08` | u32       | base_vertex  | As in Material |
| `+0x0C` | u32       | base_index   | As in Material |
| `+0x10` | u32       | unknown_10   | `0` on 6,100 sampled materials; `00 46 78 00` on 34, `00 50 82 00` on 30, `FF 00 00 00` on 28 |
| `+0x14` | char[256] | texture_name | As in Material |

### Vertex (28 bytes)

Versions 4 and 5.

| Offset  | Type      | Field      | Notes |
| ------- | --------- | ---------- | ----- |
| `+0x00` | f32[3]    | position   | x, y, z in centimetres, y up |
| `+0x0C` | f32       | unknown_0c | `1.0` on the first vertex of 2,125 of 2,147 sampled version 4 and 5 files |
| `+0x10` | f16[2]    | uv         | Texture u, v; the Model tab maps the texture with them |
| `+0x14` | bytes[4]  | unknown_14 | Not a normal as four u8 scaled to -1 to 1: no byte order matches the face normals |
| `+0x18` | bytes[4]  | unknown_18 | `FF FF FF FF` on every vertex of 1,991 of 2,500 sampled files |

### Vertex V6 (32 bytes)

Version 6: four more bytes.

| Offset  | Type      | Field      | Notes |
| ------- | --------- | ---------- | ----- |
| `+0x00` | f32[3]    | position   | As in Vertex |
| `+0x0C` | f32       | unknown_0c | `1.0` on the first vertex of 350 of 353 sampled version 6 files |
| `+0x10` | f16[2]    | uv         | As in Vertex |
| `+0x14` | bytes[4]  | unknown_14 | As in Vertex |
| `+0x18` | bytes[4]  | unknown_18 | As in Vertex |
| `+0x1C` | bytes[4]  | unknown_1c | All `0` on every vertex of 283 of 353 sampled version 6 files |

## Notes

- Every `.pam` on client 3483 walks to its last byte by this layout (61,175 files, checked with `par_mesh.py`). The sampled counts in the tables come from 2,500 random files of the same client.
- sibercat/PAZ-Unpacker (MIT) gave the first reading of the header, the material records and the vertex position and UV. It reads `unknown_14` as a packed normal and tangent and `unknown_18` as a vertex colour; neither is confirmed here.
- `has_u32_indices` is the only header byte that differs between the files with u32 and u16 indices. 255 files hold more than 65,535 vertices in all and still use u16 indices, because each of their materials stays under 65,536.
- The texture of a material is found by its file name: in the mesh's folder (the `mapdata_real/hloddata/` and `sectormapinfo_combine/` LOD meshes), then `object/texture/`, then `character/texture/`. `object/texture_thumbnail/` holds smaller copies of the same names.

## Open Questions

### Header Bytes `0x2C` to `0x35`

`unknown_2c` counts something from 0 to 6, `unknown_30` is a float of `0.0`, `1.0` or `1.5`, and `unknown_34` and `unknown_35` are `0` or `1`. None of them changes the layout. Comparing them against the folders the meshes come from (houses, decals, LOD meshes) is the next step.

### Vertex Bytes `0x0C`, `0x14` and `0x18`

`unknown_0c` is `1.0` on nearly every vertex, `unknown_14` holds four bytes that change per vertex but do not decode as a plain normal, and `unknown_18` is `FF FF FF FF` on most files. A decode of `unknown_14` that matches the face normals (another scale, octahedral, or a tangent frame) would settle it.

### `unknown_06`

Three byte patterns at `0x06` (`00 .. 09`, `00 .. 08 FF`, `00 00 01 .. 08`). The same bytes sit at `0x06` in [`*.pcm`](mesh_pcm.md) and [`*.pac`](mesh_pac.md).

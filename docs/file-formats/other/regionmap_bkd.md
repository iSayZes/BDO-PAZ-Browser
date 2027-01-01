# `*.bmp.bkd` Map Bitmap Format

## Purpose

The pixels of the maps the game looks a world position up in: its region, siege area, sea zone or audio zone. Each file is a developer bitmap (`RegionMap_New.bmp`) stored as runs of palette indexes, one file per map in `ui_texture/minimap/area/`. The `.rid` next to it holds the palette and the size. Client 3561 ships 23 pairs.

[`regionmapinfo.bss`](../bss/regionmapinfo_bss.md) names the maps in use and gives each its sector rectangle.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes     | Records                     | Row bytes |
| ------ | -------------- | ----------------------- | --------- | --------------------------- | --------- |
| 1      | 3561 and later | `greatseamap.bmp.bkd`   | 1,075,960 | 1,055 Run List, 267,930 Run | 4         |
| 1      | 3561 and later | `regionmap_new.bmp.bkd` | 1,866,484 | 1,860 Run List, 464,756 Run | 4         |
| 1      | 3561 and later | `siegemap.bmp.bkd`      | 132,424   | 1,860 Run List, 31,241 Run  | 4         |

| Layout | File                    | Known                | Unknown    |
| ------ | ----------------------- | -------------------- | ---------- |
| 1      | `greatseamap.bmp.bkd`   | 1,075,960 B (100.0%) | 0 B (0.0%) |
| 1      | `regionmap_new.bmp.bkd` | 1,866,484 B (100.0%) | 0 B (0.0%) |
| 1      | `siegemap.bmp.bkd`      | 132,424 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `fcbd7ce3a235`  |
| 3561   | Layout 1 | `fcbd7ce3a235`  |

<!-- versions:end -->

## Companion Files

| File             | Required | Role |
| ---------------- | -------- | ---- |
| `<name>.bmp.rid` | Required | Palette, width and height: region keys ([regionmap_rid](regionmap_rid.md)) or colours ([mapcolor_rid](mapcolor_rid.md)) |
| `regioninfo.bss` | Optional | The colour of each region of a region map ([regioninfo](../bss/regioninfo_bss.md)) |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type                 | Field              | Notes |
| ------------------- | -------------------- | ------------------ | ----- |
| `+0x00`             | char[4]              | magic              | ASCII `PABR` |
| `+0x04`             | u32                  | list_count         | `(width * height >> 16) + 1`: `1860` for 11,560 x 10,540 pixels, `1055` for 8,704 x 7,936 |
| `+0x08`             | Run List[list_count] | lists              | List `n` covers the pixels `n << 16` to `(n << 16) + 0xFFFF` |
| `lists+0x00`        | String Table         | string_table       | Empty |
| `string_table+0x00` | u32                  | string_table_start | Offset where the lists end |
| `string_table+0x04` | u32                  | zero               | Always `0` |

### Run List (variable: 4 bytes + runs)

| Offset  | Type           | Field     | Notes |
| ------- | -------------- | --------- | ----- |
| `+0x00` | u32            | run_count | `0` only for the last list of `greatseamap.bmp.bkd` and `greatseamap_morning.bmp.bkd`, whose bitmap ends on a list border |
| `+0x04` | Run[run_count] | runs      | Rising by `pixel_low`, the first one at `0` |

### Run (4 bytes)

| Offset  | Type | Field         | Notes |
| ------- | ---- | ------------- | ----- |
| `+0x00` | u16  | pixel_low     | Low 16 bits of the first pixel of the run |
| `+0x02` | u16  | palette_index | Index into the `.rid` palette. `65535` is no entry: 440,350 pixels of `siegemap.bmp` and all of `siegemap_morning.bmp`, whose palette is empty (client 3561) |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0` in every file of client 3561 |
| `+0x04` | pstr[string_count] | strings      | None  |

## Reading a Position

Pixels count from `0` in rows of `width`, west to east, and the first row is the north edge. The run of a pixel is the last one that starts at or before it.

```text
column = floor((x / 12800 - sector_start_x) * width  / (sector_end_x - sector_start_x))
row    = floor((sector_end_y - z / 12800)   * height / (sector_end_y - sector_start_y))
pixel  = row * width + column
```

The sector values are those of `regionmapinfo.bss`: X `-160` to `112`, Y `-88` to `160`, where Y is the world's Z axis. A pixel of the 11,560 x 10,540 maps is about 301 world units wide, one of the great sea maps 400.

On client 3561, 121,676 of the 129,740 spawns of [`regionclientdata_en_.xml`](regionclientdata_xml.md) (94%) stand on a pixel of `regionmap_new.bmp` with the region key the XML gives them. With the rows read from the south, 1,506 do.

## Notes

- The files of client 1784 have the same layout. Every fourth pixel of every fourth row of its `siegemap`, `villagesiegemap`, `horseracecoursemap`, `audiomap` and `greatseamap` has the colour of the version 1784 server's bitmap of that name.
- The version 1784 server tests the boxes of `region_info.xml` before the region map (checked in the decompiled version 1784 server code), so a position inside such a box can have another region than its pixel.
- The app draws every fourth pixel of every fourth row. The whole image would take 487 MB in memory.

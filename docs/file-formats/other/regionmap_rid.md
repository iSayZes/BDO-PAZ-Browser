# `regionmap*.bmp.rid` Region Map Palette Format

## Purpose

The palette and the size of a region map. A palette index of its [`.bkd`](regionmap_bkd.md) stands for a [`regioninfo.bss`](../bss/regioninfo_bss.md) region key. Client 3561 has three such files in `ui_texture/minimap/area/`: `regionmap_new.bmp.rid`, `regionmap_morning.bmp.rid` and `morninglandmap.bmp.rid`. Every other `.rid` holds colours instead ([mapcolor_rid](mapcolor_rid.md)).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                        | Bytes | Records        | Row bytes |
| ------ | -------------- | --------------------------- | ----- | -------------- | --------- |
| 1      | 3561 and later | `morninglandmap.bmp.rid`    | 63    | 1 String Table | 4         |
| 1      | 3561 and later | `regionmap_morning.bmp.rid` | 197   | 1 String Table | 4         |
| 1      | 3561 and later | `regionmap_new.bmp.rid`     | 2,727 | 1 String Table | 4         |

| Layout | File                        | Known            | Unknown    |
| ------ | --------------------------- | ---------------- | ---------- |
| 1      | `morninglandmap.bmp.rid`    | 62 B (98.4%)     | 1 B (1.6%) |
| 1      | `regionmap_morning.bmp.rid` | 196 B (99.5%)    | 1 B (0.5%) |
| 1      | `regionmap_new.bmp.rid`     | 2,726 B (100.0%) | 1 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `8bc160310a4a`  |
| 3561   | Layout 1 | `8bc160310a4a`  |

<!-- versions:end -->

## Companion Files

| File             | Required | Role |
| ---------------- | -------- | ---- |
| `<name>.bmp.bkd` | Optional | The number of pixels of each region |
| `regioninfo.bss` | Optional | The colour of each region |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type          | Field              | Notes |
| ------------------- | ------------- | ------------------ | ----- |
| `+0x00`             | char[4]       | magic              | ASCII `PABR` |
| `+0x04`             | u32           | palette_count      | `1334` in `regionmap_new.bmp.rid` (client 3561), `891` on client 1784 |
| `+0x08`             | u16[palette_count] | palette       | `regioninfo.bss` region keys, entry `i` for palette index `i` |
| `palette+0x00`      | u16           | map_index          | `map_index` of the map's [`regionmapinfo.bss`](../bss/regionmapinfo_bss.md) row |
| `palette+0x02`      | i32           | sector_end_x       | Right edge of the bitmap in 12,800-unit sectors, `112` |
| `palette+0x06`      | i32           | sector_start_x     | Left edge, `-160` |
| `palette+0x0A`      | i32           | row_size           | Bytes of a row in the developers' 24-bit bitmap, `width * 3` |
| `palette+0x0E`      | i32           | width              | `11560` |
| `palette+0x12`      | i32           | height             | `10540` |
| `palette+0x16`      | f32[2]        | units_per_pixel    | World units per pixel on each axis, `301.176` |
| `palette+0x1E`      | f32[2]        | sectors_per_pixel  | `units_per_pixel / 12800` |
| `palette+0x26`      | u8            | unknown_palette_26 | `0` in every file of client 3561 |
| `palette+0x27`      | String Table  | string_table       | Empty |
| `string_table+0x00` | u32           | string_table_start | Offset where the body ends |
| `string_table+0x04` | u32           | zero               | Always `0` |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0` in every file of client 3561 |
| `+0x04` | pstr[string_count] | strings      | None  |

## Notes

- No field says whether a `.rid` holds region keys or colours. The handler tells them apart by the size of the palette.
- `morninglandmap.bmp.rid` holds map index `11`, which is `ElfWar_SiegeMap.bmp` in `regionmapinfo.bss` on client 3561. No row there names `MorningLandMap.bmp`.
- Client 1784 has the same layout.

## Open Questions

### `unknown_palette_26`

What the byte after the pixel sizes holds. It is `0` in all 23 `.rid` files of client 3561.

# `*.bmp.rid` Map Colour Palette Format

## Purpose

The colour palette and the size of a map. A palette index of its [`.bkd`](regionmap_bkd.md) stands for a colour, which is the key of the table that uses the map: `map_color` in [`siegeinfo.bss`](../bss/siegeinfo_bss.md), [`oceansiegeinfo.bss`](../bss/oceansiegeinfo_bss.md) and [`hardcorechannelinfo.bss`](../bss/hardcorechannelinfo_bss.md). 20 of the 23 `.rid` files of client 3561 in `ui_texture/minimap/area/` have this layout. The three region maps hold region keys instead ([regionmap_rid](regionmap_rid.md)).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes | Records        | Row bytes |
| ------ | -------------- | --------------------- | ----- | -------------- | --------- |
| 1      | 3561 and later | `audiomap.bmp.rid`    | 3,739 | 1 String Table | 4         |
| 1      | 3561 and later | `greatseamap.bmp.rid` | 471   | 1 String Table | 4         |
| 1      | 3561 and later | `siegemap.bmp.rid`    | 83    | 1 String Table | 4         |

| Layout | File                  | Known            | Unknown    |
| ------ | --------------------- | ---------------- | ---------- |
| 1      | `audiomap.bmp.rid`    | 3,738 B (100.0%) | 1 B (0.0%) |
| 1      | `greatseamap.bmp.rid` | 470 B (99.8%)    | 1 B (0.2%) |
| 1      | `siegemap.bmp.rid`    | 82 B (98.8%)     | 1 B (1.2%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `cce4962e57a8`  |
| 3561   | Layout 1 | `cce4962e57a8`  |

<!-- versions:end -->

## Companion Files

| File             | Required | Role |
| ---------------- | -------- | ---- |
| `<name>.bmp.bkd` | Optional | The number of pixels of each colour |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type          | Field              | Notes |
| ------------------- | ------------- | ------------------ | ----- |
| `+0x00`             | char[4]       | magic              | ASCII `PABR` |
| `+0x04`             | u32           | palette_count      | `0` in `siegemap_morning.bmp.rid`, `920` in `audiomap.bmp.rid` (client 3561) |
| `+0x08`             | u32[palette_count] | palette       | Colours as `0x00rrggbb`, entry `i` for palette index `i` |
| `palette+0x00`      | u16           | map_index          | `map_index` of the map's [`regionmapinfo.bss`](../bss/regionmapinfo_bss.md) row |
| `palette+0x02`      | i32           | sector_end_x       | Right edge of the bitmap in 12,800-unit sectors, `112` |
| `palette+0x06`      | i32           | sector_start_x     | Left edge, `-160` |
| `palette+0x0A`      | i32           | row_size           | Bytes of a row in the developers' 24-bit bitmap, `width * 3` |
| `palette+0x0E`      | i32           | width              | `11560`, or `8704` in the two great sea maps |
| `palette+0x12`      | i32           | height             | `10540`, or `7936` |
| `palette+0x16`      | f32[2]        | units_per_pixel    | World units per pixel on each axis, `301.176`, or `400` |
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
- The map index of a file no `regionmapinfo.bss` row names can be that of another map: `villagesiegemap_morning.bmp.rid` holds `15`, which is `SnowBoardCourseMap.bmp` on client 3561.
- Client 1784 has the same layout.

## Open Questions

### `unknown_palette_26`

What the byte after the pixel sizes holds. It is `0` in all 23 `.rid` files of client 3561.

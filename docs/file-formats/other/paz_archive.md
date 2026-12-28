# `PAD*.PAZ` Archive Format

## Purpose

A `PAD<number>.PAZ` archive holds the game's files. Its header lists them, and
their payloads follow. The same rows, with full paths, are in
[`pad00000.meta`](pad00000_meta.md), which names every archive by its number.
`parse_paz_files` in `PAZ-Parser/paz/bdo_paz_reader.py` reads the header.
`PAZ-Parser/paz/writer/` writes it.

All multi-byte values are little-endian.

## File Layout

| Offset             | Type                 | Field           | Notes                                                              |
| ------------------ | -------------------- | --------------- | ------------------------------------------------------------------ |
| `+0x00`            | u32                  | checksum        | Over the archive from `+0x04` on, also in the archive's `.meta` row |
| `+0x04`            | u32                  | file_count      | Rows in the file table                                             |
| `+0x08`            | u32                  | path_block_size | A multiple of 8                                                    |
| `+0x0C`            | File Row[file_count] | files           |                                                                    |
| `files+0x00`       | bytes                | path_block      | ICE-encrypted, see Path Block                                      |
| `path_block+0x00`  | bytes                | payloads        | One per file row, see Payloads                                     |

### File Row (24 bytes)

| Offset  | Type | Field           | Notes                                                    |
| ------- | ---- | --------------- | -------------------------------------------------------- |
| `+0x00` | u32  | path_hash       | Checksum of the full path                                |
| `+0x04` | u32  | folder_index    | String in the path block, the folder with its last `/`   |
| `+0x08` | u32  | name_index      | String in the path block, the file name                  |
| `+0x0C` | u32  | offset          | Of the payload, from the start of the archive            |
| `+0x10` | u32  | compressed_size | Stored size of the payload                               |
| `+0x14` | u32  | original_size   | Size of the file                                         |

The checksum function is described under
[Checksum](pad00000_meta.md#checksum) in the `.meta` doc.

## Path Block

The block decrypts with ICE and the key in `PAZ-Parser/paz/bdo_ice.py`. It
holds strings that each end in a zero byte, and zero bytes pad it to 8 bytes.
A string is stored once, in the order the file rows first use it: the folder
of a row, then its name. Two files with the same name in different folders
share the name. The 60 smallest archives of clients 1784 and 3483 and the 49
smallest of client 435 all follow this order.

## Payloads

The first payload starts right after the path block. Each payload starts
where the one before it ends, in row order, and the last one ends the archive.
The writer refuses an archive where this does not hold.

A payload is stored in one of three ways:

| Mode        | Stored bytes                                                                 | Stored size                              |
| ----------- | ---------------------------------------------------------------------------- | ---------------------------------------- |
| Compressed  | `0x6F`, u32 stored length, u32 original size, then the compressed stream     | A multiple of 8                          |
| Header only | `0x6E`, u32 `original_size + 9`, u32 original size, then the file's bytes     | `original_size + 9`, padded to 8         |
| Plain       | The file's bytes                                                             | `original_size`, or that padded to 8     |

The sizes tell the modes apart, since a plain file can start with `0x6E` or
`0x6F` too: there is a header when `original_size > compressed_size` or
`compressed_size >= original_size + 9`. On clients 435, 1485, 2519, 3482 and
3483 this rule fits every one of the 932,688 files on disk.

A `.dbss` payload is not encrypted. Every other payload is encrypted with ICE
and the key of the path block.

## Writing an Archive

The app rewrites a whole archive when one of its files changes:

1. A changed file is stored header only, and a changed `.dbss` plain at its
   exact size. The other payloads are copied as they are.
2. The file rows get the new offsets and sizes, and the header a new checksum.
3. The archive's row in `pad00000.meta` gets that checksum and the new archive
   size, and the file's rows there get the new offsets and sizes.

A file the client did not have goes into a new archive, numbered one above the
highest.

## Notes

`PAZ-Parser/tests/test_paz_writer.py` builds a small client, changes, adds and
deletes files in it and reads every file back through both the archive headers
and the `.meta`.

The game loads an archive numbered above the highest it shipped with. I added
an icon file to client 1784 in a new `pad07235.paz`, pointed an item at it in
`itemenchant.dbss`, and the inventory drew it.

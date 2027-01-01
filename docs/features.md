# Features in Detail

The [README](../README.md#features) has the short list. The command line is described under [CLI](../README.md#cli).

## File Tree and Search

The tree holds every file in the PAZ archives. The name search shows every match, sorted by folder and then file name, and loads 1,000 at a time as you scroll. The content search looks inside the `.bss` and `.dbss` tables.

**Show only handled tables** limits the tree, searches and folder extraction to files with a parsed table, plus the LOC file.

The Output folder and the Extract buttons are in the bottom bar of the Files view. The Output folder is saved in `paz_config.json`.

## Previews

Each file type opens on the tab last picked for it (Parsed, Text or Hex) when the file has that tab, else on its first tab. The tab is saved per extension in `paz_config.json`, with `.bss` and `.dbss` as one type and `.dds`, `.dds1` and `.dds11` as another.

Ctrl+F searches inside the open tab: a string or hex pattern in the hex tab, records in the table tab, lines in the Text tab.

**Back** and **Forward** next to the file name step through the files you opened and the links you followed between table rows. Alt+Left, Alt+Right and the side buttons of the mouse do the same. Each step returns to the tab, page, row and scroll position you left. The last 100 steps are kept until another PAZ folder loads.

### Tables

Tables and hex dumps are paged, so a large file opens without loading every row. A table sorts on any column across all pages. It opens sorted by its first column, highest first, and remembers another sort per file.

The Columns button over a table shows and hides its columns and adds any other field of the records under its raw field name. The picks are saved per file in `paz_config.json`, and **Reset columns** brings the default ones back. The pin next to a column moves it to the left, where it stays in place while the table scrolls sideways. The first column is pinned from the start. Pinned columns past half the preview's width scroll with the rest. **Show unknown fields** adds the `unknown_*` and `padding_*` fields to every table.

The Export menu next to the entry details saves the open file as raw binary, or its parsed table as CSV. The CSV file name holds the client and handler versions, `buffsimply_3464_2026.10.12.csv`.

Game text is in the language you pick, with the colours of its `<PAColor>` tags as in game. **Show game text tags** shows the tags too. A client ships only its region's LOC files, so for a missing one the tables show their Korean text and a corner warning says so.

### Edit Tab

A `.bss` or `.dbss` table whose format doc has a layout gets an Edit tab. It shows the fields stored in the file under their doc names, one row at a time: the row list on the left, its form on the right. The search finds a row by key, name or text.

- Every value is checked against the width of its field. Counts, offsets and the companion file follow the edit.
- Rows can be duplicated and removed, and lists grow and shrink, where the layout says how the file is put together. Tables with an offset file or a trailer the layout does not explain keep their row sizes, and the tab says so.
- A field that holds the ID of an item, character, skill, buff, knowledge card, node, region, title, challenge, exchange or quest shows its name, with a picker and a jump to that row. An ID that does not exist gives a warning. **Where is it used** lists the rows of other tables that hold the open row's ID. A quest stored as chain and number has one picker that fills both.
- A field with named values, such as the installation type of an object, has a list of them next to its number. A number that is not in the list can still be typed.
- `unknown_*` fields show with **Show unknown fields** and can be changed after **Edit unknown fields**.
- A changed row and field is marked and shows the original value, and both can be restored.

Changes collect across tables until **Apply** writes them all. **Review** lists each old and new value, and **Discard** drops what is not applied. A list of IDs or a set of options without rows opens as one row, up to 256 KB.

Names and descriptions come from the LOC file of the language picked in the settings. The row of an item, character, skill, buff, knowledge card, knowledge theme, node, region, title, challenge, item exchange or quest shows its texts first, and they are edited like its other fields. All enchant levels of an item share one name. The LOC file at the top of the tree has an Edit tab of its own, which lists every text by type and finds it by ID or content, quests and dialogue included.

The Edit tab changes the client only. Prices, drops and other values the server decides stay as they are in game.

### Text and Images

Text files show numbered lines, their encoding (UTF-8 or CP949) and line ending, with a Wrap lines toggle. XML files (`.xml`, `.ai`, `.cl`, `.mxml`, `.weathercolortablexml`, `.xmp`, `.svg`) colour tags, attributes, values and comments.

Images show their size, and for DDS the format and mip count (`DXT5 · 11 mips`), with Fit, 100% and 200% zoom, three backgrounds and the color of the pixel under the cursor.

Region map bitmaps (`.bkd` in `ui_texture/minimap/area/`) open on the Image tab at a quarter of their size, north up. A region map takes its colors from `regioninfo.bss`. The `.rid` next to each one opens as its palette, with the region or color of each entry and its area on the map. The image names in `regionmapinfo.bss` and `fieldinfo.bss` link to their map. See [regionmap](https://isayzes.github.io/BDO-PAZ-Browser/regionmap_bkd.html).

### 3D Models

Meshes (`.pam` static objects, `.pcm` simple meshes, `.pac` character meshes), skeletons (`.pab`) and animation clips (`.paa`) open on a Model tab, drawn with WebGL.

- A mesh shows its vertex, triangle and submesh counts, and draws with its textures, in a tint per submesh or as a wireframe. Textures are found by name in the mesh's folder, `object/texture/` or `character/texture/`.
- Drag to orbit, right-drag to pan and use the wheel to zoom. A double-click or Reset camera fits the model again.
- A `.pac` shows its most detailed LOD and finds its skeleton, the nearest `.pab` up its folders that holds the bones it names. Bones draws that skeleton over the mesh.
- Animation lists the `.paa` clips of the matching `character/motion/` folder. A picked clip plays on the bones and the mesh.
- A `.pab` opens as its bones. A `.paa` plays on the skeleton under the matching `character/model/` folder that holds most of its bones.

The formats are described in [mesh_pam](https://isayzes.github.io/BDO-PAZ-Browser/mesh_pam.html), [mesh_pcm](https://isayzes.github.io/BDO-PAZ-Browser/mesh_pcm.html), [mesh_pac](https://isayzes.github.io/BDO-PAZ-Browser/mesh_pac.html), [skeleton_pab](https://isayzes.github.io/BDO-PAZ-Browser/skeleton_pab.html) and [animation_paa](https://isayzes.github.io/BDO-PAZ-Browser/animation_paa.html).

### AI Scripts

NPC and monster AI scripts (`.ai`) get an AI Script tab. Its summary has the states, HP gates, variables, macros, imports and the characters that run the script (from `characterstatic.dbss`). Below it is one row per state with its developer comment, behavior, cycle time, actions, the states that lead to it and its transitions with their conditions (`300 < distance ≤ 500`, character IDs with names).

Chips filter the rows by behavior, and state names jump to their row. A Text tab keeps the XML. See [aiscript](https://isayzes.github.io/BDO-PAZ-Browser/aiscript_ai.html).

### Combo Lists

Class combo lists (`.cl`) get a Combo List tab with one row per combo: its weapon type, the skills it checks as learned and off cooldown (named from LOC), and its steps with skill names, pad keys and the keyboard and mouse input of each action. A Text tab keeps the XML. See [combolist](https://isayzes.github.io/BDO-PAZ-Browser/combolist_cl.html).

### Lua Scripts

Compiled client scripts (`.luac`) get a table with one row per function and one per constant table. A function's row has its name, line and parameters, the functions and methods it calls, the `CppEnums` values and text keys it uses (with their text from LOC), and its strings and numbers. In `global_define_cpp_enum.luac` each row is an enum with its values. The table does not show the source code or the order in which a function does things. See [luascript](https://isayzes.github.io/BDO-PAZ-Browser/luascript_luac.html).

### NPC Spawns

`regionclientdata*.xml` gets one row per NPC spawn with its region, character name, dialog index, position and spawn hours. A Text tab keeps the XML. The `npcsimply.bss` and `characterspawntype.dbss` tables show the regions an NPC stands in and its number of spawns. See [regionclientdata](https://isayzes.github.io/BDO-PAZ-Browser/regionclientdata_xml.html).

## Changing the PAZ Archives

Never play on the live servers with an edited PAZ folder. It can get the account banned. The app shows this once before the first edit, and it asks again before the first write to a PAZ folder whose client the live servers may accept: its game exe was built in the last 90 days, or its version is as new as the live one. A client with a local login server in `service.ini` (`127.0.0.1`) is never asked about. After a yes, that folder is not asked about again.

**Unpack / Repack** in the bottom bar unpacks the checked files and folders into a folder of your choice. Edit them with any tool, then **Check the folder** lists what changed and **Repack** writes it into the client. Files that are gone from the folder are only deleted from the client when you tick that box. A file is never unpacked over one that is already in the folder.

The first write copies each archive it changes, and `pad00000.meta`, to `_paz_mod/original` in the PAZ folder, and keeps every edited file in `_paz_mod/files`. An edited LOC file is kept in `_paz_mod/original_text`, with the list of changed texts in `_paz_mod/text`. Later writes start from those originals. The new archives are built and read back before any of them is moved into place. If the app or the PC stops in the middle, the next start puts the old state back.

**Modified Files** lists every changed file. **Restore file** puts one original back, together with its offset file. **Restore all** puts the whole client back and can keep a backup of the edits, which **Apply again** writes back later. After a game update the kept originals no longer fit the client, and the app writes nothing until **Restore all** has dropped them. The updated client stays as it is. A backup applied after that replaces whole files with the edited ones from before the update.

## Map View

The world map is built from the client's radar images (`ui_texture/new_ui_common_forlua/widget/rader/minimap_data_pack/rader_X_Y.dds`, one 128 px image per 12,800-unit sector). The first open asks to build the map tiles into the cache folder: on client 3464, 9,802 JPEG tiles over zoom 1 to 7, 216 MB, 13 s with 8 worker processes.

Sectors without a radar image, and 2,803 sectors of placeholder art listed in `world_map.py` (client 3464), get one of 12 open sea images picked at random. The map uses world units, so the readout under the cursor shows the game's X and Z.

### Nodes

The map has 1,074 nodes on client 3464, each with the game icon of its kind at its `mapdata_realexplore2.bwp` waypoint and its name as tooltip. Sub-nodes read `Velia - Bahar Investment Bank`. Main nodes show at every zoom, sub-nodes from zoom 6.

The 1,230 links between them (client 3464) are drawn while both ends show. A link is blue when an end is an open-sea node (Margoria, Ross Sea, Vadabin, Juur Sea) and orange on land.

### Filters

The Filters panel has a node search, which shows every match at any zoom, and Hide All. Its Player and Markers chips stay disabled until such a pin exists, and Player turns on when a player pin appears.

The Nodes card has a toggle, icon and count per kind and a Links option. The Knowledge card has a toggle and count for the missing cards of each top theme (Characters, Ecology, Trade), and one Learned toggle for the learned cards of all themes. A card shows a spinner until its data is in, and Hide All waits for every card. Only the node kinds start on. The choices are saved in `paz_config.json` and come back on the next start.

### Map Pins

Other programs can place pins while the app runs, through a local HTTP API: one `player` pin and any number of `marker` pins at world positions. A pin can carry one of 29 game world map icons, built with the map tiles from the client's files (the node and position icons of `worldmap_grand_base.xml`, and the radar's own-character pointer for `player`).

A marker placed with `save` comes back after a restart, and a click on a pin opens a Remove button. See [Map API](map-api.md).

## Knowledge View

The view shows the themes and cards of the game's Knowledge window from `mentaltheme.dbss` and `mentalcard.dbss`, 12,486 cards under 9 top themes on client 3561. Each card has a checkbox for learned, and each theme shows its learned cards and the energy they give. Search by name or card ID, or show only missing cards or cards with a position. The Grade list shows the cards without a grade, or those below S, A+, A or B. A card without a grade counts as below, learned or not.

A selected card shows its texts, amity values and sources, opens its bdocodex page in the UI language and jumps to its row in the Files view. It also lists the NPCs whose dialog gives the card, with their conditions (`Not explored: Baeza Island`, `Amity with Bahar above 500`), and the quests that reward it, with the NPC that takes it. The quest and the NPC link to their bdocodex pages. Under a quest that is part of a chain is a link to the first quest of that chain. A chain is followed back through the quests each one requires and ends at the first of the same quest group.

Cards of Ecology and Trade themes have a grade box with C, B, A, A+ and S in the game's colours, since `mentaltheme.dbss` marks those themes as graded. A picked grade also marks the card as learned. Ecology grades add up to points: C and B give 1, A gives 2, A+ gives 5 and S gives 10. The sidebar shows the points of the whole theme and each Ecology theme its own. The client files do not hold these point values, I took them from my older Knowledge Tracker site.

Import Progress adds the learned cards and grades of a JSON file: this app's `knowledge_progress.json`, an export with a `checked` and a `grades` list, or a bare list of card IDs. The higher of two grades of a card stays.

### Knowledge on the Map

9,446 cards have a dot at every spot they can be had at (client 3561), red while missing and green once learned. The spots are the position `mentalcard.dbss` gives a card and each spawn of the NPCs that give it or take a quest that rewards it, from `detail_dialog.dbss`, `quest.dbss` and `regionclientdata_en_.xml`. The client has no monster spawns, so a card from a monster has at most its own position.

A click on a dot lists the shown cards there with their theme, how to get them, the NPC, the quest and where the place comes from ("From client"). A card picked in that list, or shown on the map from the Knowledge view, gets a gold border, and all its spots turn purple until a click beside the pins.

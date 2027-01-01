# BDO PAZ Browser & Binary Format Tools

> **Work in progress.** Format coverage is incomplete and the API may change. Contributions and corrections are welcome.

A Black Desert Online (BDO) tool to browse and extract the game's `.paz` archives, view 3D models, read game data tables, explore the world map and track your knowledge. It is written in Python, and each binary format is read by its own handler file.

![The item table itemenchant.dbss open in the Files view](docs/assets/screenshot.png)

## Download

For Windows 10 and 11: download `BDO-PAZ-Browser-v<version>-windows.zip` from the
[latest release](../../releases/latest), unzip it into a folder you can write
to, and run `BDO-PAZ-Browser.exe`.

The exe is not code-signed, so SmartScreen warns on the first start: click
**More info**, then **Run anyway**. Settings and caches stay in a `data` folder
next to the exe. The app checks GitHub for new versions and handlers on start,
which you can turn off in the settings. [Windows App](docs/windows-app.md) has
the checksum check, updates and offline use.

To run from source or write handlers, see [Requirements](#requirements).

## Features

| Map view | Knowledge view |
|---|---|
| [![World map with nodes, links and knowledge dots](docs/assets/map-view.jpg)](docs/assets/map-view.jpg) | [![Knowledge themes with learned cards and one card open](docs/assets/knowledge-view.jpg)](docs/assets/knowledge-view.jpg) |
| World map nodes, their links, and a dot for each knowledge card: red is missing, green is learned, purple is selected. | Tick off learned cards, follow the energy per theme, and see where and from whom to get a card. |

| Model tab | AI Script tab |
|---|---|
| [![Textured manticore mesh on the Model tab](docs/assets/model-view.jpg)](docs/assets/model-view.jpg) | [![Kzarka's AI script with its HP gates](docs/assets/ai-script.jpg)](docs/assets/ai-script.jpg) |
| A manticore `.pac` mesh with its textures, skeleton and animation clips. | Kzarka's `.ai` script: the HP gates, variables and states behind its attacks. |

- Browse every file in the PAZ archives in a tree, search by name or content, and extract files or whole folders.
- Read game tables with names, icons and links filled in, sort them by any column and export them as CSV (see [Documented Formats](#documented-formats)).
- View 3D models with their textures, skeleton and animations.
- Read NPC and monster AI scripts as a table of states, HP gates and transitions, and class combo lists as steps with their keys.
- Preview images, text, XML and hex dumps.
- Edit game tables and the names and texts the game shows in a form, or unpack files, change them with any tool and repack them. The originals are kept and can be put back (see [Changing the PAZ Archives](docs/features.md#changing-the-paz-archives)).
- Explore the world map with its nodes and links, and let other programs place pins on it through the [Map API](docs/map-api.md).
- Track your knowledge: tick off cards, see the energy per theme and find the missing ones on the map.
- Show game text in the languages your client ships. The app itself comes in six languages.
- List, extract and query records from the command line (see [CLI](#cli)).
- Add a format by dropping a handler file into `handlers/` (see [Writing a Preview Handler](CONTRIBUTING.md#writing-a-preview-handler)).

[Features in Detail](docs/features.md) describes each view.

## Contributing

Format research, doc corrections, in-game checks, UI translations and new handlers are all welcome. [`CONTRIBUTING.md`](CONTRIBUTING.md) covers how to take part, setup, writing a preview handler, the checks to run before a pull request and the project conventions.

Ask questions in [Discussions](../../discussions) and report bugs as an [issue](../../issues/new/choose).

## Documented Formats

**[Open the format docs wiki: isayzes.github.io/BDO-PAZ-Browser](https://isayzes.github.io/BDO-PAZ-Browser/)**

It lists every documented file with its known
share, open questions and in-game checks, and has one page per doc with its
layouts, byte maps and the clients each layout fits. The files differ per
client version, so its index has a client picker that shows how many of a
client's tables have a doc. The Wiki workflow
rebuilds it from `docs/file-formats/` whenever a release changes the docs.

## Requirements

- Python 3.14
- [pywebview](https://pywebview.flowrl.com/) for the GUI shell
- [aiohttp](https://docs.aiohttp.org/) for the local stream server
- [numpy](https://numpy.org/) for ICE decryption
- [Pillow](https://python-pillow.org/) for DDS image preview (optional)

```
pip install -r PAZ-Parser/requirements.txt
pip install pillow        # optional
```

### Native Decoders (Optional)

`PAZ-Parser/native/` is the BDO decompressor, the ICE rounds and the layout
walk of `check_docs.py` in Rust, built into the `_bdo_native` module with
[PyO3](https://pyo3.rs/) and [maturin](https://www.maturin.rs/).
`paz/bdo_decompress.py`, `paz/bdo_ice.py`, `format_docs/native_walk.py` and
`handlers/_common/layout/row_places.py` use it when it is installed
(`paz/native_backend.py`) and their Python and numpy versions otherwise, so a checkout without Rust still runs. On client 3464 (CPU 2, Python 3.14):

| Stage | Python and numpy | `_bdo_native` |
|---|---|---|
| Decrypt the 14 MB texture | 0.140 s | 0.012 s |
| Decompress it | 0.748 s | 0.023 s |
| Read it (disk, decrypt, decompress) | 0.892 s | 0.038 s |
| Extract all of `pad05889.paz` | 1.984 s | 0.368 s |
| Map tile build, all zooms, 8 processes | 16.2 s | 11.0 s |

On client 3537 the walk finds the layout of the action charts
(`actionchart_paac.md`) in 0.33 s instead of 38.9 s, and that of
`itemenchant.dbss` in 0.13 s instead of 12.5 s. Client 3569 ships no offset
files, and the browser builds the one of `itemenchant.dbss` in 0.2 s instead of
15 s.

It needs a Rust toolchain ([rustup](https://rustup.rs/), MSVC on Windows):

```
pip install ./PAZ-Parser/native
```

Install it again after changing the Rust code. The Python versions are the
reference: `PAZ-Parser/tests/test_decompress.py` runs both decompressors on
encoded streams, client payloads and truncated or corrupted copies, and
`PAZ-Parser/tests/test_payload_decode.py` both ICE versions on random data;
each fails when the bytes or errors differ.
`PAZ-Parser/tests/test_native_walk.py` walks random bytes by every kind of
layout row with both walks, and `PAZ-Parser/tests/test_doc_walk.py` runs each
of its tests on both.

## Testing

Handler unit tests use pytest and live beside the handler they cover. Missing test inputs are fetched into the gitignored `PAZ-Parser/tests/fixtures/` cache from the configured PAZ folder. When the installed client changes, the next run fetches all of them again (details in `docs/handler.md`).

Install dev dependencies:

```bash
python -m pip install -r PAZ-Parser/requirements-dev.txt
```

Run all unit tests with the full output (a rows / parse time / LOC summary per handler):

```bash
python -m pytest -v -s
```

Or print only failed tests and a pass/total line:

```bash
python -m pytest --clean
```

Add `-n 12 --dist loadgroup` to run in parallel with pytest-xdist (see
`docs/handler.md`).

Open a PAZ folder once in the GUI if fixture fetching has no saved game path yet. Without one, the tests that need game files are skipped and the rest still run, which is what CI does.

Every pull request into `staging` or `main`, and every push to `staging` that changes code or test config, runs pyright and the tests on a Windows runner (`.github/workflows/ci.yml`). The runner has no client, so it covers only the tests that need no game files; run the full suite locally before opening a pull request.

Type-check `PAZ-Parser/`, `browser.py` and `benchmark.py` (from the repo root, so `pyrightconfig.json` applies):

```bash
python -m pyright
```

Run both the tests and pyright before committing a Python change; both should pass with no errors.

## Benchmarking

`benchmark.py` times the decode path and a handler's parse on fixed input, so two runs on the same machine can be compared. [`docs/benchmarking.md`](docs/benchmarking.md) has the commands, workloads, stages and how each run stays comparable.

## Building the Windows Exe

The Windows build is a folder with `BDO-PAZ-Browser.exe` (the GUI),
`bdo-paz-cli.exe` (the same commands as `browser.py`, with console output) and
the `_internal` folder they share. To build it yourself, on Windows:

```bash
python -m pip install -r PAZ-Parser/requirements-build.txt
python -m pip install ./PAZ-Parser/native   # optional, see Native Decoders
python build.py
```

Without `_bdo_native` installed, `build.py` prints a warning and the exe
decodes with numpy and Python. The release workflow installs it.

`build.py` runs PyInstaller with `browser.spec` into `dist/BDO-PAZ-Browser/`,
checks that `bdo-paz-cli.exe --handlers` lists the same handlers as
`python browser.py --handlers`, and writes
`dist/BDO-PAZ-Browser-v<version>-windows.zip` with a `.sha256` file. The
version is today's date unless `--version 2026.10.12` sets it; `--no-zip`
stops after the checked folder. The handlers are copied in as plain files
under `_internal/handlers`, without their tests and with LF line endings, as
the bundled handler pack. Its `manifest.json` comes from `--handler-manifest
FILE` (the release workflow passes the pack it publishes) or is made from the
checkout with every handler at the build's version; the build fails when the
bundled files differ from it. Adding or changing handlers needs the source
version: the exe has no handler reload (Ctrl+R).

To try the update flow without a GitHub release, set `BDO_PAZ_RELEASES_URL` to a
JSON file in the shape of GitHub's releases API whose asset URLs point at a
newer build's zip and `.sha256`; `file://` URLs work. For handler packs, set
`BDO_PAZ_HANDLERS_URL` to a `manifest.json` and `BDO_PAZ_HANDLER_FILES_URL` to
where its files are, with a `{path}` field (and `{commit}`, which the default
`raw.githubusercontent.com` address uses). `BDO_PAZ_HANDLERS_DIR` runs one
handlers folder for one process.

Releases: `.github/workflows/release.yml` runs on every push to `main`.
`.github/scripts/release_plan.py` publishes an exe release when the app core
changed since the last `v<date>` tag. A change under `PAZ-Parser/handlers`
alone makes none, nor does one to the wiki and doc check code
(`PAZ-Parser/wiki`, `PAZ-Parser/format_docs`). `.github/scripts/handler_pack.py` compares the handlers with
the `handlers-latest` manifest and, when they differ, uploads a new one there.

## Usage

### GUI

```bash
python browser.py
```

On first launch, click **Open Folder** and select your BDO PAZ directory (typically `Black Desert/Paz`). The index is parsed and cached, and later launches load it from the cache.

Only one app window can be open per Windows user, the exe and a run from source
counted together. Starting the app again brings the open window to the front.
The command-line options work while it is open.

### Settings and Data Folder

Settings (`paz_config.json`), saved map pins (`map_pins.json`), learned
knowledge (`knowledge_progress.json`), the log (`app.log`), caches and downloaded
handler packs live in the data folder: `data\` next to the exe in the Windows build, or `%LOCALAPPDATA%\BDO-PAZ-Browser` from source and when
the exe folder can't be written. Caches sit in its `cache` folder, one
subfolder per PAZ folder, so a test client keeps its own.

The Settings dialog has one tab per area: **General** (Language, PAZ Folder,
Data Folder, the update checks, the log file and the caches every view reads), **Files**
(Table Row Height, game text tags, Show only handled tables, Parsed Table
Cache) and **Map** (Keep map updated, the world map). A view adds its tab
once it exists. It opens on General; Save and Cancel cover every tab.

The **Data Folder** setting picks another folder. The settings and saved map
pins are copied there (replacing any already in it; the old copy stays), the caches in the
old folder are deleted, and the loaded client's PAZ index is saved again in
the new one. A picked folder that is gone, such as an unplugged drive, is
replaced by the default until it is back.

The window writes warnings, crashes and script errors with their tracebacks to
`app.log`, and an error message on screen ends with that path. The file starts
over at 1 MB, with the one before it kept as `app.log.1`. It stays in the default data folder when
another one is picked. **Show in folder** under Log file on General opens its folder, to attach it to a
[bug report](../../issues/new/choose). The home folder in it reads
`%USERPROFILE%`, so it does not hold the Windows user name of that path. The
CLI writes its warnings to stderr instead.

**Create report** below it checks every `.bss` and `.dbss` table of the loaded client, as
`--coverage "*bss"` does, and saves `coverage-report.txt` next to `app.log` with the versions of the app,
the handlers and the client. Its folder opens when it is done. The button turns into **Cancel report** while it runs,
and the report goes on when the Settings close. It masks the home folder as the log does.

The **Parsed Table Cache** setting is Off, Cache tables when opened (default)
or Cache all tables in the background. The background mode parses every
table A to Z while the app is idle, and the status bar shows the table it is
on and how far the pass is. A table stays cached across a patch that leaves
it, its companions and the LOC text or lookup indexes it reads unchanged.

Each tab lists the caches of the loaded PAZ folder that belong to it, with
their size and a **Delete** button:

| Cache | Tab | After Delete |
| --- | --- | --- |
| PAZ index | General | The next start reads every archive header again, over a minute |
| Lookup indexes | General | Built again on the next start |
| Icon thumbnails | General | Each icon decodes again when shown |
| Parsed tables | Files | Each table parses again when opened |
| World map | Map | The Map view asks to build it again |

**Delete all caches** on General removes all of them but the PAZ index and
shows their total. Below it, General lists the cache folders of other PAZ
folders in the data folder, marks those whose PAZ folder is gone and deletes
one with its **Delete**.

**Keep map updated** is turned on by the Map view's first build. With it on,
a folder load whose client has no finished map (after a game patch, or a
repack that changed an archive's checksum or size in `pad00000.meta`) builds
the tiles and pin icons again in the background, and the old map is deleted
once the new one is in place.

`paz_config.json` carries a `config_version`. A newer app updates older
settings on load; settings it can't read are renamed to
`paz_config.backup.json` and the app starts with defaults; an older app reads
newer settings as they are and keeps their keys. Settings and caches that an
older version kept next to the code or the PAZ files move to the data folder
on the next start.

### CLI

```bash
# List files matching a pattern
python browser.py --paz-folder "C:/Games/Black Desert/Paz" --list "title*.dbss"

# Extract files matching a pattern
python browser.py --paz-folder "C:/Games/Black Desert/Paz" --file "title.dbss" --output ./out

# Glob extraction
python browser.py --paz-folder "C:/Games/Black Desert/Paz" --file "*title*" --output ./out

# Parsed records, as the GUI table has them (LOC and lookup indexes loaded)
python browser.py --records buffsimply.bss --where buff_id=48723..48728
python browser.py --records skill.dbss --where buff_ids=48723 --fields skill_no,name,buff_ids --json
python browser.py --records languagedata_en.loc --where "text*=Adventure's Boon" --limit 5

# One parsed page as a standalone HTML file with the app's CSS and icons
python browser.py --render buffsimply.bss --page 2 > page.html

# Every registered handler key; needs no PAZ folder
python browser.py --handlers

# The version of the handler that reads a file (file name, PAZ path or key like .loc),
# or of every handler without a name; takes --json / --csv; needs no PAZ folder
python browser.py --handler-version buffsimply.bss
python browser.py --handler-version

# Windows exe: this version and the newest release, then install it (or a downloaded release zip)
bdo-paz-cli.exe --check-app-update
bdo-paz-cli.exe --update-app
bdo-paz-cli.exe --update-app BDO-PAZ-Browser-v2026.10.12-windows.zip

# Windows exe: install a newer handler pack; with a command, it then runs with the new pack.
# Without --update-handlers the CLI never contacts GitHub.
bdo-paz-cli.exe --update-handlers
bdo-paz-cli.exe --update-handlers --records buffsimply.bss

# Lookup indexes: every kind with its size, all entries of one kind, or one ID
python browser.py --index
python browser.py --index knowledge_characters --limit 20
python browser.py --index buff_icon --id 48724

# Parse every file that has a parsed view (or only the ones matching a pattern)
# and list the ones that fail and the tables without a handler. --json / --csv hold every file's result
python browser.py --paz-folder "D:/Old Client/Paz" --coverage
python browser.py --coverage "quest*" --json > quest_coverage.json

# The Map view's world map as files; --dir is required. Tiles go to
# <dir>/world_map_tiles (every zoom, or only --zoom), the image to
# <dir>/world_map_z<zoom>.jpg (zoom 5 by default; zoom 7 is 31,872 x 27,648 px on client 3464)
python browser.py --map-tiles --dir ./out
python browser.py --map-tiles --dir ./out --zoom 7
python browser.py --map-image --dir ./out --zoom 4

# Unpack files to change them, write the changed ones back, and undo that.
# Never play on the live servers with an edited PAZ folder: it can get the account banned
python browser.py --paz-folder "D:/Old Client/Paz" --unpack "*buff*.dbss" --dir ./work
python browser.py --paz-folder "D:/Old Client/Paz" --repack ./work --dry-run
python browser.py --paz-folder "D:/Old Client/Paz" --repack ./work
python browser.py --paz-folder "D:/Old Client/Paz" --restore "buff.dbss"
python browser.py --paz-folder "D:/Old Client/Paz" --restore all
```

If `--paz-folder` is omitted, the CLI reuses the last folder opened in the GUI.
LOC follows the language picked in the GUI settings. Output is UTF-8 whatever
the console code page, and progress messages go to stderr, so redirected
output holds only the result.

`--records <file>` runs the file's handler `get_records()` with its companions,
the rows behind the GUI table and its CSV export. The file is a PAZ path, a
file name, or a pattern that matches one file. Options:

| Option | Meaning |
|---|---|
| `--where field=value` | Equal. Numbers compare as numbers (`0x` hex allowed), text ignores case, `true` / `false` / `yes` / `no` match flags, `none` (or nothing after `=`) matches an empty cell: no value, blank text or an empty list. A list field matches when any item does |
| `--where field=a..b` | Number in the inclusive range; `a..` and `..b` leave one side open |
| `--where field*=text` | Text contains `text`, ignoring case. Text fields are searched as stored, so `*=\n` finds the two-character newline escape |
| `--fields a,b,c` | Only these fields, in this order |
| `--sort field[:desc]` | Sort as the GUI table does (empty values last, text ignoring case, ties in file order), before `--limit` |
| `--json` / `--csv` | Full values as JSON, or CSV like the app's export. The default is an aligned text table; long cells are cut in the middle so both ends stay (a path keeps its file name), and a single row is shown whole. JSON is an object: `file` (the PAZ path), `client_version` (the `.meta` header version), `region` (`TYPE` in the `service.ini` next to the PAZ folder, such as `NA` or `RU`, `null` without that file), `handler` (its key), `handler_version` (as `--handler-version` prints it, `null` from source without git) and `records` |
| `--limit N` | At most N rows, after filtering |
| `--no-loc` | Skip loading LOC (faster; text columns fall back to inline text) |

A file its handler cannot read, such as a table of a client that fits no layout,
ends `--records` and `--render` with one line on stderr and exit code 1.

Several `--where` options must all match. `--index` takes `--json`, `--csv`
and `--limit` too, and prints JSON as a bare list.

`--coverage [pattern]` runs every handler that builds records over every file
it reads in the loaded client, the way `--records` would, without LOC. A file
passes when its records build. It fails when reading or parsing raises, when
the handler returns its "could not be parsed" record (the error page the GUI
shows), or when the handler says it read only part of the file (`gameoption.bss`
shows its first fields when no layout fits the rest). An error ends only that
file.

Two kinds of problem cause no parse failure, so the report lists them apart:

- `.bss` and `.dbss` tables without a handler, which open as raw hex. When a
  handler reads the same name under the other extension, the report names it:
  a patch likely renamed the table. The tables client 3569 renamed have their
  handlers and are not listed. Other file types without a handler
  (textures, models, sounds) are not listed.
- Lookup indexes without entries. An index counts as broken when the client has
  its source table, but under a name the app does not know, without an offset
  table it cannot build, or in a form that does not parse. An index whose table the client does
  not ship, or whose table holds nothing for it, is listed as "no error found".

With a pattern, both lists keep only the tables that match it and the indexes
built from them. The indexes come from the same cache as in the app. On client
3561, building them took 7 s before the 37 s the tables took to parse, and
reading them from the cache took 0.1 s.

The text output lists only the findings, and at most 500 tables without a
handler. The last line, on stderr, starts with `OK` or `NOT OK` and holds the
totals. The progress goes to stderr too: a line every 250 files, and after 10
seconds without one, a line with the file being read and its size. The exit code
is 0 for both results.

`--json` writes an object with these fields:

| Field | Content |
| ----- | ------- |
| `client_version`, `region` | The `.meta` version, and `TYPE` in the `service.ini` next to the PAZ folder (`NA`, `RU`), `null` without that file |
| `files`, `passed`, `failed` | Counts of the files with a parsed view. Tables without a handler are not in them |
| `no_handler`, `renamed` | Count of `unhandled`, and how many of those have a `handler_exists_for` |
| `broken_indexes` | How many of `empty_indexes` have `is_fault` set |
| `unhandled` | Every table without a handler: `file` and `handler_exists_for` (the name under the other extension when a handler reads it, else `null`) |
| `empty_indexes` | Every index without entries: `kind`, `is_fault`, `cause` (`renamed_table`, `unreadable_table`, `missing_offset_table`, `missing_table`, `no_entries`) and the source `tables` behind it |
| `results` | Every file with a parsed view: `file`, `handler`, `ok`, `records`, `error`, `seconds` |

`--csv` writes the rows of `results`, then one row per table without a handler
with `ok` false. Its two extra columns are `status` (`passed`, `failed`,
`no_handler`) and `handler_exists_for`. It leaves the indexes out.

Run on an older client, the failures are the tables whose layout changed, and
the reports of two clients can be diffed.

`--repack` writes the files that changed since `--unpack`, and new files in the
subfolders. `--delete-missing` also deletes the files that are gone from the
folder. `--dry-run` builds and checks the archives without changing the client.
A client the live servers may accept is refused without `--allow-live`. That is one whose
game exe was built in the last 90 days, or whose version is as new as the newest client the handlers know. A login
server on `127.0.0.1` or a local network in `service.ini` is a private server and never refused. `--restore`
takes a pattern, or `all` for the whole PAZ folder.

The CLI always shows game text tags, whatever the GUI setting: `--render`
draws them next to the colours, and `--records` lists the tagged text in the
fields starting with `_` (`_description_pa` next to the plain `description`).
CSV leaves those fields out, like the app's export.

## Project Structure

```
PAZ-Parser/
├── app_log.py              # The log file app.log: uncaught exceptions, logged_error() for messages on screen
├── app_dirs.py             # Data folder: config, its location pointer, cache folder per PAZ folder
├── app_version.py          # Exe version and commit from build_info.json; none from source
├── bdo_app.py              # Entry point, GUI launch + CLI argument parsing
├── single_instance.py      # One app window: a second start shows the open one
├── file_retry.py           # Another try at a settings or pin file that is in use
├── bdo_models.py           # Data models (shared by all handlers)
├── bdo_preview.py          # Preview handler registry + built-in handlers
├── preview_views.py        # Text, image and model view markup, DDS header facts
├── par_mesh.py             # Geometry of the .pam, .pcm and .pac meshes for the Model view
├── bdo_server.py           # Local HTTP server: stream preview, map tiles, map API
├── world_map.py            # Map tile grid: radar sectors, tile pyramid, sea fillers
├── world_map_build.py      # Map tile build in a process pool, into the cache folder
├── world_map_export.py     # Map tiles and single map images for --map-tiles / --map-image
├── map_pins.py             # Map pins: types, validation, the session's pin store
├── map_pins_file.py        # Saved map pins in map_pins.json
├── user_json_file.py       # Safe read and write of the user's JSON files in the Data Folder
├── knowledge_tree.py       # The Knowledge view's themes, cards and energy, from the KNOWLEDGE_* lookup indexes
├── knowledge_sources.py    # Where a card comes from: NPC dialogs and quests, their conditions and spawns
├── knowledge_progress.py   # Learned knowledge cards and grades in knowledge_progress.json, and the import
├── map_icons.py            # Map pin icons cut from the client's world map and radar textures
├── map_icons_build.py      # Map pin icons as PNG files in the map's cache folder
├── map_nodes.py            # Worldmap nodes for the Map view, from the MAP_NODE lookup index
├── map_api.py              # The map API routes on the local server (docs/map-api.md)
├── conftest.py             # pytest setup and handler test summary output
├── handler_api.py          # HANDLER_API and what handler code may import
├── record_export.py        # Records as CSV (GUI export and --records --csv)
├── ui_text.py              # UI text for Python-built messages, from ui/lang/*.json
│
├── cli/                    # Command-line commands, one module each
│   ├── session.py          # Loads the PAZ folder headless through Api
│   ├── parsed_file.py      # Resolves a file name to handler, payload, companions
│   ├── files.py            # --list, --file
│   ├── formats.py          # --formats, --handlers, --handler-version
│   ├── records.py          # --records (record_filter.py, record_output.py)
│   ├── render.py           # --render
│   ├── index.py            # --index
│   ├── coverage.py         # --coverage
│   ├── mods.py             # --unpack, --repack, --restore
│   ├── coverage_run.py     # parses its files, for the command and the Settings button
│   ├── coverage_progress.py # progress lines of --coverage
│   ├── coverage_targets.py # the files it parses, the tables without a handler
│   ├── coverage_indexes.py # the empty lookup indexes and their cause
│   ├── coverage_report.py  # its JSON, CSV, text and last line
│   ├── client_region.py    # region of an install, from service.ini
│   └── update.py           # --check-app-update, --update-app, --update-handlers
│
├── updates/                # App and handler updates for the Windows exe
│   ├── releases.py         # The newest release from the GitHub releases API
│   ├── install.py          # Download, SHA-256 check, unpack, the swap helper
│   ├── handler_manifest.py # Handler pack files, manifest.json, per-handler versions
│   ├── handler_sets.py     # The pack files each loaded handler reads
│   ├── handler_versions.py # The running version of a handler (footer, CLI)
│   └── handler_packs.py    # The pack a start runs, installing a newer one, cleanup
│
├── table_edit/             # The Edit tab's drafts, over the layouts in handlers/_common/layout
│   ├── session.py          # Every open draft of the loaded client, and the files they become
│   ├── draft.py            # One table with its unsaved changes
│   ├── row_match.py        # Rows of an edited table matched to the original's
│   ├── row_form.py         # A row as the fields of the form, and the old and new values for Review
│   ├── row_list.py         # The row list: key, name, search
│   ├── row_link.py         # The row of another table a value points to, in one field or a pair
│   ├── text_draft.py       # Unsaved LOC texts, and the rows of the LOC file's own tab
│   └── usage.py            # Where is it used: other tables that hold a key
│
├── bench/                  # benchmark.py commands (see Benchmarking)
│   ├── cli.py              # run, compare, profile
│   ├── stages.py           # Workloads (one entry, one archive) and their stages
│   ├── timing.py           # Warm-up, timed repeats, optional peak memory
│   ├── pinning.py          # CPU pinning and the performance core check
│   ├── win32.py            # Windows API calls through ctypes
│   ├── machine.py          # Machine fingerprint saved with each result
│   ├── results.py          # Result JSON, read back with every field checked
│   ├── compare.py          # Stage speedups and environment differences
│   ├── profiling.py        # cProfile of one stage
│   └── report.py           # Console tables
│
├── api/                    # pywebview JS API bridge
│   ├── bdo_api.py          # Routing and dispatch
│   ├── bdo_api_helpers.py  # Shared constants and utilities (_norm, _file_icon)
│   ├── bdo_languages.py    # The 13 game languages, their LOC files and UI support
│   ├── bdo_icon_images.py  # Icon thumbnails, the icon popup image and sprite crops
│   ├── bdo_api_preview.py  # Preview assembly and entry loading (PreviewMixin)
│   ├── bdo_api_caches.py   # Cache folder, parsed table cache modes (CacheMixin)
│   ├── bdo_api_cache_usage.py# Cache table: size and Delete per cache, Delete all, other clients (CacheUsageMixin)
│   ├── bdo_records_store.py# Parsed table cache keys and dependency digests
│   ├── bdo_records_prefill.py# Background pass that caches every table
│   ├── bdo_recent_tables.py# Which handlers keep their parsed tables in memory
│   ├── bdo_api_search.py   # File content search, single-file and cross-file (SearchMixin)
│   ├── bdo_api_file_search.py# File name search, sorted and paged for the tree (FileSearchMixin)
│   ├── bdo_file_names.py   # Search patterns against file paths, and the sorted path list the search reads
│   ├── bdo_api_updates.py  # The update banner check and one-click install (UpdateMixin)
│   ├── bdo_api_handler_updates.py# Handler pack update on start, Check now, restart, versions
│   ├── bdo_api_world_map.py# Map view state, build prompt, background builds, pin icons (WorldMapMixin)
│   ├── bdo_api_log.py      # Page errors into the log, Show in folder (LogMixin)
│   ├── bdo_api_coverage.py # Create report: --coverage of the tables as a file (CoverageMixin)
│   ├── bdo_api_map_pins.py # Map pins for the page and the popup's Remove (MapPinsMixin)
│   ├── bdo_api_knowledge.py# Knowledge view: tree, learned cards, card details, bdocodex links (KnowledgeMixin)
│   ├── bdo_api_writer.py   # Writes to the client, Modified Files, restores (WriterMixin)
│   ├── bdo_api_edit.py     # Edit tab (EditMixin)
│   ├── bdo_api_edit_text.py # Edit tab: LOC texts (TextEditMixin)
│   ├── bdo_api_repack.py   # Unpack / Repack dialog (RepackMixin)
│   ├── bdo_api_model_textures.py# Model view textures by file name (ModelTexturesMixin)
│   └── config_migrations.py# paz_config.json versions and the steps between them
│
├── paz/                    # PAZ archive reading, writing and caching
│   ├── writer/             # Changed files into the archives, the .meta and the LOC file, originals, restore, unpack / repack
│   ├── bdo_cache.py        # PAZ index cache
│   ├── bdo_checksum.py     # Pearl Abyss checksum of archives and paths (pad00000_meta.md)
│   ├── bdo_content_key.py  # Meta version + archive row digest: thumbnail and map cache key
│   ├── bdo_ice.py          # ICE cipher implementation
│   ├── bdo_meta_reader.py  # pad00000.meta: archive table and full file list (pad00000_meta.md)
│   ├── bdo_payload_cache.py# LRU payload cache
│   ├── bdo_payload_reader.py# Entry payload read: ICE decryption, then decompression
│   ├── bdo_decompress.py   # BDO decompression: Python decoder, _bdo_native when installed
│   ├── native_backend.py   # The _bdo_native functions, None when it is not installed
│   ├── source_fingerprint.py# Code hash that invalidates the disk caches
│   ├── bdo_thumbnail_cache.py# Icon thumbnail cache (SQLite, in the cache folder)
│   ├── bdo_records_cache.py# Parsed table cache (SQLite, in the cache folder)
│   ├── bdo_paz_extract.py  # File extraction logic
│   ├── na_copy.py          # NA copies (#na#x.bss): plain name, lookup fallback
│   ├── service_ini.py      # service.ini next to the PAZ folder: region and login server
│   ├── table_rename.py     # Client 3569's renamed tables (x.dbss as x.bss): names, lookup fallback
│   └── bdo_paz_reader.py   # PAZ archive parser
│
├── native/                 # _bdo_native, the decoders in Rust (see Native Decoders)
│   ├── src/decoder.rs      # Port of the Python decompressor, range checked, never panics
│   ├── src/archive.rs      # Archive checksum, and a new archive spliced from the old one
│   ├── src/ice.rs          # ICE rounds; the key schedule and S-boxes come from bdo_ice.py
│   ├── src/lib.rs          # PyO3 module: unpack(), ice_crypt(), both without holding the GIL
│   └── _bdo_native.pyi     # Type stub, shipped in the wheel and read by pyright
│
├── format_docs/            # Checks the format docs against docs/format-docs.md
├── wiki/                   # The format docs as a static site, built by build_wiki.py (static/ holds its CSS and JS)
│
├── tests/                  # Unit test framework and gitignored fixtures
│   ├── framework.py        # Public re-export for test helpers
│   ├── specs.py            # DeclaredCountTest, TargetTest, SchemaTest, RangeTest
│   ├── declared.py         # Row counts read from the input for DeclaredCountTest
│   ├── case_input.py       # CaseInput: the bytes a case parsed
│   ├── models.py           # HandlerCase, HandlerResult
│   ├── runner.py           # run_case()
│   ├── fixtures.py         # Auto-fetches test inputs from PAZ folder
│   ├── fixture_sync.py     # Refreshes fixtures when the client changes
│   ├── decompress_streams.py# BDO stream encoder for the decompress tests
│   └── fixtures/           # Gitignored cached binaries
│
├── ui/                     # Web UI (HTML + JS + CSS)
│   ├── index.html
│   ├── app.js              # Entry point, assembles feature modules
│   ├── style.css           # CSS entry point, imports css/ modules
│   ├── css/                # Per-component stylesheets (numbered load order)
│   ├── fonts/              # IBM Plex woff2 files and their OFL licence
│   ├── vendor/leaflet/     # Leaflet 1.9.4 (map view) and its BSD-2 licence
│   └── js/
│       ├── core/           # Shared state, helpers and the icon sprite
│       └── features/       # Feature modules (tree, search, extraction, …)
│
└── handlers/               # Format preview plugins (auto-loaded)
    ├── dbss_handler.py     # DBSS entry point
    ├── _dbss/              # DBSS format implementations
    │   ├── common/         # Shared binary/HTML helpers
    │   ├── title/
    │   ├── titleoffset/
    │   ├── titlebuff/
    │   ├── mentalcard/
    │   ├── mentaltheme/
    │   ├── knowledgelearning/
    │   ├── npcgift/
    │   ├── quest/
    │   └── questgroup/
    ├── _layouts/           # The format docs' layouts as JSON for the Edit tab, written by check_docs.py
    └── _common/            # Helpers shared across formats
        ├── layout/         # Reads and writes a table by its layout: doc check and Edit tab
        └── loc.py

docs/
├── handler.md              # Guide for writing preview handlers
├── features.md             # What each view does in detail
├── windows-app.md          # The Windows exe: first start, updates, network use, versions
├── format-docs.md          # How a format doc is written; format_docs/ checks it
├── style-guide.md          # UI color palette and component reference
├── benchmarking.md         # benchmark.py workloads, stages and comparable runs
└── file-formats/           # Format docs in bss/, dbss/ and other/ (other/pad00000_meta.md and other/paz_archive.md: the PAZ index and archives)

browser.py                  # Starts the app: GUI, or a CLI command
benchmark.py                # Decode benchmarks (see docs/benchmarking.md)
build.py                    # Windows build (see Building the Windows Exe)
build_wiki.py               # Format docs wiki into _site/ (see docs/format-docs.md)
browser.spec                # PyInstaller spec that build.py runs
```

## Contact

To get in touch with me, add me on Discord: `sayzes`.

## Disclaimer

This project is for research purposes only. BDO game data is copyright Pearl Abyss. Do not redistribute extracted game assets.

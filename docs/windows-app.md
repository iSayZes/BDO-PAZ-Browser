# Windows App

The release zip `BDO-PAZ-Browser-v<version>-windows.zip` holds `BDO-PAZ-Browser.exe`, `bdo-paz-cli.exe` (the command-line version, see [CLI](../README.md#cli)) and the `_internal` folder both need. The window uses Microsoft Edge WebView2, which Windows 10 and 11 already have.

## First Start

The exe is not code-signed, so SmartScreen warns on the first start: click **More info**, then **Run anyway**. Each release has a `.sha256` file to check the download with `certutil -hashfile <zip> SHA256`.

Settings and caches go into a `data` folder next to the exe, so moving or deleting the folder takes them along. An exe in a folder it can't write to, such as one in Program Files, uses `%LOCALAPPDATA%\BDO-PAZ-Browser` instead.

## App Updates

A newer release shows up as a teal notice next to the settings button. **Update** installs it in a few seconds and keeps `data`. It checks the zip's SHA-256 and puts the old version back when the new one can't load its handlers. Nothing updates without a click. From the command line: `bdo-paz-cli.exe --update-app`.

## Handler Updates

New and fixed handlers come without a new release. On start the app downloads the changed handler files in the background, then offers a restart to use them. A pack that needs a newer app, or fails to load, is skipped and the app keeps its own handlers ([Handler Packs](handler.md#handler-packs)). From the command line: `bdo-paz-cli.exe --update-handlers`.

## Network Use

On start the app contacts GitHub twice: the releases API for a newer release and the `handlers-latest` release for a newer handler pack. Turn off **Check for updates on start** and **Update handlers on start** in the settings and it stays offline.

## Versions

The bottom bar shows the app version, `app version v2026.10.12`, and with a parsed file selected the version of its handler, `buffsimply.bss 2026.10.14`. From source both are commits: the checkout's, and the last commit that changed the handler's files, with a `+` for uncommitted edits. The bug report form asks for both.

`--handler-version` prints the handler version on the command line, and `--records --json` writes it and the client version into the export.

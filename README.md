# SCmapper

A macOS app that makes map files for the Softube Console 1 from VST3 plugins: load a plugin, give its parameters
a Console 1 control (by hand or with LEARN), set the start values and save.

SCmapper is not made by or affiliated with Softube, Steinberg or Apple. Maps are plain JSON (`{ "maps": [ ... ] }`) named
`VST3SCMap_<pluginName>_Alt.json` and are read by Console 1 from `~/Library/Application Support/Softube/SCMaps`.
Nothing else is ever added to that folder, and the JSON format is not extended.
Softube's own `SCMap_...` files can be opened and edited, but the plugin GUI, LEARN, Complete and Reset need a VST3.

The guide is in `docs/SCmapper Guide.html` and in the app under Help > SCmapper Guide.

## Download

A ready-made, ad-hoc signed zip for Apple Silicon is on the Releases page. It is not notarized, so macOS asks you to
confirm once (System Settings > Privacy & Security > Open Anyway). `READ ME FIRST.txt` in the zip explains it.

## Build

You need a Mac with Apple Silicon, macOS 26 (Tahoe) or later, the Xcode command line tools (`xcode-select --install`),
`cmake` and `git` (for example `brew install cmake`).

    ./rebuild.sh

`rebuild.sh` copies the sources to `~/SCmapper`, fetches the Steinberg VST 3 SDK (v3.8.1) there the first time,
builds, puts a copy in `/Applications` and opens the app. `./package.sh` then makes `dist/SCmapper-<version>.zip`.

## Files

- `main.mm`: the whole app (single file, Objective-C++ / Cocoa, ARC, no nib)
- `CMakeLists.txt`, `rebuild.sh`, `package.sh`: build and packaging
- `docs/SCmapper Guide.html`, `docs/images/`: the user guide and its pictures; `make_guide.py` puts the pictures inside the file, and that file is the guide bundled in the app
- `AppIcon.icns`, `icon/`: the icon, `make_icon.py` (draws it) and `make_icns.sh` (makes the .icns)
- `VERSION`, `BUILD`: version number and an automatic build counter

## License

SCmapper is released under the MIT License (see `LICENSE`), Copyright (c) 2026 Dan Holm Jensen.
It uses the Steinberg VST 3 SDK, which is also MIT licensed (see `THIRD_PARTY_NOTICES.txt`).

Softube and Console 1 are trademarks of Softube AB. VST is a registered trademark of Steinberg Media Technologies GmbH.
Mac and macOS are trademarks of Apple Inc., registered in the U.S. and other countries and regions.
Other product names are trademarks of their respective owners. These names are used only to say what SCmapper works with.

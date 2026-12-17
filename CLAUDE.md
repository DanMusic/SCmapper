# SCmapper - notes for Claude

macOS app (Objective-C++, Cocoa, ARC, no nib, single file main.mm, VST3 SDK hosting) that makes Softube Console 1 map files.
Read the user's rules in the Claude Project "Music" first. Everything inside the program, docs and commits is English; chat is Danish.

## Layout
- main.mm, CMakeLists.txt, rebuild.sh (builds into ~/Programmer and dist/), package.sh (ad-hoc signed zip), VERSION, BUILD (git-ignored).
- patches/ is git-ignored: apply_*.py scripts used to change main.mm (exact-once anchors, brace-balance check).
- Build workspace ~/SCmapper holds vst3sdk v3.8.1_build_84 (MIT). Never commit the SDK.
- Public repo: https://github.com/Danmusic/SCmapper (branch main). Full old history is local on branch master.

## UI redesign (Dan, 17/12 - designed on a canvas "SCmapper redesign"; NOT yet coded)
Follows C1 MIDI and Plugin Scanner (their CLAUDE.md, "UI redesign") so the three apps feel the same.
- Decisions (Dan): design first, then code one tested step at a time; Appearance = Dark / Light / Automatic; accent = macOS blue (#0A84FF dark / #007AFF light), orange only for warnings; palette = C1's "Calm" (same hex values as Plugin Scanner).
- Layout in the design: unified toolbar (page name, status box in the middle, Open Plugin GUI, LEARN, undo/redo, Save), sidebar 196 wide (Maps, Plugins, Settings, Guide), list column 300, editor, inspector 320. Settings page holds Appearance, hover help and the maps folder. Small windows (LEARN, About with TRADEMARKS card + Licence / Third-Party Notices buttons, Check Folder) in the same palette.
- LEARN: used = blue (was green), shift = orange, grey = free; text legend changes to "blue = used".
- Icon (Dan): white tile with the grey slanted sheen like the other two apps (see Plugin Scanner's make_icon.py), foreground = the same equaliser bars as now.
- Changes after Dan's review (17/12): Settings icon = a real gear (8 teeth); no "edited by you" in the map subtitle; the map and plugin lists show only names (vendor filter stays); Check Folder lists only files WITH problems (clean = headline + count only).
- DECIDED (Dan, 17/12): REMOVE "Find in Finder..." from the Plugins page. Reason: Console 1 only reads plugins in the standard VST3 folders and their sub-folders, so a map for a plugin outside them could never be loaded. The plugin list (Scan for plugins) already covers those folders. Do NOT bring it back. Open question for Dan: the File > Open Plugin... (Cmd+O) menu item does the same thing and should probably go too.
- Later (Dan, after the design): in Settings offer a backup of all maps as a Zip on the Desktop, and a button to put a backup back (maybe; Dan may change his mind).
- Trademarks: LICENSE and READ ME FIRST (package.sh) still lack the trademark lines (Softube, Console 1, VST, Mac and macOS); the other places have them. DECIDED (Dan, 17/12): the "not made by or affiliated with" line names Softube, Steinberg and Apple, in LICENSE, THIRD_PARTY_NOTICES, READ ME FIRST, README, About and guide.
- Then the guide in the same form as the other two guides (white page, one column, contents on the left, screenshots image_<what>_<dark|light>.png).
- Order: 1) palette + Appearance (all colours in one place), toolbar and sidebar; 2) Maps / Plugins pages; 3) inspector + table; 4) Settings; 5) LEARN, About, Check Folder; 6) icon; 7) guide + new screenshots.

## Important lessons
- Dropped on purpose (Dan, 17/12): "Find in Finder..." on the Plugins page and File > Open Plugin... (Cmd+O). Console 1 only reads plugins in the standard VST3 folders and their sub-folders, so a map for any other plugin can never be loaded. Do not add a way to pick a .vst3 file from anywhere again. (The "Locate the plugin" chooser that appears when a map's own plugin is missing stays: it only helps reading an existing map.)
- Every version in RELEASE_NOTES.txt has a date in the heading (e.g. "1.0.1 - 12 December 2026"). Third-party notices: only what is linked or bundled in the app (VST3 SDK, MIT); the Python patch scripts are not shipped.
- 1.0.1: an independent review (two read-only reviewers, then every finding checked in code) found real hard-to-see bugs. Do this before each release.
- Always check the md5 of the Mac main.mm before patching; my own copies get outdated.
- device_commit_files can silently fail to overwrite an existing file: verify with grep/md5 afterwards. It also resets the executable bit (chmod +x package.sh).
- The zip must contain no ._ files: package.sh uses ditto --norsrc --noextattr --noqtn --noacl; check with unzip -l | grep -c '/\._'.
- Nothing but valid map JSON may be written to ~/Library/Application Support/Softube/SCMaps. SCMap_ files (Softube format) are only editable, never plugin-dependent features.
- Public commits use the GitHub noreply address; no Claude-Session link in the public repo.
- Claude cannot compile Cocoa on Linux: the user builds and tests; say clearly what was not tested.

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

## Controls / Parameters redesign (Dan, 17/12 evening - drawn on the canvas "SCmapper redesign", NOT yet coded)
- Idea (Dan, after looking at C1 MIDI): the middle of the main page gets a switch **Controls | Parameters**. Controls = the Console 1 hardware of the map's mapType (the old LEARN grid, now inline, with Shift as a layer); Parameters = the table as now. Both are needed: a map file holds ALL plugin parameters with values (also unmapped ones, setValueForDisplay on unmapped parameters, last id, yellow incomplete cells), so the list cannot go away.
- The separate LEARN window and the LEARN button in the toolbar are GONE: the Controls view is LEARN. Click a control (selects it), press Learn in the SELECTED card (while Learn is on, clicking another control arms that one), move the control in the plugin window. A control with a Shift function shows a small orange dot.
- Right column = ONE fixed layout, no tabs, nothing collapsible (Dan: "jumping is confusing", "More must not be able to close"): SELECTED card on top (parameter name + id + control, Learn pill, mapsTo, displayName, minValue/maxValue, knobMode/guiQuantization, setValueForDisplay/value) and a MAP card below with ALL map fields (last id, mapType, displayName, displayNameShort, autoMakeup, collectionId, the three switches, meters list + Add/Delete Meter). Needs about 940 px window height; in a shorter window the right column scrolls.
- mapName is the first row of the MAP card again (Dan, 18/12: people are used to naming maps there); a tab can still be renamed by clicking the name on the selected tab. mapType is only in the MAP card.
- Selection keeps when switching view: a control and a parameter row are the same item.
- Plugins page: only "Scan for Plugins" and "Cancel" (Find in Finder is gone, see below).
- Effect on the coding order: steps 1-2 unchanged (palette + Appearance, toolbar + sidebar, Maps/Plugins lists). Step 3 becomes "Controls | Parameters pages + the fixed right column". Step 5 loses the LEARN window (its logic moves into the Controls view). Design boards: ControlsDark/Light, ParamsDark/Light, NewMapDark (new map from a plugin, Learn running), Settings, About, Check Folder.

- SELECTED card (Dan, 17/12): its first field depends on the view. Controls view: the title is the control's mapsTo (e.g. EQ_LF_Gain) and the field "Parameter" picks the plugin parameter for it. Parameters view: the title is the parameter's name (sub line: id and parameter type) and the field "mapsTo" picks the control. Everything else in the card is the same in both views.
- Parameters table in the middle is for CHOOSING only (Dan): columns id, name, mapsTo, displayName, value, minValue, maxValue, knobMode, all plain text, nothing editable there; guiQuantization, Parameter Type and setValueForDisplay are only in the right-hand card. All editing happens in the SELECTED card. The drag-up/down for values STAYS, but in the "value" field of the SELECTED card (Dan, 17/12); the middle table has no editing or dragging.
- Console 1 EQ hardware in the Controls view (after C1 MIDI): 4 columns, the outer two half a row lower. Low type / High type are SMALL ROUND keys (smaller than the knobs), between columns 1-2 and 3-4, at the height of the outer bottom knobs' names, Dan then asked for them to be moved down, NOT exactly as on the device, with the name UNDER each key (centred), so there is room and the text belongs to its key. (C1 MIDI puts the name beside the key towards the middle, at the height of the outer bottom knobs' names.) They are called "Low type" and "High type" (as on the device), not LF/HF Type. Shift is a small round key below them, centred.

- Tidying after Dan's look (17/12): "Restore from Backup..." and "Reset Values..." moved from the middle header to the top of the RIGHT column, above the SELECTED card. Copy Map / Paste Map are small round ICON buttons at the right end of the Controls | Parameters row (tooltips "Copy Map" / "Paste Map"), so the map tabs have the whole row to themselves (Dan, 17/12 22:23). The grey hint text in the middle (Hover help / Click a control...) is gone (the toolbar status says things). MAP card stretches to the bottom of the column; the meters list takes the spare height (no dead space). "last id" keeps its up/down stepper arrows next to the field AND can still be dragged like the other numeric fields.

## To look at later (Dan, 17/12 night)
- Fields in the SELECTED/MAP cards: what happens when text is typed and the pointer is clicked outside the field is not consistent
  (sometimes it is saved and sometimes not, and the field does not always let go of its selection). Make one rule: it is saved
  when the field loses focus or Return is pressed, to the parameter/map that was being edited (not the one clicked next), and
  the focus ring goes away.
- Zoom (Size 100 / 125 / 150 %, Cmd+ / Cmd-) in Settings, once the redesign is finished. The window itself stays freely resizable.
- Speed: opening a map got slow after the redesign (Dan, 17/12 night). Suspects: reloadPluginList re-reads the index of all maps (scMapIndex) at every open; refreshSelCard/noteChange run often. Measure first, then cache.

## Dan's plan, 18/12 morning (one thing at a time, in this order; then continue with the older steps)
1. Fixed window: the whole window gets a fixed design size; it can be dragged, but then ALL content scales together like a zoom (as in C1 MIDI), not sections growing.
   Activate this only when every part has its fixed place. Controls get a fixed width and height; Parameters need a fixed column width. The window's height is set from
   the right-hand cards (everything visible there), the width first.
2. Sidebar like Plugin Scanner: 13 pt text, drawn 18 pt icons, Plugins icon = the plug turned 45 degrees (DONE in step 4, apply_side64).
3. Maps list: bigger line spacing like Plugin Scanner (26 pt rows, 13 pt text) (DONE in step 4). Later: what should happen after a plugin is chosen in Plugins -
   today it jumps back to Maps and one easily clicks an existing map by mistake. Think about that workflow when the design is finished.
4. Toolbar: ONE field at the top for help (13 pt, 2 lines); a status message replaces the help for 7 s (DONE, apply_help67). STILL TO DO: make the field exactly as wide as the middle
   box and directly above it (not centred in the whole bar) - after the middle box's width is fixed. Help on/off stays in Settings.
   Some help texts are long: shorten a few of them when the field's width is decided. The text colour is the grey SC_SECOND (Dan, 18/12).
5. (DONE, apply_head69) Top box of the middle area: show displayName; below it "Vendor - the plugin name as people see it in their DAW" (NOT the .vst3 file name in brackets); the vendor for both Maps and Plugins.
6. (DONE, apply_tabs72) Map tabs in their own box (clearly apart from Controls/Parameters) with Copy/Paste at the right end of that box.
7. (DONE, apply_tabs72) Lower box in the middle: Controls | Parameters at the far right, then the search field. The two buttons are NOT blue: the chosen one is only a lighter shade (the blue tab above is enough).
8. (DONE, apply_ptable74; widths/font later) Parameters table: columns id, name, value, displayName, mapsTo only (the rest is in the card). value, displayName and mapsTo MUST be editable in the table
   (reverses the choose-only decision of 17/12: direct editing makes making maps faster). Widths later, after the new font size.
9. Controls design: after Parameters' width and the right side's height are fixed; use the C1 MIDI "Plugin maps" page (picture 3) as inspiration.
10. Right cards inherit the new text size; decide the window height from them; the meters list may scroll (a few rows visible is fine). Bring back the mapName field in the top card
    (people are used to naming maps there; keep tab rename too). In the MAP card use the on/off switches (as in Settings > Help) instead of tick boxes.

## To look at later (Dan, 18/12)
- Go through ALL help texts and make them more effective (shorter, clearer; what it does and what to do). Several are very long. Decide the field's width first.

## Important lessons
- Help texts must fit the two lines of the help field (about 215 characters at the design width). Shortened 18/12: Reset values, setValueForDisplay, last id, FakeThreshold. Left out of the "last id" help (put it in the guide): with an opened .json, open the plugin GUI first, then "last id" can be raised above the file's last id to add the plugin's other parameters. Still to shorten if Dan says so: Restore from backup (about 250 characters).
- Height LOCKED (Dan, 18/12 11:50): design height H = 900 (window 960 with the 60 toolbar). The right column needs about 816 at least (buttons 34 + SELECTED card 290 + MAP card with a 50 pt meters list), so H = 900 leaves the meters list about 135 (6 rows). The help/status field starts at kSidebarW + kLeftW and is kDesignW - 448 wide (the same as the middle box); kDesignW, kSidebarW and kLeftW are shared constants. Next: the zoom (plan item 1).
- Middle box width LOCKED (Dan, 18/12 11:44): design width W = 1294 so the box (W - 464 = 830) is exactly as wide as the five Parameters columns (800) + 5 x 6 cell spacing; no empty space after mapsTo. If a column width or the cell spacing changes, change W by the same amount. Overlay scrollers. Next: the height.
- Parameters table (18/12): fixed column widths id 50, name 310 (Dan), value 90, displayName 100 (always a short name), mapsTo 250 = 800 of the 836 at design width 1300; name too is fixed: NO column follows the width of the box (a wider window pushed the others aside; empty space at the right is fine until the zoom exists). Columns cannot be dragged. Tried before: user-resizable columns (dropped: the layout must be the same for everyone, zoom scales it later).
- Window (Dan, 18/12 11:27): design size W = 1300 (middle box about 836 wide; it was 1420), H = 900 (screen height 960 with the toolbar). The Controls legend has no Option-click text any more: it is in the help text of the Controls page. Legend text is 12 pt like the knob names.
- Controls view (Dan, 18/12): it is also shown for mapType Pre (and an unknown type): the same grid with nothing to choose, so changing map tabs never jumps between Controls and Parameters; the Learn pill is disabled there. The orange dot only shows when the Shift function of that place HAS a parameter (not when it could have one). The white LED ring is soft grey-white (0xA4A6B0) so the blue ring of the chosen knob stays the main thing. Keys sit at level 3.3 (a bit higher than the first try, 3.5).
- Controls page (Dan, 18/12): the knobs must look EXACTLY like C1 MIDI's Plugin maps page (image_plugin_maps_dark.png): black LED ring round a dark inner knob with a pointer; the chosen knob has a thin ring round it (BLUE here, green in C1 MIDI); a knob with a parameter gets a white LED ring and shows the displayName (else the parameter name) under it; a free knob that can be chosen in this mapType says "Not assigned" in grey; one that cannot be chosen has a dark-grey ring and no text. The keys (Low type, High type, Shift) are always shown. Dropped: the id number inside the knob (confusing), the lit-white chosen knob, static key names. Grid design size about 556 x 559 (cells 130 x 86; rows exactly as far apart as columns, 130) scaled up to 2x; the orange Shift-function dot sits outside the LED ring, top right, with a little air.
- SELECTED card title (Dan, 18/12): Parameters view = one line "id N – name" (no type, no sub line); Controls view = only the control's mapsTo name (the parameter is chosen in the first field below). Window height: roughly the height of Dan's screenshot of 18/12 10:21 (cards fit with the meters list showing a few rows); decide it for good when the fixed window size is done (plan item 1).
- Right cards (18/12): 13 pt text like the rest of the app; the MAP card has on/off switches (NSSwitch, as in Settings > Help) instead of check boxes for estimateDisplayCurves, estimateGrMeter and FakeThreshold; mapName is back as its first row. The meters list is the part that scrolls when the window is low.
- Parameters table (Dan, 18/12): shows id, name, value, displayName, mapsTo; value, displayName and mapsTo are edited directly in the table again (click a cell; mapsTo is a pop-up; a value can be dragged), and also in the SELECTED card. The choose-only table of 17/12 was a mistake: direct editing makes making maps faster.
- Redesign step 2 (17/12): toolbar + sidebar + Settings page coded (patches/apply_chrome47.py). The old editor is still laid out in
  logical units and drawn scaled (uniformly, centred) in the area right of the sidebar; toolbar/sidebar/Settings are real layout.
  The old top bar buttons moved into the toolbar; filter field and ? are still in the old layout until step 3. Not compiled by Claude.
- Dropped on purpose (Dan, 17/12): "Find in Finder..." on the Plugins page and File > Open Plugin... (Cmd+O). Console 1 only reads plugins in the standard VST3 folders and their sub-folders, so a map for any other plugin can never be loaded. Do not add a way to pick a .vst3 file from anywhere again. (The "Locate the plugin" chooser that appears when a map's own plugin is missing stays: it only helps reading an existing map.)
- Every version in RELEASE_NOTES.txt has a date in the heading (e.g. "1.0.1 - 12 December 2026"). Third-party notices: only what is linked or bundled in the app (VST3 SDK, MIT); the Python patch scripts are not shipped.
- 1.0.1: an independent review (two read-only reviewers, then every finding checked in code) found real hard-to-see bugs. Do this before each release.
- Always check the md5 of the Mac main.mm before patching; my own copies get outdated.
- device_commit_files can silently fail to overwrite an existing file: verify with grep/md5 afterwards. It also resets the executable bit (chmod +x package.sh).
- The zip must contain no ._ files: package.sh uses ditto --norsrc --noextattr --noqtn --noacl; check with unzip -l | grep -c '/\._'.
- Nothing but valid map JSON may be written to ~/Library/Application Support/Softube/SCMaps. SCMap_ files (Softube format) are only editable, never plugin-dependent features.
- Public commits use the GitHub noreply address; no Claude-Session link in the public repo.
- Claude cannot compile Cocoa on Linux: the user builds and tests; say clearly what was not tested.

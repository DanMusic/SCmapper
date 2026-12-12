# SCmapper - notes for Claude

macOS app (Objective-C++, Cocoa, ARC, no nib, single file main.mm, VST3 SDK hosting) that makes Softube Console 1 map files.
Read the user's rules in the Claude Project "Music" first. Everything inside the program, docs and commits is English; chat is Danish.

## Layout
- main.mm, CMakeLists.txt, rebuild.sh (builds into ~/Programmer and dist/), package.sh (ad-hoc signed zip), VERSION, BUILD (git-ignored).
- patches/ is git-ignored: apply_*.py scripts used to change main.mm (exact-once anchors, brace-balance check).
- Build workspace ~/SCmapper holds vst3sdk v3.8.1_build_84 (MIT). Never commit the SDK.
- Public repo: https://github.com/Danmusic/SCmapper (branch main). Full old history is local on branch master.

## Important lessons
- Every version in RELEASE_NOTES.txt has a date in the heading (e.g. "1.0.1 - 12 December 2026"). Third-party notices: only what is linked or bundled in the app (VST3 SDK, MIT); the Python patch scripts are not shipped.
- 1.0.1: an independent review (two read-only reviewers, then every finding checked in code) found real hard-to-see bugs. Do this before each release.
- Always check the md5 of the Mac main.mm before patching; my own copies get outdated.
- device_commit_files can silently fail to overwrite an existing file: verify with grep/md5 afterwards. It also resets the executable bit (chmod +x package.sh).
- The zip must contain no ._ files: package.sh uses ditto --norsrc --noextattr --noqtn --noacl; check with unzip -l | grep -c '/\._'.
- Nothing but valid map JSON may be written to ~/Library/Application Support/Softube/SCMaps. SCMap_ files (Softube format) are only editable, never plugin-dependent features.
- Public commits use the GitHub noreply address; no Claude-Session link in the public repo.
- Claude cannot compile Cocoa on Linux: the user builds and tests; say clearly what was not tested.

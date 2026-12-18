#!/bin/bash
# Makes ../AppIcon.icns from icon_1024.png with the tools that come with macOS (sips and iconutil).
# Use:  cd icon && ./make_icns.sh      (icon_1024.png is made by make_icon.py)
set -e
cd "$(dirname "$0")"
[ -f icon_1024.png ] || { echo "icon_1024.png is missing - run: python3 make_icon.py icon_1024.png"; exit 1; }
SET="$(mktemp -d)/AppIcon.iconset"
mkdir -p "$SET"
for s in 16 32 128 256 512; do
  sips -z $s $s icon_1024.png --out "$SET/icon_${s}x${s}.png" >/dev/null
  sips -z $((s*2)) $((s*2)) icon_1024.png --out "$SET/icon_${s}x${s}@2x.png" >/dev/null
done
iconutil -c icns "$SET" -o ../AppIcon.icns
rm -rf "$(dirname "$SET")"
echo "Made ../AppIcon.icns"

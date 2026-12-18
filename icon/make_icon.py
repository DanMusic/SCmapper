#!/usr/bin/env python3
# SCmapper app icon: a white tile with the faint slanted sheen (same as C1 MIDI and Plugin Scanner) and five equaliser bars.
# Draws icon_1024.png. Needs Pillow and numpy (any Python 3). Use: python3 make_icon.py icon_1024.png
# Then make_icns.sh turns the PNG into ../AppIcon.icns with the tools that come with macOS (sips, iconutil).
import sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

N, K = 1024, 2                      # final size, supersampling
S = N * K
def sc(v): return v * K
def flip(y): return N - y           # the numbers below use Cocoa's y (from the bottom)

def rrect_mask(x, y, w, h, r):      # x, y = lower left in Cocoa coordinates
    m = Image.new("L", (S, S), 0)
    ImageDraw.Draw(m).rounded_rectangle([sc(x), sc(flip(y + h)), sc(x + w) - 1, sc(flip(y)) - 1], radius=sc(r), fill=255)
    return m

tile = rrect_mask(100, 100, 824, 824, 185)
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))

# soft shadow under the tile
sh = tile.filter(ImageFilter.GaussianBlur(sc(12)))
sh = Image.eval(sh, lambda v: int(v * 0.25))
sh_img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
sh_img.putalpha(sh)
off = Image.new("RGBA", (S, S), (0, 0, 0, 0))
off.paste(sh_img, (0, sc(10)))      # 10 px down
img = Image.alpha_composite(img, off)

# white tile
white = Image.new("RGBA", (S, S), (255, 255, 255, 255))
img.paste(white, (0, 0), tile)

# the sheen, only inside the tile (geometry from Plugin Scanner's make_icon.py)
P0, P1 = (100.0, 324.0), (790.0, 924.0)
dx, dy = P1[0] - P0[0], P1[1] - P0[1]
L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
nx, ny = uy, -ux
dmax = ((924.0 - P0[0]) * nx + (100.0 - P0[1]) * ny) * 0.5
STRENGTH = 0.07
xs = (np.arange(S, dtype=np.float32) + 0.5) / K
ys = N - (np.arange(S, dtype=np.float32) + 0.5) / K
X, Y = np.meshgrid(xs, ys)
D = (X - P0[0]) * nx + (Y - P0[1]) * ny
a = np.where((D >= 0) & (D <= dmax), STRENGTH * np.clip(1.0 - D / dmax, 0, 1) ** 1.6, 0.0)
lw = 3.0                                              # the line: almost invisible, 3 px wide
line = np.clip((lw / 2 - np.abs(D)) * K + 0.5, 0, 1) * 0.16
shade = np.zeros((S, S, 4), np.float32)
shade[..., 0:3] = (70, 74, 84); shade[..., 3] = a * 255
lay = Image.fromarray(shade.astype(np.uint8), "RGBA")
lay.putalpha(Image.fromarray((a * 255).astype(np.uint8)))
sheen = Image.new("RGBA", (S, S), (0, 0, 0, 0))
sheen.paste(lay, (0, 0))
ln = np.zeros((S, S, 4), np.uint8); ln[..., 0:3] = (90, 94, 104); ln[..., 3] = (line * 255).astype(np.uint8)
clip = Image.new("RGBA", (S, S), (0, 0, 0, 0))
clip = Image.alpha_composite(clip, sheen)
clip = Image.alpha_composite(clip, Image.fromarray(ln, "RGBA"))
cm = tile
tmp = Image.new("RGBA", (S, S), (0, 0, 0, 0)); tmp.paste(clip, (0, 0), cm)
img = Image.alpha_composite(img, tmp)

# the edge
edge = Image.new("RGBA", (S, S), (0, 0, 0, 0))
outer = tile
inner = rrect_mask(102, 102, 820, 820, 183)
ring = Image.fromarray(np.clip(np.asarray(outer, np.int16) - np.asarray(inner, np.int16), 0, 255).astype(np.uint8), "L")
edge_col = Image.new("RGBA", (S, S), (217, 217, 217, 255)); edge.paste(edge_col, (0, 0), ring)
img = Image.alpha_composite(img, edge)

# the equaliser bars: 5 bars of 8 segments, big and with air around them (Dan chose this design, 18/12: variant 3 of five)
lit = [3, 6, 8, 5, 7]
GREEN, ORANGE, RED = (52, 199, 89), (242, 166, 90), (255, 69, 58)    # green and red: Apple's system LED colours; the orange is the one in Plugin Scanner's icon (Dan, 18/12)
UNLIT = (205, 209, 216, 255)                           # a light grey that is still seen on the white tile
BAR_W, GAP_X, SEG_H, GAP_Y, START_X, BASE_Y = 92, 34, 52, 12, 214, 262     # 5 bars and 8 segments, centred on the tile
d = ImageDraw.Draw(img, "RGBA")
for b in range(5):
    for j in range(8):
        if j < lit[b]:
            col = GREEN if j < 5 else (ORANGE if j < 7 else RED); col = col + (255,)
        else:
            col = UNLIT
        x = START_X + b * (BAR_W + GAP_X); y = BASE_Y + j * (SEG_H + GAP_Y)
        d.rounded_rectangle([sc(x), sc(flip(y + SEG_H)), sc(x + BAR_W) - 1, sc(flip(y)) - 1], radius=sc(16), fill=col)

img = img.resize((N, N), Image.LANCZOS)
img.save(sys.argv[1])

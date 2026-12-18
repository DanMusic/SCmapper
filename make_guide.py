"""The guide for the app: docs/SCmapper Guide.html with its pictures (docs/images) put inside the file, so it is one
file that works anywhere (as in C1 MIDI and Plugin Scanner). rebuild.sh uses it to make the guide that goes in the app.
A picture that is not in docs/images yet is left out with a warning, so the app can be built before all screenshots exist.
Usage: python3 make_guide.py <output.html>"""
import base64
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "docs", "SCmapper Guide.html")
IMG = os.path.join(HERE, "docs", "images")
MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp",
        ".svg": "image/svg+xml"}


def inline(html):
    missing = []

    def one(m):                                              # one <figure class="shot"> ... </figure>
        fig = m.group(0)
        name = re.search(r'src="images/([^"]+)"', fig).group(1)
        path = os.path.join(IMG, name)
        if not os.path.isfile(path):
            missing.append(name)
            return ""
        mime = MIME.get(os.path.splitext(name)[1].lower(), "application/octet-stream")
        with open(path, "rb") as f:
            data = base64.b64encode(f.read()).decode("ascii")
        return fig.replace('src="images/%s"' % name, 'src="data:%s;base64,%s"' % (mime, data))

    out = re.sub(r'<figure class="shot">.*?</figure>\n?', one, html, flags=re.S)
    return out, missing


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(SRC, encoding="utf-8") as f:
        out, missing = inline(f.read())
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        f.write(out)
    print("Guide with %d pictures -> %s (%d KB)" % (out.count('src="data:'), sys.argv[1], len(out) // 1024))
    if missing:
        print("WARNING: %d picture(s) missing in docs/images, left out of the guide: %s" % (len(missing), ", ".join(missing)))

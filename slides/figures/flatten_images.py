"""Join each picture in an SVG from pdf2svg with its transparency.

pdf2svg writes a transparent PNG as two images, the colours and a mask built with SVG filters. Browsers show
this correctly, but the PDF export of the slides draws the transparent part black. This script replaces the
pair by one PNG with an alpha channel. Files without such a picture are not changed.

    python3 flatten_images.py ../public/figures/lecture7/images.svg [...]        (needs Pillow)
"""

import base64
import io
import re
import sys

from PIL import Image

IMAGE = re.compile(r'<image id="([^"]+)"[^>]*?href="data:image/\w+;base64,([^"]+)"[^>]*/>\s*')
MASK = re.compile(r'<mask id="([^"]+)">.*?</mask>\s*', re.S)
USE = re.compile(r'<g mask="url\(#([^)]+)\)">\s*(<use [^>]*href="#([^"]+)"[^>]*/>)\s*</g>')


def picture(data):
    return Image.open(io.BytesIO(base64.b64decode(data)))


def flatten(svg):
    images = {m[1]: m[2] for m in IMAGE.finditer(svg)}
    masks = {m[1]: re.search(r'href="#([^"]+)"', m[0])[1] for m in MASK.finditer(svg)}
    done = set()
    for mask, use, source in USE.findall(svg):
        if masks.get(mask) not in images or source not in images:
            continue
        im = picture(images[source]).convert("RGB")
        im.putalpha(picture(images[masks[mask]]).convert("L"))
        out = io.BytesIO()
        im.save(out, "PNG", optimize=True)
        svg = svg.replace(images[source], base64.b64encode(out.getvalue()).decode())
        done |= {mask, masks[mask]}
    svg = USE.sub(lambda m: m[2] if m[1] in done else m[0], svg)
    svg = MASK.sub(lambda m: "" if m[1] in done else m[0], svg)
    return IMAGE.sub(lambda m: "" if m[1] in done else m[0], svg)


for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as fh:
        old = fh.read()
    if "<mask" in old:
        new = flatten(old)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(new)
        print(f"{path}: {len(old) // 1024} -> {len(new) // 1024} kB")

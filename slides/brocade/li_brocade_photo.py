#!/usr/bin/env python3
"""Li brocade pages for Lecture 9, drawn from photographs of real Li (Hainan) brocade.

What the photographs show, and how it is drawn here:
  * a near-black ground in plain weave, with a visible grain of warp and weft threads;
  * motifs in supplementary weft: each motif is a grid of short horizontal floats
    ("stitches"), so every edge is stepped, never smooth;
  * dark plum bands that fade in and out across the black ground;
  * narrow vertical warp stripes in salmon red with small green ticks;
  * borders of sky-blue edge lines, a brown band, and rows of orange and green dots;
  * a rust panel with light-blue figures (two adults with raised arms and a child,
    birds above them), sawtooth "tree" edges, and a navy band with a pink diamond lattice;
  * motifs: a stepped ancestor figure with two peaks, a hexagonal eye and sawtooth flanks
    (magenta and lilac), a frog figure with lozenge eyes (magenta), a spreading tree with
    a diamond pendant (cyan), fern branches (green);
  * a fringe of loose threads at the lower edge.

Run: python3 li_brocade_photo.py  -> writes brocade-pattern.png, brocade-title.png,
brocade-break.png into ../public/assets/
"""
import os
import random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 2400, 1350
CW, CH = 8, 6                      # one float: 8 px wide, 6 px high
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public', 'assets')

C = {
    'ground': (22, 20, 29), 'plum': (58, 26, 62), 'magenta': (226, 52, 142), 'pinkdk': (178, 34, 108),
    'lilac': (140, 96, 212), 'cyan': (36, 164, 222), 'teal': (111, 146, 144), 'eye': (40, 96, 108),
    'salmon': (222, 106, 76), 'green': (64, 176, 132), 'orange': (238, 124, 62), 'brown': (104, 60, 44),
    'sky': (82, 160, 226), 'rust': (156, 78, 58), 'lblue': (112, 182, 224), 'navy': (40, 50, 112),
    'pink': (232, 172, 162), 'cream': (238, 228, 206), 'red': (176, 48, 64), 'mint': (120, 200, 170),
}


def weave_ground(rng, base=C['ground']):
    """Plain weave: rows and columns of thread with their own brightness, plus fine noise."""
    rows = np.repeat(rng.normal(1.0, 0.07, H // 3 + 1), 3)[:H]
    cols = np.repeat(rng.normal(1.0, 0.05, W // 3 + 1), 3)[:W]
    grain = rows[:, None] * cols[None, :] * rng.normal(1.0, 0.035, (H, W))
    img = np.empty((H, W, 3))
    for k in range(3):
        img[:, :, k] = base[k] * grain
    return img


def band(img, y0, y1, colour, rng, fade=0):
    """Paint a horizontal band of a different ground colour, keeping the weave grain."""
    y0, y1 = int(y0), int(y1)
    for y in range(y0, y1):
        a = 1.0
        if fade:
            a = min(1.0, (y - y0) / fade, (y1 - 1 - y) / fade)
            a = max(0.0, a)
        grain = img[y, :, :] / np.array(C['ground'])[None, :].clip(1)
        g = grain.mean(axis=1, keepdims=True)
        img[y, :, :] = img[y, :, :] * (1 - a) + np.array(colour)[None, :] * g * a


class Loom:
    """Draws stitches (floats) on the cell grid."""

    def __init__(self, img, rng):
        self.im = Image.fromarray(np.clip(img, 0, 255).astype('uint8'))
        self.d = ImageDraw.Draw(self.im)
        self.rng = rng

    def stitch(self, px, py, colour, w=CW, h=CH):
        j = self.rng.uniform(0.9, 1.08)
        c = tuple(int(min(255, v * j)) for v in colour)
        hi = tuple(int(min(255, v * 1.22 + 10)) for v in c)
        lo = tuple(int(v * 0.68) for v in c)
        x0, y0, x1, y1 = px + 0.25, py + 0.45, px + w - 0.35, py + h - 0.5
        self.d.rounded_rectangle([x0, y0, x1, y1], radius=1.6, fill=c)
        self.d.line([(x0 + 1.5, y0 + 0.6), (x1 - 1.5, y0 + 0.6)], fill=hi, width=1)
        self.d.line([(x0 + 1.5, y1 - 0.3), (x1 - 1.5, y1 - 0.3)], fill=lo, width=1)

    def cells(self, ox, oy, pts):
        for (x, y, col) in pts:
            self.stitch(ox + x * CW, oy + y * CH, C[col] if isinstance(col, str) else col)

    def row(self, y, colour, step=1, x0=0, x1=W, offset=0, h=CH):
        n = (x1 - x0) // CW
        for i in range(n):
            if (i + offset) % step == 0:
                self.stitch(x0 + i * CW, y, C[colour] if isinstance(colour, str) else colour, h=h)

    def dots(self, y, colours, gap=3, x0=0, x1=W):
        n = (x1 - x0) // CW
        k = 0
        for i in range(0, n, gap):
            self.stitch(x0 + i * CW, y, C[colours[k % len(colours)]])
            k += 1


# ---------------------------------------------------------------- motifs (cell grids)

def fill(pts, xs, y, col):
    for x in xs:
        pts.append((x, y, col))


def ancestor():
    """Stepped figure with two peaks, a hexagonal eye, a grey-green band, a speckled body,
    lilac sawtooth flanks and a dark red tail (first photograph)."""
    p = []
    cx = 16
    for r in range(9):                                   # two peaks
        for x in range(cx - 7 - r, cx - 7 + r + 1):
            p.append((x, r, 'magenta'))
        for x in range(cx + 7 - r, cx + 7 + r + 1):
            p.append((x, r, 'magenta'))
    for r in range(9, 13):                               # head
        fill(p, range(cx - 15 + (r - 9), cx + 16 - (r - 9)), r, 'magenta')
    for r, half in zip(range(5, 11), [1, 2, 3, 3, 2, 1]):  # hexagonal eye
        for x in range(cx - half, cx + half + 1):
            p.append((x, r, 'eye' if abs(x - cx) < half or half == 1 else 'teal'))
    for r, half in zip(range(13, 20), [9, 11, 12, 12, 12, 11, 9]):   # band (mouth)
        for x in range(cx - half, cx + half + 1):
            edge = abs(x - cx) >= half - 1 or r in (13, 19)
            p.append((x, r, 'magenta' if edge else 'teal'))
    for r in range(20, 48):                              # speckled body
        for x in range(cx - 6, cx + 7):
            if (x + r) % 4 == 0 and r % 2 == 0:
                continue
            p.append((x, r, 'magenta' if (x + r) % 3 else 'pinkdk'))
    for k in range(5):                                   # sawtooth flanks
        top = 16 + k * 6
        for j in range(6):
            for s in range(j + 1):
                p.append((cx - 7 - s, top + j, 'lilac'))
                p.append((cx + 7 + s, top + j, 'lilac'))
    for r, half in zip(range(48, 56), [6, 5, 4, 3, 3, 4, 6, 8]):  # tail, flaring at the base
        for x in range(cx - half, cx + half + 1):
            p.append((x, r, 'red' if r > 51 else 'magenta'))
    return p, 33, 56


def frog():
    """Frog figure: diagonal limbs, lozenge eyes and a cross body (second photograph)."""
    p = []
    S = 40
    c = S // 2

    def put(x, y, col='magenta'):
        if 0 <= x < S and 0 <= y < S:
            p.append((x, y, col))
    for t in range(-14, 15):                             # two thick diagonals: the X
        for w in (0, 1, 2):
            put(c + t, c + t + w)
            put(c + t, c - t + w)
    for (ex, ey) in [(c - 9, c - 4), (c + 9, c + 4)]:    # lozenge eyes
        for dy in range(-4, 5):
            hw = 5 - abs(dy)
            for t in (0, 1):
                put(ex - hw + t, ey + dy)
                put(ex + hw - t, ey + dy)
        put(ex, ey, 'cream')
    for (fx, fy, sx, sy) in [(c - 15, c - 15, -1, -1), (c + 15, c - 15, 1, -1),
                             (c - 15, c + 15, -1, 1), (c + 15, c + 15, 1, 1)]:   # feet
        for k in range(5):
            for t in (0, 1):
                put(fx + sx * k, fy + sy * t, 'magenta')
                put(fx + sx * t, fy + sy * k, 'magenta')
    for k in range(5):                                   # head antennae
        for t in (0, 1):
            put(c - 3 - k - t, c - 12 - k)
            put(c + 3 + k + t, c - 12 - k)
    for x in range(c - 12, c + 13):                      # base line
        put(x, S - 1); put(x, S - 2)
    return p, S, S


def family():
    """Two adults with raised arms, a child between them and two birds above, in light
    blue on a rust panel (third photograph)."""
    p = []
    Wd, Hd = 46, 46
    for y in range(Hd):
        for x in range(Wd):
            p.append((x, y, 'rust'))
    fig = []

    def put(x, y, col='lblue'):
        fig.append((x, y, col))

    def adult(cx):
        for y in range(16, 19):                          # head (diamond)
            for x in range(cx - (1 if y != 17 else 2), cx + (2 if y != 17 else 3)):
                put(x, y)
        for y in range(19, 33):                          # body, two floats wide
            put(cx, y); put(cx + 1, y)
        for y in range(20, 28):                          # raised U arms
            put(cx - 6, y); put(cx - 5, y); put(cx + 6, y); put(cx + 7, y)
        for x in range(cx - 6, cx + 8):
            put(x, 27); put(x, 28)
        put(cx - 7, 20); put(cx + 8, 20)
        for k in range(6):                               # legs
            for t in (0, 1):
                put(cx - 1 - k // 2 + t - 1, 33 + k); put(cx + 2 + k // 2 - t + 1, 33 + k)
        put(cx - 4, 39); put(cx - 5, 39); put(cx + 5, 39); put(cx + 6, 39)
    adult(11)
    adult(33)
    cx = 22                                              # the child
    for y in range(28, 30):
        put(cx, y); put(cx + 1, y)
    for y in range(30, 36):
        put(cx, y); put(cx + 1, y)
    for x in range(cx - 2, cx + 4):
        put(x, 31)
    put(cx - 1, 36); put(cx + 2, 36); put(cx - 2, 37); put(cx + 3, 37)
    for (bx, d) in [(14, -1), (31, 1)]:                  # birds with long tails
        for k in range(7):
            put(bx + d * k, 8 + k // 2)
        put(bx, 7); put(bx - d, 6); put(bx - d, 7)
        for k in range(5):
            put(bx + d * (3 + k), 12 - k)
    for y in range(9, 16):                               # central post and roof
        put(22, y); put(23, y)
    for x in range(17, 29):
        put(x, 13)
    for x in range(4, 42):                               # ground line
        put(x, 41)
    for (x, y, col) in fig:
        p.append((x, y, col))
    for y in range(0, Hd, 1):                            # sawtooth trees at the edges
        k = y % 7
        for s in range(k // 2 + 1):
            p.append((s, y, 'navy'))
            p.append((Wd - 1 - s, y, 'navy'))
    return p, Wd, Hd


def tree():
    """Spreading tree with a hanging diamond (first photograph, upper panel)."""
    p = []
    S = 44
    c = S // 2
    for y in range(0, 8):                                # trunk
        for w in range(-1, 2):
            p.append((c + w, y, 'cyan'))
    for k in range(18):                                  # outer arms going down and out
        for w in range(3):
            p.append((c - 2 - k - w, 6 + k, 'cyan'))
            p.append((c + 2 + k + w, 6 + k, 'cyan'))
    for k in range(12):                                  # inner arms
        for w in range(3):
            p.append((c - 2 - k // 2 - w, 10 + k, 'cyan'))
            p.append((c + 2 + k // 2 + w, 10 + k, 'cyan'))
    for y in range(8, 22):                               # thread to the pendant
        p.append((c, y, 'cyan'))
    for dy in range(-4, 5):                              # diamond pendant
        hw = 4 - abs(dy)
        p.append((c - hw, 26 + dy, 'cyan'))
        p.append((c + hw, 26 + dy, 'cyan'))
    p.append((c, 26, 'cream'))
    return p, S, 32


def fern():
    """Fern branch: a stem with nested chevrons (second photograph)."""
    p = []
    S = 30
    c = S // 2
    for y in range(2, 44):
        p.append((c, y, 'green')); p.append((c + 1, y, 'green'))
    for k in range(7):
        top = 4 + k * 5
        for j in range(1, 9):
            for t in (0, 1):
                p.append((c - j, top + j + t, 'green'))
                p.append((c + 1 + j, top + j + t, 'green'))
    for j in range(3):                                   # three-pronged base
        p.append((c - 3 - j, 44 + j, 'green'))
        p.append((c + 3 + j, 44 + j, 'green'))
    return p, S, 47


# ---------------------------------------------------------------- page layout

PANE0, PANE1 = int(0.27 * H), int(0.645 * H)


def mini(kind, col):
    """Small motifs for the frieze in the border bands."""
    p = []
    if kind == 'diamond':                                # a lozenge with a centre
        for dy in range(-6, 7):
            hw = 6 - abs(dy)
            for t in (0, 1):
                if hw - t >= 0:
                    p.append((7 - hw + t, 6 + dy, col)); p.append((7 + hw - t, 6 + dy, col))
        p.append((7, 6, 'cream'))
    elif kind == 'figure':                               # a small person with raised arms
        for y in range(0, 3):
            p.append((6, y, col)); p.append((7, y, col))
        for y in range(3, 9):
            p.append((6, y, col)); p.append((7, y, col))
        for y in range(2, 6):
            p.append((2, y, col)); p.append((11, y, col))
        for x in range(2, 12):
            p.append((x, 5, col))
        for k in range(4):
            p.append((5 - k, 9 + k, col)); p.append((8 + k, 9 + k, col))
    else:                                                # a little fern
        for y in range(0, 13):
            p.append((7, y, col))
        for k in range(3):
            for j in range(1, 5):
                p.append((7 - j, 1 + k * 4 + j, col)); p.append((7 + j, 1 + k * 4 + j, col))
    return p


def frieze(loom, y):
    kinds = [('diamond', 'magenta'), ('figure', 'orange'), ('fern', 'green'), ('diamond', 'cyan'),
             ('figure', 'lilac'), ('fern', 'salmon')]
    x, k = 10, 0
    while x < W - 15 * CW:
        kind, col = kinds[k % len(kinds)]
        loom.cells(x, y, mini(kind, col))
        x += 22 * CW
        k += 1


def borders(loom, rng, top=True):
    """Upper or lower border, following the photographs: sky-blue edges, a brown band with
    orange and green dots, a frieze of small motifs on black, a navy band with a pink diamond
    lattice, and lilac sawtooth teeth at the edge of the central pane."""
    if top:
        y = 16
        loom.row(y, 'sky'); y += CH + 3
        loom.row(y, 'sky'); y += CH + 10
        loom.dots(y, ['orange', 'green'], gap=2); y += CH + 6
        loom.dots(y, ['green', 'orange'], gap=2, x0=CW); y += CH + 14
        frieze(loom, y); y += 13 * CH + 14
        lattice(loom, y, 7, ground='navy'); y += 7 * CH + 10
        loom.dots(y, ['orange', 'green', 'sky'], gap=3); y += CH + 6
        loom.row(y, 'sky'); y += CH + 12
        hstripe(loom, y); y += 2 * CH + 12
        loom.dots(y, ['magenta', 'lilac'], gap=4)
        sawtooth(loom, PANE0 - 5 * CH - 2, 'lilac', up=False)
    else:
        y = PANE1 + 4
        sawtooth(loom, y, 'lilac', up=True); y += 5 * CH + 10
        loom.row(y, 'sky'); y += CH + 6
        loom.dots(y, ['orange', 'green', 'sky'], gap=3); y += CH + 10
        lattice(loom, y, 7, ground='navy'); y += 7 * CH + 14
        frieze(loom, y); y += 13 * CH + 14
        loom.dots(y, ['orange', 'green'], gap=2); y += CH + 6
        loom.dots(y, ['green', 'orange'], gap=2, x0=CW); y += CH + 10
        loom.row(y, 'sky'); y += CH + 3
        loom.row(y, 'sky')
        return y


def lattice(loom, y, rows, ground=None):
    n = W // CW
    for r in range(rows):
        for i in range(n):
            m = i % (rows * 2 - 2)
            d = min(m, rows * 2 - 2 - m)
            if d == r or d == rows - 1 - r:
                loom.stitch(i * CW, y + r * CH, C['pink'])
            elif ground and (i + r) % 2 == 0:
                loom.stitch(i * CW, y + r * CH, C[ground])


def sawtooth(loom, y, col, up=True):
    n = W // CW
    for r in range(5):
        for i in range(n):
            k = i % 10
            hw = r if up else 4 - r
            if abs(k - 5) <= hw:
                loom.stitch(i * CW, y + r * CH, C[col])


def hstripe(loom, y):
    """A horizontal salmon stripe with green ticks, as in the warp stripes."""
    n = W // CW
    for i in range(n):
        loom.stitch(i * CW, y, C['green'] if i % 6 == 0 else C['salmon'])
        loom.stitch(i * CW, y + CH, C['salmon'] if i % 6 else C['orange'])


def warp_stripe(loom, x, y0, y1):
    """Narrow vertical stripe in salmon with a green tick every few rows."""
    for y in range(y0, y1, CH):
        k = (y // CH) % 5
        loom.stitch(x, y, C['green'] if k == 0 else C['salmon'], w=CW)
        loom.stitch(x + CW, y, C['salmon'] if k else C['orange'], w=CW)


def fringe(img_arr, rng, y0):
    im = Image.fromarray(np.clip(img_arr, 0, 255).astype('uint8'))
    d = ImageDraw.Draw(im)
    d.rectangle([0, y0, W, H], fill=(11, 10, 15))
    cols = [(30, 28, 40)] * 6 + [C[k] for k in ['magenta', 'cyan', 'salmon', 'green', 'lilac']]
    x = 0
    while x < W:
        col = cols[rng.integers(len(cols))]
        L = rng.integers(int(0.3 * (H - y0)), int(0.75 * (H - y0)))
        dx = rng.normal(0, 3)
        d.line([(x, y0), (x + dx, y0 + L)], fill=col, width=3)
        d.line([(x + 1, y0), (x + 1 + dx, y0 + L)], fill=tuple(min(255, int(v * 1.2)) for v in col), width=1)
        x += int(rng.integers(5, 9))
    return np.asarray(im).astype(float)


def page(kind, seed):
    rng = np.random.default_rng(seed)
    random.seed(seed)
    img = weave_ground(rng)
    band(img, 30, 78, C['brown'], rng)                                  # brown band behind the dots
    band(img, int(0.86 * H) - 62, int(0.86 * H) - 14, C['brown'], rng)
    for (a, b) in [(0.30, 0.36), (0.44, 0.50), (0.57, 0.62)]:         # plum bands in the pane
        band(img, a * H, b * H, C['plum'], rng, fade=18)
    img = fringe(img, rng, int(0.86 * H) + 2)
    loom = Loom(img, rng)
    loom.rng = rng
    borders(loom, rng, top=True)
    borders(loom, rng, top=False)
    if kind == 'pattern':
        motifs = [ancestor(), frog(), family(), tree(), fern()]
        slot = W / len(motifs)
        for i, (pts, mw, mh) in enumerate(motifs):
            ox = int(slot * i + slot / 2 - mw * CW / 2)
            oy = int((PANE0 + PANE1) / 2 - mh * CH / 2)
            loom.cells(ox, oy, pts)
            if i:
                warp_stripe(loom, int(slot * i - CW), PANE0 + 2 * CH, PANE1 - 2 * CH)
    else:
        # title and break: an open pane for the text, framed by warp stripes and two motifs
        for x in (int(0.025 * W), W - int(0.025 * W) - 2 * CW):
            warp_stripe(loom, x, PANE0 + 2 * CH, PANE1 - 2 * CH)
        if kind == 'break':
            pts, mw, mh = fern()
            loom.cells(int(0.885 * W), int((PANE0 + PANE1) / 2 - mh * CH / 2), pts)
    im = loom.im.filter(ImageFilter.GaussianBlur(0.35))
    return im


if __name__ == '__main__':
    for name, kind, seed in [('brocade-pattern', 'pattern', 9), ('brocade-title', 'title', 19),
                             ('brocade-break', 'break', 29)]:
        im = page(kind, seed)
        im = im.resize((1920, 1080), Image.LANCZOS)
        im.save(os.path.join(OUT, name + '.png'), optimize=True)
        print('wrote', name)

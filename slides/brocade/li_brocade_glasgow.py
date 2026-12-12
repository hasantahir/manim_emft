#!/usr/bin/env python3
"""Li brocade pages for Lecture 9: the layout and Glasgow colours of the Lecture 7 and 8 artwork,
woven with the technique seen in photographs of real Li brocade.

Kept from the earlier artwork (an incremental change):
  * the same layout: a navy border above and below, a dark central pane, a fringe;
  * the same palette: Glasgow navy, cream, gold, red, teal and sky blue;
  * the same border elements: dashed lines, a red square wave, a teal stepped line with dots,
    a row of small diamonds, gold and cream teeth, a strip of memory cells with arrows;
  * the same story motifs: an archer whose arrow reaches a target (a pointer), beads on a
    thread (a string), figures together (here a family under one roof: a structure), fish
    nose to tail (a linked list), and a frog drawn as a chip.

New, from the photographs:
  * every shape is built from short floats of thread, so every edge is stepped;
  * the ground shows the grain of a plain weave, with faint lighter bands in the pane;
  * thin warp stripes in red with gold ticks frame the pane.

Run: python3 li_brocade_glasgow.py  -> writes brocade-pattern.png, brocade-title.png and
brocade-break.png into ../public/assets/
"""
import os
import numpy as np
from PIL import Image, ImageFilter
import li_brocade_photo as L

W, H, CW, CH = L.W, L.H, L.CW, L.CH
PANE0, PANE1 = L.PANE0, L.PANE1

L.C.update({
    'ground': (8, 24, 44),      # dark navy of the central pane
    'navy': (9, 56, 103),        # Glasgow navy, the border ground
    'deep': (7, 44, 82),
    'band': (13, 38, 68),
    'cream': (239, 230, 207), 'gold': (224, 168, 46), 'red': (201, 71, 46),
    'teal': (79, 163, 165), 'sky': (143, 184, 222), 'panel': (20, 66, 110),
})
# the fringe uses these names: give them Glasgow colours
L.C.update({'magenta': L.C['red'], 'cyan': L.C['sky'], 'salmon': L.C['gold'],
            'green': L.C['teal'], 'lilac': L.C['cream']})
C = L.C


def dashed(loom, y, col, on=3, off=2, offset=0):
    n = W // CW
    for i in range(n):
        if (i + offset) % (on + off) < on:
            loom.stitch(i * CW, y, C[col])


def square_wave(loom, y, col, period=12, amp=4):
    n = W // CW
    for i in range(n):
        k = i % period
        top = k < period // 2
        loom.stitch(i * CW, y + (0 if top else amp * CH), C[col])
        if k in (0, period // 2):
            for r in range(1, amp):
                loom.stitch(i * CW, y + r * CH, C[col])


def stepped_dots(loom, y, col, dot, period=40, amp=3):
    n = W // CW
    for i in range(n):
        k = i % period
        lvl = 0 if k < period // 2 else amp
        loom.stitch(i * CW, y + lvl * CH, C[col])
        if k in (0, period // 2):
            for r in range(1, amp):
                loom.stitch(i * CW, y + r * CH, C[col])
        if k % 5 == 2:
            loom.stitch(i * CW, y + lvl * CH, C[dot])


def diamond_row(loom, y, cols, gap=9):
    n = W // CW
    k = 0
    for i in range(2, n - 2, gap):
        col = C[cols[k % len(cols)]]
        for dy, hw in ((0, 0), (1, 1), (2, 2), (3, 1), (4, 0)):
            for dx in range(-hw, hw + 1):
                loom.stitch((i + dx) * CW, y + dy * CH, col)
        loom.stitch((i + gap // 2) * CW, y + 2 * CH, C['cream'])
        k += 1


def teeth(loom, y, up):
    n = W // CW
    for r in range(4):
        hw = r if up else 3 - r
        for i in range(n):
            k = i % 9
            if abs(k - 4) <= hw:
                loom.stitch(i * CW, y + r * CH, C['gold'] if (i // 9) % 2 else C['cream'])


def memory_strip(loom, y):
    """A row of memory cells with a few marked, as in the earlier artwork."""
    n = W // CW
    cell = 7
    for i in range(0, n - cell, cell):
        c = (i // cell)
        col = C['sky'] if c % 12 in (5, 11) else C['red']
        for dx in range(cell):
            loom.stitch((i + dx) * CW, y, col)
            loom.stitch((i + dx) * CW, y + 6 * CH, col)
        for dy in range(7):
            loom.stitch(i * CW, y + dy * CH, col)
        for d in range((c * 7) % 4):
            loom.stitch((i + 2 + 2 * d) * CW, y + 3 * CH, C['teal'])
        if c % 12 in (0, 7):
            for dy in range(3):
                loom.stitch((i + 4) * CW, y - (5 - dy) * CH, C['cream'])
            for dx in (-1, 0, 1):
                loom.stitch((i + 4 + dx) * CW, y - 2 * CH, C['cream'])


def borders(loom):
    y = 20
    dashed(loom, y, 'cream'); y += CH + 10
    dashed(loom, y, 'sky', 2, 3, 1); y += CH + 10
    dashed(loom, y, 'teal', 4, 2); y += CH + 26
    square_wave(loom, y, 'red', period=14, amp=6); y += 7 * CH + 22
    stepped_dots(loom, y, 'teal', 'sky', amp=4); y += 5 * CH + 24
    diamond_row(loom, y, ['red', 'teal', 'gold', 'sky', 'cream']); y += 5 * CH + 26
    dashed(loom, y, 'red', 3, 3); y += CH + 10
    dashed(loom, y, 'teal', 3, 3, 3)
    teeth(loom, PANE0 - 4 * CH - 2, up=False)
    y = PANE1 + 2
    teeth(loom, y, up=True); y += 4 * CH + 16
    dashed(loom, y, 'red', 3, 3); y += CH + 8
    dashed(loom, y, 'gold', 2, 4, 2); y += CH + 14
    diamond_row(loom, y, ['gold', 'red', 'sky', 'teal', 'cream']); y += 5 * CH + 34
    memory_strip(loom, y); y += 7 * CH + 16
    dashed(loom, y, 'red', 1, 5); y += CH + 10
    dashed(loom, y, 'sky', 3, 2); y += CH + 8
    dashed(loom, y, 'teal', 4, 2, 2)


# ---------------------------------------------------------------- story motifs, in floats

def archer():
    """An archer whose arrow reaches a target: a pointer."""
    p = []
    g, r, cr = 'gold', 'red', 'cream'
    for (x, y) in [(6, 2), (5, 3), (7, 3), (4, 4), (8, 4), (5, 5), (7, 5), (6, 6)]:   # head ring
        p.append((x, y, g))
    for y in range(7, 24):                                                           # body
        p += [(6, y, g), (7, y, g)]
    for k in range(10):                                                              # legs
        p += [(6 - k // 2, 24 + k, g), (7 + k // 2, 24 + k, g)]
    p += [(1, 33, g), (0, 33, g), (12, 33, g), (13, 33, g)]
    for x in range(8, 14):                                                           # drawing arm
        p.append((x, 13, g))
    for yy in range(4, 28):                                                          # bow
        d = abs(yy - 16)
        x = 18 - (d * d) // 40
        p += [(x, yy, r), (x + 1, yy, r)]
        if yy in (4, 27):
            p.append((x - 1, yy, r))
    for yy in range(5, 27):                                                          # string
        p.append((14, yy, cr))
    for x in range(8, 40):                                                           # arrow
        p += [(x, 15, r), (x, 16, r)]
    for k in range(3):
        p += [(39 - k, 13 + k, r), (39 - k, 18 - k, r)]
    cx, cy = 46, 16                                                                  # target
    for dy in range(-5, 6):
        hw = 5 - abs(dy)
        for dx in range(-hw, hw + 1):
            p.append((cx + dx, cy + dy, r if abs(dx) + abs(dy) > 1 else cr))
    for (dx, dy) in [(0, -8), (0, 8), (8, 0), (-6, -6), (6, -6), (6, 6)]:            # rays
        p.append((cx + dx, cy + dy, g))
        p.append((cx + dx + (1 if dx > 0 else -1 if dx < 0 else 0), cy + dy + (1 if dy > 0 else -1 if dy < 0 else 0), g))
    return p, 54, 34


def beads():
    """Beads on a thread, ending in a tassel: a string and its terminator."""
    p = []
    for k in range(38):                                                              # thread
        p += [(4 + k * 3 // 4, 2 + k, 'teal')]
    cols = ['sky', 'teal', 'cream', 'sky', 'teal', 'gold']
    for j, k in enumerate(range(2, 36, 6)):
        cx, cy = 4 + k * 3 // 4, 2 + k
        col = cols[j % len(cols)]
        for dy in range(-2, 3):
            hw = 2 - abs(dy)
            for dx in range(-hw - 1, hw + 2):
                p.append((cx + dx, cy + dy, col))
    ex, ey = 4 + 37 * 3 // 4, 40                                                     # tassel
    for t in (-2, 0, 2):
        for y in range(ey, ey + 7):
            p.append((ex + t, y, 'cream'))
    return p, 36, 48


def family():
    """Two adults and a child under one roof, with birds above: a structure."""
    pts, w, h = L.family()
    remap = {'rust': 'panel', 'lblue': 'cream', 'navy': 'teal'}
    return [(x, y, remap.get(c, c)) for (x, y, c) in pts], w, h


def fish_chain():
    """Three fish, each pointing at the next: a linked list."""
    p = []
    for j, (cx, cy) in enumerate([(9, 7), (22, 22), (35, 37)]):
        for dy in range(-5, 6):                                                      # body outline
            hw = 5 - abs(dy)
            for t in (0, 1):
                if hw - t >= 0:
                    p += [(cx - hw + t, cy + dy, 'red'), (cx + hw - t, cy + dy, 'red')]
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                if abs(dx) + abs(dy) <= 1:
                    p.append((cx + dx, cy + dy, 'teal'))
        for k in range(4):                                                           # tail
            p += [(cx - 6 - k, cy - k, 'red'), (cx - 6 - k, cy + k, 'red')]
        if j < 2:                                                                    # link to the next fish
            for k in range(8):
                p.append((cx + 6 + k, cy, 'teal'))
            for k in range(1, 10):
                p.append((cx + 13, cy + k, 'teal'))
    for k in range(4):                                                               # NULL at the end
        p.append((44, 37 + k, 'cream'))
    for x in range(42, 47):
        p.append((x, 41, 'cream'))
    return p, 48, 44


def chip():
    """A frog drawn as a chip."""
    p = []
    x0, y0, s = 10, 10, 20
    for i in range(s):                                                               # body outline
        for t in (0, 1):
            p += [(x0 + i, y0 + t, 'sky'), (x0 + i, y0 + s - 1 - t, 'sky'),
                  (x0 + t, y0 + i, 'sky'), (x0 + s - 1 - t, y0 + i, 'sky')]
    for k in range(4):                                                               # pins
        for j in range(3):
            yy = y0 + 4 + k * 4
            p += [(x0 - 1 - j, yy, 'sky'), (x0 + s + j, yy, 'sky')]
    cx, cy = x0 + s // 2, y0 + s // 2                                                # cream diamond
    for dy in range(-4, 5):
        hw = 4 - abs(dy)
        for t in (0, 1):
            if hw - t >= 0:
                p += [(cx - hw + t, cy + dy, 'cream'), (cx + hw - t, cy + dy, 'cream')]
    p.append((cx, cy, 'gold'))
    for k in range(7):                                                               # legs
        p += [(x0 + 2 - k // 2, y0 - 1 - k, 'sky'), (x0 + s - 3 + k // 2, y0 - 1 - k, 'sky'),
              (x0 + 2 - k // 2, y0 + s + k, 'sky'), (x0 + s - 3 + k // 2, y0 + s + k, 'sky')]
    for (fx, fy) in [(x0 - 2, y0 - 8), (x0 + s + 1, y0 - 8), (x0 - 2, y0 + s + 7), (x0 + s + 1, y0 + s + 7)]:
        for d in (-1, 0, 1):
            p.append((fx + d, fy, 'sky'))
    for (ex, ey) in [(cx - 3, y0 - 3), (cx + 3, y0 - 3)]:                            # eyes
        p += [(ex, ey, 'cream'), (ex, ey - 1, 'cream')]
    return p, 42, 40


def separator(loom, x):
    """Dotted sky line with a double chevron, as in the earlier artwork."""
    mid = (PANE0 + PANE1) // 2
    for y in range(PANE0 + 3 * CH, PANE1 - 3 * CH, 2 * CH):
        if abs(y - mid) > 7 * CH:
            loom.stitch(x, y, C['sky'])
    for k in range(4):
        for off in (0, 3):
            loom.stitch(x - 2 * CW + (k if k < 2 else 3 - k) * CW + off * CW, mid - 2 * CH + k * CH, C['sky'])


def page(kind, seed):
    rng = np.random.default_rng(seed)
    img = L.weave_ground(rng, base=C['ground'])
    L.band(img, 0, PANE0 - 2, C['navy'], rng)
    L.band(img, PANE1 + 2, int(0.86 * H), C['navy'], rng)
    for (a, b) in [(0.31, 0.37), (0.45, 0.51), (0.57, 0.62)]:
        L.band(img, a * H, b * H, C['band'], rng, fade=20)
    img = L.fringe(img, rng, int(0.86 * H) + 2)
    loom = L.Loom(img, rng)
    borders(loom)
    for x in (int(0.012 * W), W - int(0.012 * W) - 2 * CW):                          # warp stripes
        for y in range(PANE0 + 2 * CH, PANE1 - 2 * CH, CH):
            k = (y // CH) % 6
            loom.stitch(x, y, C['gold'] if k == 0 else C['red'])
            loom.stitch(x + CW, y, C['red'])
    if kind == 'pattern':
        motifs = [archer(), beads(), family(), fish_chain(), chip()]
        mcw, mch = 8, 8                                       # floats a little taller in the motifs
        x0, x1 = 0.035 * W, 0.965 * W
        widths = [mw * mcw for (_, mw, _) in motifs]
        gap = (x1 - x0 - sum(widths)) / (len(motifs) - 1)
        x = x0
        for i, (pts, mw, mh) in enumerate(motifs):
            oy = int((PANE0 + PANE1) / 2 - mh * mch / 2)
            for (cx, cy, c) in pts:
                loom.stitch(int(x) + cx * mcw, oy + cy * mch, C[c], w=mcw, h=mch)
            x += widths[i]
            if i < len(motifs) - 1:
                separator(loom, int(x + gap / 2))
                x += gap
    elif kind == 'break':
        pts, mw, mh = chip()
        loom.cells(int(0.86 * W), int((PANE0 + PANE1) / 2 - mh * CH / 2), pts)
    return loom.im.filter(ImageFilter.GaussianBlur(0.35))


if __name__ == '__main__':
    out = L.OUT
    for name, kind, seed in [('brocade-pattern', 'pattern', 7), ('brocade-title', 'title', 17),
                             ('brocade-break', 'break', 27)]:
        im = page(kind, seed).resize((1920, 1080), Image.LANCZOS)
        im.save(os.path.join(out, name + '.png'), optimize=True)
        print('wrote', name)

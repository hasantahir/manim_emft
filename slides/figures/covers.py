#!/usr/bin/env python3
"""Line drawings for the title slides, one per lecture, each drawn from its equation.

  python3 figures/covers.py          all covers
  python3 figures/covers.py 4 9      Lectures 4 and 9

Writes public/figures/lectureN/cover.svg. Needs numpy and contourpy (Lecture 9 only).
Lecture 6 has its own TikZ source, figures/lecture6/cover.tex.
Colours follow the course rule: electric field red, magnetic field blue.
"""
import sys
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / 'public' / 'figures'
INK, E, H, GOLD = '#093867', '#C62828', '#1565C0', '#B07D10'


class Svg:
    def __init__(self, w=900, h=640):
        self.w, self.h, self.items = w, h, []

    def line(self, pts, colour=INK, width=4, opacity=1.0, close=False, fill='none', fill_opacity=1.0):
        d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + (' Z' if close else '')
        self.items.append(f'<path d="{d}" fill="{fill}" fill-opacity="{fill_opacity}" stroke="{colour}" '
                          f'stroke-width="{width}" stroke-opacity="{opacity}" stroke-linejoin="round" stroke-linecap="round"/>')

    def dot(self, x, y, r, colour=INK):
        self.items.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour}"/>')

    def save(self, n):
        path = OUT / f'lecture{n}' / 'cover.svg'
        path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">\n'
                        + '\n'.join(self.items) + '\n</svg>\n')
        print('wrote', path.relative_to(OUT.parent.parent))


def lecture1(s):
    """A trapezoidal clock and the amplitudes of its harmonics."""
    x0, x1, base, top = 40, 860, 210, 50
    period, edge = (x1 - x0) / 2.5, 34
    pts = [(x0, base)]
    for k in range(3):
        a = x0 + k * period
        for dx, y in ((edge, top), (period / 2, top), (period / 2 + edge, base), (period, base)):
            if a + dx <= x1 + 1:
                pts.append((a + dx, y))
    s.line(pts, INK, 7)
    f = np.linspace(0.35, 15.6, 500)
    px = lambda v: 40 + v * 52
    env = lambda v: np.abs(np.sinc(v * 0.1))
    s.line([(px(v), 600 - 290 * min(1, 1 / v) * env(v)) for v in f if v >= 1], GOLD, 4)
    for n in range(1, 16, 2):
        y = 600 - 290 / n * env(n)
        s.line([(px(n), 600), (px(n), y)], INK, 9)
        s.dot(px(n), y, 10)
    s.line([(40, 600), (860, 600)], INK, 4, 0.5)


def lecture2(s):
    """Magnetic field round a straight wire, linking a loop in the plane of the wire."""
    cx, cy, tilt = 330, 320, 0.34
    radii = 60 * 1.37 ** np.arange(6)
    t = np.linspace(0, 2 * np.pi, 200)
    loop = [(cx + 130, cy - 170), (cx + 470, cy - 170), (cx + 470, cy + 170), (cx + 130, cy + 170)]
    s.line(loop, GOLD, 9, close=True, fill=GOLD, fill_opacity=0.10)
    for i, r in enumerate(radii):
        s.line([(cx + r * np.cos(a), cy + tilt * r * np.sin(a)) for a in t], H, 5, 1 - 0.13 * i)
    s.line([(cx, 20), (cx, 620)], INK, 13)


def lecture3(s):
    """The phase of a signal along a 15 cm trace at 10 kHz, 30 MHz and 1 GHz (eps_eff = 3.2)."""
    z = np.linspace(0, 0.15, 300)
    for row, (f, op) in enumerate(((1e4, 0.45), (3e7, 0.7), (1e9, 1.0))):
        y0 = 120 + row * 200
        beta = 2 * np.pi * f * np.sqrt(3.2) / 2.998e8
        s.line([(50, y0), (850, y0)], INK, 3, 0.35)
        s.line([(50 + 800 * v / 0.15, y0 - 78 * np.cos(beta * v)) for v in z], INK, 8, op)
        s.dot(50, y0 - 78, 13, GOLD)
        s.dot(850, y0 - 78 * np.cos(beta * 0.15), 13, GOLD)


def lecture4(s):
    """A uniform plane wave: E vertical, H horizontal, in phase."""
    x0, y0, ax, ay = 60, 330, 780, -40
    axis = lambda u: np.array([x0 + ax * u, y0 + ay * u])
    e, h = np.array([0, -215.0]), np.array([-120.0, 105.0])
    u = np.linspace(0, 1, 400)
    amp = np.sin(4 * np.pi * u)
    for v in np.linspace(0, 1, 49):
        a = np.sin(4 * np.pi * v)
        s.line([axis(v), axis(v) + a * h], H, 3, 0.45)
        s.line([axis(v), axis(v) + a * e], E, 3, 0.45)
    s.line([axis(v) + a * h for v, a in zip(u, amp)], H, 7)
    s.line([axis(0), axis(1.05)], INK, 5)
    s.line([axis(v) + a * e for v, a in zip(u, amp)], E, 7)


def lecture5(s):
    """The field inside a good conductor at successive instants, with its envelope exp(-z/delta)."""
    x0, y0, delta, a = 120, 320, 210, 250
    s.line([(x0, 30), (890, 30), (890, 610), (x0, 610)], INK, 0, close=True, fill=INK, fill_opacity=0.10)
    s.line([(x0, 30), (x0, 610)], INK, 9)
    z = np.linspace(0, 770, 300)
    for sign in (1, -1):
        s.line([(x0 + v, y0 - sign * a * np.exp(-v / delta)) for v in z], GOLD, 5)
    for ph, op in zip(np.arange(6) * np.pi / 6, (1, .75, .55, .4, .3, .25)):
        s.line([(x0 + v, y0 - a * np.exp(-v / delta) * np.cos(ph - v / delta)) for v in z], E, 6, op)
    s.line([(20, y0), (890, y0)], INK, 3, 0.45)


def lecture7(s):
    """Electric field of a trace over a ground plane, and the return current density below it."""
    cx, gnd, h = 450, 330, 150
    for ang in np.radians([8, 24, 40, 56, 72, 90, 108, 126]):
        for side in (1, -1):
            # circular arc through the trace at height h, meeting the plane at right angles
            xc = h / np.tan(ang)          # centre on the plane at x = -+xc, radius sqrt(h^2 + xc^2)
            rad = np.hypot(h, xc)
            t1 = np.arctan2(h, xc)
            t = np.linspace(t1, 0, 120)
            s.line([(cx + side * (-xc + rad * np.cos(a)), gnd - rad * np.sin(a)) for a in t
                    if abs(-xc + rad * np.cos(a)) < 420], E, 5, 0.85)
    s.line([(cx, gnd - h), (cx, gnd)], E, 5, 0.85)
    s.line([(30, gnd), (870, gnd)], INK, 9)
    s.line([(cx - 44, gnd - h), (cx + 44, gnd - h)], GOLD, 18)
    x = np.linspace(-420, 420, 400)
    curve = [(cx + v, gnd + 14 + 250 * h * h / (h * h + v * v)) for v in x]
    s.line([(30, gnd + 14)] + curve + [(870, gnd + 14)], GOLD, 6, fill=GOLD, fill_opacity=0.13)


def lecture8(s):
    """The Smith chart: circles of constant resistance and arcs of constant reactance."""
    cx, cy, big = 450, 320, 300
    t = np.linspace(0, 2 * np.pi, 361)
    pt = lambda g: (cx + big * g.real, cy - big * g.imag)
    for r in (0.2, 0.5, 1, 2, 5):
        s.line([pt(r / (1 + r) + np.exp(1j * a) / (1 + r)) for a in t], INK, 7 if r == 1 else 3.5, 1 if r == 1 else 0.6)
    r = np.concatenate([np.linspace(0, 4, 300), np.geomspace(4, 400, 100)])
    for x in (0.2, 0.5, 1, 2, 5):
        for sign in (1, -1):
            z = r + 1j * sign * x
            s.line([pt(g) for g in (z - 1) / (z + 1)], INK, 3.5, 0.6)
    s.line([pt(-1 + 0j), pt(1 + 0j)], INK, 3.5, 0.6)
    s.line([pt(np.exp(1j * a)) for a in t], INK, 8)
    z = 1 / (0.5 + 1j * np.linspace(-1.0, 0.5, 80))       # shunt C on the 0.4 + j0.8 load
    z = np.concatenate([z, 1 + 1j * np.linspace(-1, 0, 40)])  # then series L
    s.line([pt(g) for g in (z - 1) / (z + 1)], GOLD, 11)
    s.dot(*pt((z[0] - 1) / (z[0] + 1)), 14, GOLD)
    s.dot(cx, cy, 14, GOLD)


def lecture9(s):
    """Electric field lines of a short dipole: contours of sin^2(theta) Re{(1 + 1/jkr) exp(j(wt - kr))}."""
    import contourpy
    cx, cy, scale = 450, 320, 34.0      # pixels per unit of kr
    x = np.linspace(-13.2, 13.2, 700)
    y = np.linspace(-9.4, 9.4, 500)
    X, Y = np.meshgrid(x, y)
    R = np.hypot(X, Y) + 1e-9
    psi = (X / R) ** 2 * np.real((1 + 1 / (1j * R)) * np.exp(1j * (0.55 * np.pi - R)))
    psi[R < 0.35] = np.nan
    gen = contourpy.contour_generator(x, y, np.ma.masked_invalid(psi))
    for level in (-0.8, -0.5, -0.2, 0.2, 0.5, 0.8):
        for line in gen.lines(level):
            if len(line) > 12:
                s.line([(cx + scale * a, cy + scale * b) for a, b in line[::2]], E, 4.5, 0.85)
    s.line([(cx, cy - 26), (cx, cy + 26)], INK, 16)


def lecture10(s):
    """Two elements half a wavelength apart: field patterns for phase shifts of 0, 90 and 180 degrees."""
    cx, cy, a = 450, 320, 290
    t = np.linspace(0, 2 * np.pi, 720)
    for alpha, op in ((0, 1.0), (np.pi / 2, 0.55), (np.pi, 0.3)):
        af = np.abs(np.cos((np.pi * np.cos(t) + alpha) / 2))
        s.line([(cx + a * r * np.cos(p), cy - a * r * np.sin(p)) for r, p in zip(af, t)], E, 7, op, close=True)
    s.line([(cx + a * np.cos(p), cy - a * np.sin(p)) for p in t], INK, 3, 0.35)
    for x in (-34, 34):
        s.dot(cx + x, cy, 13)


if __name__ == '__main__':
    for n in map(int, sys.argv[1:] or (1, 2, 3, 4, 5, 7, 8, 9, 10)):
        fig = Svg()
        globals()[f'lecture{n}'](fig)
        fig.save(n)

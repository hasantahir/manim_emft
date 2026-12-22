"""TikZ figures for Tutorial 5, drawn from the KiCad boards (geometry.py) and the solved return current.

    python3 figures.py GEOMETRY_DIR ../../slides/figures/tutorial5

GEOMETRY_DIR holds g-<board>.json for the boards 2layer, 2layer-slot, guarded and faults. Needs numpy, contourpy.
"""

import json
import math
import os
import sys

import contourpy
import numpy as np

import return_current as rc

W, H, YC, XM = 195.0, 60.0, 28.0, 100.0  # as in boards.py, which needs KiCad to import

S = 0.047  # cm per mm
HEAD = r"""\documentclass[tikz,border=4pt]{standalone}
\input{emc-style}
\definecolor{copper}{HTML}{C98B5A}
\definecolor{board}{HTML}{E4EBDD}
\definecolor{supply}{HTML}{7B5EA7}
\begin{document}
\begin{tikzpicture}[line join=round, line cap=round]
"""
TAIL = "\\end{tikzpicture}\n\\end{document}\n"


def pt(x, y, dy=0.0):
    return f"({x * S:.3f},{-y * S + dy:.3f})"


def board(g, dy=0.0, plane=True, top=True, supply=True):
    """The board seen from above, with the plane showing through it."""
    o = [f"\\fill[board, rounded corners=2pt] {pt(0, 0, dy)} rectangle {pt(W, H, dy)};"]
    if plane:
        for _, _, rs in g["fills"]:
            path = " ".join(" -- ".join(pt(x, y, dy) for x, y in r) + " -- cycle" for r in rs)
            o.append(f"\\fill[copper!42, even odd rule] {path};")
    for x0, y0, x1, y1, w, layer, net in g["tracks"]:
        if net == "GND" and layer == "F.Cu" and plane and y0 < H - 1:
            continue
        if (net == "VM" and not supply) or (net == "+3V3" and not top):
            continue
        col = {"CLK": "ink", "CLK_SRC": "ink", "VM": "supply", "+3V3": "inksoft!55"}.get(net, "inksoft")
        width = {"CLK": 2.2, "CLK_SRC": 2.2, "VM": 2.6}.get(net, 1.1)
        o.append(f"\\draw[{col}, line width={width}pt] {pt(x0, y0, dy)} -- {pt(x1, y1, dy)};")
    if top:
        for x, y, w, h, net, ref in g["pads"]:
            o.append(f"\\fill[inksoft] {pt(x - w / 2, y - h / 2, dy)} rectangle {pt(x + w / 2, y + h / 2, dy)};")
    return o


def chip(x0, y0, x1, y1, text, dy=0.0):
    c = pt((x0 + x1) / 2, (y0 + y1) / 2, dy)
    return [f"\\draw[fill=ink, draw=ink, rounded corners=1pt] {pt(x0, y0, dy)} rectangle {pt(x1, y1, dy)};",
            f"\\node[font=\\sffamily\\footnotesize, text=white] at {c} {{{text}}};"]


def clock(dy=0.0):
    return [f"\\draw[ink, line width=2.2pt] {pt(25.8, YC, dy)} -- {pt(175.8, YC, dy)};"]


def parts(dy=0.0):
    return chip(10.5, 23.5, 26, 36, "clock", dy) + chip(172, 23.5, 186, 36, "chip", dy)


def draw_line(line, arrows, dy):
    path = " -- ".join(pt(a, b, dy) for a, b in line)
    mark = ", ".join(f"mark=at position {a} with {{\\arrow{{Stealth[length=5pt]}}}}" for a in arrows)
    deco = f", postaction={{decorate}}, decoration={{markings, {mark}}}" if abs(line[0][0] - line[-1][0]) > 100 else ""
    return f"\\draw[teal, line width=0.9pt{deco}] {path};"


def through_current(ix):
    """Current passing between the top edge and each point: its contours are the lines of current."""
    psi = np.vstack([np.zeros((1, ix.shape[1])), np.cumsum(ix.real, axis=0)])
    return rc.X0 + np.arange(rc.NX) + 0.5, rc.Y0 - 0.5 + np.arange(rc.NY + 2.0), psi


def whole_plane_lines(freq, n, dy=0.0):
    """Lines of current in the whole plane, each carrying 1/n of it, traced both ways from the middle of the board."""
    ix, iy, _, _ = rc.solve(freq, False)
    ix, iy = ix.real, iy.real

    def bilinear(a, u, v):
        u, v = min(max(u, 0), a.shape[1] - 1.001), min(max(v, 0), a.shape[0] - 1.001)
        i, j = int(u), int(v)
        f, g = u - i, v - j
        return ((1 - g) * ((1 - f) * a[j, i] + f * a[j, i + 1]) + g * ((1 - f) * a[j + 1, i] + f * a[j + 1, i + 1]))

    def direction(q):
        x, y = q[0] - rc.X0, q[1] - rc.Y0
        v = np.array([bilinear(ix, x - 0.5, y), bilinear(iy, x, y - 0.5)])
        return v / np.hypot(*v)

    x, y, psi = through_current(ix)
    mid = np.argmin(np.abs(x - XM))
    o = []
    for level in (np.arange(n) + 0.5) / n:
        start = np.array([x[mid], np.interp(level, -psi[:, mid], y)])
        halves = []
        for sign, via in ((1, rc.PATH[0]), (-1, rc.PATH[-1])):  # downstream to the clock, upstream to the chip
            q, line = start.copy(), [start]
            for _ in range(1200):
                q = q + sign * 0.25 * direction(q + sign * 0.125 * direction(q))
                line.append(q)
                if math.dist(q, via) < 1.5:
                    break
            halves.append(line)
        whole = halves[1][::-1] + halves[0][1:]
        o.append(draw_line(whole[::8] + [whole[-1]], (0.5,), dy))
    return o


def cut_plane_lines(freq, n, dy=0.0):
    """Lines of current in the cut plane, from the contours of the current above each point."""
    x, y, psi = through_current(rc.solve(freq, True)[0])
    gx, gy = np.meshgrid(x, y)
    cut = np.zeros_like(psi, bool)  # below each ground via the sum steps by the full current
    for vx, vy in (rc.PATH[0], rc.PATH[-1]):
        cut |= (np.abs(gx - vx) < 0.6) & (gy > vy - 0.5)
    gen = contourpy.contour_generator(x, y, np.ma.array(psi, mask=cut))
    lines = [q for level in -(np.arange(n) + 0.5) / n for q in gen.lines(level) if len(q) >= 4]
    lines = [q if q[0][0] > q[-1][0] else q[::-1] for q in lines]  # the current returns towards -x
    return [draw_line(np.vstack([q[::3], q[-1:]]) if len(q) > 60 else q, (0.25, 0.75), dy) for q in lines]


def label(x, y, text, dy=0.0, style="lbl"):
    return f"\\node[{style}] at {pt(x, y, dy)} {{{text}}};"


def marker(x, y, r, text, tx, ty, dy=0.0, anchor="west"):
    return [f"\\draw[goldL, line width=2.4pt] {pt(x, y, dy)} circle[radius={r * S:.3f}];",
            f"\\draw[gold, line width=1pt] {pt(tx, ty, dy)} -- ($({x * S:.3f},{-y * S + dy:.3f})!{r * S:.3f}cm!{pt(tx, ty, dy)}$);",
            f"\\node[lbl, text=gold, anchor={anchor}, fill=paper, inner sep=2pt] at {pt(tx, ty, dy)} {{{text}}};"]


def arc(cx, cy, r, a0, a1, style, mark=0.55):
    p = f"({cx + r * math.cos(math.radians(a0)):.3f},{cy + r * math.sin(math.radians(a0)):.3f})"
    d = f", postaction={{decorate}}, decoration={{markings, mark=at position {mark} with {{\\arrow{{Stealth[length=5pt]}}}}}}"
    if r * math.radians(abs(a1 - a0)) < 0.3:  # too short for an arrow
        d = ""
    return f"\\draw[{style}, line width=1pt{d}] {p} arc[start angle={a0:.1f}, end angle={a1:.1f}, radius={r:.3f}];"


def three_boards():
    """Cross-sections at one scale, 3 mm to the centimetre, with the field of two line conductors (or of a track and
    its image). The dielectric is ignored in the field."""
    k = 0.3
    o = []
    for n, (x, title, note) in enumerate(((0, "one layer", "10 mm"), (5.0, "two layers", "1.6 mm"),
                                          (9.3, "four layers", "0.2 mm"))):
        half = 2.45 if n == 0 else 1.9
        o.append(f"\\begin{{scope}}[shift={{({x},0)}}]")
        o.append(f"\\fill[board] ({-half},{-1.6 * k}) rectangle ({half},0);")
        if n == 0:
            a = 5 * k
            for deg in (25, 55, 85):
                r, c = a / math.sin(math.radians(deg)), a / math.tan(math.radians(deg))
                o.append(arc(0, -c, r, 90 + deg, 90 - deg, "efield"))
                o.append(arc(0, c, r, 270 - deg, 270 + deg, "efield"))
            for r in (0.3, 0.62):
                c = math.hypot(a, r)
                o.append(arc(-c, 0, r, 90, -270, "hfield", 0.5))
                o.append(arc(c, 0, r, 90, 450, "hfield", 0.5))
            o.append(f"\\fill[ink] ({-a - .14},-.02) rectangle ({-a + .14},0.09);")
            o.append(f"\\fill[copper!90!black] ({a - .24},-.02) rectangle ({a + .24},0.09);")
        else:
            h = (1.6 if n == 1 else 0.2) * k
            for deg in (30, 65, 100):
                r = h / math.sin(math.radians(deg))
                c = h / math.tan(math.radians(deg))
                o.append(arc(-c, -h, r, deg, 0, "efield"))
                o.append(arc(c, -h, r, 180 - deg, 180, "efield"))
            for r in ((0.22, 0.5) if n == 1 else (0.12,)):
                o.append(arc(0, -h + math.hypot(h, r), r, 90, -270, "hfield", 0.25))
            for d in ((1.6,) if n == 1 else (0.2, 1.4, 1.6)):
                o.append(f"\\draw[copper!90!black, line width=2pt, line cap=butt] ({-half},{-d * k - .02}) -- ({half},{-d * k - .02});")
            o.append(f"\\fill[ink] (-.14,{0 if n == 1 else .015}) rectangle (.14,{.09 if n == 1 else .105});")
        o.append(f"\\node[capt, font=\\sffamily\\bfseries] at (0,1.8) {{{title}}};")
        o.append(f"\\node[lbl, font=\\sffamily] at (0,-1.7) {{$s = {note[:-3]}$ mm}};")
        o.append("\\end{scope}")
    return o


def write(out, name, lines):
    with open(os.path.join(out, name + ".tex"), "w") as f:
        f.write(HEAD + "\n".join("  " + s for s in lines) + "\n" + TAIL)
    print("wrote", name)


def main(geo, out):
    os.makedirs(out, exist_ok=True)
    g = {b: json.load(open(os.path.join(geo, f"g-{b}.json"))) for b in ("2layer", "2layer-slot", "guarded", "faults")}

    lines = []
    for f, dy, text in ((1e3, 0.0, "1 kHz: spread over the plane"), (1e6, -3.7, "1 MHz: under the track")):
        lines += board(g["2layer"], dy, top=False, supply=False) + whole_plane_lines(f, 12, dy) + clock(dy) + parts(dy)
        lines.append(label(0, -5, text, dy, "capt, anchor=west"))
    write(out, "return-current", lines)

    lines = board(g["2layer-slot"], top=False) + cut_plane_lines(1e8, 10) + clock() + parts()
    lines += [label(XM + 26, 52, "supply track", style="lbl, anchor=west, text=supply")]
    write(out, "slot-detour", lines)

    write(out, "three-boards", three_boards())

    lines = board(g["2layer-slot"]) + parts()
    lines += [label(62, YC - 5, "150 mm clock track", style="lbl"),
              label(XM + 3, 47, "motor supply (bottom)", style="lbl, anchor=west, text=supply"),
              label(50, 47, "ground plane (bottom)", style="lbl")]
    write(out, "board-slot", lines)

    lines = board(g["faults"]) + parts()
    lines += marker(62, YC, 5, "short circuit", 70, 18) + marker(125, H - 0.5, 6, "copper at the board edge", 112, 46,
                                                                    anchor="east")
    lines += marker(184, 23, 5.5, "not connected", 168, 15, anchor="east")
    write(out, "board-faults", lines)

    area = g["guarded"]["areas"][0][1][0]
    lines = board(g["guarded"])
    lines.append("\\draw[gold, line width=1.4pt, pattern=north east lines, pattern color=gold] "
                 + " -- ".join(pt(x, y) for x, y in area) + " -- cycle;")
    lines += clock() + parts()
    lines += marker(XM, YC, 7, "items not allowed", 112, 46) + [
        label(62, 18, "rule area", style="lbl, text=gold")]
    write(out, "board-guarded", lines)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

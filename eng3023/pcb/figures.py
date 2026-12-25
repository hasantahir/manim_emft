"""TikZ figures for Tutorial 5, the boards seen from above, drawn from the KiCad files (geometry.py).

    python3 figures.py GEOMETRY_DIR ../../slides/figures/tutorial5

GEOMETRY_DIR holds g-<board>.json for the boards 2layer, 2layer-slot, guarded and faults.
"""

import json
import os
import sys

W, H, YC, XM = 195.0, 60.0, 28.0, 100.0  # as in boards.py, which needs KiCad to import

S = 0.047  # cm per mm
HEAD = r"""\documentclass[tikz,border=4pt]{standalone}
\input{emc-style}
\definecolor{copper}{HTML}{F2A25C}
% Text and lines beside the board. figures-dark.py gives only these two colours a dark version;
% the board itself is a picture and keeps its colours.
\definecolor{ink}{HTML}{011451}
\definecolor{paper}{HTML}{FFFFFF}
\definecolor{beside}{HTML}{093868}
\definecolor{fault}{HTML}{8A5A01}
\definecolor{board}{HTML}{1F5A3A}
\definecolor{plane}{HTML}{3F9163}
\definecolor{supply}{HTML}{0A2F52}
\definecolor{track}{HTML}{A9DDB9}
\definecolor{pad}{HTML}{C9CDD1}
\definecolor{can}{HTML}{A9AEB4}
\definecolor{part}{HTML}{23262B}
\definecolor{ceramic}{HTML}{B98A5C}
\definecolor{lamp}{HTML}{F3EDDA}
\definecolor{pin}{HTML}{D2A63C}
\tikzset{tag/.style={font=\sffamily\bfseries\footnotesize, text=ink, fill=paper, rounded corners=1.5pt, inner sep=2pt},
  note/.style={tag, font=\sffamily\small}}
\begin{document}
\begin{tikzpicture}[line join=round, line cap=round]
"""
TAIL = "\\end{tikzpicture}\n\\end{document}\n"


def pt(x, y):
    return f"({x * S:.3f},{-y * S:.3f})"


def rect(x0, y0, x1, y1, style):
    return f"\\fill[{style}] {pt(x0, y0)} rectangle {pt(x1, y1)};"


def board(g):
    """The board seen from above, with the plane showing through it."""
    o = [f"\\fill[board, rounded corners=2pt] {pt(0, 0)} rectangle {pt(W, H)};"]
    for _, _, rs in g["fills"]:
        path = " ".join(" -- ".join(pt(x, y) for x, y in r) + " -- cycle" for r in rs)
        o.append(f"\\fill[plane, even odd rule] {path};")
    main = {"CLK": ("copper", 2.4), "CLK_SRC": ("copper", 2.4), "VM": ("supply", 2.6), "+3V3": ("track", 0.9), "GND": ("track", 1.5)}
    for x0, y0, x1, y1, w, layer, net in sorted(g["tracks"], key=lambda t: t[6] in main):
        if net == "GND" and y0 < H - 1:
            continue  # the short links to the plane end in the vias drawn below
        col, width = main.get(net, ("track", 0.5))
        o.append(f"\\draw[{col}, line width={width}pt] {pt(x0, y0)} -- {pt(x1, y1)};")
    for x, y, net in g["vias"]:
        o.append(f"\\fill[track!55!board] {pt(x, y)} circle[radius={0.42 * S:.3f}];")
    for x, y, w, h, net, ref in g["pads"]:
        o.append(rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, "pad"))
    for x0, y0, x1, y1, ref, value in g["bodies"]:
        o += body(x0, y0, x1, y1, ref, value)
    return o


def body(x0, y0, x1, y1, ref, value):
    """One part from above, in its own colours."""
    kind, tall = ref[0], y1 - y0 > x1 - x0
    if kind == "C" and x1 - x0 > 5:  # a round capacitor in a metal can, on its black base
        c, r = pt((x0 + x1) / 2, (y0 + y1) / 2), (x1 - x0) / 2 * S
        return [rect(x0, y0, x1, y1, "part"), f"\\fill[can] {c} circle[radius={0.94 * r:.3f}];",
                f"\\fill[part] {c} ++(200:{0.94 * r:.3f}) arc[start angle=200, end angle=340, radius={0.94 * r:.3f}] -- cycle;"]
    if kind in "CRD":
        o = [rect(x0, y0, x1, y1, {"C": "ceramic", "R": "part", "D": "lamp"}[kind])]
        for a, b in ((0, 0.24), (0.76, 1)):
            q = (x0, y0 + a * (y1 - y0), x1, y0 + b * (y1 - y0)) if tall else (x0 + a * (x1 - x0), y0, x0 + b * (x1 - x0), y1)
            o.append(rect(*q, "can"))
        return o
    if kind == "J":
        o = [rect(x0, y0, x1, y1, "part")]
        n = round(max(x1 - x0, y1 - y0) / 2.54)
        for i in range(n):
            u = (i + 0.5) / n
            x, y = ((x0 + x1) / 2, y0 + u * (y1 - y0)) if tall else (x0 + u * (x1 - x0), (y0 + y1) / 2)
            o.append(rect(x - 0.45, y - 0.45, x + 0.45, y + 0.45, "pin"))
        return o
    c = (x0 + 0.8, y0 + 0.8)
    font = r"font=\sffamily\fontsize{4}{4}\selectfont"
    middle = pt((x0 + x1) / 2, (y0 + y1) / 2)
    name = [f"\\node[rotate=90, {font}, text=white, inner sep=0pt] at {middle} {{{value}}};"] if x1 - x0 > 5 else []
    return [f"\\fill[{'can' if kind == 'X' else 'part'}, rounded corners=0.4pt] {pt(x0, y0)} rectangle {pt(x1, y1)};",
            f"\\fill[can!60!part] {pt(*c)} circle[radius={0.35 * S:.3f}];"] + name


def clock():
    return [f"\\draw[copper, line width=2.4pt] {pt(25.8, YC)} -- {pt(175.8, YC)};"]


def names():
    """The two ends of the clock track."""
    return [label(21, 21.5, "clock", "tag"), label(180.3, 21.5, "chip", "tag")]


def label(x, y, text, style="lbl"):
    return f"\\node[{style}] at {pt(x, y)} {{{text}}};"


def marker(x, y, r, text, tx, ty, anchor="west", beside=True):
    """A ring around a point, with its label beside the board or on it."""
    look = "text=fault" if beside else "text=ink, fill=paper, rounded corners=1.5pt"
    return [f"\\draw[goldL, line width=2.4pt] {pt(x, y)} circle[radius={r * S:.3f}];",
            f"\\draw[gold, line width=1.2pt] {pt(tx, ty)} -- ($({x * S:.3f},{-y * S:.3f})!{r * S:.3f}cm!{pt(tx, ty)}$);",
            f"\\node[lbl, font=\\sffamily\\small, {look}, anchor={anchor}, inner sep=2pt] at {pt(tx, ty)} {{{text}}};"]


def write(out, name, lines):
    with open(os.path.join(out, name + ".tex"), "w") as f:
        f.write(HEAD + "\n".join("  " + s for s in lines) + "\n" + TAIL)
    print("wrote", name)


def main(geo, out):
    os.makedirs(out, exist_ok=True)
    g = {b: json.load(open(os.path.join(geo, f"g-{b}.json"))) for b in ("2layer", "2layer-slot", "guarded", "faults")}

    plane = ["\\draw[beside, line width=0.9pt] " + pt(45, 57.5) + " -- " + pt(45, 63) + ";",
             f"\\fill[beside] {pt(45, 57.5)} circle[radius=1.4pt];",
             label(45, 63, "ground plane (bottom)", "lbl, font=\\sffamily\\small, text=beside, anchor=north")]
    track = [label(62, 34, "150 mm clock track", "note")]

    write(out, "board-slot", board(g["2layer-slot"]) + names() + track + plane
          + [label(XM + 3, 34, "motor supply (bottom)", "note, anchor=west")])

    write(out, "board-rerouted", board(g["2layer"]) + names() + track + plane
          + ["\\draw[beside, line width=0.9pt] " + pt(145, 56) + " -- " + pt(145, 63) + ";",
             label(145, 63, "motor supply (top)", "lbl, font=\\sffamily\\small, text=beside, anchor=north")])

    # both pictures take the same space, so the board stays still when the answer appears
    lines = [f"\\path[use as bounding box] {pt(-1, -8)} rectangle {pt(W + 1, 68)};"] + board(g["faults"]) + names()
    write(out, "board-faults-open", lines)
    lines += marker(62, YC, 5, "short circuit", 71, 33.4, beside=False)
    lines += marker(125, H - 0.5, 6, "copper at the board edge", 115, 64.5, anchor="east")
    lines += marker(140.75, 9, 8, "not connected", 151, -4)
    write(out, "board-faults", lines)

    area = g["guarded"]["areas"][0][1][0]
    lines = board(g["guarded"])
    lines.append("\\draw[goldL, line width=1.6pt, pattern=north east lines, pattern color=goldL] "
                 + " -- ".join(pt(x, y) for x, y in area) + " -- cycle;")
    lines += clock() + names()
    lines += marker(XM, YC, 7, "items not allowed", 110, 66.5)
    lines += ["\\draw[gold, line width=1pt] " + pt(32.6, 32.8) + " -- " + pt(32.6, 63) + ";",
              label(32.6, 63, "rule area", "lbl, font=\\sffamily\\small, text=fault, anchor=north")]
    write(out, "board-guarded", lines)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

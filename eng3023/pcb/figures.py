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
\definecolor{copper}{HTML}{C98B5A}
\definecolor{board}{HTML}{E4EBDD}
\definecolor{supply}{HTML}{7B5EA7}
\begin{document}
\begin{tikzpicture}[line join=round, line cap=round]
"""
TAIL = "\\end{tikzpicture}\n\\end{document}\n"


def pt(x, y):
    return f"({x * S:.3f},{-y * S:.3f})"


def board(g, plane=True, top=True):
    """The board seen from above, with the plane showing through it."""
    o = [f"\\fill[board, rounded corners=2pt] {pt(0, 0)} rectangle {pt(W, H)};"]
    if plane:
        for _, _, rs in g["fills"]:
            path = " ".join(" -- ".join(pt(x, y) for x, y in r) + " -- cycle" for r in rs)
            o.append(f"\\fill[copper!42, even odd rule] {path};")
    for x0, y0, x1, y1, w, layer, net in g["tracks"]:
        if net == "GND" and layer == "F.Cu" and plane and y0 < H - 1:
            continue
        if net == "+3V3" and not top:
            continue
        col = {"CLK": "ink", "CLK_SRC": "ink", "VM": "supply", "+3V3": "inksoft!55"}.get(net, "inksoft")
        width = {"CLK": 2.2, "CLK_SRC": 2.2, "VM": 2.6}.get(net, 1.1)
        o.append(f"\\draw[{col}, line width={width}pt] {pt(x0, y0)} -- {pt(x1, y1)};")
    if top:
        for x, y, w, h, net, ref in g["pads"]:
            o.append(f"\\fill[inksoft] {pt(x - w / 2, y - h / 2)} rectangle {pt(x + w / 2, y + h / 2)};")
    return o


def chip(x0, y0, x1, y1, text):
    c = pt((x0 + x1) / 2, (y0 + y1) / 2)
    return [f"\\draw[fill=ink, draw=ink, rounded corners=1pt] {pt(x0, y0)} rectangle {pt(x1, y1)};",
            f"\\node[font=\\sffamily\\footnotesize, text=white] at {c} {{{text}}};"]


def clock():
    return [f"\\draw[ink, line width=2.2pt] {pt(25.8, YC)} -- {pt(175.8, YC)};"]


def parts():
    return chip(10.5, 23.5, 26, 36, "clock") + chip(172, 23.5, 186, 36, "chip")


def label(x, y, text, style="lbl"):
    return f"\\node[{style}] at {pt(x, y)} {{{text}}};"


def marker(x, y, r, text, tx, ty, anchor="west"):
    return [f"\\draw[goldL, line width=2.4pt] {pt(x, y)} circle[radius={r * S:.3f}];",
            f"\\draw[gold, line width=1pt] {pt(tx, ty)} -- ($({x * S:.3f},{-y * S:.3f})!{r * S:.3f}cm!{pt(tx, ty)}$);",
            f"\\node[lbl, text=gold, anchor={anchor}, fill=paper, inner sep=2pt] at {pt(tx, ty)} {{{text}}};"]


def write(out, name, lines):
    with open(os.path.join(out, name + ".tex"), "w") as f:
        f.write(HEAD + "\n".join("  " + s for s in lines) + "\n" + TAIL)
    print("wrote", name)


def main(geo, out):
    os.makedirs(out, exist_ok=True)
    g = {b: json.load(open(os.path.join(geo, f"g-{b}.json"))) for b in ("2layer", "2layer-slot", "guarded", "faults")}

    lines = board(g["2layer-slot"]) + parts()
    lines += [label(62, YC - 5, "150 mm clock track", style="lbl"),
              label(XM + 3, 47, "motor supply (bottom)", style="lbl, anchor=west, text=supply"),
              label(50, 47, "ground plane (bottom)", style="lbl")]
    write(out, "board-slot", lines)

    lines = board(g["2layer"]) + parts()
    lines += [label(62, YC - 5, "150 mm clock track", style="lbl"),
              label(XM + 6, 48, "motor supply (top)", style="lbl, anchor=west, text=supply"),
              label(50, 40, "ground plane (bottom)", style="lbl")]
    write(out, "board-rerouted", lines)

    lines = board(g["faults"]) + parts()
    write(out, "board-faults-open", lines)
    lines += marker(62, YC, 5, "short circuit", 70, 18) + marker(125, H - 0.5, 6, "copper at the board edge", 112, 46,
                                                                    anchor="east")
    lines += marker(141, 9, 8, "not connected", 145, 19)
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

"""A check that KiCad does not run by itself: is there ground copper under every point of the clock track?

For each clock track, walks along it in 0.25 mm steps and looks for filled GND copper on the next copper layer,
under the track and 3h to each side (h: height above that layer). Prints the places where it is missing.

Run with the Python that ships with KiCad 10:  python3 return_path.py BOARD.kicad_pcb [NET]
"""

import math
import sys

import pcbnew as k

STEP = 0.25


def check(path, net="CLK", ground="GND"):
    b = k.LoadBoard(path)
    layers = [x for x in b.GetEnabledLayers().CuStack()]
    h = 1.6 if len(layers) == 2 else 0.2
    fills = {}
    for z in b.Zones():
        if not z.GetIsRuleArea() and z.GetNetname() == ground:
            for layer in z.GetLayerSet().CuStack():
                fills.setdefault(layer, []).append(z.GetFilledPolysList(layer))
    missing, total = [], 0.0
    for t in b.GetTracks():
        if t.GetNetname() != net or t.Type() != k.PCB_TRACE_T:
            continue
        i = layers.index(t.GetLayer())
        near = [layers[j] for j in (i - 1, i + 1) if 0 <= j < len(layers)]
        ax, ay, bx, by = (k.ToMM(v) for v in (t.GetStart().x, t.GetStart().y, t.GetEnd().x, t.GetEnd().y))
        length = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / length, (by - ay) / length
        total += length
        for n in range(int(length / STEP) + 1):
            x, y = ax + ux * n * STEP, ay + uy * n * STEP
            side = [(x - uy * s * h, y + ux * s * h) for s in (-3, -1.5, 0, 1.5, 3)]
            ok = any(all(any(p.Contains(k.VECTOR2I(k.FromMM(q[0]), k.FromMM(q[1]))) for p in fills.get(layer, []))
                         for q in side) for layer in near)
            if not ok:
                missing.append((x, y))
    return total, missing


if __name__ == "__main__":
    total, missing = check(sys.argv[1], *sys.argv[2:3])
    if missing:
        xs = [p[0] for p in missing]
        print(f"FAIL  no whole ground copper under {min(len(missing) * STEP, total):.1f} of {total:.1f} mm "
              f"of clock track, x = {min(xs):.1f} to {max(xs):.1f} mm")
    else:
        print(f"PASS  ground copper under all {total:.1f} mm of clock track")

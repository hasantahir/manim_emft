"""Write the geometry of a KiCad board as JSON (mm), for figures.py. Run with KiCad's Python: BOARD OUT.json"""

import json
import sys

import pcbnew as k

mm = k.ToMM
b = k.LoadBoard(sys.argv[1])
name = b.GetLayerName
out = {"tracks": [], "vias": [], "pads": [], "fills": [], "areas": [], "bodies": []}
for t in b.GetTracks():
    if t.Type() == k.PCB_VIA_T:
        out["vias"].append([mm(t.GetPosition().x), mm(t.GetPosition().y), t.GetNetname()])
    else:
        s, e = t.GetStart(), t.GetEnd()
        out["tracks"].append([mm(s.x), mm(s.y), mm(e.x), mm(e.y), mm(t.GetWidth()), name(t.GetLayer()),
                              t.GetNetname()])
for fp in b.GetFootprints():
    box = k.BOX2I()
    for g in fp.GraphicalItems():  # the outline of the part on the assembly drawing
        if g.GetLayer() == k.F_Fab and isinstance(g, k.PCB_SHAPE):
            box.Merge(g.GetBoundingBox())
    out["bodies"].append([mm(v) for v in (box.GetLeft(), box.GetTop(), box.GetRight(), box.GetBottom())]
                         + [fp.GetReference(), fp.GetValue()])
    for p in fp.Pads():
        c, z = p.GetPosition(), p.GetBoundingBox()
        out["pads"].append([mm(c.x), mm(c.y), mm(z.GetWidth()), mm(z.GetHeight()), p.GetNetname(), fp.GetReference()])


def rings(poly):
    r = []
    for i in range(poly.OutlineCount()):
        chains = [poly.Outline(i)] + [poly.Hole(i, j) for j in range(poly.HoleCount(i))]
        r += [[[mm(c.CPoint(n).x), mm(c.CPoint(n).y)] for n in range(c.PointCount())] for c in chains]
    return r


for z in b.Zones():
    if z.GetIsRuleArea():
        out["areas"].append([z.GetZoneName(), rings(z.Outline())])
    else:
        for layer in z.GetLayerSet().CuStack():
            out["fills"].append([name(layer), z.GetNetname(), rings(k.SHAPE_POLY_SET(z.GetFilledPolysList(layer)))])
json.dump(out, open(sys.argv[2], "w"))

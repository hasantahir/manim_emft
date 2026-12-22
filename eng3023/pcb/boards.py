"""ENG3023 Tutorial 5: the same clock circuit laid out on one, two and four layers, as KiCad boards.

A 20 MHz oscillator X1 drives the clock input of U2 through a series resistor and a 150 mm track, the length of
the conductor in the Lecture 9 problem. A motor supply (VM)
has to cross the board between two terminals. The boards differ only in how the return current and VM are routed.

    1layer        ground is a track 10 mm below the clock track
    2layer-slot   ground plane on the bottom, cut under the clock track by the VM track
    2layer        the same plane left whole: VM goes round the edge on the top
    4layer        a ground plane 0.2 mm below the clock track, VM on the power layer
    guarded       2layer-slot with a rule area under the clock track that forbids other tracks in the plane
    faults        the 2layer board with three ordinary layout mistakes, to show what the checker reports

The rule area is 3h = 4.8 mm wide on each side of the clock track (h = 1.6 mm, the height above the plane), which
holds (2/pi) atan(3) = 80% of the return current.

Run with the Python that ships with KiCad 10:  python3 boards.py OUTPUT_DIR
"""

import os
import sys

import pcbnew as k

FP = os.environ.get("KICAD10_FOOTPRINT_DIR", "/usr/share/kicad/footprints")
W, H = 195.0, 60.0
YC = 28.0  # the clock track, from x = 25.825 to 175.825 mm
XM = 100.0  # the motor supply crosses here
F, B, G2, P3 = k.F_Cu, k.B_Cu, k.In1_Cu, k.In2_Cu
BOARDS = ("1layer", "2layer-slot", "2layer", "4layer", "guarded", "faults")


def mm(x, y):
    return k.VECTOR2I(k.FromMM(x), k.FromMM(y))


class Board:
    def __init__(self, path, layers):
        self.path = path
        self.b = k.NewBoard(path)
        self.b.SetCopperLayerCount(max(layers, 2))
        self.nets = {}
        for n in ("GND", "+3V3", "CLK_SRC", "CLK", "VM"):
            net = k.NETINFO_ITEM(self.b, n)
            self.b.Add(net)
            self.nets[n] = net
        r = k.PCB_SHAPE(self.b, k.SHAPE_T_RECT)
        r.SetStart(mm(0, 0))
        r.SetEnd(mm(W, H))
        r.SetLayer(k.Edge_Cuts)
        r.SetWidth(k.FromMM(0.1))
        self.b.Add(r)

    def part(self, lib, name, ref, value, x, y, nets, rot=0):
        fp = k.FootprintLoad(f"{FP}/{lib}.pretty", name)
        fp.SetFPID(k.LIB_ID(lib, name))
        fp.SetReference(ref)
        fp.SetValue(value)
        self.b.Add(fp)
        fp.SetPosition(mm(x, y))
        fp.SetOrientationDegrees(rot)
        for pad in fp.Pads():
            if pad.GetNumber() in nets:
                pad.SetNet(self.nets[nets[pad.GetNumber()]])
        return {p.GetNumber(): (k.ToMM(p.GetPosition().x), k.ToMM(p.GetPosition().y)) for p in fp.Pads()}

    def track(self, net, pts, layer=F, w=0.4):
        for a, b in zip(pts, pts[1:]):
            t = k.PCB_TRACK(self.b)
            t.SetStart(mm(*a))
            t.SetEnd(mm(*b))
            t.SetLayer(layer)
            t.SetWidth(k.FromMM(w))
            t.SetNet(self.nets[net])
            self.b.Add(t)

    def via(self, net, x, y):
        v = k.PCB_VIA(self.b)
        v.SetPosition(mm(x, y))
        v.SetDrill(k.FromMM(0.3))
        v.SetWidth(k.FromMM(0.6))
        v.SetNet(self.nets[net])
        self.b.Add(v)

    def plane(self, net, layer, name):
        z = k.ZONE(self.b)
        z.SetLayer(layer)
        z.SetNet(self.nets[net])
        z.SetZoneName(name)
        z.SetLocalClearance(k.FromMM(0.5))
        z.SetMinThickness(k.FromMM(0.25))
        z.SetPadConnection(k.ZONE_CONNECTION_FULL)
        o = z.Outline()
        o.NewOutline()
        for x, y in ((0.5, 0.5), (W - 0.5, 0.5), (W - 0.5, H - 0.5), (0.5, H - 0.5)):
            o.Append(mm(x, y))
        self.b.Add(z)

    def keep_whole(self, layer, x0, x1, half):
        """Rule area: no track may cut the plane between x0 and x1 within `half` of the clock track."""
        z = k.ZONE(self.b)
        z.SetIsRuleArea(True)
        z.SetZoneName("Return path of CLK")
        z.SetLayer(layer)
        z.SetDoNotAllowTracks(True)
        z.SetDoNotAllowVias(False)
        z.SetDoNotAllowPads(False)
        z.SetDoNotAllowFootprints(False)
        z.SetDoNotAllowZoneFills(False)
        o = z.Outline()
        o.NewOutline()
        for x, y in ((x0, YC - half), (x1, YC - half), (x1, YC + half), (x0, YC + half)):
            o.Append(mm(x, y))
        self.b.Add(z)

    def save(self):
        k.ZONE_FILLER(self.b).Fill(self.b.Zones())
        k.SaveBoard(self.path, self.b)


def circuit(kind, path):
    """Place the parts, which are the same on every board, then route them for this kind of board."""
    d = Board(path, {"1layer": 1, "4layer": 4}.get(kind, 2))
    j1 = d.part("Connector_PinHeader_2.54mm", "PinHeader_1x02_P2.54mm_Vertical", "J1", "3V3 supply", 8, YC,
                {"1": "+3V3", "2": "GND"})
    x1 = d.part("Oscillator", "Oscillator_SMD_Abracon_ASE-4Pin_3.2x2.5mm", "X1", "20 MHz", 20, YC + 0.825,
                {"1": "+3V3", "2": "GND", "3": "CLK_SRC", "4": "+3V3"})
    r1 = d.part("Resistor_SMD", "R_0603_1608Metric", "R1", "33R", 25, YC, {"1": "CLK_SRC", "2": "CLK"})
    u2 = d.part("Package_SO", "SOIC-8_3.9x4.9mm_P1.27mm", "U2", "MCU", 178.3, YC + 1.905,
                {"1": "CLK", "4": "GND", "8": "+3V3"})
    c1 = d.part("Capacitor_SMD", "C_0603_1608Metric", "C1", "100n", 15, YC + 0.775, {"1": "+3V3", "2": "GND"}, 270)
    c2 = d.part("Capacitor_SMD", "C_0603_1608Metric", "C2", "100n", 186, YC + 0.775, {"1": "+3V3", "2": "GND"}, 270)
    vm = [d.part("Connector_PinHeader_2.54mm", "PinHeader_1x01_P2.54mm_Vertical", ref, "VM", XM, y, {"1": "VM"})["1"]
          for ref, y in (("J2", 4.0), ("J3", H - 4.0))]

    d.track("CLK_SRC", [x1["3"], r1["1"]], w=0.3)
    d.track("CLK", [r1["2"], u2["1"]], w=0.3)
    d.track("+3V3", [c1["1"], x1["4"], x1["1"]])

    if kind == "4layer":  # both supplies on the third layer; the plane below the clock stays whole
        d.plane("GND", G2, "GND plane")
        d.plane("GND", B, "GND bottom")
        d.plane("+3V3", P3, "3V3 plane")
        d.track("VM", vm, layer=P3, w=1.0)
        for x, y in (c1["1"], c2["1"]):
            d.track("+3V3", [(x, y), (x, y - 1.6)])
            d.via("+3V3", x, y - 1.6)
        d.track("+3V3", [u2["8"], c2["1"]])
    else:
        d.track("+3V3", [j1["1"], (8, 9), (c1["1"][0], 9), (c2["1"][0], 9), c2["1"], u2["8"]])
        d.track("+3V3", [(c1["1"][0], 9), c1["1"]])

    if kind == "1layer":  # the ground track runs 10 mm from the clock track
        yg = YC + 10
        d.track("GND", [j1["2"], (8, yg), (c2["2"][0], yg), c2["2"]], w=0.8)
        for p in (c1["2"], x1["2"], u2["4"]):
            d.track("GND", [p, (p[0], yg)], w=0.6)
    else:
        for x, y in (c1["2"], x1["2"], u2["4"], c2["2"]):
            d.track("GND", [(x, y), (x, y + 1.6)])
            d.via("GND", x, y + 1.6)
    if kind in ("2layer", "2layer-slot", "guarded", "faults"):
        d.plane("GND", B, "GND plane")
    if kind == "guarded":
        d.keep_whole(B, r1["2"][0], u2["1"][0], 4.8)
    if kind in ("2layer-slot", "guarded"):
        d.track("VM", vm, layer=B, w=1.0)
    elif kind != "4layer":
        d.track("VM", [vm[0], (W - 4, 4), (W - 4, H - 4), vm[1]], w=1.0)

    if kind == "faults":
        d.track("+3V3", [(60, 9), (60, YC - 0.225), (64, YC - 0.225)], w=0.3)  # touches the clock track
        d.track("GND", [(120, H - 0.05), (130, H - 0.05), (130, H - 1.8)], w=0.3)  # at the edge of the board
        d.via("GND", 130, H - 1.8)
        for t in list(d.b.GetTracks()):  # a piece of the supply track to the chip is missing
            if t.GetNetname() == "+3V3" and t.GetEnd() == mm(c2["1"][0], 9):
                d.b.Delete(t)
        for x0, x1 in ((c1["1"][0], 134), (148, c2["1"][0])):
            d.track("+3V3", [(x0, 9), (x1, 9)])
    d.save()


def main(out):
    os.makedirs(out, exist_ok=True)
    for kind in BOARDS:
        circuit(kind, os.path.join(out, f"clock-{kind}.kicad_pcb"))
        print("saved", kind)


if __name__ == "__main__":
    main(sys.argv[1])

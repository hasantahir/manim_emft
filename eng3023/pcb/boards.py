"""ENG3023 Tutorial 5: the same clock circuit laid out on one, two and four layers, as KiCad boards.

A 20 MHz oscillator X1 drives the clock input of U2 through a series resistor and a 150 mm track, the length of
the conductor in the Lecture 9 problem. A motor supply (VM) has to cross the board between two terminals. Sensor
chips, connectors, indicator lamps and capacitors fill the rest of the board. The parts are the same on every board,
which differ only in how the return current and VM are routed.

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


PINS = {"C": ("Capacitor_SMD", "C_1206_3216Metric"), "R": ("Resistor_SMD", "R_1206_3216Metric"),
        "D": ("LED_SMD", "LED_1206_3216Metric"), "U": ("Package_SO", "SOIC-16W_7.5x10.3mm_P1.27mm"),
        "J": ("Connector_PinHeader_2.54mm", "PinHeader_1x06_P2.54mm_Vertical"), "E": ("Capacitor_SMD", "CP_Elec_6.3x5.8")}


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

    def part(self, lib, name, ref, value, x, y, nets, rot=0, fab=False):
        fp = k.FootprintLoad(f"{FP}/{lib}.pretty", name)
        fp.SetFPID(k.LIB_ID(lib, name))
        fp.SetReference(ref)
        fp.SetValue(value)
        if fab:  # the name goes on the assembly drawing; there is no room for it on the board
            fp.Reference().SetLayer(k.F_Fab)
        self.b.Add(fp)
        fp.SetPosition(mm(x, y))
        fp.SetOrientationDegrees(rot)
        for pad in fp.Pads():
            if pad.GetNumber() in nets:
                pad.SetNet(self.nets[nets[pad.GetNumber()]])
        return {p.GetNumber(): (k.ToMM(p.GetPosition().x), k.ToMM(p.GetPosition().y)) for p in fp.Pads()}

    def net(self, name):
        if name not in self.nets:
            self.nets[name] = k.NETINFO_ITEM(self.b, name)
            self.b.Add(self.nets[name])
        return name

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
        z.SetLocalClearance(k.FromMM(0.25))  # leaves copper between the pins of a connector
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


class Row:
    """A row of ordinary parts between a 3V3 track at y3 and the ground at yg."""

    def __init__(self, d, yc, y3, yg, ground_track, count):
        self.d, self.yc, self.y3, self.yg, self.ground_track, self.count = d, yc, y3, yg, ground_track, count
        self.s = 1 if yg > y3 else -1  # -1: the row is turned by 180 degrees

    def part(self, kind, value, x, y, nets, rot=0):
        """x, y from the centre of the group; pads come back in board coordinates."""
        self.count[kind] = self.count.get(kind, 10) + 1
        ref = f"{'C' if kind == 'E' else kind}{self.count[kind] + (40 if kind == 'E' else 0)}"
        return self.d.part(*PINS[kind], ref, value, self.x + self.s * x, self.yc + self.s * y, nets,
                           rot + (180 if self.s < 0 else 0), fab=True)

    def supply(self, p):
        self.d.track("+3V3", [p, (p[0], self.y3)], w=0.3)

    def ground(self, p):
        if self.ground_track:
            self.d.track("GND", [p, (p[0], self.yg)], w=0.4)
        else:
            self.d.track("GND", [p, (p[0], p[1] + 1.6 * self.s)], w=0.3)
            self.d.via("GND", p[0], p[1] + 1.6 * self.s)

    def chip(self, x, name):
        """A chip with two pull-up resistors, two filter capacitors and an indicator lamp."""
        self.x = x
        n = [self.d.net(f"{name}{i}") for i in range(1, 7)]
        at = lambda pin: 1.27 * (min(pin, 17 - pin) - 4.5)  # height of a pin; 1 to 8 on the left, 9 to 16 on the right
        u = self.part("U", name, 0, 0, {"4": n[0], "5": n[1], "6": n[2], "8": "GND", "11": n[3], "13": n[4], "16": "+3V3"})
        r1 = self.part("R", "10k", -7.6, at(4) - 1.4625, {"1": n[0], "2": "+3V3"}, 90)
        r2 = self.part("R", "10k", -10.1, at(4) - 1.4625, {"1": n[1], "2": "+3V3"}, 90)
        c1 = self.part("C", "1n", -7.6, at(6) + 1.475, {"1": n[2], "2": "GND"}, 270)
        c2 = self.part("C", "1n", 7.6, at(11) + 1.475, {"1": n[3], "2": "GND"}, 270)
        r3 = self.part("R", "1k", 8.56, at(13), {"1": n[4], "2": n[5]})
        led = self.part("D", "LED", 12.5, at(13) + 1.4, {"2": n[5], "1": "GND"}, 90)
        self.d.track(n[0], [u["4"], r1["1"]], w=0.25)
        self.d.track(n[1], [u["5"], (r2["1"][0], u["5"][1]), r2["1"]], w=0.25)
        self.d.track(n[2], [u["6"], c1["1"]], w=0.25)
        self.d.track(n[3], [u["11"], c2["1"]], w=0.25)
        self.d.track(n[4], [u["13"], r3["1"]], w=0.25)
        self.d.track(n[5], [r3["2"], led["2"]], w=0.25)
        for p in (u["16"], r1["2"], r2["2"]):
            self.supply(p)
        for p in (u["8"], led["1"], c1["2"], c2["2"]):
            self.ground(p)

    def lamp(self, x):
        self.x = x
        n = self.d.net(f"LED{len(self.d.nets)}")
        r = self.part("R", "1k", 0, -3.0, {"1": "+3V3", "2": n}, 270)
        led = self.part("D", "LED", 0, 1.8, {"2": n, "1": "GND"}, 90)
        self.supply(r["1"])
        self.d.track(n, [r["2"], led["2"]], w=0.25)
        self.ground(led["1"])

    def capacitor(self, x, kind="C", value="100n"):
        self.x = x
        c = self.part(kind, value, 0, 0, {"1": "+3V3", "2": "GND"}, 270)
        self.supply(c["1"])
        self.ground(c["2"])

    def port(self, x):
        """A six-pin connector: supply, ground and four signals, each with a resistor and a capacitor."""
        self.x = x
        nets = [self.d.net(f"IO{len(self.d.nets)}") for _ in range(4)]
        pins = dict(zip("123456", ["+3V3", *nets, "GND"]))
        j = self.part("J", "sensors", -6.35, 0, pins, 90)
        self.supply(j["1"])
        self.ground(j["6"])
        for i, n in enumerate(nets):
            u = -6.35 + 2.54 * (i + 1)
            r = self.part("R", "10k", u, -4.2, {"1": "+3V3", "2": n}, 270)
            c = self.part("C", "1n", u, 4.2, {"1": n, "2": "GND"}, 270)
            self.supply(r["1"])
            self.d.track(n, [r["2"], c["1"]], w=0.25)
            self.ground(c["2"])


def other_parts(d, ground_track):
    count = {}
    top = Row(d, 16.0, 9.0, 23.0, ground_track, count)
    for x, name in ((42, "SENSE"), (84.9, "AMP"), (114.5, "LIGHT")):
        top.chip(x, name)
    for x in (129.5, 132.1, 149.5, 152.1, 154.7, 157.3):
        top.capacitor(x)
    for x in (67, 162.7, 170.2):
        top.capacitor(x, "E", "47u")
    low = Row(d, 46.0, 54.0, 38.0, ground_track, count)
    for x, name in ((21, "RADIO"), (63.2, "AUDIO"), (117, "FLASH"), (159.2, "DRIVER")):
        low.chip(x, name)
    for x in (41, 88.5, 137):
        low.port(x)
    for x in (76, 78.6, 172, 174.6, 177.2, 179.8):
        low.lamp(x)
    low.capacitor(182.4)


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
        d.track("VM", vm, layer=P3, w=1.5)
        for x, y in (c1["1"], c2["1"]):
            d.track("+3V3", [(x, y), (x, y - 1.6)])
            d.via("+3V3", x, y - 1.6)
        d.track("+3V3", [u2["8"], c2["1"]])
        d.track("+3V3", [(31.9, 9), (170.2, 9)])
        d.track("+3V3", [(16.35, 54), (182.4, 54)])
        for x in (58, 102, 142):
            d.via("+3V3", x, 9)
            d.via("+3V3", x, 54)
    else:
        d.track("+3V3", [j1["1"], (8, 9), (c1["1"][0], 9), (c2["1"][0], 9), c2["1"], u2["8"]])
        d.track("+3V3", [(c1["1"][0], 9), c1["1"]])
        d.track("+3V3", [(8, 9), (4, 9), (4, 54), (182.4, 54)])

    if kind == "1layer":  # the ground track runs 10 mm from the clock track
        yg = YC + 10
        d.track("GND", [j1["2"], (8, yg), (c2["2"][0], yg), c2["2"]], w=0.8)
        for p in (c1["2"], x1["2"], u2["4"]):
            d.track("GND", [p, (p[0], yg)], w=0.6)
        d.track("GND", [u2["4"], (178.3, u2["4"][1]), (178.3, 23), (34.4, 23)], w=0.6)  # feeds the upper row only
    else:
        for x, y in (c1["2"], x1["2"], u2["4"], c2["2"]):
            d.track("GND", [(x, y), (x, y + 1.6)])
            d.via("GND", x, y + 1.6)
    if kind in ("2layer", "2layer-slot", "guarded", "faults"):
        d.plane("GND", B, "GND plane")
    other_parts(d, ground_track=kind == "1layer")
    if kind == "guarded":
        d.keep_whole(B, r1["2"][0], u2["1"][0], 4.8)
    if kind in ("2layer-slot", "guarded"):
        d.track("VM", vm, layer=B, w=1.5)
    elif kind != "4layer":
        d.track("VM", [vm[0], (W - 4, 4), (W - 4, H - 4), vm[1]], w=1.5)

    if kind == "faults":
        d.track("+3V3", [(60, 9), (60, YC - 0.225), (64, YC - 0.225)], w=0.3)  # touches the clock track
        d.track("GND", [(120, H - 0.05), (130, H - 0.05), (130, H - 1.8)], w=0.5)  # at the edge of the board
        d.via("GND", 130, H - 1.8)
        for t in list(d.b.GetTracks()):  # a piece of the supply track to the chip is missing
            if t.GetNetname() == "+3V3" and t.GetEnd() == mm(c2["1"][0], 9):
                d.b.Delete(t)
        for x0, x1 in ((c1["1"][0], 135), (146.5, c2["1"][0])):
            d.track("+3V3", [(x0, 9), (x1, 9)])
    d.save()


def main(out):
    os.makedirs(out, exist_ok=True)
    for kind in BOARDS:
        circuit(kind, os.path.join(out, f"clock-{kind}.kicad_pcb"))
        print("saved", kind)


if __name__ == "__main__":
    main(sys.argv[1])

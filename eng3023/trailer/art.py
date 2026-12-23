"""Pictures that are drawn, not photographed, and used as surface textures by materials.py: the circuit board
artwork, the quantum chip, the printing on parts and cables, and the laptop screen.

    python art.py /tmp/art        writes them all as PNG files, to look at

Every function returns 8-bit grey or BGR arrays; masks are white where the material is present."""

import sys
from collections import deque

import cv2
import numpy as np

FONT = cv2.FONT_HERSHEY_SIMPLEX  # a stroke font, as the silkscreen of a real board


def text(img, s, xy, size, col=255, thick=None, centre=True, angle=0):
    """Stroke text with capital height `size` in pixels, centred on xy."""
    k = size / 21.0
    thick = thick or max(1, int(round(size / 7)))
    (w, h), _ = cv2.getTextSize(s, FONT, k, thick)
    if angle:
        pad = np.zeros((h + 4 * thick + 8, w + 4 * thick + 8), np.uint8)
        cv2.putText(pad, s, (2 * thick + 4, h + 2 * thick + 2), FONT, k, 255, thick, cv2.LINE_AA)
        pad = np.rot90(pad, angle // 90)
        y, x = int(xy[1] - pad.shape[0] / 2), int(xy[0] - pad.shape[1] / 2)
        y0, x0 = max(y, 0), max(x, 0)
        part = img[y0:y + pad.shape[0], x0:x + pad.shape[1]]
        np.maximum(part, pad[y0 - y:y0 - y + part.shape[0], x0 - x:x0 - x + part.shape[1]], out=part)
        return
    x = xy[0] - w / 2 if centre else xy[0]
    cv2.putText(img, s, (int(x), int(xy[1] + h / 2)), FONT, k, col, thick, cv2.LINE_AA)


# ---------------------------------------------------------------------------------------- circuit board
class Board:
    """Artwork of a W x H cm board, `ppc` pixels per cm: copper, bare pads and silkscreen. The nets are routed on a
    1 mm grid (45 degree corners) by breadth-first search, clear of each other and of the main trace."""

    def __init__(self, W, H, keep, parts, ppc=240, seed=5, nets=170, clear=0.42):
        self.W, self.H, self.ppc = W, H, ppc
        self.shape = (int(H * ppc), int(W * ppc))
        self.copper, self.pads, self.silk, self.holes = (np.zeros(self.shape, np.uint8) for _ in range(4))
        self.pitch = 0.1
        self.nx, self.ny = int(W / self.pitch) - 5, int(H / self.pitch) - 5
        self.busy = np.zeros((self.nx, self.ny), bool)
        X, Y = np.meshgrid(*(self.pos(np.arange(n), k) for k, n in enumerate((self.nx, self.ny))), indexing="ij")
        self.X, self.Y = X, Y
        for p in keep:
            self.busy |= np.hypot(X - p[0], Y - p[1]) < clear
        rng = np.random.default_rng(seed)
        ends = []
        for x, y, w, h, kind, name in parts:
            ends += self.part(x, y, w, h, kind, name)
        self.route(rng, ends, nets)
        self.dress(keep)

    def pos(self, i, axis):
        n = (self.nx, self.ny)[axis]
        return (i - (n - 1) / 2) * self.pitch

    def cell(self, x, y):
        return int(round(x / self.pitch + (self.nx - 1) / 2)), int(round(y / self.pitch + (self.ny - 1) / 2))

    def px(self, x, y):
        return (x + self.W / 2) * self.ppc, (self.H / 2 - y) * self.ppc

    def rect(self, img, x, y, w, h, col=255, thick=-1):
        a, b = self.px(x - w / 2, y + h / 2), self.px(x + w / 2, y - h / 2)
        cv2.rectangle(img, tuple(int(round(v)) for v in a), tuple(int(round(v)) for v in b), col, thick, cv2.LINE_AA)

    def line(self, img, pts, w, col=255):
        q = np.array([self.px(*p) for p in pts])
        cv2.polylines(img, [np.round(q * 16).astype(np.int32)], False, col, max(1, int(round(w * self.ppc))), cv2.LINE_AA, 4)

    def disc(self, img, x, y, r, col=255):
        q = self.px(x, y)
        cv2.circle(img, (int(round(q[0] * 16)), int(round(q[1] * 16))), int(round(r * self.ppc * 16)), col, -1, cv2.LINE_AA, 4)

    def part(self, x, y, w, h, kind, name):
        """Pads and outline of one part; returns the grid points where its nets can start."""
        ends = []
        lw = max(2, int(0.014 * self.ppc))
        if kind == "ic":  # leads on the two long sides
            for i in range(pins := int(w / 0.18)):
                for s in (-1, 1):
                    px, py = x + (i - (pins - 1) / 2) * 0.18, y + s * (h / 2 + 0.14)
                    self.rect(self.pads, px, py, 0.1, 0.3)
                    ends.append((px, py + s * 0.24))
                    self.line(self.copper, [(px, py), ends[-1]], 0.035)
            for s in (-1, 1):
                self.line(self.silk, [(x + s * (w / 2 + 0.08), y - h / 2), (x + s * (w / 2 + 0.08), y + h / 2)], lw / self.ppc)
            self.disc(self.silk, x - w / 2 - 0.17, y - h / 2 - 0.1, 0.045)
            text(self.silk, name, self.px(x + w / 2 + 0.36, y), 0.13 * self.ppc, angle=90)
        else:  # two-terminal part
            for s in (-1, 1):
                self.rect(self.pads, x + s * w * 0.46, y, 0.15, h * 1.25)
                ends.append((x + s * (w * 0.46 + 0.16), y))
                self.line(self.copper, [(x + s * w * 0.46, y), ends[-1]], 0.035)
            self.rect(self.silk, x, y, w * 1.75, h * 2.1, thick=lw)
            text(self.silk, name, self.px(x, y + h * 1.05 + 0.13), 0.1 * self.ppc)
        gx, gy = np.abs(self.X - x) < w / 2 + (0.1 if kind == "ic" else 0.14), np.abs(self.Y - y) < h / 2 + (0.36 if kind == "ic" else 0.1)
        self.busy |= gx & gy
        return ends

    def route(self, rng, ends, nets):
        for sx in (-1, 1):  # mounting holes
            for sy in (-1, 1):
                self.busy |= np.hypot(self.X - sx * (self.W / 2 - 0.55), self.Y - sy * (self.H / 2 - 0.55)) < 0.45
        pins = {self.cell(*e): e for e in ends}
        pins = {c: e for c, e in pins.items() if 0 <= c[0] < self.nx and 0 <= c[1] < self.ny}
        for c in pins:
            self.busy[c] = False
        todo = list(pins)
        rng.shuffle(todo)
        self.nets = 0
        for a in [tuple(c) for c in todo] + [None] * 400:
            if self.nets >= nets:
                break
            if a is None:  # a net between two layers: starts and ends at a via
                a = (int(rng.integers(2, self.nx - 2)), int(rng.integers(2, self.ny - 2)))
                if self.busy[a[0] - 1:a[0] + 2, a[1] - 1:a[1] + 2].any() or a in pins:
                    continue
            if self.busy[a]:
                continue
            for _ in range(8):  # end: another free pin or a via
                if a in pins and rng.random() < 0.4:
                    free = [c for c in pins if c != a and not self.busy[c]]
                    end = min(free, key=lambda c: abs(np.hypot(c[0] - a[0], c[1] - a[1]) - rng.uniform(6, 40))) if free else None
                else:
                    end = tuple(int(v) for v in np.clip(np.array(a) + rng.integers(-26, 27, 2), 1, [self.nx - 2, self.ny - 2]))
                    if self.busy[end[0] - 1:end[0] + 2, end[1] - 1:end[1] + 2].any() or end in pins or max(abs(end[0] - a[0]), abs(end[1] - a[1])) < 5:
                        continue
                path = self.search(a, end, pins) if end else None
                if path:
                    break
            else:
                continue
            for c in path:
                self.busy[c] = True
            pts = [(self.pos(c[0], 0), self.pos(c[1], 1)) for c in path]
            w = rng.choice([0.03, 0.03, 0.045])
            self.line(self.copper, ([pins[a]] if a in pins else []) + pts + ([pins[end]] if end in pins else []), w)
            for c, q in ((a, pts[0]), (end, pts[-1])):
                if c not in pins:
                    self.via(*q)
            self.nets += 1

    def search(self, a, end, pins):
        """Shortest path on the grid that prefers to go straight on, or None."""
        steps = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
        prev, q = {a: None}, deque([a])
        while q:
            c = q.popleft()
            last = prev[c]
            for s in steps if last is None else sorted(steps, key=lambda s: s != (c[0] - last[0], c[1] - last[1])):
                n = (c[0] + s[0], c[1] + s[1])
                if n in prev or not (0 <= n[0] < self.nx and 0 <= n[1] < self.ny) or self.busy[n] or n in pins and n != end:
                    continue
                if s[0] and s[1] and (self.busy[c[0] + s[0], c[1]] or self.busy[c[0], c[1] + s[1]]):
                    continue  # keep clear of corners
                prev[n] = c
                if n == end:
                    path = [n]
                    while prev[path[-1]] is not None:
                        path.append(prev[path[-1]])
                    return path[::-1]
                q.append(n)
        return None

    def via(self, x, y, r=0.062):
        self.disc(self.copper, x, y, r)
        self.disc(self.holes, x, y, 0.45 * r)

    def dress(self, keep):
        """Mounting holes, edge line, stitching vias, name and revision."""
        for sx in (-1, 1):
            for sy in (-1, 1):
                x, y = sx * (self.W / 2 - 0.55), sy * (self.H / 2 - 0.55)
                self.disc(self.pads, x, y, 0.3)
                self.disc(self.holes, x, y, 0.17)
        for x in np.arange(-self.W / 2 + 1.2, self.W / 2 - 1.1, 0.38):
            for s in (-1, 1):
                self.via(x, s * (self.H / 2 - 0.16), 0.05)
        text(self.silk, "MOTOR CONTROLLER", self.px(-self.W / 2 + 3.1, -self.H / 2 + 0.52), 0.22 * self.ppc)
        text(self.silk, "10 MHz CLOCK", self.px(self.W / 2 - 2.6, -self.H / 2 + 0.52), 0.16 * self.ppc)

    def image(self):
        """BGR preview."""
        w = lambda a: a[..., None].astype(float) / 255
        out = np.full((*self.shape, 3), (42, 66, 16), float)
        out = out * (1 - w(self.copper)) + w(self.copper) * (62, 112, 30)
        out = out * (1 - w(self.pads)) + w(self.pads) * (110, 190, 230)
        out = out * (1 - w(self.silk)) + w(self.silk) * (235, 240, 240)
        return (out * (1 - w(self.holes))).astype(np.uint8)


# ---------------------------------------------------------------------------------------- quantum chip
def quantum_chip(n=5, size=2000):
    """Metal film (white) of an n x n qubit chip: two pads per qubit, a folded resonator each, feed lines and
    launch pads at the edge. Drawn, not a mask of a real chip."""
    a = np.full((size, size), 255, np.uint8)
    cell = size * 0.8 / n
    m = size * 0.1

    def slot(pts, w=5, gap=8, col=0):
        q = np.round(np.array(pts) * 16).astype(np.int32)
        cv2.polylines(a, [q], False, 0, w + 2 * gap, cv2.LINE_AA, 4)
        cv2.polylines(a, [q], False, 255, w, cv2.LINE_AA, 4)

    for i in range(n):  # feed line above each row
        y = m + (i + 0.07) * cell
        slot([(m * 0.45, y), (size - m * 0.45, y)], 13, 9)
        for x in (m * 0.42, size - m * 0.42):
            cv2.rectangle(a, (int(x - 38), int(y - 34)), (int(x + 38), int(y + 34)), 0, -1)
            cv2.rectangle(a, (int(x - 26), int(y - 22)), (int(x + 26), int(y + 22)), 255, -1)
    for i in range(n):
        for j in range(n):
            x0, y0 = m + j * cell, m + i * cell
            # folded quarter-wave resonator
            pts, x1, x2 = [], x0 + 0.2 * cell, x0 + 0.8 * cell
            for k in range(4):
                y = y0 + (0.16 + 0.095 * k) * cell
                pts += [(x1, y), (x2, y)] if k % 2 == 0 else [(x2, y), (x1, y)]
            slot(pts + [(x1, y0 + 0.52 * cell), (x0 + 0.5 * cell, y0 + 0.52 * cell), (x0 + 0.5 * cell, y0 + 0.57 * cell)], 9, 10)
            # qubit: two rectangular pads in a pocket, joined by the junction
            p = lambda u, v: (int(x0 + u * cell), int(y0 + v * cell))
            cv2.rectangle(a, p(0.2, 0.6), p(0.8, 0.94), 0, -1)
            for s in (0.25, 0.54):
                cv2.rectangle(a, p(s, 0.65), p(s + 0.21, 0.89), 255, -1)
            cv2.line(a, p(0.46, 0.77), p(0.54, 0.77), 255, 7, cv2.LINE_AA)
    return cv2.resize(a, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)


# ---------------------------------------------------------------------------------------- printing
def label(lines, w, h, ppu, frame=False, align="centre", dot=False):
    """Printed or laser-marked text, h x w units at ppu pixels per unit. lines: (text, height, y from the centre)."""
    a = np.zeros((int(h * ppu), int(w * ppu)), np.uint8)
    for s, size, y in lines:
        x = a.shape[1] / 2 if align == "centre" else 0.06 * a.shape[1]
        text(a, s, (x, a.shape[0] / 2 - y * ppu), size * ppu, centre=align == "centre")
    if dot:
        cv2.circle(a, (int(0.09 * a.shape[1]), int(a.shape[0] - 0.09 * a.shape[1])), int(0.035 * a.shape[1]), 255, -1, cv2.LINE_AA)
    if frame:
        cv2.rectangle(a, (3, 3), (a.shape[1] - 4, a.shape[0] - 4), 255, 3)
    return a


def cable_print(length=9.0, ppu=130, height=0.3):
    """Printing along a cable jacket, repeated every `length` units."""
    a = np.zeros((int(1.0 * ppu), int(length * ppu)), np.uint8)
    y = a.shape[0] / 2
    text(a, "MOTOR LEAD    3 x 2.5 mm", (0.06 * a.shape[1], y), height * ppu, thick=4, centre=False)
    text(a, "2", (0.62 * a.shape[1], y - 0.13 * ppu), 0.55 * height * ppu, thick=3, centre=False)
    text(a, "450/750 V", (0.69 * a.shape[1], y), height * ppu, thick=4, centre=False)
    return a


def screen(w=970, h=590):
    """Laptop screen: a file copy window over a dark desktop (BGR)."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    a = np.zeros((h, w, 3), np.float32)
    g = 0.5 + 0.5 * np.sin(x / 190 + 1.6 * np.sin(y / 150))
    for k, (lo, hi) in enumerate(((70, 150), (38, 96), (20, 44))):
        a[..., k] = lo + (hi - lo) * g * (1 - 0.5 * y / h)
    a = a.astype(np.uint8)
    cv2.rectangle(a, (0, h - 34), (w, h), (28, 24, 22), -1)
    for i in range(7):
        cv2.rectangle(a, (340 + 44 * i, h - 27), (362 + 44 * i, h - 7), ((190, 150, 90), (90, 180, 235), (150, 200, 120))[i % 3], -1)
    cv2.rectangle(a, (190, 120), (780, 420), (246, 244, 242), -1)
    cv2.rectangle(a, (190, 120), (780, 162), (222, 216, 210), -1)
    text(a, "Copying to USB 3.0 drive", (330, 142), 18, (60, 52, 46), 2)
    for i in range(3):
        cv2.rectangle(a, (230, 200 + 62 * i), (740, 218 + 62 * i), (214, 208, 202), -1)
        cv2.rectangle(a, (230, 200 + 62 * i), (230 + (510, 300, 90)[i], 218 + 62 * i), (200, 140, 40), -1)
    return a


def motor_board():
    """Board of the `trace` and `ret` shots: (Board, parts). The main trace is timeline-independent geometry."""
    import geometry as G

    return Board(19, 9, G.resample(G.TRACE, 300)[0], G.PARTS), G.PARTS


if __name__ == "__main__":
    import os

    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    b, _ = motor_board()
    print("nets routed:", b.nets)
    cv2.imwrite(f"{out}/board.png", b.image())
    cv2.imwrite(f"{out}/chip.png", quantum_chip())
    cv2.imwrite(f"{out}/cable.png", cable_print())
    cv2.imwrite(f"{out}/screen.png", screen())

"""Return current of the clock track in the ground plane of the 2layer and 2layer-slot boards (boards.py).

Model: the plane is a thin copper sheet (35 um) divided into square cells, each with its resistance and its partial
inductances to every other cell (PEEC, magnetoquasistatic, no displacement current, no capacitance). The track is
a filament 1.6 mm above it carrying 1 A. The unknowns are the mesh currents, so continuity holds exactly; the
convolution with the inductance kernel uses the FFT. The motor supply track inside the slot is left out.

    python3 return_current.py          loop inductance and current spread, for the numbers on the slides
    solve(freq, slot)                  current density (Jx, Jy) in A per cell, for the figures and videos
"""

import math

import numpy as np

MU = 4e-7 * math.pi
RS = 1 / (5.8e7 * 35e-6)  # ohm per square
X0, Y0, WP, HP = 1.0, 0.5, 193, 59  # plane of boards.py: corner and size (mm), on the 1 mm grid of the slot
D = 1.0  # cell (mm)
NX, NY = int(WP / D), int(HP / D)
HT = 1.6  # height of the track (mm)
PATH = ((21.0, 31.5), (21.0, 28.0), (176.0, 28.0), (176.0, 33.5))  # ground via, clock track, ground via (mm)
SLOT = (99.0, 101.0, 2.5, 57.5)  # x and y limits of the cut made by the motor supply track (mm)


def _kernel(nx, ny):
    """Partial inductance (H) between two square cells, for all offsets."""
    x, y = np.meshgrid(np.arange(-nx + 1, nx), np.arange(-ny + 1, ny))
    r = np.hypot(x, y)
    with np.errstate(divide="ignore"):
        g = 1 / r
    s = (np.arange(12) + 0.5) / 12
    a, b = np.meshgrid(s, s)
    for j, i in zip(*np.where(r < 3.5)):
        if x[j, i] or y[j, i]:
            dx = x[j, i] + a.ravel()[:, None] - a.ravel()[None]
            dy = y[j, i] + b.ravel()[:, None] - b.ravel()[None]
            g[j, i] = np.mean(1 / np.hypot(dx, dy)) if r[j, i] > 1.5 else np.mean(
                1 / np.sqrt(dx**2 + dy**2 + (0.3 / 12) ** 2))
    g[r == 0] = 4 * math.log(1 + math.sqrt(2)) + 4 / 3 * (1 - math.sqrt(2))
    return MU / (4 * math.pi) * 1e-3 * D * g


class Conv:
    def __init__(self, ny, nx):
        self.s = (3 * ny, 3 * nx)
        self.o = (ny, nx)
        self.k = np.fft.rfft2(_kernel(nx, ny), self.s)

    def __call__(self, a):
        def real(v):
            f = np.fft.irfft2(np.fft.rfft2(v, self.s) * self.k, self.s)
            return f[self.o[0] - 1:2 * self.o[0] - 1, self.o[1] - 1:2 * self.o[1] - 1]
        return real(a.real) + 1j * real(a.imag) if np.iscomplexobj(a) else real(a)


def _filament(p, q, x, y, z):
    """Integral of dl'/r along the segment p-q seen from the points (x, y) at a distance z below (mm / mm)."""
    p, q = np.array(p), np.array(q)
    n = np.linalg.norm(q - p)
    u = (q - p) / n
    s = (x - p[0]) * u[0] + (y - p[1]) * u[1]
    rho = np.sqrt(np.maximum((x - p[0]) ** 2 + (y - p[1]) ** 2 - s**2, 0) + z**2)
    return u, np.arcsinh((n - s) / rho) + np.arcsinh(s / rho)


def _emf(x, y, axis):
    """Partial inductance (H) between the track and the branches centred at (x, y) along `axis`."""
    out = 0
    for p, q in zip(PATH, PATH[1:]):
        for d in (-0.33 * D, 0.0, 0.33 * D):
            u, f = _filament(p, q, x + (d if axis else 0), y + (0 if axis else d), HT)
            out = out + u[axis] * f / 3
    return MU / (4 * math.pi) * 1e-3 * D * out


def solve(freq, slot=False):
    """Return (Jx, Jy, L): branch currents (A per cell) on the grid and the loop inductance (H), for 1 A."""
    xb, yb = np.meshgrid(X0 + (np.arange(NX) + 0.5) * D, Y0 + np.arange(NY + 1) * D)  # x branches
    xc, yc = np.meshgrid(X0 + np.arange(NX + 1) * D, Y0 + (np.arange(NY) + 0.5) * D)  # y branches
    cx, cy = Conv(NY + 1, NX), Conv(NY, NX + 1)
    w = 2 * math.pi * freq
    xm, ym = np.meshgrid(X0 + (np.arange(NX) + 0.5) * D, Y0 + (np.arange(NY) + 0.5) * D)
    hole = (xm > SLOT[0]) & (xm < SLOT[1]) & (ym > SLOT[2]) & (ym < SLOT[3]) if slot else np.zeros_like(xm, bool)

    def branches(m):  # mesh currents, anticlockwise with y down the page, to branch currents
        return np.diff(np.pad(m, ((1, 1), (0, 0))), axis=0), -np.diff(np.pad(m, ((0, 0), (1, 1))), axis=1)

    def mesh(vx, vy):
        return -np.diff(vx, axis=0) + np.diff(vy, axis=1)

    def merge(v):  # inside the slot there is no copper, so all its meshes carry one current
        if slot:
            v = v.copy()
            v[hole] = v[hole].mean()
        return v

    def z(ix, iy):
        return RS * ix + 1j * w * cx(ix), RS * iy + 1j * w * cy(iy)

    # base flow: back along the grid from the ground via at U2 to the one at X1, by way of the end of the slot
    ix0, iy0 = np.zeros((NY + 1, NX)), np.zeros((NY, NX + 1))
    (xa, ya), (xz, yz) = PATH[0], PATH[-1]
    ia, ja, iz, jz = (int(round(v / D)) for v in (xa - X0, ya - Y0, xz - X0, yz - Y0))
    row = 1
    iy0[row:jz, iz] = -1
    ix0[row, ia:iz] = -1
    iy0[row:ja, ia] = 1
    tx, ty = _emf(xb, yb, 0), _emf(xc, yc, 1)
    vx, vy = z(ix0, iy0)
    rhs = merge(-mesh(vx + 1j * w * tx, vy + 1j * w * ty))

    def op(m):
        return merge(mesh(*z(*branches(m))))

    m = np.zeros_like(rhs)
    r = rhs.copy()
    p = r.copy()
    rr = np.sum(r * r)
    for it in range(4000):
        q = op(p)
        a = rr / np.sum(p * q)
        m += a * p
        r -= a * q
        if np.linalg.norm(r) < 1e-6 * np.linalg.norm(rhs):
            break
        new = np.sum(r * r)
        p = r + new / rr * p
        rr = new
    ix, iy = branches(m)
    ix, iy = ix + ix0, iy + iy0
    length = sum(math.dist(p, q) for p, q in zip(PATH, PATH[1:]))
    wt = 0.335
    own = MU / (2 * math.pi) * length * 1e-3 * (math.log(2 * length / wt) + 0.5)
    cross = np.sum(ix * tx) + np.sum(iy * ty)
    plane = np.sum(ix.conj() * cx(ix)) + np.sum(iy.conj() * cy(iy))
    return ix, iy, float((own + 2 * cross.real + plane.real)), it


if __name__ == "__main__":
    for f in (1e3, 5e4, 1e6, 1e8):
        for s in (False, True):
            ix, iy, ind, it = solve(f, s)
            col = np.abs(ix[:, NX // 4].real)
            y = Y0 + np.arange(NY + 1) * D
            near = col[np.abs(y - 28) <= 4.8].sum() / col.sum()
            print(f"{f:9.0f} Hz  slot={s!s:5}  L = {ind * 1e9:6.1f} nH  within 3h of the track: {near:4.0%}  ({it} it)")

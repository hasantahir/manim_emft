"""Radio noise from a satellite constellation: the numbers behind Tutorial 6.

Every satellite is treated as an isotropic source that just meets the CISPR 32
Class B limit, 30 dB(uV/m) at 10 m in a 120 kHz bandwidth. Its flux density
falls as 1/d^2. The total at the ground is compared with the threshold of
Rec. ITU-R RA.769-2 for the 150.05-153 MHz radio astronomy band,
-259 dB(W/m^2/Hz), which assumes a receiving gain of 0 dBi.

Two estimates of the total are printed:
  uniform   satellites spread evenly over a sphere (the formula on the slides)
  inclined  random circular orbits inclined at 53 degrees, seen from 53 N,
            where such orbits crowd together

    python3 eng3023/satellites/constellation.py

Di Vruno et al. (A&A 676, A75, 2023) simulate the same 4408 satellites with a
real antenna pattern and a 98th-percentile criterion. They find that each
satellite must stay below 11.7 dB(uV/m), stricter than both estimates here.
"""
import numpy as np

ETA = 376.73            # ohm
JY = 1e-26              # W/m^2/Hz
R = 6371.0              # km, Earth radius
THRESHOLD = 10**-25.9   # W/m^2/Hz, RA.769-2 Table 1, 151.525 MHz
B = 120e3               # Hz, CISPR measuring bandwidth


def flux(e_db, d):
    """Flux density in W/m^2/Hz at d metres, for e_db dB(uV/m) at 10 m."""
    e = 1e-6 * 10**(e_db / 20)
    return e**2 / ETA / B * (10 / d)**2


def visible(n, h):
    """Mean number above the horizon, for n satellites at height h km."""
    return n * h / (2 * (R + h))


def overhead_equivalent(n, h):
    """How many satellites directly overhead would give the same total."""
    rs = R + h
    return n * h**2 / (4 * R * rs) * np.log((rs**2 - R**2) / h**2)


def inclined(n, h, inc=53.0, lat=53.0, trials=1000, seed=1):
    """(visible, overhead equivalent) for random orbits, by Monte Carlo."""
    rng = np.random.default_rng(seed)
    rs, i, la = R + h, np.radians(inc), np.radians(lat)
    obs = R * np.array([np.cos(la), 0, np.sin(la)])
    u, node = rng.uniform(0, 2 * np.pi, (2, trials * n))
    p = rs * np.stack([
        np.cos(node) * np.cos(u) - np.sin(node) * np.sin(u) * np.cos(i),
        np.sin(node) * np.cos(u) + np.cos(node) * np.sin(u) * np.cos(i),
        np.sin(u) * np.sin(i)], axis=1)
    up = p @ obs > R**2
    d2 = ((p[up] - obs)**2).sum(axis=1)
    return up.sum() / trials, (h**2 / d2).sum() / trials


def report(name, seen, equivalent, h):
    total = equivalent * flux(30, h * 1e3)
    over = 10 * np.log10(total / THRESHOLD)
    print(f"{name:22s} visible {seen:5.0f}  as if overhead {equivalent:5.1f}"
          f"  total {total / JY:5.1f} Jy  {over:+5.1f} dB  each below {30 - over:4.1f} dB(uV/m)")


if __name__ == "__main__":
    n, h = 4408, 550.0
    print(f"threshold              {THRESHOLD / JY:.2f} Jy")
    print(f"one satellite, 550 km  {flux(30, h * 1e3) / JY:.2f} Jy")
    print(f"same product at 10 m   {10 * np.log10(flux(30, 10) / THRESHOLD):.0f} dB over the threshold")
    report("uniform, 550 km", visible(n, h), overhead_equivalent(n, h), h)
    report("uniform, 1100 km", visible(n, 2 * h), overhead_equivalent(n, 2 * h), 2 * h)
    report("inclined 53, 550 km", *inclined(n, h), h)

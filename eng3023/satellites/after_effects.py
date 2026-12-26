"""What satellites leave behind in telescope images: two simulated illustrations for Tutorial 6.

radio     One minute of data from 60 antennas spread over 1.4 km, at 151 MHz. Three 100 Jy satellites at 550 km
          cross the 8 x 8 degree field. Their signal at every pair of antennas is computed from the exact
          distances and averaged over the minute. The sky sources are drawn as they look after the
          usual correction for the shape of the array. Panels: without satellites; with them; with every
          second that had a satellite in the field deleted (fewer data, more noise).
optical   One 30 s exposure of a 3.5 degree field of invented stars and galaxies. Satellites cross at 0.79
          degrees per second. Panels: without; with four trails; with the trails masked.

    python3 eng3023/satellites/after_effects.py OUTDIR      (needs numpy, scipy, matplotlib and LaTeX)

Nothing here is an observation. Brightnesses are chosen to be typical, not fitted to one telescope.
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.ndimage import gaussian_filter

plt.rcParams.update({"text.usetex": True, "font.family": "serif", "font.size": 17,
                     "text.latex.preamble": r"\usepackage{lmodern}\usepackage[T1]{fontenc}"})
LAM, H, RATE = 1.98, 550e3, 0.79  # m, m, degrees per second overhead


def radio(n=280, half=4.0, seconds=60, seed=5):
    rng = np.random.default_rng(seed)
    r, a = 700 * np.sqrt(rng.uniform(0, 1, 60)), rng.uniform(0, 2 * np.pi, 60)
    ant = np.stack([r * np.cos(a), r * np.sin(a)], 1)
    i, j = np.triu_indices(60, 1)
    u = (ant[i] - ant[j]) / LAM  # baselines in wavelengths
    x = np.radians(np.linspace(-half, half, n))
    ex, ey = np.exp(2j * np.pi * np.outer(u[:, 0], x)), np.exp(2j * np.pi * np.outer(u[:, 1], x))
    # ---- satellites: exact distance to every antenna, averaged over the minute
    vis, busy = np.zeros(len(i), complex), np.zeros(seconds, bool)
    dt = 0.01
    for t0, miss, az in ((14.0, 0.9, 24.0), (31.0, -1.7, 101.0), (47.0, -0.4, 155.0)):
        ca, sa = np.cos(np.radians(az)), np.sin(np.radians(az))
        for t in np.arange(t0 - 6.5, t0 + 6.5, dt):
            s = RATE * (t - t0)
            px, py = s * ca - miss * sa, s * sa + miss * ca
            if max(abs(px), abs(py)) > half + 0.6:
                continue
            busy[int(t)] = True
            p = H * np.tan(np.radians([px, py]))
            d = np.sqrt(((p - ant) ** 2).sum(1) + H ** 2)
            vis += 100 * np.exp(-2j * np.pi * (d[j] - d[i]) / LAM) * dt / seconds
    sat = np.real(ey.T @ (vis[:, None] * ex)) / len(i)  # Jy per beam; rows are y
    # ---- sky sources, drawn with a round beam
    beam = np.degrees(LAM / 1400) * 1.0
    pix = 2 * half / (n - 1)
    sky = np.zeros((n, n))
    for _ in range(70):
        f = 0.12 * (1 - rng.uniform()) ** (-1 / 1.3)
        sky[rng.integers(4, n - 4), rng.integers(4, n - 4)] += min(f, 3.0)
    s = beam / 2.355 / pix
    sky = gaussian_filter(sky, s) * 2 * np.pi * s ** 2
    noise = gaussian_filter(rng.normal(size=(n, n)), s)
    noise *= 0.02 / noise.std()
    left = 1 - busy.mean()
    print(f"radio: satellites add up to {sat.max():.2f} Jy per beam, rms {sat.std() * 1e3:.0f} mJy; "
          f"{100 * (1 - left):.0f}% of the minute deleted, noise x {left ** -0.5:.2f}")
    return [sky + noise, sky + noise + sat, sky + noise * left ** -0.5], half, (-0.06, 0.45), left


def optical(n=900, half=1.75, seed=8):
    rng = np.random.default_rng(seed)
    pix = 2 * half / n
    im = np.zeros((n, n))
    y, x = np.mgrid[0:n, 0:n]
    for _ in range(900):  # stars
        im[rng.integers(n), rng.integers(n)] += min(3.0 * (1 - rng.uniform()) ** (-1 / 0.9), 900)
    im = 0.72 * gaussian_filter(im, 1.1) + 0.28 * gaussian_filter(im, 3.0)
    for _ in range(26):  # galaxies
        cx, cy, a, q, th, f = *rng.uniform(40, n - 40, 2), rng.uniform(4, 13), rng.uniform(0.3, 0.9), rng.uniform(0, np.pi), rng.uniform(0.4, 1.5)
        dx, dy = x - cx, y - cy
        rr = np.hypot(dx * np.cos(th) + dy * np.sin(th), (dy * np.cos(th) - dx * np.sin(th)) / q)
        im += f * np.exp(-rr / a * 1.7)
    im += rng.normal(0, 0.05, (n, n))
    trail, mask = np.zeros((n, n)), np.zeros((n, n), bool)
    for miss, az, f in ((0.55, 18.0, 2.6), (-0.35, 32.0, 1.5), (-1.0, 158.0, 2.0), (0.1, 97.0, 1.2)):
        t = np.radians(az)
        d = np.abs((y - n / 2) * np.cos(t) - (x - n / 2) * np.sin(t) - miss / pix)
        trail += f * (np.exp(-0.5 * (d / 2.0) ** 2) + 0.05 * np.exp(-d / 14))
        mask |= d < 16
    print(f"optical: a satellite crosses the field in {2 * half / RATE:.1f} s; {100 * mask.mean():.0f}% of the pixels masked")
    return [im, im + trail, np.where(mask, np.nan, im + trail)], half, (-0.12, 1.9), 1 - mask.mean()


def draw(panels, half, clim, titles, xlabel, path):
    fig, ax = plt.subplots(1, 3, figsize=(15.6, 5.75))
    cm = plt.get_cmap("gray").copy()
    cm.set_bad("#EF8F00")
    for a, im, t in zip(ax, panels, titles):
        a.imshow(im, origin="lower", extent=(-half, half, -half, half), cmap=cm, vmin=clim[0], vmax=clim[1], interpolation="nearest")
        a.set_title(t, fontsize=22, pad=10)
        a.set_xlabel(xlabel)
        a.tick_params(length=4)
    for a in ax[1:]:
        a.set_yticklabels([])
    fig.tight_layout(w_pad=1.6)
    fig.savefig(path, dpi=130, transparent=True)
    plt.close(fig)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    p, h, c, left = radio()
    draw(p, h, c, ["No satellites", "Three satellites in one minute", rf"Spoiled seconds deleted: {100 * left:.0f}\% left"],
         "degrees", f"{out}/after-radio.png")
    p, h, c, left = optical()
    draw(p, h, c, ["No satellites", "Four satellites in 30 seconds", rf"Trails masked: {100 * left:.0f}\% left"],
         "degrees", f"{out}/after-optical.png")

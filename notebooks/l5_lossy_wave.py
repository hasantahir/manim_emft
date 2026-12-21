# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""ENG3023 Lecture 5: a plane wave in a lossy medium.

Interactive companion to the slides "A Plane Wave in a Lossy Medium",
"Seawater Changes Class" and "Skin Depth in a Good Conductor".
Run locally with `marimo run notebooks/l5_lossy_wave.py`, or open the
WebAssembly export in a browser (no install). Add `?embed` to the URL for the
compact view used inside the Slidev decks.
"""

import marimo

__generated_with = "0.26.1"
app = marimo.App(
    width="medium",
    app_title="ENG3023 L5 · Plane wave in a lossy medium",
)


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    E_COL, H_COL, INK, GREY = "#C62828", "#1565C0", "#1A1A1A", "#9E9E9E"
    EPS0, MU0 = 8.854e-12, 4e-7 * np.pi
    return EPS0, E_COL, GREY, H_COL, INK, MU0, mo, np, plt


@app.cell
def _(mo):
    # `?embed` in the URL: compact layout for a slide, no page chrome.
    embed = "embed" in mo.query_params()
    embed_css = mo.Html(
        "<style>[data-testid=watermark],[data-testid=notebook-actions-dropdown]{display:none!important}"
        "#App>div{padding:0 .25rem!important}#App .m-auto{max-width:none!important;min-width:0!important;"
        "padding-bottom:0!important}#App{overflow:hidden!important}.marimo-cell{margin:0!important}"
        "body,#App{background:transparent!important}</style>"
    )
    return embed, embed_css


@app.cell
def _(embed, mo):
    mo.md(r"""
    ## A plane wave in a lossy medium

    A uniform plane wave $\vec{E} = \hat{x}\,E_0\,e^{-\alpha z}\cos(\omega t - \beta z)$
    travels in $+z$ through a material with conductivity $\sigma$,
    permittivity $\varepsilon_r$ and permeability $\mu_r$, where

    $$\gamma = \alpha + j\beta = \sqrt{j\omega\mu\,(\sigma + j\omega\varepsilon)},\qquad
    \eta = \sqrt{\frac{j\omega\mu}{\sigma + j\omega\varepsilon}},\qquad
    \delta = \frac{1}{\alpha}.$$

    **Learning outcome:** predict, from the loss tangent $\sigma/\omega\varepsilon$,
    how fast a wave decays and how far $\vec{H}$ lags $\vec{E}$, then check it here.
    """) if not embed else None
    return


@app.cell
def _(mo, np):
    materials = {
        "Free space": (0.0, 1.0, 1.0),
        "Dry soil": (1e-3, 4.0, 1.0),
        "Fresh water": (1e-2, 80.0, 1.0),
        "Seawater": (4.0, 81.0, 1.0),
        "Stainless steel": (1.4e6, 1.0, 1.0),
        "Copper": (5.8e7, 1.0, 1.0),
        "Custom": None,
    }
    material = mo.ui.dropdown(list(materials), value="Seawater", label="Material")
    freqs = [float(f"{x:.3g}") for x in np.logspace(3, 10, 71)]  # 1 kHz .. 10 GHz
    freq = mo.ui.slider(steps=freqs, value=freqs[50], label="$f$, 1 kHz to 10 GHz")
    log_sigma = mo.ui.slider(-4, 8, step=0.1, value=0.6, label=r"$\log_{10}\sigma$ (Custom)")
    eps_r = mo.ui.slider(1, 100, step=1, value=81, label=r"$\varepsilon_r$ (Custom)")
    wt = mo.ui.slider(0, 360, step=5, value=0, label=r"Time $\omega t$ (deg)", show_value=True)
    return eps_r, freq, log_sigma, material, materials, wt


@app.cell
def _(EPS0, MU0, eps_r, freq, log_sigma, material, materials, np):
    if materials[material.value] is None:
        sigma, er, mur = 10**log_sigma.value, float(eps_r.value), 1.0
    else:
        sigma, er, mur = materials[material.value]
    f = float(freq.value)
    w = 2 * np.pi * f
    eps, mu = er * EPS0, mur * MU0
    gamma = np.sqrt(1j * w * mu * (sigma + 1j * w * eps))
    alpha, beta = gamma.real, gamma.imag
    eta = np.sqrt(1j * w * mu / (sigma + 1j * w * eps))
    loss_tan = sigma / (w * eps)
    delta = np.inf if alpha < 1e-12 * beta else 1 / alpha
    lam = 2 * np.pi / beta
    if loss_tan < 0.01:
        regime = "low-loss dielectric"
    elif loss_tan > 100:
        regime = "good conductor"
    else:
        regime = "quasi-conductor"
    return alpha, beta, delta, eta, f, lam, loss_tan, regime


@app.cell
def _(E_COL, GREY, H_COL, INK, alpha, beta, delta, embed, eta, lam, np, plt, wt):
    z_max = 2 * lam if not np.isfinite(delta) else min(2 * lam, 4 * delta)
    z = np.linspace(0, z_max, 600)
    ph = np.deg2rad(wt.value)
    th = np.angle(eta)
    env = np.exp(-alpha * z)
    E = env * np.cos(ph - beta * z)
    H = env * np.cos(ph - beta * z - th)  # |eta| H / E0

    fig, ax = plt.subplots(figsize=(5.9, 3.0) if embed else (8, 3.4))
    ax.plot(z, env, color=GREY, lw=1, ls="--")
    ax.plot(z, -env, color=GREY, lw=1, ls="--")
    ax.plot(z, E, color=E_COL, lw=2.4, label=r"$E_x / E_0$")
    ax.plot(z, H, color=H_COL, lw=2.4, label=r"$|\eta|\,H_y / E_0$")
    if np.isfinite(delta) and delta < z_max:
        ax.axvline(delta, color=INK, lw=1)
        ax.text(delta, 1.1, r"  $z=\delta$", ha="left", color=INK)
    ax.set_xlim(0, z_max)
    ax.set_ylim(-1.15, 1.25)
    ax.set_xlabel(r"depth $z$ (m)")
    ax.axhline(0, color=INK, lw=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="upper right", frameon=False, ncol=2)
    fig.tight_layout()
    plot = fig
    return (plot,)


@app.cell
def _(delta, eta, f, lam, loss_tan, mo, np, regime):
    def eng(x, unit):
        if not np.isfinite(x):
            return "∞"
        for p, s in ((1e9, "G"), (1e6, "M"), (1e3, "k"), (1, ""), (1e-3, "m"), (1e-6, "µ"), (1e-9, "n")):
            if abs(x) >= p:
                return f"{x / p:.3g} {s}{unit}"
        return f"{x:.3g} {unit}"

    stats = [
        mo.stat(label="frequency", value=eng(f, "Hz")),
        mo.stat(label="loss tangent σ/ωε", value=f"{loss_tan:.3g}", caption=regime),
        mo.stat(label="skin depth δ", value=eng(delta, "m")),
        mo.stat(label="wavelength λ", value=eng(lam, "m")),
        mo.stat(
            label="|η|",
            value=eng(abs(eta), "Ω"),
            caption=f"H lags E by {np.degrees(np.angle(eta)):.1f}°",
        ),
    ]
    return (stats,)


@app.cell
def _(embed, embed_css, eps_r, freq, log_sigma, material, mo, plot, stats, wt):
    if embed:
        _view = mo.vstack(
            [
                embed_css,
                mo.hstack(
                    [
                        mo.vstack([material, freq, wt, log_sigma, eps_r], gap=0.6),
                        plot,
                    ],
                    justify="start",
                    align="center",
                    gap=1,
                    widths=[1, 2.1],
                ),
                mo.hstack(stats, justify="space-between"),
            ],
            gap=0.4,
        )
    else:
        _view = mo.vstack(
            [
                mo.hstack([material, freq], justify="start", gap=2),
                mo.hstack([log_sigma, eps_r], justify="start", gap=2),
                wt,
                plot,
                mo.hstack(stats, justify="space-between", wrap=True),
            ]
        )
    _view
    return


@app.cell
def _(embed, mo):
    mo.md(r"""
    ### Try this

    1. **Seawater, 1 kHz → 1 GHz.** Watch the loss tangent cross 1. Where does
       $\angle\eta$ move from $45^\circ$ towards $0^\circ$?
    2. **Copper.** Check $\delta \approx 66\ \mu\mathrm{m}$ at 1 MHz, and that
       $\vec{H}$ lags $\vec{E}$ by $45^\circ$ at every frequency.
    3. **Free space.** Why does the dashed envelope stay flat, and the red and blue
       curves lie on top of each other?
    4. Drag $\omega t$: in a good conductor the wave is gone within about one wavelength.
       Count how many crests you see before $z = \delta$.
    """) if not embed else None
    return


if __name__ == "__main__":
    app.run()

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

    def mini_stats(items):
        """Compact readouts for the slide view: (label, value, note) triples, stacked."""
        rows = "".join(
            f'<div style="margin:0 0 .55rem 0"><div style="font-size:11px;color:#666">{a}</div>'
            f'<div style="font-size:19px;font-weight:700;color:#1a1a1a;line-height:1.15">{b}</div>'
            + (f'<div style="font-size:10.5px;color:#777">{c}</div>' if c else "")
            + "</div>"
            for a, b, c in items
        )
        return mo.Html(f"<div>{rows}</div>")

    return embed, embed_css, mini_stats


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

    **Learning outcome:** use the loss tangent $\sigma/\omega\varepsilon$ to predict how fast a wave decays
    and by which angle $\vec{H}$ lags $\vec{E}$, and compare with the picture.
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
    freq = mo.ui.slider(steps=freqs, value=freqs[50], label="$f$")
    log_sigma = mo.ui.slider(-4, 8, step=0.1, value=0.6, label=r"$\log_{10}\sigma$ (Custom)")
    eps_r = mo.ui.slider(1, 100, step=1, value=81, label=r"$\varepsilon_r$ (Custom)")
    wt = mo.ui.slider(0, 345, step=15, value=0, label=r"$\omega t$ (°)", show_value=True)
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
def _(delta, eta, f, lam, loss_tan, mini_stats, mo, np, regime):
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
    mini = mini_stats([
        ("frequency", eng(f, "Hz"), ""),
        ("loss tangent σ/ωε", f"{loss_tan:.3g}", regime),
        ("skin depth δ", eng(delta, "m"), f"λ = {eng(lam, 'm')}"),
        ("|η|", eng(abs(eta), "Ω"), f"H lags E by {np.degrees(np.angle(eta)):.1f}°"),
    ])
    return mini, stats


@app.cell
def _(alpha, beta, embed, loss_tan, mo, np, wt):
    # Blender frames (notebooks/blender/l5_lossy.py): the picture depends only on the loss
    # tangent (log10 from -2 to 3 in steps of 0.5) and on omega t (every 15 degrees).
    _i = int(np.clip(np.round((np.log10(max(loss_tan, 1e-12)) + 2) / 0.5), 0, 10))
    _ab = alpha / beta
    _span = 2.0 if _ab <= 0 else min(2.0, 5.0 / (2 * np.pi * _ab))
    view3d = mo.image(
        src=str(mo.notebook_location() / "public" / "l5" / f"p{_i}_t{int(wt.value):03d}.webp"),
        height=320 if embed else None,
        width=None if embed else "100%",
        alt="A plane wave inside the medium in 3D: red E arrows and blue H arrows decaying with depth",
    )
    legend3d = mo.md(
        rf"red $\vec{{E}}$ · blue $|\eta|\vec{{H}}$ · grey $e^{{-\alpha z}}$ · black $z = \delta$ · "
        rf"{_span:.2g} $\lambda$ shown"
    ).style({"font-size": "0.72rem", "color": "#555", "text-align": "center"})
    return legend3d, view3d


@app.cell
def _(embed, embed_css, eps_r, freq, legend3d, log_sigma, material, mini, mo, plot, stats, view3d, wt):
    if embed:
        _view = mo.vstack(
            [
                embed_css,
                mo.hstack(
                    [
                        mo.vstack([material, freq, wt, log_sigma, eps_r], gap=0.6),
                        mo.vstack([view3d, legend3d], gap=0, align="center"),
                        mini,
                    ],
                    justify="space-between",
                    align="center",
                    gap=0.6,
                    widths=[1.05, 1.9, 0.75],
                ),
            ],
            gap=0,
        )
    else:
        _view = mo.vstack(
            [
                mo.hstack([material, freq], justify="start", gap=2),
                mo.hstack([log_sigma, eps_r], justify="start", gap=2),
                wt,
                view3d,
                legend3d,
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

    1. **Seawater, from 1 kHz to 1 GHz.** Find the frequency where the loss tangent is 1. Where does
       $\angle\eta$ move from $45^\circ$ towards $0^\circ$?
    2. **Copper.** Check $\delta \approx 66\ \mu\mathrm{m}$ at 1 MHz, and that
       $\vec{H}$ lags $\vec{E}$ by $45^\circ$ at every frequency.
    3. **Free space.** Why does the dashed envelope stay flat, and the red and blue
       curves lie on top of each other?
    4. Move the slider $\omega t$. In a good conductor the wave decays to 0.2% of its amplitude within one
       wavelength. How many crests do you see before $z = \delta$?
    """) if not embed else None
    return


if __name__ == "__main__":
    app.run()

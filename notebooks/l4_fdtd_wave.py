# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""ENG3023 Lecture 4: a 1D FDTD leapfrog wave meeting a dielectric.

Interactive companion to "Mutual Regeneration of E and H", "Following a Crest",
"A Wave in a Dielectric" and "Simulate a 1D FDTD Wave". Run locally with
`marimo run notebooks/l4_fdtd_wave.py`, or open the WebAssembly export.
Add `?embed` to the URL for the compact view used inside the Slidev decks.
"""

import marimo

__generated_with = "0.26.1"
app = marimo.App(
    width="medium",
    app_title="ENG3023 L4 · FDTD leapfrog wave",
)


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    E_COL, H_COL, INK, GREY = "#C62828", "#1565C0", "#1A1A1A", "#9E9E9E"
    N, K_SRC, K_SLAB, N_MAX = 400, 60, 230, 900
    return E_COL, GREY, H_COL, INK, K_SLAB, K_SRC, N, N_MAX, mo, np, plt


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
    ## E and H leapfrog into a dielectric

    The finite-difference time-domain (FDTD) method turns the two curl equations into two
    update rules. $E_x$ and $H_y$ live on interleaved grids, half a cell and half a time step apart:

    $$H_y^{\,n+\frac12}(k+\tfrac12) = H_y^{\,n-\frac12}(k+\tfrac12) - \frac{\Delta t}{\mu\,\Delta z}\Bigl[E_x^n(k+1)-E_x^n(k)\Bigr],$$
    $$E_x^{\,n+1}(k) = E_x^{\,n}(k) - \frac{\Delta t}{\varepsilon\,\Delta z}\Bigl[H_y^{\,n+\frac12}(k+\tfrac12)-H_y^{\,n+\frac12}(k-\tfrac12)\Bigr].$$

    Each field is updated from the spatial change of the other: this is
    $\nabla\times\vec{H} = \varepsilon\,\partial\vec{E}/\partial t$ and
    $\nabla\times\vec{E} = -\mu\,\partial\vec{H}/\partial t$ on a grid.

    **Learning outcome:** see a pulse slow to $c/\sqrt{\varepsilon_r}$ in a dielectric, split into
    reflected and transmitted parts that match $\Gamma$ and $\tau$, and see why the Courant number
    $S = c\,\Delta t/\Delta z$ must stay at or below 1.
    """) if not embed else None
    return


@app.cell
def _(mo):
    get_n, set_n = mo.state(300)
    return get_n, set_n


@app.cell
def _(N_MAX, get_n, mo, set_n):
    n_slider = mo.ui.slider(0, N_MAX, step=10, value=get_n(), on_change=set_n, label="Time step $n$", show_value=True)
    return (n_slider,)


@app.cell
def _(mo):
    eps_r = mo.ui.slider(1, 9, step=0.5, value=4, label=r"Slab $\varepsilon_r$", show_value=True)
    courant = mo.ui.slider(steps=[0.25, 0.5, 0.75, 0.9, 1.0, 1.02, 1.05], value=1.0,
                           label=r"Courant $S$", show_value=True)
    width = mo.ui.slider(4, 30, step=1, value=12, label="Pulse width", show_value=True)
    play = mo.ui.refresh(options=["0.15s", "0.3s"], label="Step / play")
    return courant, eps_r, play, width


@app.cell
def _(N_MAX, play, set_n):
    # Every tick of the Play control advances the clock by 10 steps.
    if play.value:
        set_n(lambda n: (n + 10) % (N_MAX + 10))
    return


@app.cell
def _(K_SLAB, K_SRC, N, courant, eps_r, get_n, np, width):
    def run(n_steps, S, er, w):
        """Normalised 1D FDTD: E and (eta0 H) on a staggered grid with Mur boundaries."""
        eps = np.ones(N)
        eps[K_SLAB:] = er
        E = np.zeros(N)
        H = np.zeros(N - 1)
        t0 = 3 * w
        cl, cr = S, S / np.sqrt(er)
        ml, mr = (cl - 1) / (cl + 1), (cr - 1) / (cr + 1)
        for n in range(n_steps):
            H += S * (E[1:] - E[:-1])
            e1, em2 = E[1], E[-2]
            e0, em1 = E[0], E[-1]
            E[1:-1] += S / eps[1:-1] * (H[1:] - H[:-1])
            # Soft source: launches equal pulses left and right; the left one leaves through Mur.
            E[K_SRC] += np.exp(-(((n - t0) / w) ** 2))
            E[0] = e1 + ml * (E[1] - e0)
            E[-1] = em2 + mr * (E[-2] - em1)
            if not np.isfinite(E).all() or np.abs(E).max() > 1e6:
                break
        return E, H

    n_now = get_n()
    E, H = run(n_now, courant.value, eps_r.value, width.value)
    # Height of the launched pulse, from a free-space run, to normalise the plot to 1.
    _Eref, _ = run(6 * width.value + 40, min(courant.value, 1.0), 1.0, width.value)
    a0 = np.abs(_Eref[K_SRC + 10 :]).max()
    return E, H, a0, n_now


@app.cell
def _(E, E_COL, GREY, H, H_COL, INK, K_SLAB, N, a0, courant, embed, eps_r, n_now, np, plt):
    n_idx = np.sqrt(eps_r.value)
    gam = (1 - n_idx) / (1 + n_idx)
    tau = 1 + gam

    fig, ax = plt.subplots(figsize=(5.9, 3.0) if embed else (8, 3.4))
    ax.axvspan(K_SLAB, N, color=GREY, alpha=0.15, lw=0)
    ax.text(K_SLAB + 6, -1.0, rf"$\varepsilon_r = {eps_r.value:g}$", color=INK)
    k = np.arange(N)
    ax.plot(k, E / a0, color=E_COL, lw=2.2, label=r"$E_x$")
    ax.plot(k[:-1] + 0.5, -H / a0, color=H_COL, lw=2.2, label=r"$\eta_0 H_y$")
    for lvl, txt in ((gam, r"$\Gamma$"), (tau, r"$\tau$")):
        ax.axhline(lvl, color=GREY, lw=0.8, ls=":")
        ax.text(4, lvl + 0.04, txt, color=INK, fontsize=10)
    ax.set_xlim(0, N)
    ax.set_ylim(-1.2, 1.75)
    ax.axhline(0, color=INK, lw=0.6)
    ax.set_xlabel(r"position $z$ (cells)")
    ax.set_title(f"n = {n_now}", loc="right", fontsize=9, color=INK)
    if courant.value > 1 and not (np.abs(E).max() < 10):
        ax.text(N / 2, 0.6, "S > 1: unstable", ha="center", color=INK, fontsize=13,
                bbox=dict(facecolor="white", edgecolor=INK))
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="upper left", bbox_to_anchor=(0.12, 1.0), frameon=False, ncol=2)
    fig.tight_layout()
    plot = fig
    return gam, n_idx, plot, tau


@app.cell
def _(courant, gam, mo, n_idx, tau):
    stats = [
        mo.stat(label="speed in slab", value=f"c / {n_idx:.2g}", caption=f"{3e8 / n_idx / 1e8:.2g} × 10⁸ m/s"),
        mo.stat(label="η in slab", value=f"{376.7 / n_idx:.0f} Ω"),
        mo.stat(label="Γ = (η₂ − η₁)/(η₂ + η₁)", value=f"{gam:.2f}"),
        mo.stat(label="τ = 1 + Γ", value=f"{tau:.2f}"),
        mo.stat(label="Courant S", value=f"{courant.value:g}",
                caption="stable" if courant.value <= 1 else "unstable"),
    ]
    return (stats,)


@app.cell
def _(courant, embed, embed_css, eps_r, mo, n_slider, play, plot, stats, width):
    if embed:
        _view = mo.vstack(
            [
                embed_css,
                mo.hstack(
                    [mo.vstack([play, n_slider, eps_r, courant, width], gap=0.6), plot],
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
                mo.hstack([play, n_slider], justify="start", gap=2),
                mo.hstack([eps_r, courant, width], justify="start", gap=2),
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

    1. **Press Play.** Watch $E_x$ and $\eta_0 H_y$ travel together: in a forward wave they are in step and equal.
    2. **Slab $\varepsilon_r = 4$.** The pulse in the slab is shorter and slower: $c/2$. The reflected pulse is
       inverted and its height matches $\Gamma = -1/3$; the transmitted one matches $\tau = 2/3$.
    3. Where is $\eta_0 H_y$ larger than $E_x$, and why? (Hint: $\eta = \eta_0/\sqrt{\varepsilon_r}$.)
    4. **Courant $S = 1.02$.** Run to $n = 600$. Why does a 2% larger time step destroy the simulation?
    """) if not embed else None
    return


if __name__ == "__main__":
    app.run()

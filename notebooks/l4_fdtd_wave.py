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
    N, K_SRC, K_SLAB, WIDTH = 400, 60, 230, 20
    STEPS = list(range(130, 551, 15))  # time steps with a Blender frame (notebooks/blender/l4_fdtd.py)
    return E_COL, GREY, H_COL, INK, K_SLAB, K_SRC, N, STEPS, WIDTH, mo, np, plt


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
    ## A pulse enters a dielectric slab

    The finite-difference time-domain (FDTD) method replaces the derivatives in the two curl equations by
    differences. $E_x$ and $H_y$ are calculated at points that are half a cell and half a time step apart:

    $$H_y^{\,n+\frac12}(k+\tfrac12) = H_y^{\,n-\frac12}(k+\tfrac12) - \frac{\Delta t}{\mu\,\Delta z}\Bigl[E_x^n(k+1)-E_x^n(k)\Bigr],$$
    $$E_x^{\,n+1}(k) = E_x^{\,n}(k) - \frac{\Delta t}{\varepsilon\,\Delta z}\Bigl[H_y^{\,n+\frac12}(k+\tfrac12)-H_y^{\,n+\frac12}(k-\tfrac12)\Bigr].$$

    The change of one field in time follows from the change of the other field in space. This is
    $\nabla\times\vec{H} = \varepsilon\,\partial\vec{E}/\partial t$ and
    $\nabla\times\vec{E} = -\mu\,\partial\vec{H}/\partial t$ on a grid.

    **Learning outcome:** calculate the speed of a pulse in a dielectric and the heights of the reflected
    and the transmitted pulse from $\Gamma$ and $\tau$, and explain why the Courant number
    $S = c\,\Delta t/\Delta z$ must not be larger than 1.
    """) if not embed else None
    return


@app.cell
def _(mo):
    get_n, set_n = mo.state(340)
    return get_n, set_n


@app.cell
def _(STEPS, get_n, mo, set_n):
    n_slider = mo.ui.slider(steps=STEPS, value=get_n(), on_change=set_n, label="Step $n$", show_value=True)
    return (n_slider,)


@app.cell
def _(mo):
    eps_r = mo.ui.slider(steps=[2.0, 4.0, 6.25, 9.0], value=4.0, label=r"Slab $\varepsilon_r$", show_value=True)
    courant = mo.ui.radio(["1 (stable)", "1.02 (unstable)"], value="1 (stable)", label=r"Courant number $S$")
    play = mo.ui.refresh(options=["0.2s", "0.4s"], label="Step / play")
    return courant, eps_r, play


@app.cell
def _(STEPS, play, set_n):
    # Every tick of the Play control advances the clock to the next frame.
    if play.value:
        set_n(lambda n: STEPS[(STEPS.index(n) + 1) % len(STEPS)] if n in STEPS else STEPS[0])
    return


@app.cell
def _(K_SLAB, K_SRC, N, WIDTH, courant, eps_r, get_n, np):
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
    S = 1.02 if courant.value.startswith("1.02") else 1.0
    er = 4.0 if S > 1 else eps_r.value  # the unstable run is shown for eps_r = 4
    E, H = run(n_now, S, er, WIDTH)
    # Height of the launched pulse, from a free-space run, to normalise the plot to 1.
    _Eref, _ = run(6 * WIDTH + 40, 1.0, 1.0, WIDTH)
    a0 = np.abs(_Eref[K_SRC + 10 :]).max()
    return E, H, S, a0, er, n_now


@app.cell
def _(E, E_COL, GREY, H, H_COL, INK, K_SLAB, N, S, a0, embed, er, n_now, np, plt):
    n_idx = np.sqrt(er)
    gam = (1 - n_idx) / (1 + n_idx)
    tau = 1 + gam

    fig, ax = plt.subplots(figsize=(5.9, 3.0) if embed else (8, 3.4))
    ax.axvspan(K_SLAB, N, color=GREY, alpha=0.15, lw=0)
    ax.text(K_SLAB + 6, -1.0, rf"$\varepsilon_r = {er:g}$", color=INK)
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
    if S > 1 and not (np.abs(E).max() < 10):
        ax.text(N / 2, 0.6, "S > 1: unstable", ha="center", color=INK, fontsize=13,
                bbox=dict(facecolor="white", edgecolor=INK))
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="upper left", bbox_to_anchor=(0.12, 1.0), frameon=False, ncol=2)
    fig.tight_layout()
    plot = fig
    return gam, n_idx, plot, tau


@app.cell
def _(S, gam, mini_stats, mo, n_idx, tau):
    mini = mini_stats([
        ("speed in slab", f"c / {n_idx:.3g}", f"{3e8 / n_idx / 1e8:.2g} × 10⁸ m/s"),
        ("η in slab", f"{376.7 / n_idx:.0f} Ω", ""),
        ("Γ, reflected", f"{gam:.2f}", "inverted" if gam < 0 else ""),
        ("τ = 1 + Γ, transmitted", f"{tau:.2f}", ""),
    ])
    stats = [
        mo.stat(label="speed in slab", value=f"c / {n_idx:.2g}", caption=f"{3e8 / n_idx / 1e8:.2g} × 10⁸ m/s"),
        mo.stat(label="η in slab", value=f"{376.7 / n_idx:.0f} Ω"),
        mo.stat(label="Γ = (η₂ − η₁)/(η₂ + η₁)", value=f"{gam:.2f}"),
        mo.stat(label="τ = 1 + Γ", value=f"{tau:.2f}"),
        mo.stat(label="Courant S", value=f"{S:g}", caption="stable" if S <= 1 else "unstable"),
    ]
    return mini, stats


@app.cell
def _(S, embed, er, mo, n_now):
    # Blender frames (notebooks/blender/l4_fdtd.py): one per eps_r, Courant number and time step.
    _i = [2.0, 4.0, 6.25, 9.0].index(er)
    _s = "s102" if S > 1 else "s100"
    view3d = mo.image(
        src=str(mo.notebook_location() / "public" / "l4" / f"e{_i}_{_s}_n{n_now}.webp"),
        height=315 if embed else None,
        width=None if embed else "100%",
        alt="E and H pulses in 3D: a reflected pulse travelling back and a shorter transmitted pulse in the slab",
    )
    legend3d = mo.md(
        r"red: $E_x$ · blue: $\eta_0 H_y$ · tinted floor: slab"
        + (r" · unstable run shown for $\varepsilon_r = 4$" if S > 1 else "")
    ).style({"font-size": "0.72rem", "color": "#555", "text-align": "center"})
    return legend3d, view3d


@app.cell
def _(courant, embed, embed_css, eps_r, legend3d, mini, mo, n_slider, play, plot, stats, view3d):
    if embed:
        _view = mo.vstack(
            [
                embed_css,
                mo.hstack(
                    [
                        mo.vstack([play, n_slider, eps_r, courant], gap=0.7),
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
                mo.hstack([play, n_slider], justify="start", gap=2),
                mo.hstack([eps_r, courant], justify="start", gap=2),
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

    1. **Press Play.** Watch $E_x$ and $\eta_0 H_y$ travel together: in a forward wave they are in phase and equal.
    2. **Slab $\varepsilon_r = 4$.** The pulse in the slab is shorter and slower: $c/2$. The reflected pulse is
       inverted and its height matches $\Gamma = -1/3$; the transmitted one matches $\tau = 2/3$.
    3. Where is $\eta_0 H_y$ larger than $E_x$, and why? (Hint: $\eta = \eta_0/\sqrt{\varepsilon_r}$.)
    4. **Courant $S = 1.02$.** Step to $n = 550$. Why do the values grow without limit when the time step is 2% larger?
    """) if not embed else None
    return


if __name__ == "__main__":
    app.run()

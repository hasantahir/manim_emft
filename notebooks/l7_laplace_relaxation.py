# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""ENG3023 Lecture 7: Laplace's equation in a trough, by relaxation and by series.

Interactive companion to "Building the Trough Term by Term", "Finite Differences:
Laplace as an Average", "Watching the Grid Relax", "The Uniqueness Theorem" and
"Solve Laplace Numerically". Run locally with
`marimo run notebooks/l7_laplace_relaxation.py`, or open the WebAssembly export.
Add `?embed` to the URL for the compact view used inside the Slidev decks.
"""

import marimo

__generated_with = "0.26.1"
app = marimo.App(
    width="medium",
    app_title="ENG3023 L7 · Laplace by relaxation",
)


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap

    E_COL, INK, GREY, SERIES = "#C62828", "#1A1A1A", "#9E9E9E", "#2E7D32"
    POT = LinearSegmentedColormap.from_list("pot", ["#FFFFFF", "#D9D4E7"])  # pale, so red E arrows stand out
    return E_COL, GREY, INK, POT, SERIES, mo, np, plt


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
    ## The potential in a square channel, calculated with two methods

    A long metal channel has a square cross-section of side $a$. Its lid is at $V_0$ and the other three walls
    are at $0$. Inside, $\nabla^2 V = 0$. Two methods solve this equation:

    - **Finite differences.** Start from $V = 0$ and replace every interior point by the average of its four
      neighbours, $V_{i,j} \leftarrow \tfrac14\left(V_{i+1,j}+V_{i-1,j}+V_{i,j+1}+V_{i,j-1}\right)$. One pass over
      all points is a sweep. Repeat the sweeps until the values no longer change.
    - **Separation of variables.**
      $$V(x,y) = \frac{4V_0}{\pi}\sum_{n\ \mathrm{odd}} \frac{1}{n}\,\sin\frac{n\pi x}{a}\,\frac{\sinh(n\pi y/a)}{\sinh n\pi}.$$

    **Learning outcome:** explain why both methods give the same potential (the uniqueness theorem), and find
    how many sweeps and how many terms are enough.
    """) if not embed else None
    return


@app.cell
def _(mo):
    sweeps = mo.ui.slider(steps=[0, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000], value=20,
                          label="Sweeps", show_value=True)
    method = mo.ui.radio(["Jacobi", "Over-relaxation (SOR)"], value="Jacobi", label="Method")
    grid = mo.ui.slider(steps=[21, 41, 81], value=41, label="Grid size", show_value=True)
    terms = mo.ui.slider(1, 41, step=2, value=21, label="Series terms", show_value=True)
    show = mo.ui.radio(["Relaxation", "Series"], value="Relaxation", label="3D view", inline=True)
    return grid, method, show, sweeps, terms


@app.cell
def _(embed, grid, method, mo, show, sweeps, terms):
    # Blender frames (notebooks/blender/l7_surface.py), one per slider combination.
    _loc = mo.notebook_location() / "public" / "l7"
    if show.value == "Series":
        _name = f"series_{terms.value}"
    else:
        _m = "sor" if method.value.startswith("Over") else "jacobi"
        _name = f"relax_{_m}_{grid.value}_{sweeps.value}"
    view3d = mo.image(
        src=str(_loc / f"{_name}.webp"),
        height=335 if embed else None,
        width=None if embed else "100%",
        alt="The potential in the trough drawn as a 3D sheet with red E arrows running downhill",
    )
    legend3d = mo.md(
        r"red: $\vec{E} = -\nabla V$ · black: equipotentials $0.1\,V_0$ apart"
    ).style({"font-size": "0.72rem", "color": "#555", "text-align": "center"})
    return legend3d, view3d


@app.cell
def _(grid, method, np, sweeps, terms):
    N = grid.value
    x = np.linspace(0, 1, N)
    X, Y = np.meshgrid(x, x)  # rows = y, columns = x

    def boundary(V):
        V[0, :] = 0.0
        V[:, 0] = 0.0
        V[:, -1] = 0.0
        V[-1, 1:-1] = 1.0  # lid at V0 = 1
        return V

    def relax(n_sweeps, sor):
        V = boundary(np.zeros((N, N)))
        if not sor:
            for _ in range(n_sweeps):
                V[1:-1, 1:-1] = 0.25 * (V[2:, 1:-1] + V[:-2, 1:-1] + V[1:-1, 2:] + V[1:-1, :-2])
            return V
        w = 2 / (1 + np.sin(np.pi / (N - 1)))  # optimal over-relaxation factor
        ii, jj = np.meshgrid(np.arange(N), np.arange(N), indexing="ij")
        masks = [((ii + jj) % 2 == c)[1:-1, 1:-1] for c in (0, 1)]
        for _ in range(n_sweeps):
            for m in masks:
                avg = 0.25 * (V[2:, 1:-1] + V[:-2, 1:-1] + V[1:-1, 2:] + V[1:-1, :-2])
                inner = V[1:-1, 1:-1]
                inner[m] += w * (avg[m] - inner[m])
        return V

    def series(n_max):
        V = np.zeros_like(X)
        for n in range(1, n_max + 1, 2):
            k = n * np.pi
            # sinh(k y)/sinh(k), written to avoid overflow
            ratio = np.exp(k * (Y - 1)) * (1 - np.exp(-2 * k * Y)) / (1 - np.exp(-2 * k))
            V += 4 / (np.pi * n) * np.sin(k * X) * ratio
        V[-1, 1:-1] = 1.0
        return V

    V_r = relax(sweeps.value, method.value.startswith("Over"))
    V_s = series(terms.value)
    c = N // 2
    err = abs(V_r[c, c] - 0.25)  # exact centre value, by superposition of four rotated troughs
    return N, V_r, V_s, X, Y, c, err, x


@app.cell
def _(E_COL, GREY, INK, N, POT, SERIES, V_r, V_s, X, Y, c, embed, np, plt, x):
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(6.2, 3.0) if embed else (8.4, 3.6), gridspec_kw={"width_ratios": [1.05, 1]}
    )
    ax1.imshow(V_r, origin="lower", extent=(0, 1, 0, 1), cmap=POT, vmin=0, vmax=1)
    ax1.contour(X, Y, V_r, levels=np.arange(0.1, 1.0, 0.1), colors=INK, linewidths=0.7)
    gy, gx = np.gradient(V_r, x, x)
    s = max(1, N // 10)
    sl = (slice(s // 2, None, s), slice(s // 2, None, s))
    Ex, Ey = -gx[sl], -gy[sl]
    mag = np.hypot(Ex, Ey) + 1e-12
    ax1.quiver(X[sl], Y[sl], Ex / mag, Ey / mag, color=E_COL, scale=14, width=0.012, headwidth=4)
    ax1.set_title(r"relaxed $V$ and $\vec{E} = -\nabla V$", fontsize=9)
    ax1.set_xticks([0, 0.5, 1])
    ax1.set_yticks([0, 0.5, 1])
    ax1.set_xlabel("$x/a$")
    ax1.set_ylabel("$y/a$")
    ax1.axvline(0.5, color=GREY, lw=0.8, ls=":")

    ax2.plot(x, V_s[:, c], color=SERIES, lw=2, label="series")
    ax2.plot(x, V_r[:, c], "o", color=INK, ms=3, label="relaxation")
    ax2.set_xlim(0, 1)
    ax2.set_ylim(-0.05, 1.12)
    ax2.set_xlabel("$y/a$ along $x = a/2$")
    ax2.set_ylabel("$V/V_0$")
    ax2.legend(frameon=False, loc="upper left", fontsize=8)
    for s_ in ("top", "right"):
        ax2.spines[s_].set_visible(False)
    fig.tight_layout()
    plot = fig
    return (plot,)


@app.cell
def _(V_r, V_s, c, err, mini_stats, mo):
    mini = mini_stats([
        ("centre V, relaxed", f"{V_r[c, c]:.3f} V₀", ""),
        ("centre V, series", f"{V_s[c, c]:.3f} V₀", ""),
        ("exact (symmetry)", "0.250 V₀", "a quarter of V₀"),
        ("relaxation error", f"{err:.4f} V₀", "converged" if err < 0.0005 else "keep sweeping"),
    ])
    stats = [
        mo.stat(label="V at the centre, relaxed", value=f"{V_r[c, c]:.3f} V₀"),
        mo.stat(label="V at the centre, series", value=f"{V_s[c, c]:.3f} V₀"),
        mo.stat(label="exact centre value", value="0.250 V₀", caption="by symmetry: a quarter of V₀"),
        mo.stat(label="centre error, relaxed", value=f"{err:.4f} V₀",
                caption="converged" if err < 0.0005 else "keep sweeping"),
    ]
    return mini, stats


@app.cell
def _(embed, embed_css, grid, legend3d, method, mini, mo, plot, show, stats, sweeps, terms, view3d):
    if embed:
        _view = mo.vstack(
            [
                embed_css,
                mo.hstack(
                    [
                        mo.vstack([show, sweeps, method, grid, terms], gap=0.55),
                        mo.vstack([view3d, legend3d], gap=0, align="center"),
                        mini,
                    ],
                    justify="space-between",
                    align="center",
                    gap=0.6,
                    widths=[1.05, 1.7, 0.75],
                ),
            ],
            gap=0,
        )
    else:
        _view = mo.vstack(
            [
                mo.hstack([sweeps, method], justify="start", gap=2),
                mo.hstack([grid, terms, show], justify="start", gap=2),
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

    1. **Jacobi, 41 points.** Step the sweeps from 0 upwards. The potential spreads from the lid into the channel. How many
       sweeps does the centre need to reach $0.25\,V_0$ to three decimal places?
    2. **SOR (successive over-relaxation).** This method changes each value by more than the average requires, and
       needs only a few per cent of the sweeps. Why is the final result the same? (Uniqueness: the equation and
       the boundary values are the same.)
    3. **Series with 1 term.** Where is the error largest? Add terms and watch the values at the lid, where the
       series oscillates near the corners (the Gibbs phenomenon).
    4. **81 points with Jacobi.** Twice as many points on each side need about four times as many sweeps. Explain this:
       how far does a change at the lid move in one sweep?
    """) if not embed else None
    return


if __name__ == "__main__":
    app.run()

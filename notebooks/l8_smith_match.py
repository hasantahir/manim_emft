# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""ENG3023 Lecture 8: design an L-network on the Smith chart.

Interactive companion to "Four Lumped Elements, Four Trajectories", "Designing an
L-Network", "20 + j40 Ω to 50 Ω at 1 GHz" and "Match Across a Band", and to
Tutorial 2. Run locally with `marimo run notebooks/l8_smith_match.py`, or open the
WebAssembly export. Add `?embed` to the URL for the compact view used in the slides.
"""

import marimo

__generated_with = "0.26.1"
app = marimo.App(
    width="medium",
    app_title="ENG3023 L8 · Smith chart L-network",
)


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    INK, GRID, SERIES, SHUNT, LOAD = "#1A1A1A", "#C9C9C9", "#7B1FA2", "#00897B", "#1A1A1A"
    Z0 = 50.0
    # Design frequency in GHz, optional preset from the URL: ?f0=2.4 (Lecture 8).
    try:
        F0 = min(max(float(mo.query_params().get("f0")), 0.1), 10.0) * 1e9
    except (TypeError, ValueError):
        F0 = 1e9
    return F0, GRID, INK, LOAD, SERIES, SHUNT, Z0, mo, np, plt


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
def _(F0, embed, mo):
    mo.md(rf"""
    ## Match a load with two components

    A load $Z_L$ on a $Z_0 = 50\ \Omega$ system reflects $\Gamma = (Z_L - Z_0)/(Z_L + Z_0)$.
    Two components move the point on the Smith chart to the centre, where $\Gamma = 0$:

    - a component in **series** changes $x$ and moves the point along a circle of constant $r$ (purple);
    - a component in **parallel** changes $b$ and moves the point along a circle of constant $g$ (teal).

    The first component is next to the load. The design frequency is {F0 / 1e9:g} GHz.

    **Learning outcome:** choose the order and the type of the two components from the position of the load
    on the chart, calculate their values, and read the bandwidth of the match.
    """) if not embed else None
    return


@app.cell
def _(mo):
    # Optional presets from the URL, e.g. ?embed&R=60&X=30 (Tutorial 2).
    _qp = mo.query_params()

    def preset(key, default, lo, hi):
        try:
            return int(min(max(round(float(_qp.get(key))), lo), hi))
        except (TypeError, ValueError):
            return default

    r_load = mo.ui.slider(5, 200, step=1, value=preset("R", 20, 5, 200), label=r"$R_L$ (Ω)", show_value=True)
    x_load = mo.ui.slider(-150, 150, step=1, value=preset("X", 40, -150, 150), label=r"$X_L$ (Ω)", show_value=True)
    kinds = ["none", "parallel C", "parallel L", "series L", "series C"]
    kind1 = mo.ui.dropdown(kinds, value="parallel C", label="1st, at the load")
    kind2 = mo.ui.dropdown(kinds, value="series L", label="2nd")
    reveal = mo.ui.switch(label="Calculated solutions")
    return kind1, kind2, r_load, reveal, x_load


@app.cell
def _(mo, np):
    _steps = [float(f"{v:.3g}") for v in np.geomspace(0.1, 40, 161)]

    def value_slider(kind, default, label):
        if kind == "none":
            return mo.ui.slider(0, 1, value=0, label=label, disabled=True)
        unit = "nH" if kind.endswith("L") else "pF"
        d = min(_steps, key=lambda v: abs(v - default))
        return mo.ui.slider(steps=_steps, value=d, label=f"{label} ({unit})", show_value=True)

    return (value_slider,)


@app.cell
def _(kind1, value_slider):
    val1 = value_slider(kind1.value, 2.0 if kind1.value.endswith("C") else 3.0, "value")
    return (val1,)


@app.cell
def _(kind2, value_slider):
    val2 = value_slider(kind2.value, 2.0 if kind2.value.endswith("C") else 3.0, "value")
    return (val2,)


@app.cell
def _(F0, Z0, kind1, kind2, np, r_load, val1, val2, x_load):
    def load_z(f):
        """Load modelled as R in series with the L or C that gives X_L at the design frequency."""
        X = x_load.value
        w0, w = 2 * np.pi * F0, 2 * np.pi * f
        x = X * w / w0 if X >= 0 else X * w0 / w
        return r_load.value + 1j * x

    def element(kind, value, f):
        """Return ('series', Z) or ('parallel', Y) for one component at frequency f."""
        w = 2 * np.pi * f
        if kind == "none":
            return None
        if kind.endswith("L"):
            zx = 1j * w * value * 1e-9
        else:
            zx = 1 / (1j * w * value * 1e-12)
        return ("series", zx) if kind.startswith("series") else ("parallel", 1 / zx)

    def apply(z, el, frac=1.0):
        if el is None:
            return z
        kind, v = el
        if kind == "series":
            return z + frac * v
        return 1 / (1 / z + frac * v)

    def network(f, fr1=1.0, fr2=1.0):
        z = load_z(f)
        z = apply(z, element(kind1.value, val1.value, f), fr1)
        return apply(z, element(kind2.value, val2.value, f), fr2)

    def gamma(z):
        return (z - Z0) / (z + Z0)

    fr = np.linspace(0, 1, 120)
    zl = load_z(F0)
    path1 = gamma(np.array([apply(zl, element(kind1.value, val1.value, F0), t) for t in fr]))
    z1 = apply(zl, element(kind1.value, val1.value, F0))
    path2 = gamma(np.array([apply(z1, element(kind2.value, val2.value, F0), t) for t in fr]))
    g_end = gamma(network(F0))
    f_band = np.linspace(0.5 * F0, 1.5 * F0, 301)
    g_band = np.abs(gamma(np.array([network(f) for f in f_band])))
    return f_band, g_band, g_end, gamma, path1, path2, zl


@app.cell
def _(F0, Z0, np, zl):
    def textbook_solutions(z):
        """All networks of two components for a load z (ohms), as text rows, at the design frequency."""
        w = 2 * np.pi * F0
        zn = z / Z0
        rows = []

        def part(kind, react_n):
            # react_n: normalised reactance (series) or susceptance (parallel) to add
            if abs(react_n) < 1e-9:
                return f"{kind}: none"
            if kind == "series":
                X = react_n * Z0
                return f"series L = {X / w * 1e9:.2f} nH" if X > 0 else f"series C = {-1 / (w * X) * 1e12:.2f} pF"
            B = react_n / Z0
            return f"parallel C = {B / w * 1e12:.2f} pF" if B > 0 else f"parallel L = {-1 / (w * B) * 1e9:.2f} nH"

        y = 1 / zn
        if y.real <= 1:  # parallel component next to the load, onto the r = 1 circle
            for sgn in (1, -1):
                b_new = sgn * np.sqrt(y.real - y.real**2)
                z_mid = 1 / complex(y.real, b_new)
                rows.append((part("parallel", b_new - y.imag), part("series", -z_mid.imag)))
        if zn.real <= 1:  # series component next to the load, onto the g = 1 circle
            for sgn in (1, -1):
                x_new = sgn * np.sqrt(zn.real - zn.real**2)
                y_mid = 1 / complex(zn.real, x_new)
                rows.append((part("series", x_new - zn.imag), part("parallel", -y_mid.imag)))
        return rows

    solutions = textbook_solutions(zl)
    return (solutions,)


@app.cell
def _(F0, GRID, INK, LOAD, SERIES, SHUNT, embed, f_band, g_band, g_end, gamma, kind1, kind2, np, path1, path2, plt):
    def smith_grid(ax):
        t = np.linspace(0, 2 * np.pi, 400)
        ax.fill(np.cos(t), np.sin(t), color="#FAFAFC", zorder=0)
        r_vals = np.geomspace(1e-3, 60, 500)
        # admittance grid, faint and dashed (teal family, like the arcs of parallel components)
        for g_ in (0.2, 0.5, 1, 2, 5):
            c, rad = -g_ / (1 + g_), 1 / (1 + g_)
            ax.plot(c + rad * np.cos(t), rad * np.sin(t), color="#B2DFDB", lw=0.6, ls=(0, (3, 3)), zorder=1)
        # impedance grid
        for r in (0.2, 0.5, 2, 5):
            c, rad = r / (1 + r), 1 / (1 + r)
            ax.plot(c + rad * np.cos(t), rad * np.sin(t), color=GRID, lw=0.7, zorder=1)
        for x in (0.2, 0.5, 1, 2, 5):
            for s_ in (1, -1):
                g = gamma(50 * (r_vals + 1j * s_ * x))
                ax.plot(g.real, g.imag, color=GRID, lw=0.7, zorder=1)
        ax.plot([-1, 1], [0, 0], color=GRID, lw=0.7, zorder=1)
        # the two circles every two-element match lands on: r = 1 and g = 1
        ax.plot(0.5 + 0.5 * np.cos(t), 0.5 * np.sin(t), color="#B39DDB", lw=1.6, zorder=2)
        ax.plot(-0.5 + 0.5 * np.cos(t), 0.5 * np.sin(t), color="#80CBC4", lw=1.6, zorder=2)
        ax.plot(np.cos(t), np.sin(t), color=INK, lw=1.6, zorder=3)
        for x, lbl in ((1, "+j1"), (-1, "−j1")):
            p = gamma(50 * (0 + 1j * x))
            ax.text(p.real * 1.12, p.imag * 1.12, lbl, fontsize=7, color=INK, ha="center", va="center")
        ax.text(0.5, -0.07, "r = 1", fontsize=6.5, color="#5E35B1", ha="center", va="top")
        ax.text(-0.5, -0.07, "g = 1", fontsize=6.5, color="#00796B", ha="center", va="top")
        ax.set_aspect("equal")
        ax.set_xlim(-1.12, 1.12)
        ax.set_ylim(-1.12, 1.12)
        ax.axis("off")

    def path_with_arrow(ax, path, col):
        ax.plot(path.real, path.imag, color="white", lw=5.5, solid_capstyle="round", zorder=4)
        ax.plot(path.real, path.imag, color=col, lw=3.0, solid_capstyle="round", zorder=5)
        if len(path) > 10 and abs(path[-1] - path[-6]) > 1e-3:
            ax.annotate("", xy=(path[-1].real, path[-1].imag), xytext=(path[-6].real, path[-6].imag),
                        arrowprops=dict(arrowstyle="-|>", color=col, lw=2.0, mutation_scale=14), zorder=6)

    def colour(kind):
        return SHUNT if kind.startswith("parallel") else SERIES

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(5.3, 3.4) if embed else (8.4, 3.8), gridspec_kw={"width_ratios": [1.5, 1]}
    )
    smith_grid(ax1)
    if kind1.value != "none":
        path_with_arrow(ax1, path1, colour(kind1.value))
    if kind2.value != "none":
        path_with_arrow(ax1, path2, colour(kind2.value))
    ax1.plot(path1.real[0], path1.imag[0], "s", color=LOAD, ms=7, zorder=7)
    ax1.text(path1.real[0] + 0.06, path1.imag[0] + 0.07, "$z_L$", fontsize=10, zorder=7)
    ax1.plot(g_end.real, g_end.imag, "o", color=INK, ms=8, mfc="#FFD54F", mew=1.6, zorder=7)
    ax1.plot(0, 0, "+", color=INK, ms=9, mew=1.4, zorder=7)

    rl = -20 * np.log10(np.maximum(g_band, 1e-6))
    ok = rl >= 10
    ax2.fill_between(f_band / 1e9, 0, rl, where=ok, color="#C8E6C9", lw=0, interpolate=True)
    ax2.plot(f_band / 1e9, rl, color=INK, lw=2.2)
    ax2.axhline(10, color="#9E9E9E", lw=1, ls="--")
    ax2.text(0.52 * F0 / 1e9, 11, "10 dB", fontsize=7, color=INK)
    if ok.any():
        f_ok = f_band[ok] / 1e9
        ax2.text(f_ok.mean(), 2.0, f"{(f_ok.max() - f_ok.min()) * 1e3:.0f} MHz", ha="center", fontsize=8,
                 color="#2E7D32", fontweight="bold")
    ax2.axvline(F0 / 1e9, color=GRID, lw=0.8)
    ax2.grid(axis="y", color="#EEEEEE", lw=0.6)
    ax2.set_ylim(0, 40)
    ax2.set_xlim(0.5 * F0 / 1e9, 1.5 * F0 / 1e9)
    ax2.set_xlabel("frequency (GHz)")
    ax2.set_ylabel("return loss (dB)")
    for s in ("top", "right"):
        ax2.spines[s].set_visible(False)
    fig.tight_layout()
    plot = fig
    return (plot,)


@app.cell
def _(F0, g_end, mini_stats, mo, np, reveal, solutions):
    f0_txt = f"{F0 / 1e9:g} GHz"
    m = abs(g_end)
    vswr = (1 + m) / (1 - m) if m < 0.999 else np.inf
    mini = mini_stats([
        (f"|Γ| at {f0_txt}", f"{m:.3f}", "matched" if m < 0.05 else ""),
        ("return loss", f"{-20 * np.log10(max(m, 1e-6)):.1f} dB", ""),
        ("VSWR", f"{vswr:.2f}" if np.isfinite(vswr) else "∞", ""),
        ("power reflected", f"{100 * m**2:.1f} %", ""),
    ])
    stats = [
        mo.stat(label=f"|Γ| at {f0_txt}", value=f"{m:.3f}"),
        mo.stat(label="return loss", value=f"{-20 * np.log10(max(m, 1e-6)):.1f} dB"),
        mo.stat(label="VSWR", value=f"{vswr:.2f}" if np.isfinite(vswr) else "∞"),
        mo.stat(label="power reflected", value=f"{100 * m**2:.1f} %",
                caption="matched" if m < 0.05 else ""),
    ]
    if reveal.value:
        sol = mo.md(
            "**Calculated solutions** (component at the load first)\n\n"
            + "\n".join(f"{i + 1}. {a}, then {b}" for i, (a, b) in enumerate(solutions))
        )
    else:
        sol = None
    return mini, sol, stats


@app.cell
def _(embed, embed_css, kind1, kind2, mini, mo, plot, r_load, reveal, sol, stats, val1, val2, x_load):
    _controls = mo.vstack(
        [r_load, x_load, mo.hstack([kind1, val1], justify="start"), mo.hstack([kind2, val2], justify="start"), reveal],
        gap=0.5,
    )
    if embed:
        _view = mo.vstack(
            [
                embed_css,
                mo.hstack(
                    [
                        mo.vstack([r_load, x_load, kind1, val1, kind2, val2, reveal], gap=0.45),
                        plot,
                        sol.style({"font-size": "0.72rem"}) if sol is not None else mini,
                    ],
                    justify="space-between",
                    align="center",
                    gap=0.5,
                    widths=[1.05, 1.9, 0.75],
                ),
            ],
            gap=0,
        )
    else:
        _view = mo.vstack([_controls, plot, mo.hstack(stats, justify="space-between", wrap=True), sol])
    _view
    return


@app.cell
def _(embed, mo):
    mo.md(r"""
    ### Try this

    1. **$20 + j40\ \Omega$.** Use a parallel C at the load, then a series L. Set the parallel C so that the teal arc ends on the
       $r = 1$ circle, then set the series L to reach the centre. Compare with $4.77$ pF and $7.96$ nH at 1 GHz.
    2. **Change the order.** Can the series component be next to this load? (Where must $z_L$ be for that?)
    3. **Read the band.** How wide is the 10 dB return-loss band? Which of the two solutions is wider?
    4. **Tutorial 2: $60 + j30\ \Omega$.** Find both solutions, then switch on the calculated solutions to check.
    """) if not embed else None
    return


if __name__ == "__main__":
    app.run()

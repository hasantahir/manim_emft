# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""ENG3023 Lecture 6: shielding effectiveness SE = R + A + B, and the slot that ruins it.

Interactive companion to "SE = R + A + B Across Frequency", "Magnetic Sources at
Low Frequency" and "Apertures Limit Real Enclosures". Run locally with
`marimo run notebooks/l6_shielding_budget.py`, or open the WebAssembly export.
"""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="ENG3023 L6 · Shielding budget")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    INK, GREY = "#1A1A1A", "#9E9E9E"
    C_R, C_A, C_B, C_SE, C_SLOT = "#6D4C41", "#2E7D32", "#F9A825", "#1A1A1A", "#7B1FA2"
    EPS0, MU0, C0 = 8.854e-12, 4e-7 * np.pi, 2.998e8
    ETA0 = np.sqrt(MU0 / EPS0)
    return C0, C_A, C_B, C_R, C_SE, C_SLOT, ETA0, GREY, INK, MU0, mo, np, plt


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
    ## Draft a shielding budget

    A sheet of metal of thickness $t$ stops a wave in three ways:

    $$SE = R + A + B,\qquad
    R = 20\log_{10}\frac{|Z_w|}{4|\eta_s|},\qquad
    A = 8.686\,\frac{t}{\delta},\qquad
    B = 20\log_{10}\bigl|1 - q^2 e^{-2\gamma t}\bigr|.$$

    A slot of length $\ell$ caps the whole enclosure at $SE_{\text{slot}} \approx 20\log_{10}(\lambda/2\ell)$.

    **Learning outcome:** say which term dominates for a given source, metal and frequency,
    and show that the seams, not the metal, usually set the real shielding.
    """) if not embed else None
    return


@app.cell
def _(mo):
    # Optional presets from the URL, e.g. ?embed&t=1000&slot=100&f=1e9 (Tutorial 1).
    _qp = mo.query_params()

    def preset(key, default, steps=None):
        try:
            v = float(_qp.get(key))
        except (TypeError, ValueError):
            return default
        return min(steps, key=lambda s: abs(s - v)) if steps else v

    metals = {
        "Copper": (5.8e7, 1.0),
        "Aluminium": (3.82e7, 1.0),
        "Steel (μr = 200)": (1.0e7, 200.0),
        "Stainless steel": (1.4e6, 1.0),
    }
    metal = mo.ui.dropdown(list(metals), value="Aluminium", label="Metal")
    source = mo.ui.radio(
        ["Plane wave (far field)", "Electric source (high Z)", "Magnetic source (low Z)"],
        value="Plane wave (far field)",
        label="Source",
    )
    _t_steps = [1, 2, 5, 10, 20, 35, 50, 100, 200, 500, 1000, 2000]
    _slot_steps = [0, 1, 2, 5, 10, 15, 20, 50, 100, 150]
    _f_steps = [1e4, 1e5, 1e6, 1e7, 1e8, 1e9, 2.4e9, 5e9, 1e10]
    t_um = mo.ui.slider(steps=_t_steps, value=preset("t", 500, _t_steps),
                        label="Thickness (µm)", show_value=True)
    r_cm = mo.ui.slider(1, 100, step=1, value=10, label="Distance $r$ (cm)", show_value=True)
    slot_mm = mo.ui.slider(steps=_slot_steps, value=preset("slot", 0, _slot_steps),
                           label=r"Slot $\ell$ (mm)", show_value=True)
    f_marker = mo.ui.slider(steps=_f_steps, value=preset("f", 1e6, _f_steps),
                            label="Read out at $f$")
    return f_marker, metal, metals, r_cm, slot_mm, source, t_um


@app.cell
def _(C0, ETA0, MU0, metal, metals, np, r_cm, slot_mm, source, t_um):
    def budget(f):
        sigma, mur = metals[metal.value]
        w = 2 * np.pi * f
        t = t_um.value * 1e-6
        r = r_cm.value * 1e-2
        delta = np.sqrt(2 / (w * mur * MU0 * sigma))
        gamma = (1 + 1j) / delta
        eta_s = (1 + 1j) * np.sqrt(w * mur * MU0 / (2 * sigma))
        kr = w / C0 * r
        if source.value.startswith("Electric"):
            zw = ETA0 * np.maximum(1.0, 1.0 / kr)
        elif source.value.startswith("Magnetic"):
            zw = ETA0 * np.minimum(1.0, kr)
        else:
            zw = ETA0 * np.ones_like(f)
        R = 20 * np.log10(zw / (4 * np.abs(eta_s)))
        A = 8.686 * t / delta
        q = (zw - eta_s) / (zw + eta_s)
        B = 20 * np.log10(np.abs(1 - q**2 * np.exp(-2 * gamma * t)))
        SE = R + A + B
        lam = C0 / f
        if slot_mm.value > 0:
            l = slot_mm.value * 1e-3
            slot = np.clip(20 * np.log10(lam / (2 * l)), 0, None)
            total = np.minimum(SE, slot)
        else:
            slot, total = None, SE
        return dict(R=R, A=A, B=B, SE=SE, slot=slot, total=total, delta=delta)

    return (budget,)


@app.cell
def _(C_A, C_B, C_R, C_SE, C_SLOT, GREY, INK, budget, embed, f_marker, np, plt):
    f = np.logspace(4, 10, 400)
    b = budget(f)
    fig, ax = plt.subplots(figsize=(5.6, 2.9) if embed else (8, 3.8))
    ax.semilogx(f, b["R"], color=C_R, lw=2, label="$R$ (reflection)")
    ax.semilogx(f, b["A"], color=C_A, lw=2, label="$A$ (absorption)")
    ax.semilogx(f, b["B"], color=C_B, lw=2, label="$B$ (re-reflection)")
    ax.semilogx(f, b["SE"], color=C_SE, lw=2.8, label="$SE$ of the sheet")
    if b["slot"] is not None:
        ax.semilogx(f, b["slot"], color=C_SLOT, lw=1.6, ls="--", label="slot limit")
        ax.fill_between(f, -20, b["total"], color=C_SLOT, alpha=0.08, lw=0)
    ax.axvline(f_marker.value, color=GREY, lw=1)
    ax.set_ylim(-20, 330 if embed else 250)
    ax.set_xlim(f[0], f[-1])
    ax.set_xlabel("frequency $f$ (Hz)")
    ax.set_ylabel("dB")
    ax.axhline(0, color=INK, lw=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    if embed:
        ax.legend(frameon=False, ncol=2, loc="upper left", fontsize=8)
    else:
        ax.legend(frameon=False, ncol=5, loc="upper center", bbox_to_anchor=(0.5, -0.2), fontsize=9)
    fig.tight_layout()
    plot = fig
    return (plot,)


@app.cell
def _(budget, f_marker, mo, np):
    p = {k: (None if v is None else float(np.atleast_1d(v)[0])) for k, v in budget(np.array([f_marker.value])).items()}
    fm = f_marker.value
    f_txt = f"{fm / 1e9:g} GHz" if fm >= 1e9 else f"{fm / 1e6:g} MHz" if fm >= 1e6 else f"{fm / 1e3:g} kHz"
    def db(x):
        return "> 300 dB" if x > 300 else f"{x:.0f} dB"

    cards = [
        mo.stat(label="readout frequency", value=f_txt),
        mo.stat(label="skin depth δ", value=f"{p['delta'] * 1e6:.3g} µm"),
        mo.stat(label="R", value=db(p["R"])),
        mo.stat(label="A", value=db(p["A"])),
        mo.stat(label="B", value=f"{p['B'] + 0.0:.1f} dB".replace("-0.0", "0.0")),
        mo.stat(label="SE of the sheet", value=db(p["SE"])),
    ]
    if p["slot"] is not None:
        cards.append(mo.stat(label="with the slot", value=db(p["total"]),
                             caption="the slot wins" if p["slot"] < p["SE"] else "the metal wins"))
    return (cards,)


@app.cell
def _(cards, embed, embed_css, f_marker, metal, mo, plot, r_cm, slot_mm, source, t_um):
    if embed:
        _view = mo.vstack(
            [
                embed_css,
                mo.hstack(
                    [mo.vstack([metal, source, r_cm, t_um, slot_mm, f_marker], gap=0.4), plot],
                    justify="start",
                    align="center",
                    gap=0.5,
                    widths=[1.25, 2],
                ),
                mo.hstack([cards[0]] + cards[2:], justify="space-between"),
            ],
            gap=0.3,
        )
    else:
        _view = mo.vstack(
            [
                mo.hstack(
                    [mo.vstack([metal, t_um, slot_mm, f_marker]), mo.vstack([source, r_cm])],
                    justify="start",
                    gap=3,
                ),
                plot,
                mo.hstack(cards, justify="space-between", wrap=True),
            ]
        )
    _view
    return


@app.cell
def _(embed, mo):
    mo.md(r"""
    ### Try this

    1. **Aluminium, 0.5 mm, plane wave.** Where does $A$ overtake $R$? Why does $B$ only matter at low frequency?
    2. **Switch to a magnetic source at 10 cm.** $R$ collapses at 10 kHz. Which metal rescues you, and through which term?
    3. **Add a 50 mm slot.** Read the total at 1 GHz and 2.4 GHz. Then predict the slot length that keeps 20 dB at 2.4 GHz and check it.
    4. **Thin copper foil (35 µm) at 1 MHz.** Compare with the slide "A 0.5 mm Copper Shield at 1 MHz".
    """) if not embed else None
    return


if __name__ == "__main__":
    app.run()

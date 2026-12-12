"""Shared visual style for the ENG3023 (EMC) Manim videos.

House rules
-----------
* White background; videos are embedded in the lecture slides, so no title cards.
* RED is reserved for the electric field and BLUE for the magnetic field.
  Nothing else on screen uses red or blue.
* All text is typeset by LaTeX (Tex / MathTex). Vectors carry an arrow: \\vec{E}.
* About 30 s per video, one topic per video, slow text transitions.
"""

from manim import DOWN, LEFT, UP, MathTex, Tex, VGroup, config

# ---------------------------------------------------------------- colours
BG = "#FFFFFF"
E_COLOR = "#C62828"  # electric field: red
H_COLOR = "#1565C0"  # magnetic field: blue
INK = "#1A1A1A"  # text, equations, charges, currents
MUTED = "#5F5F5F"  # secondary text, axes
FAINT = "#C8C8C8"  # grid lines, guides, wavefronts
COPPER = "#8D6E63"  # conductors, wires
DIELECTRIC = "#ECEFF1"  # fills
METAL = "#90A4AE"  # ground planes, shields
INCIDENT = "#424242"  # signal waveform
REFLECTED = "#EF8F00"  # spectra, induced/coupled signals
TOTAL = "#2E7D32"  # highlights
POYNTING = "#6A1B9A"  # Poynting vector

# ---------------------------------------------------------------- pacing (s)
FADE = 1.2  # text fade in / out
HOLD = 4.0  # minimum time a caption stays on screen

_PREAMBLE = r"""
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
"""


def setup():
    """Call once at module import in every scene file."""
    config.background_color = BG
    from manim import TexTemplate

    tpl = TexTemplate()
    tpl.add_to_preamble(_PREAMBLE)
    config.tex_template = tpl
    Tex.set_default(color=INK)
    MathTex.set_default(color=INK)


def T(text, size=30, color=INK, bold=False):
    """LaTeX text (inline math allowed with $...$)."""
    if bold:
        text = r"\textbf{" + text + "}"
    return Tex(text, font_size=size, color=color)


def M(*tex, size=36, color=INK, **kw):
    """LaTeX display math."""
    return MathTex(*tex, font_size=size, color=color, **kw)


def caption(text, size=30):
    """Bottom caption, LaTeX."""
    c = T(r"\mbox{" + text + "}", size=size, color=MUTED)
    if c.width > 13.2:
        c.scale_to_fit_width(13.2)
    c.add_background_rectangle(color=BG, opacity=0.92, buff=0.1)
    return c.to_edge(DOWN, buff=0.35).set_z_index(10)


def lines(*rows, size=26, color=INK, bold=False, buff=0.12):
    return VGroup(*[T(r, size, color, bold) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def bg(mob, opacity=0.88):
    """White backing so a label stays readable over field lines."""
    return mob.add_background_rectangle(color=BG, opacity=opacity, buff=0.06)

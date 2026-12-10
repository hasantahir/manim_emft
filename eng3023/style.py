"""Shared visual style for the ENG3023 (EMC) Manim videos.

House rules
-----------
* White background.
* RED is reserved for the electric field (E, D) and BLUE for the magnetic
  field (H, B). Nothing else on screen uses red or blue.
* Everything else uses the neutral / accent colours below.
"""

import manimpango
from manim import (
    DOWN,
    LEFT,
    UP,
    Line,
    MathTex,
    Rectangle,
    Tex,
    Text,
    VGroup,
    config,
)

# ---------------------------------------------------------------- colours
BG = "#FFFFFF"
E_COLOR = "#C62828"  # electric field: red
H_COLOR = "#1565C0"  # magnetic field: blue
INK = "#1A1A1A"  # text, equations, charges, currents
MUTED = "#6B6B6B"  # secondary text, axes
FAINT = "#BDBDBD"  # grid lines, guides
COPPER = "#8D6E63"  # conductors, wires, PCB copper
DIELECTRIC = "#ECEFF1"  # substrates, dielectrics (fill)
METAL = "#90A4AE"  # shields, enclosures, ground planes
INCIDENT = "#424242"  # incident wave / signal waveform
REFLECTED = "#EF8F00"  # reflected wave, noise, interference
TOTAL = "#2E7D32"  # sums, highlights, "good" outcome
POYNTING = "#6A1B9A"  # Poynting vector / power flow

# ---------------------------------------------------------------- fonts
_PREFERRED = ["Inter", "Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"]
_available = set(manimpango.list_fonts())
FONT = next((f for f in _PREFERRED if f in _available), "")


def setup():
    """Call once at module import in every scene file."""
    config.background_color = BG
    Text.set_default(font=FONT, color=INK)
    MathTex.set_default(color=INK)
    Tex.set_default(color=INK)


def T(text, size=32, color=INK, weight="NORMAL", **kw):
    """House-style Text.

    Rendered at 2x and scaled down: Pango drops word spaces in small bold text.
    """
    return Text(text, font=FONT, font_size=2 * size, color=color, weight=weight, **kw).scale(0.5)


def M(*tex, size=40, color=INK, **kw):
    """House-style MathTex."""
    return MathTex(*tex, font_size=size, color=color, **kw)


def title_card(lecture, title, subtitle=None):
    """Course-branded title block (top-left aligned)."""
    tag = T(f"ENG3023  ·  {lecture}", size=24, color=MUTED)
    head = T(title, size=54, weight="BOLD")
    parts = [tag, head]
    if subtitle:
        parts.append(T(subtitle, size=30, color=MUTED))
    g = VGroup(*parts).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
    rule = Line(LEFT, LEFT + 1.2 * UP * 0, color=REFLECTED, stroke_width=6)
    rule.set_width(1.2).next_to(g, UP, aligned_edge=LEFT, buff=0.3)
    return VGroup(rule, g)


def section_label(text):
    """Small heading used at the top-left during a scene."""
    return T(text, size=30, weight="BOLD").to_corner(UP + LEFT, buff=0.5)


def caption(text, size=26):
    """Bottom caption."""
    c = T(text, size=size, color=MUTED)
    if c.width > 13.0:
        c.scale_to_fit_width(13.0)
    return c.to_edge(DOWN, buff=0.45)


def lines(*rows, size=22, color=INK, weight="NORMAL", buff=0.08):
    """Multi-line text block (one Text per row keeps word spacing intact)."""
    return VGroup(*[T(r, size, color, weight) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def bg(mob, opacity=0.85):
    """White backing so a label stays readable over field lines."""
    return mob.add_background_rectangle(color=BG, opacity=opacity, buff=0.05)


def panel(width, height, fill=DIELECTRIC):
    return Rectangle(width=width, height=height, stroke_width=0, fill_color=fill, fill_opacity=1)

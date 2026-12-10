# ENG3023 (EMC) videos

Manim scenes for the ENG3023 Electromagnetic Compatibility course.

## House style

All scenes import `style.py`:

- white background, **red reserved for the electric field**, **blue for the magnetic field**;
- all text typeset by LaTeX (`Tex` / `MathTex`), vectors written with an arrow (`\vec{E}`);
- no title cards (the videos are embedded in the lecture slides);
- about 30 s per video, one topic per video, captions held for at least 4 s.

Field pictures are computed, not hand-drawn: each file's docstring states the
physics it uses, and every number on screen is calculated in the script.

## Lecture 1

| # | Topic | File | Scene |
| --- | --- | --- | --- |
| 1 | Common-impedance (conducted) coupling | `l1_coupling.py` | `CommonImpedanceCoupling` |
| 2 | Electric-field (capacitive) coupling | `l1_coupling.py` | `ElectricFieldCoupling` |
| 3 | Magnetic-field (inductive) coupling | `l1_coupling.py` | `MagneticFieldCoupling` |
| 4 | Radiated coupling | `l1_coupling.py` | `RadiatedCoupling` |
| 5 | Spectrum of a trapezoidal clock | `l1_spectrum.py` | `TrapezoidSpectrum` |
| 6 | Effect of rise time on the spectrum | `l1_spectrum.py` | `RiseTimeEffect` |

## Render

From the repository root, one scene at a time (parallel renders collide on
Manim's shared LaTeX cache):

```bash
uv run manim -qh --format=mp4 eng3023/l1_coupling.py ElectricFieldCoupling
```

`-qh` gives 1080p at 60 fps; use `-ql` for a quick 480p preview. A LaTeX
installation with `dvisvgm` and `lmodern` is required.

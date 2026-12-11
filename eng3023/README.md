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

## Part 2: Maxwell's equations

Shared helpers (captions, field symbols, crossing counts, live readouts) are in `common.py`.

| # | Topic | File | Scene |
| --- | --- | --- | --- |
| 7 | Flux as a sum of $\vec{E}\cdot\hat{n}\,\Delta A$; tilting gives $\cos\theta$ | `l2_gauss.py` | `FluxIntegral` |
| 8 | Gauss's law: net lines out depends only on enclosed charge | `l2_gauss.py` | `GaussLaw` |
| 9 | Line charge with a Gaussian cylinder (Exercise L2.1) | `l2_gauss.py` | `LineChargeGauss` |
| 10 | Gauss's law for $\vec{B}$: every line closes | `l2_gauss.py` | `GaussMagnetic` |
| 11 | Ampère's law: circulation of $\vec{H}$ round any path | `l2_laws.py` | `AmpereCirculation` |
| 12 | Faraday's law, Lenz, and loop area | `l2_laws.py` | `FaradayLaw` |
| 13 | Displacement current (two surfaces on one ring) | `l2_laws.py` | `DisplacementCurrent` |
| 14 | Divergence as flux per volume of a shrinking box | `l2_operators.py` | `Divergence` |
| 15 | Curl as local rotation (paddle wheel) | `l2_operators.py` | `Curl` |
| 16 | Stokes and divergence theorems by tiling | `l2_operators.py` | `IntegralTheorems` |
| 17 | Phasors: $\partial/\partial t \to j\omega$ | `l2_frequency.py` | `Phasors` |
| 18 | Conduction vs displacement current (seawater) | `l2_frequency.py` | `ConductionDisplacement` |
| 19 | Which Maxwell term sits behind each coupling path | `l2_frequency.py` | `MaxwellCouplingMap` |

## Render

From the repository root, one scene at a time (parallel renders collide on
Manim's shared LaTeX cache):

```bash
uv run manim -qh --format=mp4 eng3023/l1_coupling.py ElectricFieldCoupling
```

`-qh` gives 1080p at 60 fps; use `-ql` for a quick 480p preview. A LaTeX
installation with `dvisvgm` and `lmodern` is required.

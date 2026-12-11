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

## Part 3: Plane waves, loss and shielding

| # | Topic | File | Scene |
| --- | --- | --- | --- |
| 20 | $\vec{E}$ and $\vec{H}$ regenerate each other (curl leapfrog) | `l3_waves.py` | `LeapfrogWave` |
| 21 | Wave equation: curvature in $z$ drives acceleration in $t$ | `l3_waves.py` | `WaveEquationBeads` |
| 22 | Phase velocity $u=\omega/\beta$ and $\lambda = 2\pi/\beta$ (Exercise L3.3) | `l3_waves.py` | `TravellingWave` |
| 23 | Intrinsic impedance $\eta = E/H$ | `l3_waves.py` | `IntrinsicImpedance` |
| 24 | Poynting vector $\vec{E}\times\vec{H}$ | `l3_waves.py` | `PoyntingVector` |
| 25 | $e^{-\gamma z}$ as a shrinking helix: $\beta$ turns it, $\alpha$ shrinks it | `l3_lossy.py` | `PropagationSpiral` |
| 26 | Loss tangent: conductor or dielectric depends on frequency | `l3_lossy.py` | `LossTangent` |
| 27 | Skin depth $\delta = 1/\sqrt{\pi f\mu\sigma}$ | `l3_lossy.py` | `SkinDepth` |
| 28 | Reflection at a boundary and the standing-wave pattern | `l3_shielding.py` | `ReflectionBoundary` |
| 29 | Reflection loss: $377\,\Omega$ against milliohms | `l3_shielding.py` | `ReflectionLoss` |
| 30 | Absorption loss $A = 8.69\,t/\delta$ dB | `l3_shielding.py` | `AbsorptionLoss` |
| 31 | Shielding effectiveness $SE = R + A + B$ against frequency | `l3_shielding.py` | `ShieldingEffectiveness` |
| 32 | Slot leakage: $SE = 20\log_{10}(\lambda/2l)$ | `l3_shielding.py` | `SlotLeakage` |

## Part 4: Boundary value problems

| # | Topic | File | Scene |
| --- | --- | --- | --- |
| 33 | Pillbox and loop: normal $\vec{D}$ jumps, tangential $\vec{E}$ continues | `l4_boundary.py` | `PillboxBoundary` |
| 34 | Refraction of field lines at a dielectric boundary | `l4_boundary.py` | `FieldLineRefraction` |
| 35 | Perfect conductor: surface charge and current | `l4_boundary.py` | `ConductorBoundary` |
| 36 | Laplace's equation solved by relaxation | `l4_boundary.py` | `LaplaceRelaxation` |
| 37 | Uniqueness theorem: two methods, one answer | `l4_boundary.py` | `Uniqueness` |
| 38 | Method of images and induced surface charge | `l4_boundary.py` | `MethodOfImages` |
| 39 | Separation of variables as a Fourier series | `l4_boundary.py` | `SeparationOfVariables` |
| 40 | Poisson's equation: curvature means charge | `l4_boundary.py` | `PoissonCurvature` |

## Part 5: Smith chart and matching

| # | Topic | File | Scene |
| --- | --- | --- | --- |
| 41 | Reflection coefficient $\Gamma$ on a line | `l5_smith.py` | `ReflectionOnLine` |
| 42 | $\Gamma = (z-1)/(z+1)$ maps the $z$ half-plane to a disc | `l5_smith.py` | `MobiusMap` |
| 43 | Reading $|\Gamma|$, VSWR and return loss | `l5_smith.py` | `ReadingTheChart` |
| 44 | Moving along a line rotates $\Gamma$ | `l5_smith.py` | `LineRotation` |
| 45 | The admittance chart | `l5_smith.py` | `AdmittanceChart` |
| 46 | Series and shunt elements move along circles | `l5_smith.py` | `ElementMoves` |
| 47 | L-network match (two solutions) | `l5_smith.py` | `LNetworkMatch` |
| 48 | Single-stub match | `l5_smith.py` | `SingleStubMatch` |
| 49 | Bandwidth of a match | `l5_smith.py` | `MatchBandwidth` |
| 50 | Tutorial example, worked on the chart | `l5_smith.py` | `TutorialMatch` |

## Part 6: Antennas

| # | Topic | File | Scene |
| --- | --- | --- | --- |
| 51 | Radiation from an accelerated charge (field-line kink) | `l6_antennas.py` | `KinkRadiation` |
| 52 | Retarded potential: the field arrives at $t - r/c$ | `l6_antennas.py` | `RetardedPotential` |
| 53 | Near field and far field of a short dipole | `l6_antennas.py` | `NearFarField` |
| 54 | Field lines detaching from a dipole | `l6_antennas.py` | `DipoleFieldLines` |
| 55 | Radiation pattern $\sin\theta$ in 3D and in dB | `l6_antennas.py` | `RadiationPattern` |
| 56 | Radiated power and radiation resistance | `l6_antennas.py` | `RadiatedPower` |
| 57 | The half-wave dipole | `l6_antennas.py` | `HalfWaveDipole` |
| 58 | Directivity | `l6_antennas.py` | `Directivity` |
| 59 | Two-element array | `l6_antennas.py` | `TwoElementArray` |
| 60 | Differential vs common-mode radiation from cables | `l6_antennas.py` | `CommonModeRadiation` |
| 61 | Friis link budget | `l6_antennas.py` | `FriisLink` |

## Blender 3D layer (trial: video 55)

`blender/radiation_pattern.py` renders the 3D part of video 55 with Blender's Cycles engine (lit, see-through
pattern surface), and `l6_overlays.py::RadiationPatternOverlay` renders the LaTeX captions, the $z$ label and
the dB plot on a transparent background. Both are keyed to `blender/timeline_rp.py`.

```bash
uv venv /tmp/bvenv --python 3.13 && VIRTUAL_ENV=/tmp/bvenv uv pip install bpy
/tmp/bvenv/bin/python eng3023/blender/radiation_pattern.py -- --project /tmp/bl/rp_proj.json   # z-label positions
/tmp/bvenv/bin/python eng3023/blender/radiation_pattern.py -- --render /tmp/bl/rp              # 3D frames
RP_PROJ=/tmp/bl/rp_proj.json uv run manim -qh --transparent --frame_rate 30 eng3023/l6_overlays.py RadiationPatternOverlay
eng3023/blender/composite_rp.sh /tmp/bl/rp media/videos/l6_overlays/1080p30/RadiationPatternOverlay.mov RadiationPattern3D.mp4
```

Frames where nothing moves are copied rather than re-rendered. On a 4-core CPU the 3D layer takes about an hour.

## Render

From the repository root. To render several scenes in parallel, give each
process its own `--media_dir`, otherwise they collide on Manim's LaTeX cache:

```bash
uv run manim -qh --format=mp4 eng3023/l1_coupling.py ElectricFieldCoupling
```

`-qh` gives 1080p at 60 fps; use `-ql` for a quick 480p preview. A LaTeX
installation with `dvisvgm` and `lmodern` is required.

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

## Tutorial 3: case study, EMC inside a quantum processor

Based on Molavi et al., [arXiv:2609.22442](https://arxiv.org/abs/2609.22442). Core concept: a
two-pad qubit picks up the *difference* of the package cavity mode across it, so its coupling
follows the slope of the mode.

| # | Topic | File | Scene |
| --- | --- | --- | --- |
| T3-1 | The package box as a resonant cavity (TM110, 7.07 to 6.5 GHz) | `t3_package.py` | `BoxMode` |
| T3-2 | Differential pickup: coupling follows the slope of the mode | `t3_package.py` | `DifferentialPickup` |
| T3-3 | Coupling map across the 10 by 10 qubit array | `t3_package.py` | `CouplingMap` |
| T3-4 | Avoided crossing: the minimum gap is 2g | `t3_package.py` | `AvoidedCrossing` |

## Tutorial 4: case study, USB 3.0 noise in the 2.4 GHz Wi-Fi band

Based on Intel document [327216](https://www.usb.org/sites/default/files/327216.pdf). Core concept:
noise inside the receiver's own band cannot be filtered out, so it must be stopped at the source
or along the path. The slides use the Blender versions (table below); `t4_usb_wifi.py` is the quick 2D fallback.

| # | Topic | File | Scene |
| --- | --- | --- | --- |
| T4-1 | Spectrum of USB 3.0 data across the 2.4 GHz band | `t4_usb_wifi.py` | `DataSpectrum` |
| T4-2 | In-band noise cannot be filtered out | `t4_usb_wifi.py` | `NoiseFloor` |
| T4-3 | A poor connector bond drives the cable shield | `t4_usb_wifi.py` | `ConnectorLeak` |
| T4-4 | A higher noise floor shortens the range | `t4_usb_wifi.py` | `RangeLoss` |

## Tutorial 6: case study, satellites and radio astronomy

Core concept: an emission limit protects only the receptor it was written for. The four videos exist only as
Blender versions (table below). `satellites/constellation.py` reproduces the numbers on the slides, and
`satellites/after_effects.py` calculates the two simulated telescope images.

## Tutorial 7: reading a weak signal

Built on a photothermal microscope: a change of 0.55 % in the light from a 1 um bead has to be measured next to
mains and wireless-charger fields. Core concept: gain, loop area and shielding each act on a different term of the
signal-to-noise ratio. These videos exist only as Blender versions (table below).

| # | Topic | Main numbers |
| --- | --- | --- |
| T7-1 | Hot and cold frames: averaging pairs brings the bead out of the noise | signal/noise 0.44 for one pair, 9.9 for 500 |
| T7-2 | A photomultiplier amplifies before the resistor adds its noise | gain 100 000; signal/noise 1.1 and 5.7 at 1 nW |
| T7-3 | Pickup of a wireless charger's field by a cable loop | 63 uV for 10 cm^2, 0.63 uV for a twisted pair |
| T7-4 | A thin aluminium shield at 50 Hz and at 100 kHz | shielding 0.85 dB and 71 dB |

The charger field (0.1 uT), loop area, light level (1 nW), bandwidth (100 Hz) and photon count per frame are
assumed values; each script states its assumptions in its docstring.

## Blender 3D layer

The 3D videos also have a Blender version: lit, solid geometry rendered with Cycles, with a projector-friendly
palette (darker, more saturated colours, thicker lines, less translucency). Each has two layers keyed to
the same timeline module (`blender/tl_*.py`):

- a Blender script (`blender/*.py`, shared code in `blender/bl_common.py`) that renders the 3D frames, and
- a Manim overlay (`l2_overlays.py`, `l3_overlays.py`, `l6_overlays.py`, `t4_overlays.py`, `t6_overlays.py`, `t7_overlays.py`, base class in `overlay.py`) with
  the LaTeX captions, formulas and plots on a transparent background. Labels on 3D objects follow screen
  positions that the Blender script exports with `--project`.

| # | Blender script | Overlay scene |
|---|---|---|
| 7 | `flux_integral.py` | `l2_overlays.py::FluxIntegralOverlay` |
| 9 | `line_charge_gauss.py` | `l2_overlays.py::LineChargeGaussOverlay` |
| 12 | `faraday_law.py` | `l2_overlays.py::FaradayLawOverlay` |
| 13 | `displacement_current.py` | `l2_overlays.py::DisplacementCurrentOverlay` |
| 20 | `leapfrog_wave.py` | `l3_overlays.py::LeapfrogWaveOverlay` |
| 23 | `intrinsic_impedance.py` | `l3_overlays.py::IntrinsicImpedanceOverlay` |
| 24 | `poynting_vector.py` | `l3_overlays.py::PoyntingVectorOverlay` |
| 25 | `propagation_spiral.py` | `l3_overlays.py::PropagationSpiralOverlay` |
| 28 | `reflection_wall.py` | `l3_overlays.py::ReflectionWallOverlay` |
| 32 | `slot_leakage.py` | `l3_overlays.py::SlotLeakageOverlay` |
| 55 | `radiation_pattern.py` | `l6_overlays.py::RadiationPatternOverlay` |
| 56 | `radiated_power.py` | `l6_overlays.py::RadiatedPowerOverlay` |
| 57 | `halfwave_dipole.py` | `l6_overlays.py::HalfWaveDipoleOverlay` |
| 59 | `two_element_array.py` | `l6_overlays.py::TwoElementArrayOverlay` |
| 60 | `common_mode.py` | `l6_overlays.py::CommonModeOverlay` |
| T4-1 | `data_spectrum.py` | `t4_overlays.py::DataSpectrumOverlay` |
| T4-2 | `noise_floor.py` | `t4_overlays.py::NoiseFloorOverlay` |
| T4-3 | `connector_leak.py` | `t4_overlays.py::ConnectorLeakOverlay` |
| T4-4 | `range_loss.py` | `t4_overlays.py::RangeLossOverlay` |
| T6-1 | `satellite_cable.py` | `t6_overlays.py::SatelliteCableOverlay` |
| T6-2 | `constellation_sum.py` | `t6_overlays.py::ConstellationSumOverlay` |
| T6-3 | `beam_crossing.py` | `t6_overlays.py::BeamCrossingOverlay` |
| T6-4 | `data_loss.py` | `t6_overlays.py::DataLossOverlay` |
| T7-1 | `hot_cold.py` | `t7_overlays.py::HotColdPairOverlay` |
| T7-2 | `photomultiplier.py` | `t7_overlays.py::PhotomultiplierGainOverlay` |
| T7-3 | `loop_pickup.py` | `t7_overlays.py::LoopPickupOverlay` |
| T7-4 | `shield_frequency.py` | `t7_overlays.py::ShieldFrequencyOverlay` |

```bash
uv venv /tmp/bvenv --python 3.13 && VIRTUAL_ENV=/tmp/bvenv uv pip install bpy   # Blender as a Python module
# build.sh SCRIPT OVERLAY_FILE OVERLAY_SCENE FADE_START OUT.mp4: labels, overlay, 3D frames, composite
SAMPLES=16 eng3023/blender/build.sh faraday_law.py l2_overlays.py FaradayLawOverlay 30.4 FaradayLaw-Blender.mp4
/tmp/bvenv/bin/python eng3023/blender/faraday_law.py -- --still 5 20 --render /tmp/stills   # quick stills
```

Only Cycles on the CPU works headless (EEVEE needs a GPU). Frames where nothing moves are copied rather than
re-rendered; a video takes 30 to 90 minutes on a 4-core CPU. The Tutorial 4 scenes (props in `t4_models.py`) are
denoised with Open Image Denoise, so `RES=75 SAMPLES=3` is enough for them. The Tutorial 6 scenes (props in
`t6_models.py`, physics in `tl_t6.py`) have no 2D fallback and were built with `RENDER_FPS=24 RES=67`; two simulated
telescope images come from `satellites/after_effects.py`. The Tutorial 7 scenes (`t7_common.py`) set their own sample
count: run them with `RES=75`. `composite.sh` un-premultiplies Manim's
transparent `.mov` before overlaying it, and fades the 3D layer to white at the end.

## Render

From the repository root. To render several scenes in parallel, give each
process its own `--media_dir`, otherwise they collide on Manim's LaTeX cache:

```bash
uv run manim -qh --format=mp4 eng3023/l1_coupling.py ElectricFieldCoupling
```

`-qh` gives 1080p at 60 fps; use `-ql` for a quick 480p preview. A LaTeX
installation with `dvisvgm` and `lmodern` is required.

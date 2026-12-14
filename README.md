# Manim EMFT

Animations and figures for teaching electromagnetic field theory and
electromagnetic compatibility (EMC) at the University of Glasgow.

The aim of every video is to make the abstract mathematics visible: each one
states one idea, shows the field or the equation behind it, and ends on what
the student should take away. Scenes are written in
[Manim Community Edition](https://www.manim.community/) and the static
diagrams in TikZ.

## Gallery

The previews below are sped up and reduced to 480 px; render a scene yourself
(see [Rendering](#rendering)) for the full-quality 1080p video.

### ENG3023 Electromagnetic Compatibility: Lecture 1

| | | |
| :---: | :---: | :---: |
| ![Common-impedance coupling](docs/media/eng3023_l1_common_impedance_coupling.gif) | ![Electric-field coupling](docs/media/eng3023_l1_electric_field_coupling.gif) | ![Magnetic-field coupling](docs/media/eng3023_l1_magnetic_field_coupling.gif) |
| **Common-impedance coupling**<br>`CommonImpedanceCoupling` | **Electric-field (capacitive) coupling**<br>`ElectricFieldCoupling` | **Magnetic-field (inductive) coupling**<br>`MagneticFieldCoupling` |
| ![Radiated coupling](docs/media/eng3023_l1_radiated_coupling.gif) | ![Trapezoid spectrum](docs/media/eng3023_l1_trapezoid_spectrum.gif) | ![Rise-time effect](docs/media/eng3023_l1_rise_time_effect.gif) |
| **Radiated coupling**<br>`RadiatedCoupling` | **Spectrum of a trapezoidal clock**<br>`TrapezoidSpectrum` | **Effect of rise time on the spectrum**<br>`RiseTimeEffect` |

Source: [`eng3023/`](eng3023/) (all 61 ENG3023 scenes across Parts 1–6, including 14 Blender 3D composited animations, are catalogued in [`eng3023/README.md`](eng3023/README.md); Slidev lecture decks, printable handouts and accessibility tooling live in [`slides/`](slides/README.md)).

### Magnetostatics

| | | |
| :---: | :---: | :---: |
| ![Divergence and curl](docs/media/div_curl.gif) | ![Stokes and Ampère](docs/media/amperes_law.gif) | ![Ampère's law for a wire](docs/media/biot_savart_amperes_law.gif) |
| **Divergence and curl of E and B**<br>`div_curl.py` · `ElectromagneticsVectorFields` | **Ampère's law: integral to differential form via Stokes**<br>`amperes_law.py` · `AmperesLawDerivation` | **Ampère's law: B inside and outside a wire**<br>`biot_savart.py` · `AmpLaw` |
| ![Biot-Savart law](docs/media/biot_savart_law.gif) | ![Biot-Savart for a loop](docs/media/biot_savart_loop.gif) | ![Relativistic origin of B](docs/media/charge_origin.gif) |
| **Biot–Savart law on the axis of a loop**<br>`biot_savart.py` · `BiotSavartLaw` | **Biot–Savart: summing current elements on a loop**<br>`biot_savart_loop.py` · `BiotSavartLoop` | **Magnetism as a relativistic effect**<br>`charge_origin.py` · `RelativisticMagnetism` |
| ![Two parallel wires](docs/media/wire.gif) | ![Lorentz force](docs/media/lorentz.gif) | ![Hall effect](docs/media/hall.gif) |
| **Field of a wire and force between two wires**<br>`wire.py` · `WireAttraction` | **Lorentz force on a moving charge, then B of a loop**<br>`lorentz.py` · `VideoConcept1` | **Hall effect**<br>`hall.py` · `HallEffectWhiteBg` |
| ![Magnetic materials](docs/media/magnetic_materials.gif) | ![Divergence](docs/media/divergence.gif) | ![Curl](docs/media/curl.gif) |
| **Dia-, para- and ferromagnetism**<br>`magnetic_materials.py` · `MagneticMaterialsClear` | **Divergence of E (short)**<br>`em_classes.py` · `DivergenceScene` | **Curl of B (short)**<br>`em_classes.py` · `CurlScene` |

`em_classes.py` also has `CoulombScene` and `BiotSavartScene`, two short
clips in the same style.

### TikZ figures

| | | |
| :---: | :---: | :---: |
| ![Boundary conditions](figures/bc.svg) | ![Coaxial cable](figures/coax.svg) | ![Solenoid](figures/solenoid.svg) |
| `bc` boundary conditions | `coax` coaxial cable | `solenoid` |
| ![Toroid](figures/toroid_ex_just.svg) | ![Hysteresis](figures/hysteresis.svg) | ![Magnetisation](figures/magnetisation.svg) |
| `toroid_ex_just` toroid | `hysteresis` B–H loop | `magnetisation` |

All 17 figures (sources, PDFs and SVGs) are in [`figures/`](figures/).

## Repository layout

```text
manim_emft/
├── eng3023/              61 ENG3023 EMC course videos (see eng3023/README.md)
│   ├── style.py          shared house style (colours, LaTeX template, helpers)
│   ├── l<N>_<topic>.py   Manim scenes for course block N
│   └── blender/          Cycles 3D layer + Manim overlay pipeline (14 scenes)
├── slides/               Slidev decks for ENG3023 Lectures 1–10 & Tutorials 1–2 (see slides/README.md)
│   ├── figures/          TikZ figures and A4 student handouts (formula sheet, blank Smith chart)
│   ├── public/           built SVGs, handouts, video posters and WebVTT captions
│   ├── scripts/          accessible PDF/UA export, WCAG AA contrast check, video & caption tools
│   └── site/             student course portal landing page (GitHub Pages)
├── magnetostatics/       magnetostatics lectures (div/curl, Ampère, Biot–Savart, forces, materials)
│   ├── stills/           PNG stills that some scenes save for the slides
│   └── archive/          earlier variants kept for reference (dark background, voice-over)
├── figures/              TikZ diagrams (.tikz source, .pdf and .svg output) and build.sh
├── docs/
│   ├── media/            GIF previews used in this README
│   └── make_preview.sh   turns a rendered video into a preview GIF
├── pyproject.toml        Python dependencies (managed with uv; optional `slides` & `archive` extras)
└── uv.lock
```

New material goes in a folder per course or topic, next to `eng3023/` and
`magnetostatics/`, so each folder stays self-contained.

## Setup

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. Install a LaTeX distribution with `dvisvgm` (Manim typesets all text with it),
   plus `pdf2svg` for the TikZ figures. On Ubuntu or Debian:

   ```bash
   sudo apt install texlive-latex-extra texlive-fonts-recommended texlive-science \
                    cm-super lmodern dvisvgm pdf2svg ffmpeg \
                    libcairo2-dev libpango1.0-dev pkg-config
   ```

   On macOS, install [MacTeX](https://www.tug.org/mactex/) and then
   `brew install pdf2svg ffmpeg pkg-config cairo pango`.
3. Install the Python dependencies:

   ```bash
   uv sync
   ```

   The voice-over scripts in `magnetostatics/archive/` also need
   `uv sync --extra archive`.

## Rendering

Run every command from the repository root and render one scene at a time
(parallel renders collide on Manim's shared LaTeX cache):

```bash
uv run manim -qh --format=mp4 <file.py> <SceneName>
```

For example:

```bash
uv run manim -qh eng3023/l1_coupling.py ElectricFieldCoupling
uv run manim -qh magnetostatics/hall.py HallEffectWhiteBg
```

| Flag | Meaning |
| --- | --- |
| `-ql` / `-qm` / `-qh` / `-qk` | 480p15 / 720p30 / 1080p60 / 4K60 |
| `-p` | open the video when it finishes |
| `-s` | save only the last frame as a PNG |
| `--disable_caching` | force a fresh render of every animation |

Videos are written to `media/videos/<file>/<quality>/<SceneName>.mp4`
(ignored by git). Scenes in `magnetostatics/` that save slide stills write
them to `magnetostatics/stills/`.

### Figures

```bash
./figures/build.sh            # every figure: .tikz -> .pdf -> .svg
./figures/build.sh coax bc    # only the named ones
```

### README previews

```bash
uv run manim -ql magnetostatics/hall.py HallEffectWhiteBg
docs/make_preview.sh media/videos/hall/480p15/HallEffectWhiteBg.mp4 hall 2
```

The last argument is the speed-up factor. The GIF lands in `docs/media/`.

## House style

- White background. **Red** is reserved for the electric field **E**,
  **blue** for the magnetic field **B** / **H**.
- All on-screen text is typeset in LaTeX (`Tex` / `MathTex`); vectors carry an
  arrow, `\vec{E}`.
- One topic per video, about 30 s, with no title card (the videos are
  embedded in the lecture slides). Transitions are slow enough to read.
- Textbook terminology only.
- Field pictures are computed from the physics, not drawn by hand, and every
  number on screen is calculated in the script.

The `eng3023/` scenes import these settings from `eng3023/style.py`. The older
magnetostatics scenes predate it and still use some plain `Text` and other
colours.

## Adding a scene

1. Put it in the folder for its course or topic, named after the lecture and
   topic (for example `eng3023/l3_skin_depth.py`).
2. Start the file with a docstring giving the idea, the learning outcome and
   the physics used.
3. Render a preview GIF with `docs/make_preview.sh` and add it to the gallery
   above.

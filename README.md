# ENG3023 Electromagnetic Compatibility

Interactive lecture slides, worked tutorials, printable handouts, and visual
animations for **ENG3023 Electromagnetic Compatibility** (and supplementary
magnetostatics) at the James Watt School of Engineering, University of Glasgow.

Electromagnetics is much easier to grasp when you can actually see the fields
move. Every animation here focuses on one physical idea, computes the fields
directly from Maxwell's equations, and ends on the takeaway you need for class,
labs, and design work.

> [!TIP]
> **Students — you don't need to install anything to use this course.**
>
> **[Open the ENG3023 Course Portal →](https://hasantahir.github.io/manim_emft/)**
>
> Quick links: [Formula & Constants Sheet (A4 PDF)](https://hasantahir.github.io/manim_emft/handouts/formula-sheet.pdf) · [Blank Smith Chart (A4 PDF)](https://hasantahir.github.io/manim_emft/handouts/smith-chart-blank.pdf) · [Searchable Animation Transcripts](https://hasantahir.github.io/manim_emft/handouts/video-transcripts.html)

---

## How to get the most out of these materials

- **Use the web slides directly in your browser.** Use the arrow keys to step
  through equations and reveal answers at your own pace, and press **`o`** on
  any deck to jump between slides in overview mode.
- **Follow one product through the course.** All ten lectures use the same
  invented example, a motor controller that is 8 dB over an emissions limit at
  30 MHz. Each lecture answers one question about it. Try each **vote** and
  **exam practice** question on paper before you click to reveal the answer.
- **Print the handouts for tutorials and Labs 1–3.** Keep the
  [one-page Formula Sheet](https://hasantahir.github.io/manim_emft/handouts/formula-sheet.pdf)
  beside you while working through problems, and print a few copies of the
  [Blank Smith Chart](https://hasantahir.github.io/manim_emft/handouts/smith-chart-blank.pdf)
  with a compass and ruler for Lecture 8 and Tutorial 2.
- **Revise with the summaries and the videos.** Every lecture ends with a
  summary table and an exam practice question. All
  74 videos, each with its transcript, are on the page
  [Course Videos and Transcripts](https://hasantahir.github.io/manim_emft/handouts/video-transcripts.html).
- **One colour rule everywhere:** **Red** is always the electric field
  (**E** / **D**); **blue** is always the magnetic field (**B** / **H**).

---

## Course map

| Session | Topic | Key ideas | Slides |
| --- | --- | --- | --- |
| **Lecture 1** | Introduction to EMC | Sources, coupling paths, receptors, clock spectra | [Open deck](https://hasantahir.github.io/manim_emft/lecture1/) |
| **Lecture 2** | Maxwell's Equations (Integral Form) | Gauss, Ampère, Faraday, displacement current | [Open deck](https://hasantahir.github.io/manim_emft/lecture2/) |
| **Lecture 3** | Maxwell's Equations (Differential & Phasors) | Divergence, curl, materials, time-harmonic form | [Open deck](https://hasantahir.github.io/manim_emft/lecture3/) |
| **Lecture 4** | Plane Waves in Lossless Media | Wave equation, TEM waves, intrinsic impedance, Poynting | [Open deck](https://hasantahir.github.io/manim_emft/lecture4/) |
| **Lecture 5** | Lossy Media & Skin Depth | Attenuation, loss tangent, skin depth, dB and Nepers | [Open deck](https://hasantahir.github.io/manim_emft/lecture5/) |
| **Lecture 6** | Reflection & Shielding | Normal incidence, SE = R + A + B, near fields, slots | [Open deck](https://hasantahir.github.io/manim_emft/lecture6/) |
| **Tutorial 1** | Plane Waves & Shielding | Worked exam-style problems & lab connections | [Open deck](https://hasantahir.github.io/manim_emft/tutorial1/) |
| **Lecture 7** | Boundary Value Problems | Boundary conditions, Laplace/Poisson, images, relaxation | [Open deck](https://hasantahir.github.io/manim_emft/lecture7/) |
| **Tutorial 3** | EMC Inside a Quantum Processor | Case study: package cavity mode, differential pickup, coupling map ([arXiv:2609.22442](https://arxiv.org/abs/2609.22442)) | [Open deck](https://hasantahir.github.io/manim_emft/tutorial3/) |
| **Lecture 8** | The Smith Chart & Matching | Reflection coefficient, immittance grid, L-networks, stubs | [Open deck](https://hasantahir.github.io/manim_emft/lecture8/) |
| **Tutorial 2** | Smith Chart Matching | Worked L-network and quarter-wave matching | [Open deck](https://hasantahir.github.io/manim_emft/tutorial2/) |
| **Lecture 9** | Antennas I: Current to Radiation | Accelerated charges, retarded potentials, Hertzian dipole | [Open deck](https://hasantahir.github.io/manim_emft/lecture9/) |
| **Lecture 10** | Antennas II: Dipoles to Cables | Half-wave dipole, gain, arrays, DM/CM cable radiation, Friis | [Open deck](https://hasantahir.github.io/manim_emft/lecture10/) |
| **Tutorial 4** | USB 3.0 Meets Wi-Fi | Case study: data spectrum, noise floor, connector bonding, range ([Intel 327216](https://www.usb.org/sites/default/files/327216.pdf)) | [Open deck](https://hasantahir.github.io/manim_emft/tutorial4/) |
| **Tutorial 5** | One Circuit, Three Boards | An introduction to circuit boards: the return current, loop area, ground plane gaps and automatic design checks, on real KiCad boards | [Open deck](https://hasantahir.github.io/manim_emft/tutorial5/) |
| **Tutorial 6** | Satellites and Radio Astronomy | Case study: unintended radiation from satellites, one satellite against 4,408, effect on the data, and what the rules cover ([Di Vruno et al. 2023](https://arxiv.org/abs/2307.02316)) | [Open deck](https://hasantahir.github.io/manim_emft/tutorial6/) |

---

## Inside the animations

Here is a sample of the visualisations you will meet in the course (sped up for
preview; full-speed clips play inside the lectures). Curious how a plot or field
pattern is calculated? Every Python script in [`eng3023/`](eng3023/README.md)
and [`magnetostatics/`](magnetostatics/) starts with a short note explaining
the physics behind it.

### ENG3023 Lecture 1: Coupling & Clock Spectra

| | | |
| :---: | :---: | :---: |
| ![Common-impedance coupling](docs/media/eng3023_l1_common_impedance_coupling.gif) | ![Electric-field coupling](docs/media/eng3023_l1_electric_field_coupling.gif) | ![Magnetic-field coupling](docs/media/eng3023_l1_magnetic_field_coupling.gif) |
| **Common-impedance coupling** | **Electric-field (capacitive) coupling** | **Magnetic-field (inductive) coupling** |
| ![Radiated coupling](docs/media/eng3023_l1_radiated_coupling.gif) | ![Trapezoid spectrum](docs/media/eng3023_l1_trapezoid_spectrum.gif) | ![Rise-time effect](docs/media/eng3023_l1_rise_time_effect.gif) |
| **Radiated coupling** | **Spectrum of a trapezoidal clock** | **Effect of rise time on the spectrum** |

All 61 ENG3023 animation scripts (including 14 Blender 3D scenes) are indexed
in [`eng3023/README.md`](eng3023/README.md).

### Supplementary Magnetostatics Visualisations

Helpful revision clips covering divergence, curl, Ampère's law, Biot–Savart,
forces on currents, and magnetic materials:

| | | |
| :---: | :---: | :---: |
| ![Divergence and curl](docs/media/div_curl.gif) | ![Stokes and Ampère](docs/media/amperes_law.gif) | ![Ampère's law for a wire](docs/media/biot_savart_amperes_law.gif) |
| **Divergence and curl of E and B** | **Stokes' theorem & Ampère's law** | **B inside and outside a wire** |
| ![Biot-Savart law](docs/media/biot_savart_law.gif) | ![Biot-Savart for a loop](docs/media/biot_savart_loop.gif) | ![Relativistic origin of B](docs/media/charge_origin.gif) |
| **Biot–Savart on the axis of a loop** | **Summing current elements on a loop** | **Magnetism as a relativistic effect** |
| ![Two parallel wires](docs/media/wire.gif) | ![Lorentz force](docs/media/lorentz.gif) | ![Hall effect](docs/media/hall.gif) |
| **Force between two parallel wires** | **Lorentz force & field of a loop** | **Hall effect** |
| ![Magnetic materials](docs/media/magnetic_materials.gif) | ![Divergence](docs/media/divergence.gif) | ![Curl](docs/media/curl.gif) |
| **Dia-, para- and ferromagnetism** | **Divergence of E** | **Curl of B** |

### Reference Diagrams

| | | |
| :---: | :---: | :---: |
| ![Boundary conditions](figures/bc.svg) | ![Coaxial cable](figures/coax.svg) | ![Solenoid](figures/solenoid.svg) |
| Boundary conditions | Coaxial cable | Solenoid |
| ![Toroid](figures/toroid_ex_just.svg) | ![Hysteresis](figures/hysteresis.svg) | ![Magnetisation](figures/magnetisation.svg) |
| Toroid | B–H hysteresis loop | Magnetisation |

All 17 standalone diagrams (`.tikz`, `.pdf`, `.svg`) live in
[`figures/`](figures/).

---

## For lecturers & contributors: building locally

> Students can safely skip everything below — this section is only needed if
> you are rendering full-resolution videos, editing slide decks, or exporting
> tagged Moodle PDFs on your own machine.

The root [`Makefile`](Makefile) compiles videos, TikZ figures, slides, and PDFs
for any lecture in one command:

```bash
make setup                 # install Python (uv) and Slidev (npm) dependencies
make lecture1              # render videos + build figures + compile Lecture 1 slides
make dev-lecture1          # present Lecture 1 live at http://localhost:3030
make pdf-lecture1          # export tagged accessible PDF for Moodle (slides/lecture1.pdf)
make site                  # build the 16 published decks, landing page & handouts into slides/dist/
make help                  # list every target and option
```

Every deck accepts its full name (`lecture1`–`lecture10`, `tutorial1`–`tutorial6`, `revision1`, `revision2`)
or short alias (`l1`–`l10`, `t1`–`t6`, `r1`, `r2`). Run `make list` to see
all 17 decks with their video and figure counts.

```bash
make l3 QUALITY=l          # fast 480p preview build (l=480p15, m=720p30, h=1080p60, k=4K60)
make l2 BLENDER=1          # render 3D scenes with Cycles/Blender instead of Manim fallback
make videos-l4             # render and install only Lecture 4's videos
make slides-l4             # rebuild Lecture 4's figures and slides without re-rendering videos
make handouts captions     # rebuild A4 handouts, WebVTT captions, and transcript page
make all                   # build all 61 videos, figures, handouts, captions, and the portal
```

Video and figure targets are incremental: existing outputs newer than their
sources are skipped automatically. Use `make -B videos-l1 QUALITY=h` to force
a fresh render at a new quality.

<details>
<summary><strong>Prerequisites, repository layout, house style &amp; single-scene commands</strong></summary>

### Prerequisites

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), Node.js,
and a TeX distribution with `dvisvgm`, `pdf2svg` (or `pdftocairo`), and
`ffmpeg`:

- **macOS:** install [MacTeX](https://www.tug.org/mactex/), then
  `brew install node poppler ffmpeg pkg-config cairo pango`
- **Ubuntu / Debian:**
  `sudo apt install texlive-latex-extra texlive-fonts-recommended texlive-science cm-super lmodern dvisvgm pdf2svg ffmpeg libcairo2-dev libpango1.0-dev pkg-config nodejs npm`

Then run `make setup` (add `uv sync --extra archive` only for legacy
voice-over scripts in `magnetostatics/archive/`).

### Repository layout

```text
manim_emft/
├── Makefile              unified build for ENG3023 videos, figures, handouts, slides & PDFs
├── eng3023/              61 ENG3023 EMC course animations (see eng3023/README.md)
│   ├── style.py          shared house style (colours, LaTeX template, helpers)
│   ├── l<N>_<topic>.py   Manim scenes for course block N
│   ├── blender/          Cycles 3D layer + Manim overlay pipeline (14 scenes)
│   └── trailer/          86-second course trailer: 3D shots, words, soundtrack, edit
├── slides/               Slidev decks for ENG3023 Lectures 1–10 & Tutorials 1–2 (see slides/README.md)
│   ├── figures/          TikZ figures and A4 student handouts
│   ├── public/           built SVGs, handouts, video posters and WebVTT captions
│   ├── scripts/          accessible PDF/UA export, WCAG AA contrast check, video & caption tools
│   └── site/             student course portal landing page (GitHub Pages)
├── magnetostatics/       supplementary magnetostatics scenes and stills
├── figures/              standalone magnetostatics TikZ diagrams and build.sh
├── docs/                 gallery preview GIFs and make_preview.sh
└── pyproject.toml        Python dependencies (managed with uv)
```

### House style & adding a scene

- White background; **red** reserved for **E**, **blue** for **B** / **H**.
- All on-screen text typeset in LaTeX (`Tex` / `MathTex`); vectors carry `\vec{}`.
- One topic per clip (~30 s, no title card), fields computed from the physics.
- Put new scenes in the relevant course folder (e.g. `eng3023/l3_skin_depth.py`)
  with a docstring stating the idea, learning outcome, and physics used.

### Rendering a single scene or preview GIF

```bash
uv run manim -qh --format=mp4 magnetostatics/hall.py HallEffectWhiteBg
make magnetostatics-figures
docs/make_preview.sh media/videos/hall/480p15/HallEffectWhiteBg.mp4 hall 2
```

(Render Manim scenes one at a time unless using separate `--media_dir` paths,
as parallel runs collide on Manim's LaTeX cache; the `Makefile` serializes
renders automatically.)

</details>

# ENG3023 interactive notebooks (marimo)

Reactive Python notebooks embedded in the slides: move a slider and every plot
and number that depends on it updates. Python runs in the browser
(WebAssembly), so the slides need no server. Each notebook follows the video
conventions: one idea, a stated learning outcome, red E and blue H, and a
"Try this" list that ends in a prediction students can check.

| Notebook | Topic | Embedded in |
|---|---|---|
| `l4_fdtd_wave.py` | Lecture 4: a pulse enters a dielectric | L4 |
| `l5_lossy_wave.py` | Lecture 5: a plane wave in a lossy medium | L5 |
| `l6_shielding_budget.py` | Lecture 6: SE = R + A + B with a slot | L6 (1 mm aluminium, 10 cm slot, 30 MHz); T1, "Check It in the Notebook" |
| `l7_laplace_relaxation.py` | Lecture 7: finite differences for Laplace's equation | L7 |
| `l8_smith_match.py` | Lecture 8: L-network matching on the Smith chart | L8 (20 + j40 Ω at 2.4 GHz); T2, "Check Both Solutions" |

In Lectures 4 to 8 the notebook is a backup slide after the closing slide, outside the
50 minutes. On the course site all decks share one copy in `dist/notebooks/`.

## Run on your own machine

```sh
pip install marimo uv numpy matplotlib
marimo run notebooks/l5_lossy_wave.py      # app view, code hidden
marimo edit notebooks/l5_lossy_wave.py     # open the code and change it
```

## How the slides embed them

1. `sh notebooks/build.sh` exports every notebook with `marimo export html-wasm`
   to `slides/public/notebooks/<name>.html`, sharing one `assets/` folder
   (about 24 MB, git-ignored). `slides/scripts/build-site.sh` runs it when
   marimo is installed.
2. A slide uses `<Notebook name="l5_lossy_wave" title="..." />`
   (`slides/components/Notebook.vue`). It loads `<name>.html?embed`: with
   `?embed` the notebook hides its text and page chrome and lays the controls
   beside the plot to fit the slide (878 x 400 px). Extra URL presets go in
   `params`, for example `params="R=60&X=30"` in Tutorial 2.
3. Until Python is ready (10 to 20 s, faster once cached), and in the PDF
   export, the slide shows `slides/public/notebooks/posters/<name>.png`.
   Regenerate the stills after changing a notebook: `node notebooks/make_posters.mjs`.
4. In the lecture: click into the notebook to use it. PageDown/PageUp (clickers)
   still change slides and Escape returns focus to the deck. "open full
   notebook" opens the full version with notes and exercises in a new tab.

The first load needs internet (Pyodide comes from cdn.jsdelivr.net). Offline
fallback: `marimo run notebooks/<name>.py` on the lecture PC.

`slides/scripts/add_notebooks.py` inserted the notebook slides into the earlier
lecture decks and still holds their speaker notes.

## 3D pictures (Blender)

The 3D views in L4, L5, L6 and L7 are rendered ahead of time in Blender, one
WebP frame for every slider combination, and the notebook shows the frame that
matches the sliders. The numbers next to the picture are still computed live.
L8 stays 2D because the Smith chart is a chart.

| Notebook | Script | Frames | What the frames vary |
|---|---|---|---|
| L4 FDTD pulse | `blender/l4_fdtd.py` | 145 | slab εr (2, 4, 6.25, 9), time step, Courant number |
| L5 lossy wave | `blender/l5_lossy.py` | 264 | loss tangent (10^-2 to 10^3), ωt every 15° |
| L6 slot leakage | `blender/l6_slot.py` | 120 | slot length ℓ/λ (0.003 to 0.5, or no slot), wave phase |
| L7 Laplace | `blender/l7_surface.py` | 99 | Jacobi/SOR, grid size, sweeps, or series terms |

Frames live in `notebooks/public/<lecture>/` (about 16 MB, tracked) and
`build.sh` copies them next to the exported pages. To re-render one set
(Blender 5.3 as the `bpy` Python module, Cycles on the CPU, a few seconds a frame):

```sh
cd notebooks/blender
python l5_lossy.py -- --out ../public/l5          # skips frames that exist
python l5_lossy.py -- --out ../public/l5 --only p6_t000 --samples 32
python crop_frames.py ../public/l5                # trim the white margin
```

The scripts reuse `eng3023/blender/bl_common.py` (palette, materials, camera)
through `blender/nb_common.py`. Red is only for E and blue only for H.

## 3D pictures on the lecture slides

The same Blender setup makes the 3D field pictures that replace flat figures and 2D
videos on the slides of L1 to L5, L7, L9 and L10.

| Slide | Script | Output (under `slides/public/`) |
|---|---|---|
| L4 Uniform Plane Waves; L5 A Plane Wave in a Lossy Medium | `blender/slide_waves.py` | `figures3d/lecture4/plane-wave-3d.webp`, `figures3d/lecture5/lossy-wave-3d.webp` |
| L4 Plane Waves and Spherical Waves | `blender/slide_spherical.py` | `figures3d/lecture4/plane-spherical-3d.webp` |
| L5 Skin Depth in a Good Conductor | `eng3023/blender/skin_depth_wire.py` (renders) + `slides/figures/lecture5/skin-wires.tex` | `figures/lecture5/skin-wires.svg` (flat colour = exact current density, no lighting, with profiles and R/R_DC) |
| L2 Gauss's Law; L2 Ampère's Law | `blender/clip_gauss.py`, `blender/clip_ampere.py` | `videos3d/lecture2/*.mp4` (`<Loop3D>`) |
| L1 Magnetic-Field Coupling | `blender/clip_coupling.py` | `videos3d/lecture1/magnetic-coupling.mp4` (video layout, `loop: true`) |
| L9 Field Lines Pinch Off | `blender/clip_dipole.py` | `videos3d/lecture9/dipole-fields.mp4` (video layout, `loop: true`) |
| L1 Capacitive Coupling | `blender/clip_capacitive.py` + `blender/capacitive_overlay.tex` (labels and graphs, needs pdflatex) | `videos3d/lecture1/capacitive-coupling.mp4` (192 frames, already framed: no `crop_frames.py`) |
| L3 Divergence and Curl | `eng3023/blender/field_stills.py` scenes `div`, `curl` | `figures/lecture3/div-curl.svg` |
| L4 Polarisation and a Wire Grid | `field_stills.py` scenes `grid-q`, `grid-a` | `figures/lecture4/wire-grid-question.svg`, `wire-grid-answer.svg` (shown on the click) |
| L7 The Method of Images; L7 Return Current Density Below a Trace | `field_stills.py` scenes `image-r`, `image-i`, `return` | `figures/lecture7/images.svg`, `return-density.svg` (flat colour = exact values, no lighting) |
| L10 Differential-Mode and Common-Mode Current | `field_stills.py` scenes `dm`, `cm` | `figures/lecture10/cm-dm.svg` |

Stills: render with `--out ../../slides/public/figures3d --only <name>`, then
`python crop_one.py <file>` (crops and makes the white background transparent).
`field_stills.py SCENE out.png points.tex 32` writes a cropped transparent picture and its label
positions; copy both to `slides/figures/<deck>/renders/` and run `sh figures/build.sh <deck>` in `slides/`.
Clips: render 144 frames to a folder, `python crop_frames.py <folder>`, then
`sh encode_clip.sh <folder> ../../slides/public/videos3d/<deck>/<name>.mp4`, which also
writes the posters used in the PDF export. The 2D videos they replace are still in the repo.

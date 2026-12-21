# ENG3023 interactive notebooks (marimo)

Reactive Python notebooks embedded in the slides: move a slider and every plot
and number that depends on it updates. Python runs in the browser
(WebAssembly), so the slides need no server. Each notebook follows the video
conventions: one idea, a stated learning outcome, red E and blue H, and a
"Try this" list that ends in a prediction students can check.

| Notebook | Embedded in | Slide title | Slides it extends |
|---|---|---|---|
| `l4_fdtd_wave.py` | L4 | A Pulse Meets a Dielectric | Mutual Regeneration; A Wave in a Dielectric; Simulate a 1D FDTD Wave |
| `l5_lossy_wave.py` | L5 | Explore a Lossy Medium | A Plane Wave in a Lossy Medium; Copper at 1 MHz |
| `l6_shielding_budget.py` | L6, T1 | Build a Shielding Budget; Check It in the Notebook | SE = R + A + B; Apertures Limit Real Enclosures; T1 Problems 5 and 6 |
| `l7_laplace_relaxation.py` | L7 | Relax the Grid Yourself | Building the Trough Term by Term; Watching the Grid Relax; Uniqueness |
| `l8_smith_match.py` | L8, T2 | Design the Match Yourself; Check Both Solutions | 20 + j40 Ω to 50 Ω; Match Across a Band; T2 Problem 3 |

## Run on your own machine

```sh
pip install marimo numpy matplotlib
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

The Explore slides are inserted by `slides/scripts/add_notebooks.py`
(idempotent), which also holds each slide's speaker notes.

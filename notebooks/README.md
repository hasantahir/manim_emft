# ENG3023 interactive notebooks (marimo)

Reactive Python notebooks that sit beside the slides: move a slider and every
plot and number that depends on it updates. Each notebook follows the video
convention: one idea, a stated learning outcome, red E and blue H, and a short
"Try this" list that ends in a prediction students can check.

| Notebook | Lecture | Slides it extends |
|---|---|---|
| `l5_lossy_wave.py` | L5 | A Plane Wave in a Lossy Medium; Seawater Changes Class; Skin Depth in a Good Conductor |
| `l6_shielding_budget.py` | L6 | SE = R + A + B Across Frequency; Magnetic Sources at Low Frequency; Apertures Limit Real Enclosures |

## Run

```sh
pip install marimo numpy matplotlib
marimo run notebooks/l5_lossy_wave.py      # app view, code hidden
marimo edit notebooks/l5_lossy_wave.py     # open the code and change it
```

or with no install: `uvx marimo run --sandbox notebooks/l5_lossy_wave.py`.

## Publish for students (no install)

`sh notebooks/build.sh` exports each notebook to `notebooks/dist/<name>/` as a
WebAssembly page (Python runs in the browser through Pyodide). Host the folder
on GitHub Pages or Moodle web space and link it from the slide, or put it in an
`<iframe>`. The first load downloads Pyodide (about 10 MB) from a CDN.

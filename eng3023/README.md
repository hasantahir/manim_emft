# ENG3023 (EMC) videos

Manim scenes for the ENG3023 Electromagnetic Compatibility course.

## House style

All scenes import `style.py`, which sets a white background and reserves
**red for the electric field** and **blue for the magnetic field**. No other
element uses red or blue. Neutral and accent colours (copper conductors,
grey metal, amber for noise / reflected waves, green for highlights, purple
for the Poynting vector) are defined there too.

Field pictures are computed, not hand-drawn: each file's docstring states the
physics it uses, and every number on screen is calculated in the script.

## Lecture 1

| Video | File | Scene |
| --- | --- | --- |
| Source, path, receptor | `l1_source_path_receptor.py` | `SourcePathReceptor` |
| Rise time sets the emission spectrum | `l1_rise_time_spectrum.py` | `RiseTimeSpectrum` |

## Render

From the repository root:

```bash
uv run manim -qh --format=mp4 eng3023/l1_source_path_receptor.py SourcePathReceptor
uv run manim -qh --format=mp4 eng3023/l1_rise_time_spectrum.py RiseTimeSpectrum
```

`-qh` gives 1080p at 60 fps; use `-ql` for a quick 480p preview. LaTeX
(with `dvisvgm`) is needed for the equations. The text font is Inter if
installed, otherwise Helvetica, Arial or DejaVu Sans.

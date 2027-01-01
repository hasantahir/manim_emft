# Course trailer

A 48-second film that opens the course: one scene of 3 s for each lecture, with the lecture number as a large digit and
one question, then three applications from the tutorials and the course title. 1920 x 1080, 30 frames per second.

| File | What it does |
|---|---|
| `timeline.py` | Order and length of the scenes, lecture numbers and words. **Edit the wording and timing here.** |
| `shots.py` | The 14 3D shots (Blender Cycles), rendered at 24 frames per second. Each class states the field model it uses. `hero` is not in this cut, and `emission` is used twice. |
| `materials.py` | Surface textures: brushed, turned, milled and rolled metal, plastic, cable jackets, stone, circuit board, etched aluminium section, Earth. All are calculated in the shader. |
| `art.py` | Drawn textures: circuit board artwork (routed by a small program), quantum chip, printing on parts and cables, laptop screen. `python art.py /tmp/art` writes them as pictures. |
| `geometry.py` | The 15 cm trace and the parts on the board, shared by the two files above and `shots.py`. |
| `render.sh` | Renders the shots; finished frames are kept, so it can be stopped and restarted. |
| `titles.py` | Typesets the words with XeLaTeX (Inter). |
| `music.py` | Synthesises the soundtrack with numpy: quiet strings, soft mallets and a low pulse, without a tune or a drum kit. It is original and nothing is recorded, so no licence is needed. `LEVEL` sets the balance; `--stems` also writes the parts separately. |
| `edit.py` | Puts frames, words and sound together, with a quick transition and a lens flare at every cut. |
| `earth.jpg` | Surface of the Earth: NASA Blue Marble Next Generation (free to reuse, credit "NASA", which is on the closing card), from the PyPI package `basemap-data`. |

The shots also use `bl_common.py` and `t4_models.py` from `../blender/`.

## Build

```sh
uv venv /tmp/bvenv --python 3.13
uv pip install --python /tmp/bvenv/bin/python bpy numpy scipy contourpy opencv-python-headless
sudo apt-get install texlive-xetex texlive-latex-extra fonts-inter poppler-utils ffmpeg
PY=/tmp/bvenv/bin/python
sh render.sh                       # frames in /tmp/tr, about 2.5 hours on 4 cores
$PY titles.py /tmp/tr/titles
$PY music.py /tmp/tr/music.wav
$PY edit.py /tmp/tr trailer.mp4
```

The rendered shots are also kept as near-lossless videos in the project files (`videos/trailer/shots/`), so the
rendering can be skipped:

```sh
for f in shots/*.mkv; do s=$(basename "$f" .mkv); mkdir -p /tmp/tr/$s; ffmpeg -i "$f" -start_number 0 /tmp/tr/$s/%04d.png; done
```

After a change of wording only `titles.py` and `edit.py` have to run again (a few minutes).
`python edit.py /tmp/tr stills 12.0 40.5` writes single frames for checking.

## Transitions and lens flares

`edit.py` adds them to the finished frames, so they need no new render. At each cut the picture whips sideways or
pushes in for 0.17 s before and 0.25 s after the change (`BEFORE`, `AFTER`). The flare is white because red, blue and
amber have a meaning in the shots; `GHOSTS` lists its lens reflections. The cuts are 3 s
apart; keep below three flashes per second for viewers with photosensitive epilepsy.
The soft noise at each cut in `music.py` uses the same list (`cut_times` in `timeline.py`).

## Textures and data

A texture must not look like a field. Where a calculated field is drawn on a surface (return current, skin depth, Wi-Fi
range) the field colour itself has no texture and hides the surface where it is strong. The floor tiles in the Wi-Fi shot are to scale: 1 m wide. The aluminium grains in the skin depth shot are
illustrative: drawn 50 µm thick and 140 µm long, next to a skin depth of 15.5 µm.

## Words and fields

Every scene asks a question whose correct answer is "no" (Betteridge's law of headlines), and the lecture explains why.
The questions use terms that
third-year students of electronic and electrical engineering know. The film gives no
answers and no results. The fields, currents and reflections in the shots are calculated with the numbers of the lectures; the motor
controller is a teaching example. Red is the electric field, blue the magnetic field and amber current or power, in brighter
tones than in the lecture videos because the background is black.

# Course trailer

An 86-second film that opens the course: one product that fails its emissions test, one shot for each lecture
question, three problems from the tutorials, and the course title. 1920 x 1080, 24 frames per second.

| File | What it does |
|---|---|
| `timeline.py` | Shot order, words, lecture labels and small print. **Edit the wording and timing here.** |
| `shots.py` | The 14 3D shots (Blender Cycles). Each class states the field model it uses. |
| `render.sh` | Renders the shots; finished frames are kept, so it can be stopped and restarted. |
| `titles.py` | Typesets the words with XeLaTeX (Inter). |
| `music.py` | Synthesises the soundtrack with numpy. It is original, so no licence is needed. |
| `edit.py` | Puts frames, words and sound together. |
| `land_points.py`, `land.npy` | Land areas of the Earth, from Natural Earth (public domain). |

## Build

```sh
uv venv /tmp/bvenv --python 3.13
uv pip install --python /tmp/bvenv/bin/python bpy numpy scipy contourpy opencv-python-headless
sudo apt-get install texlive-xetex texlive-latex-extra fonts-inter poppler-utils ffmpeg
PY=/tmp/bvenv/bin/python
sh render.sh                       # frames in /tmp/tr, more than an hour on 4 cores
$PY titles.py /tmp/tr/titles
$PY music.py /tmp/tr/music.wav
$PY edit.py /tmp/tr trailer.mp4
```

The rendered shots are also kept as near-lossless videos in the project files (`videos/trailer/shots/`), so the hour of
rendering can be skipped:

```sh
for f in shots/*.mkv; do s=$(basename "$f" .mkv); mkdir -p /tmp/tr/$s; ffmpeg -i "$f" -start_number 0 /tmp/tr/$s/%04d.png; done
```

After a change of wording only `titles.py` and `edit.py` have to run again (a few minutes).
`python edit.py /tmp/tr stills 12.0 40.5` writes single frames for checking.

## Where the numbers come from

All numbers are those of the lectures and tutorials, and all are calculated: the motor controller is a teaching
example. Red is the electric field, blue the magnetic field and amber current or power, in brighter tones than in
the lecture videos because the background is black.

# Archive

Earlier variants of the magnetostatics scenes, kept for reference. The
maintained version of each lives one folder up. Nothing here is needed to
render the current videos, and these files can be deleted once you no longer
need them (git history keeps them either way).

| File | What it is | Maintained version |
| --- | --- | --- |
| `div_curl_dark.py` | Dark-background divergence/curl scene | `../div_curl.py` |
| `em_classes_dark.py` | Dark-background short clips | `../em_classes.py` |
| `amperes_dark.py` | First Ampère / Biot–Savart scenes, dark background | `../biot_savart.py` |
| `amperes_white.py` | White-background version of the above | `../biot_savart.py` |
| `biot_savart_law.py` | Same scenes before thinner vectors and upright labels | `../biot_savart.py` |
| `voiceover_ampere_biot.py` | Ampère / Biot–Savart with gTTS voice-over (`manim-voiceover`) | `../biot_savart.py` |
| `voiceover_ampere_biot_physics.py` | Same, also importing `manim-physics` | `../biot_savart.py` |
| `main_Biot.py` | Unfinished voice-over draft (does not run: `VoiceoverScene` is not imported) | `../biot_savart.py` |
| `lorentz_unrotated.py` | Lorentz force before the grid and label rotation fix | `../lorentz.py` |
| `magnetic_material_dark.py` | Dark-background magnetic materials scene | `../magnetic_materials.py` |

The voice-over files need `uv sync --extra archive`.

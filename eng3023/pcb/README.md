# Tutorial 5: the clock circuit as KiCad boards

One clock circuit laid out six times in KiCad 10, to show what a design rule check finds and what it does not. About
100 other parts (sensor chips, connectors, lamps, capacitors) fill the board, the same on all six.

| Board (`boards/clock-*.kicad_pcb`) | Ground under the clock track | KiCad 10.0.9 design rule check | `return_path.py` |
|---|---|---|---|
| `1layer` | none, ground track 10 mm away | 0 errors | fails for all 150 mm |
| `2layer-slot` | plane 1.6 mm below, cut by the motor supply | 0 errors | fails for 2 mm |
| `2layer` | whole plane 1.6 mm below | 0 errors | passes |
| `4layer` | whole plane on the next layer | 0 errors | passes |
| `guarded` | as `2layer-slot`, with a rule area under the clock | 1 error: items not allowed | |
| `faults` | as `2layer`, with three planted mistakes | short, edge clearance, missing connection | |

- `boards.py OUT` writes the boards and `return_path.py BOARD` checks the ground under the clock track. Both need the
  Python that ships with KiCad 10.
- `return_current.py` calculates the return current and the loop inductance (needs numpy). The cut adds 7 nH.
- `gap_current.py` calculates the return current for gaps of 0 to 55 mm and writes the numbers of the live figure in
  Tutorial 5, `slides/utils/live/gapCurrent.ts` (about a minute, needs contourpy).
- `geometry.py` (KiCad's Python) and `figures.py` draw the boards from above as TikZ.
- `current_lines.py` traces the return current (needs contourpy) for the 3D pictures, which
  `eng3023/blender/t5_pictures.py` renders with Blender. `eng3023/blender/pcb_models.py` holds the parts, the board
  materials and an automatic placer for those pictures, ready for use in other scenes.

Run KiCad's check from the command line with `kicad-cli pcb drc boards/clock-2layer-slot.kicad_pcb`.
The students' copy is `slides/public/handouts/tutorial5-kicad-boards.zip`.

#!/usr/bin/env python3
"""Check the timing of the ten lectures and write the timetable for the board notes.

Every slide inside the lecture has a line "Clock h:mm to h:mm (N min)" in its notes.
This script checks that the windows follow each other and end at 0:50, and writes
handouts/board-times.tex, which board-notes.tex reads. Run it after a change of timing:

    python3 slides/scripts/lecture-times.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLOCK = re.compile(r"Clock (\d):(\d\d) to (\d):(\d\d) \((\d+) min\)")
SPECIAL = {"&": r"\&", "%": r"\%", "#": r"\#", "Ω": r"$\Omega$", "Γ": r"$\Gamma$", "−": "$-$", "’": "'"}

out = ["% Written by slides/scripts/lecture-times.py from the notes of the slides. Do not edit by hand."]
for n in range(1, 11):
    text = (ROOT / f"slides/lecture{n}.md").read_text()
    blocks = re.split(r"(?m)^---[ \t]*\n", text)
    slides = [(blocks[i], blocks[i + 1]) for i in range(1, len(blocks), 2)]
    now, rows = 0, []
    for front, body in slides:
        m, title = CLOCK.search(body), re.search(r"(?m)^# (.*)$", body)
        name = title.group(1) if title else "Next lecture, and questions"
        # Gauss' law, as in the University language guide (handouts/README.md, "Brand rules")
        name = re.sub(r"\b(Gauss|Stokes)['’]s", r"\1'", name)
        name = re.sub(r"(\d) (dB|[kMG]?Hz|[mc]?m|m?V|m?A)\b", r"\1\\,\2", name)  # the same space as \SI, without a line break
        if re.search(r"(?m)^layout: section", front):
            rows.append(rf"\multicolumn{{2}}{{@{{}}l}}{{\bfseries Part {re.search(r'part: (.)', front).group(1)}: {name}}}\\")
        if not m:
            continue
        a, b = int(m[1]) * 60 + int(m[2]), int(m[3]) * 60 + int(m[4])
        assert a == now and b - a == int(m[5]), f"lecture{n}: {m[0]} on '{name}', expected a start at 0:{now:02d}"
        now = b
        if name == "Learning outcomes":
            name = "Learning outcomes and outline"
        name = "".join(SPECIAL.get(c, c) for c in name)
        board = r"\quad\textbf{board}" if "On the board" in body else ""
        rows.append(rf"0:{a:02d} & {name}{board}\\")
    assert now == 50, f"lecture{n} ends at {now} minutes"
    out.append(rf"\expandafter\def\csname times{n}\endcsname{{" + "%\n" + "\n".join(rows) + "}")
    print(f"lecture{n}: {len([r for r in rows if r.startswith('0:')])} timed slides, 50 minutes")
(ROOT / "handouts/board-times.tex").write_text("\n".join(out) + "\n")

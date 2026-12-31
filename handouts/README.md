# ENG3023 lecture handouts

Standalone LaTeX handouts for the ENG3023 Electromagnetic Compatibility lectures and tutorials.
Each handout follows its Slidev deck in `../slides/` but goes deeper: full derivations,
TikZ/pgfplots figures, worked examples, "Going deeper" and "EMC in practice" boxes,
pointers to the Manim/Blender animations (P1-01 ... P6-61) and further reading.

Every lecture handout has the same parts:

1. **Introduction**: the part of the example product (a motor controller) that the lecture calculates.
2. **The theory** with full derivations and worked examples, then the case calculated step by step.
3. **Reflection**: questions with a short comment to compare with.
4. **Exam practice**: one Section A question (10 marks) and one Section B question (25 marks), each with a model answer, marks and a marking note. They are written for these handouts and not taken from past papers.
5. **Problems and full solutions**, each with the section of the textbook that holds the theory. References are to Paul, Scully and Steffka, 3rd ed. (2023), with Ott (2009) and Sevgi (2017).

`build.sh` makes two versions from the same source: `lectureN.pdf` with everything, and
`lectureN-questions.pdf` without model answers, short answers and solutions, for release before the answers.

| File | Topic |
|---|---|
| `lecture1.tex` | Introduction to EMC: coupling paths, spectra, rise time |
| `lecture2.tex` | Maxwell's equations in integral form |
| `lecture3.tex` | Differential form, displacement current, phasors |
| `lecture4.tex` | Plane waves in lossless media, Poynting vector |
| `lecture5.tex` | Lossy media and skin depth |
| `lecture6.tex` | Reflection and shielding |
| `tutorial1.tex` | Tutorial 1: waves and shields (worked solutions) |
| `lecture7.tex` | Boundary value problems |
| `lecture8.tex` | The Smith chart and matching networks |
| `tutorial2.tex` | Tutorial 2: Smith chart (worked solutions) |
| `lecture9.tex` | Antennas I: from current to radiation |
| `lecture10.tex` | Antennas II: half-wave dipole, arrays, cable emissions, Friis |

## Board notes

`board-notes.tex` is for the lecturer: one A4 page for each lecture, with the lines to write on the board, a sketch, the minutes and the
timetable of the slides. The last page lists the kit and the expected results of the hardware demonstrations. The timetable (`board-times.tex`) is written by `python3 slides/scripts/lecture-times.py` from the speaker notes.

## Build

```sh
sh build.sh          # all handouts + merged eng3023-handouts.pdf
latexmk -pdf lecture4.tex   # one handout
```

Needs `texlive-latex-extra texlive-pictures texlive-science texlive-fonts-recommended lmodern latexmk`
(and `poppler-utils` for the merged PDF). Built PDFs are not committed.

## Style

The rules for the text, with the list of terms, are in [`WRITING.md`](../WRITING.md).

All handouts use `eng3023-handout.sty`. The text is grayscale and plain, with no coloured
boxes; colour appears only in figures, where red is reserved for electric fields and blue for
magnetic fields. Vectors carry an arrow (`\vec`, `\Ev`, `\Hv`, ...). The package provides
the plain headed blocks (`keyresult`, `example` + `\solution`, `deeper`, `inpractice`, `pitfall`,
`\video`, `\selfcheck`), `outcomes`, `problems` + `\ans`, the study parts (`\plainsection`,
`\reflect{question}{comment}`, `examq` + `modelans`, `\mks{n}`, `\examiner{note}`,
`solutions` + `\sol{n}{textbook section}`), and a TikZ Smith chart
(`\smithchart[radius]`, `\zpt{r}{x}`, `\ypt{g}{b}`).

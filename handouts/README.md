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
5. **Problems and full solutions**, each with the section of the textbook that holds the theory. References are to Paul, Scully and Steffka, 3rd edition (2023), with Ott (2009) and Sevgi (2017).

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
sh build.sh                       # all handouts, the versions without answers and the merged eng3023-handouts.pdf
latexmk -lualatex lecture4.tex    # one handout
make handouts                     # in the folder above: formula sheet, reading guide and blank Smith chart
```

Needs LuaLaTeX: `texlive-luatex texlive-latex-extra texlive-pictures texlive-science latexmk`, and `poppler-utils` for the merged PDF.
The fonts are in `fonts/` and do not have to be installed. Built PDFs are not committed, except the three reference sheets in
`slides/public/handouts/`.

## Brand rules

The handouts follow the [brand toolkit of the University](https://www.gla.ac.uk/myglasgow/staff/brandtoolkit/) (version of 2026) and the
University guidance on accessible documents. `python3 check-brand.py` lists what differs.

| Subject | Rule | Where it is set |
|---|---|---|
| Typeface | Noto Sans everywhere, also in the maths (Noto Sans Math) and the figures. The toolkit allows no other typeface | `uog-brand.sty`, `fonts/` |
| Text size | 12 point, left-aligned, no hyphenation. Labels in figures are 8 to 10 point, the reference sheets 10 point | `eng3023-handout.sty`, `uog-sheet.sty` |
| Colour | Black text, headings and lines in University Blue `#011451`. Figures use the University palette and tints of it. Red is the electric field, blue the magnetic field | `uog-brand.sty` |
| Margins | The toolkit gives no margins for documents. The sides are 23 mm, the wide margin of the University letterhead, top and bottom 25 mm. The reference sheets use its narrow margin, 13.5 mm | `eng3023-handout.sty`, `uog-sheet.sty` |
| Logo | Top left on the first page only, 55 mm wide as on the letterhead, with nothing beside it. Only in copies for Moodle, see below | `\universitymark` |
| Titles | Sentence case, no italics | the text |
| Abbreviations | No full stops: eg, ie, et al, Dr, CR Paul | the text |
| Numbers | Words up to ten, figures above, 1,000 with a comma. With a unit always figures | the text, `siunitx` |
| Units | A space before the unit, as in the SI standard and the slides: 30 MHz, 8 dB. Always write `\SI{30}{MHz}`. This is the one exception to the language guide, see below | `\unitgap` in `uog-brand.sty` |
| Lists | No comma before "and", little punctuation at the end of list items | the text |
| Names | Gauss' law, Stokes' theorem, wi-fi | the text |

**Units.** The language guide asks for 30MHz. The SI standard, the textbook and the slides write 30 MHz, and Hasan chose the space for the handouts
(1 January 2027). To take it out, change one line in `uog-brand.sty`: `\newcommand{\unitgap}{}`.

**Logo.** The logo files must not be in this public repository or on the public site. If `UoG_logo_boxed.svg` is in `slides/public/assets/`
(git ignores it, see `slides/README.md`), `build.sh` puts the logo on the first page. Without the file the page says "University of Glasgow" in
words. The reference sheets are on the public site and never have the logo.

## Style

The rules for the text, with the list of terms, are in [`WRITING.md`](../WRITING.md).

All handouts use `eng3023-handout.sty`, which loads the typeface, units and colours from `uog-brand.sty`. The text is plain, with no
coloured boxes; colour appears in headings (University Blue) and in figures, where red is reserved for electric fields and blue for
magnetic fields. Start a new handout with `\documentclass[12pt]{article}`. Use `\degr` for a degree sign in maths, `\conj` for the star of a conjugate,
`\phasorvec{E}` for the phasor of a vector, and `tabularx` with the columns `Y` (equal) or `Z{1.3}` (weighted) for a table with text. Vectors carry an arrow (`\vec`, `\Ev`, `\Hv`, ...). The package provides
the plain headed blocks (`keyresult`, `example` + `\solution`, `deeper`, `inpractice`, `pitfall`,
`\video`, `\selfcheck`), `outcomes`, `problems` + `\ans`, the study parts (`\plainsection`,
`\reflect{question}{comment}`, `examq` + `modelans`, `\mks{n}`, `\examiner{note}`,
`solutions` + `\sol{n}{textbook section}`), and a TikZ Smith chart
(`\smithchart[radius]`, `\zpt{r}{x}`, `\ypt{g}{b}`).

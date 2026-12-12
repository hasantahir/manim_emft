# ENG3023 Electromagnetic Compatibility: lecture slides (Slidev)

The ENG3023 lectures as [Slidev](https://sli.dev) decks, in the theme of the UESTC(HN) 1005
programming decks (Slidev 53, Quicksand, navy and cream, glow backgrounds, Li brocade
covers, footer with a map of the lecture). Figures are TikZ, built to SVG; videos are the
Manim and Blender animations of this repository.

| Deck | File | Slides | Videos | Script suffix |
|---|---|---|---|---|
| Lecture 1: Introduction to EMC | `lecture1.md` | 36 | 7 | `l1` |
| Lecture 2: Maxwell's equations, integral form | `lecture2.md` | 25 | 7 | `l2` |
| Lecture 3: Maxwell's equations, differential form, phasors | `lecture3.md` | 25 | 6 | `l3` |
| Lecture 4: Plane waves in lossless media | `lecture4.md` | 24 | 5 | `l4` |
| Lecture 5: Lossy media and skin depth | `lecture5.md` | 23 | 3 | `l5` |
| Lecture 6: Reflection and shielding | `lecture6.md` | 23 | 5 | `l6` |
| Tutorial 1: Plane waves and shielding | `tutorial1.md` | 17 | 0 | `t1` |
| Lecture 7: Boundary value problems | `lecture7.md` | 27 | 8 | `l7` |
| Lecture 8: Smith chart and matching | `lecture8.md` | 24 | 9 | `l8` |
| Tutorial 2: Smith chart | `tutorial2.md` | 14 | 1 | `t2` |
| Lecture 9: Antennas I, current to radiation | `lecture9.md` | 22 | 6 | `l9` |
| Lecture 10: Antennas II, dipoles to cables | `lecture10.md` | 21 | 5 | `l10` |

All decks are first drafts for review.

## Run

    npm install
    npm run dev:l1          # present from http://localhost:3030 (o = overview, p = presenter view)
    npm run build:l1        # static site in dist/lecture1
    npm run export:l1       # tagged accessible PDF lecture1.pdf (needs python3 + pikepdf)
    # likewise dev:l2 ... dev:l10, dev:t1, dev:t2 for the other lectures and tutorials
    npm run figures         # rebuild every TikZ figure (needs pdflatex and pdf2svg)

Every slide's speaker notes begin with its clock window (50-minute lecture).

## Layout

* `lecture1.md`, later `lecture2.md`, ...: one file per lecture, sharing everything below.
  The headmatter sets the footer: `lectureTag` and `parts` (the four-step map).
* `figures/emc-style.tex`: shared TikZ look (navy ink, field colours: electric RED `#C62828`,
  magnetic BLUE `#1565C0`; other accents teal and gold so they never read as fields).
  `figures/lectureN/*.tex` build to `public/figures/lectureN/*.svg` with `figures/build.sh`.
* `public/videos/lecture1/` and `public/videos/part2/` ... `part6/`: the MP4s (renders of
  `eng3023/`, Blender versions where they exist) and their poster frames in `posters/`.
  Only the posters are in git; the MP4s are too large. Unzip the video bundle
  (`slides-videos.zip`) into `public/videos/` before presenting. The PDF shows the posters;
  a missing MP4 shows a placeholder on the slide.
* `components/Video.vue`: a video with poster; if the file is missing it draws a
  placeholder with the title, so a slide can be written before its video exists.
* `public/videos/external/` is git-ignored: third-party clips (for example the "EMI story
  550" cartoon used in Lecture 1) go there on the lecture machine only.
* `layouts/`, `components/`, `style.css`, `uno.config.ts`, `setup/`, `global-bottom.vue`,
  `brocade/`, `scripts/`: the theme, unchanged from the programming decks apart from the
  footer reading its labels from the headmatter and the figure/video helpers.

## EMC explorer (interactive calculators)

`public/tools/emc-explorer.html` is one self-contained page with four calculators, each on
its own hash: `#shielding` (skin depth, R, A, B, SE and slot leakage), `#smith` (|Γ|, VSWR,
both L-network matches with component values, a line that rotates the point), `#antenna`
(dipole of any length: pattern, D, beamwidth, R; two-element array) and `#link` (Friis link
budget; differential- and common-mode cable emissions against the FCC Class B limits).

* Open it straight from disk, or at `/tools/emc-explorer.html` while a deck is running.
* `<Explorer tab="smith" />` (`components/Explorer.vue`) embeds it live in a slide.
  `q="a-L=5"` presets controls by element id. Lectures 6, 8, 9 and 10 have a "Try It" slide.
* `?embed` hides the page header; the slides add it.

## Active learning in every lecture

Each lecture deck follows the same routine (added by `scripts/add_active_learning.py`):

* **Warm-up** (slide 2, 3 min): two recall questions on the previous lecture, answered on paper
  with no notes, and a "You asked" panel. Replace its two items each week with the top answers
  to the previous lecture's Menti question "What is still unclear?".
* **Today's Problem** (slide 3): a real application the lecture solves; **Back to the Problem**
  sits before the summary (Lectures 9 and 10 solve theirs in the existing exercise).
* **Live demo** slides (cue "Live demo · vote"), one per lecture (two in Lectures 1 and 10), in
  front of the video that explains them: students vote a prediction on Menti, the demo runs,
  a click reveals the answer and the explanation. The speaker notes carry the kit and the
  procedure; the full run sheets, safety notes and kit list are in the "ENG3023 lecture demos:
  run sheets" document.
* **Skills you used today** on every summary slide, top right.
* **Go further with AI** (before the summary, added by `scripts/add_genai.py`): one task that uses
  GenAI as a tool to do more than students could by hand (a spectrum plotter, an FDTD sim, a
  Laplace solver, a band-wide matching design...), an example prompt, and how to verify the
  result against a hand check, the EMC explorer or the live demo. AI use is expected, not policed;
  students note the tool and prompt and add good prompts to a class library.

The new slides add about 12 minutes; the clock windows in the older notes do not include them.
Make room by setting the video after each demo as pre-lecture viewing.

## Adding a lecture

1. Copy the headmatter of `lecture1.md` into `lectureN.md`; change `title`, `lectureTag`,
   `parts` and `exportFilename`.
2. Put figures in `figures/lectureN/` and run `sh figures/build.sh lectureN`.
3. Copy videos into `public/videos/lectureN/` and make posters, for example
   `ffmpeg -ss 22 -i X.mp4 -frames:v 1 -vf scale=1280:-1 posters/X.jpg`.
4. Add `dev:lN`, `build:lN` and `export:lN` scripts to `package.json`.

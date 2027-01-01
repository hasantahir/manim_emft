# ENG3023 Electromagnetic Compatibility: lecture slides (Slidev)

The ENG3023 lectures as [Slidev](https://sli.dev) decks, in the theme of the UESTC(HN) 1005
programming decks (Slidev 53, Noto Sans, University of Glasgow colours, light and dark modes,
one slide number and no other frame). Figures are TikZ, built to SVG; videos are the
Manim and Blender animations of this repository.

| Deck | File | Slides | Videos | Script suffix |
|---|---|---|---|---|
| Lecture 1: Introduction to EMC | `lecture1.md` | 32 | 2 | `l1` |
| Lecture 2: Maxwell's equations, integral form | `lecture2.md` | 29 | 4 | `l2` |
| Lecture 3: Maxwell's equations, differential form, phasors | `lecture3.md` | 35 | 1 | `l3` |
| Lecture 4: Plane waves in lossless media | `lecture4.md` | 28 | 2 | `l4` |
| Lecture 5: Lossy media and skin depth | `lecture5.md` | 26 | 1 | `l5` |
| Lecture 6: Reflection and shielding | `lecture6.md` | 28 | 2 | `l6` |
| Tutorial 1: Plane waves and shielding | `tutorial1.md` | 18 | 0 | `t1` |
| Lecture 7: Boundary value problems | `lecture7.md` | 32 | 2 | `l7` |
| Tutorial 3: EMC inside a quantum processor (case study) | `tutorial3.md` | 25 | 4 | `t3` |
| Lecture 8: Smith chart and matching | `lecture8.md` | 27 | 2 | `l8` |
| Tutorial 2: Smith chart | `tutorial2.md` | 16 | 1 | `t2` |
| Lecture 9: Antennas I, current to radiation | `lecture9.md` | 30 | 2 | `l9` |
| Lecture 10: Antennas II, dipoles to cables | `lecture10.md` | 31 | 2 | `l10` |
| Tutorial 4: Interference from USB 3.0 to Wi-Fi (case study) | `tutorial4.md` | 22 | 4 | `t4` |
| Tutorial 5: one circuit, three boards (circuit boards and design tools) | `tutorial5.md` | 22 | 0 | `t5` |
| Tutorial 6: Satellites and radio astronomy (case study) | `tutorial6.md` | 25 | 4 | `t6` |
| Revision 1: worked problems | `revision1.md` | 11 | 0 | `r1` |
| Revision 2: mock exam | `revision2.md` | 12 | 0 | `r2` |

## Run

From the **repository root**, use the [`Makefile`](../Makefile) to build videos, figures, slides, and Moodle PDFs for any lecture in one command:

```bash
make l1             # render Lecture 1 videos + build figures + compile slides
make dev-l1         # present Lecture 1 live at http://localhost:3030 (o = overview); notes at http://localhost:3030/#/presenter/
make pdf-l1         # export tagged accessible PDF slides/lecture1.pdf
make site           # build the 16 published decks + landing page + handouts into slides/dist/
make help           # full target list (l1..l10, t1..t6, r1, r2, QUALITY=l, BLENDER=1, etc.)
```

Or run Slidev directly inside `slides/` (`npm run dev:l1`, `npm run build:l1`, `npm run export:l1`, `npm run check:contrast`).

Every slide's speaker notes begin with its clock window; the windows of a lecture add up to 50 minutes.
The student site and the Moodle packages are built without the notes. To see them in class, present from the repository
with `make dev-l1` and open http://localhost:3030/#/presenter/.
After a change of timing, run `python3 scripts/lecture-times.py`: it checks the windows and updates the timetable in `../handouts/board-notes.tex`.

## University theme

The Slidev theme follows the GOSIM Shenzhen 2026 talk by Neko Ayaka: dark cover, soft glow, blurred reveals, gradient bar and lecture map.
Its colours, font and wording follow the University.

* **Colours**: four palette colours per deck, tinted where needed: University Blue for text, the cover and the
  closing slide, light yellow for half of the glow, and one dark and one light colour for the course block, chosen by
  `block:` in the headmatter (tokens at the top of `style.css`).
* **Glow**: `glow: left | right | top | bottom | center` in a slide's frontmatter places it; `glowOpacity` sets its
  strength (0.18 by default). It is also in the PDF export.
* **Dark mode**: follows the device; press `d` to switch. SVG figures carry both palettes (rerun
  `python3 scripts/figures-dark.py public/figures/*/*.svg` after building figures). White-background clips are
  recoloured live by the `uog-dark` filter in `global-bottom.vue`; E stays red and H stays blue.
* **Logo**: the course site and this repository are public and not on a University server, so they do not contain the University logo.
  Only a copy for the University's own servers may have it. Put `UoG_logo_boxed.svg` in `public/assets/` (git ignores it):
  `build-moodle.py` then puts it on the cover, and `VITE_UOG_LOGO=1` does the same for `npm run dev:l1` and `npm run export:l1`.
  `build-site.sh` always leaves it out.
* **Text size**: `text: large` in the headmatter sets body text to about 18 pt on a 13.33 inch slide. Use it when a
  deck is rebuilt; older decks need shorter text first. Slides for home study (`class: exam`) keep the normal size.
* **Pictures on dark slides**: no figure may stand as a bright panel on a dark slide. `figures-dark.py` gives the rendered pictures
  inside the SVG figures the `uog-dark` filter, or one for gold colour scales, in which the largest value is the brightest.
* **Gauge**: `node scripts/gauge.mjs dist/lecture6` runs axe-core (WCAG 2.2 A and AA) on every slide and counts titles,
  alt texts, words, text size, figures, motion, steps and student tasks. It counts; a person must still judge.
* **Language**: `python3 scripts/house-style.py` applies the University language guide to titles and labels.
* **Moodle**: `make moodle` packs the whole course (see "The course on Moodle"); `python3 scripts/build-moodle.py lecture2`
  makes one self-contained zip of a deck.

## Layout

* `lecture1.md` ... `lecture10.md`, `tutorial1.md` ... `tutorial6.md`, `revision1.md`, `revision2.md`: one file per deck.
  The headmatter names the `parts`. With `topics` (one list for each part) and `board` they fill the outline slide and the section slides, so a topic is changed in one place.
* `figures/emc-style.tex`: shared TikZ look (navy ink, field colours: electric RED `#C62828`,
  magnetic BLUE `#1565C0`; other accents teal and gold so they never read as fields).
  `figures/lectureN/*.tex` and `figures/tutorial1/*.tex` build to `public/figures/` with `figures/build.sh`.
* `figures/covers.py`: draws the line figure on each lecture cover, `public/figures/lectureN/cover.svg`
  (`python3 figures/covers.py`; needs numpy).
* `figures/handouts/`: LaTeX sources for printable A4 student handouts compiled to `public/handouts/` by `make handouts`. They use the
  University typeface and colours from `../handouts/` (`uog-sheet.sty`) and need LuaLaTeX. They are on the public site, so they have no logo:
  * `formula-sheet.pdf`: ENG3023 equations and constants, two sides of A4.
  * `reading-guide.pdf`: reading for each lecture and laboratory, and the standards, two sides of A4.
  * `smith-chart-blank.pdf` — compass-ready printable impedance/admittance Smith chart for Lecture 8 and Tutorial 2.
  * `video-transcripts.html` — all 74 videos with their transcripts (generated by `scripts/extract-captions.py`).
* `public/videos/lecture1/` and `public/videos/part2/` ... `part6/`: the MP4s (renders of
  `eng3023/`, Blender versions where they exist), their poster frames in `posters/`, and
  their WebVTT caption tracks in `captions/`. Only posters and captions are tracked in git;
  before you present locally, run `make videos`, or copy the finished files from the branch
  `course-videos` (see "Videos on the course site"). If an MP4 is absent, `Video.vue` keeps
  the poster frame visible with a subtle badge rather than an empty box.
* `public/videos/external/` is git-ignored: third-party clips (for example the "EMI story
  550" cartoon used in Lecture 1) go there on the lecture machine only.
* `site/index.html` and `.github/workflows/pages.yml`: student portal landing page and
  GitHub Pages deployment workflow for the lectures, tutorials and handouts. The two revision decks are
  not published: add them to `DECKS` in `scripts/build-site.sh` and to `site/index.html` when they are reviewed.
* `utils/asset.ts`: resolves `public/` paths against `import.meta.env.BASE_URL` so static
  builds with `--base ./` work cleanly on subpaths (GitHub Pages or Moodle).
* `layouts/`, `components/`, `style.css`, `uno.config.ts`, `setup/`, `global-bottom.vue`,
  `brocade/`, `scripts/`: shared theme, auto-pausing
  `Video.vue`, and PDF/UA + WCAG AA verification scripts.

## The course on Moodle

`make moodle` builds everything that the students need and packs it as Moodle course backups in `dist/moodle/`:

* `sessions/06-lecture6.mbz` and so on: one backup for each session, to share the course lecture by lecture.
* `ENG3023-course.mbz`: all 16 sessions, one section for each, and the formula sheet, reading guide and Smith chart under "General".
  The sessions arrive hidden: **Show** on a section shares it. Hide sections 1 to 16 before the restore if the course has them already.
* `files/06-lecture6/` and so on: the same items as zips and PDFs, to add or replace one by hand. Upload a zip to a "File"
  resource, unzip it, and set `index.html` as the main file.

**To put a backup into a course**: More → Course reuse → Restore, upload the `.mbz`, choose "Restore into this course" and
"Merge the backup course into this course", and continue to the end. Merging deletes nothing. The items go into the section with
the same number; a section that has a name keeps it. A second restore adds every item a second time, so delete the old items of a
session before you restore a new version of it.

**Offline use**: each session has a folder that students download ("Lecture 6 for offline use"). It holds the slides PDF, the handout
without answers, the videos, and the interactive slides as one HTML file that opens from the disk without the internet
(`scripts/build-offline.mjs`). That file needs a computer: the Files app of an iPad does not run it. It works because the script puts
every figure, style and font inside the page and joins the modules into one script. For a new component:

* Write each path in full (`figures/lecture6/slot.svg`) in the `src` of an `<img>`, or pass it through `asset()`.
* Do not use `fetch`, web workers, or a script or font from a web address.

The handouts with answers and the worked solutions of Tutorials 1 and 2 are hidden from students until the lecturer shows them. Speaker
notes, board notes, third-party clips and the two revision decks are left out. `python3 scripts/build-moodle-course.py lecture6` packs only the
sessions that you name; `--reuse` packs the decks as they were last built.

The format is that of a Moodle 4.5 backup without users, tested by restoring it into Moodle 4.5.17 and 5.2.6. The live
notebooks load Python from cdn.jsdelivr.net, wasm.marimo.app and files.pythonhosted.org.

## Videos on the course site

The MP4s for the course site are on the branch `course-videos`, in `videos/<folder>/<name>.mp4`, so that `main` stays small.
The deployment copies them into the site once (`dist/videos/`), and all decks and the page "Course Videos & Transcripts" play that copy.

* **Get the videos for your own machine**, from the repository root:
  `git fetch origin course-videos && git archive FETCH_HEAD videos | tar -x -C slides/public`
* **Clone the repository without the videos**: `git clone --single-branch https://github.com/hasantahir/manim_emft.git`
* **Add or replace a video**: commit the MP4 to `course-videos` and its poster and captions to `main`
  (`scripts/extract-captions.py`). A push to `course-videos` alone does not rebuild the site: run the workflow
  **Deploy ENG3023 Course Slides** by hand, or push a change in `slides/` to `main`. Use H.264 without sound, about 2 Mbit/s, with the index
  at the start of the file: `ffmpeg -i in.mp4 -an -c:v libx264 -crf 25 -pix_fmt yuv420p -movflags +faststart out.mp4`
* **Size**: GitHub Pages allows 1 GB for a site and about 100 GB of traffic a month. `scripts/prune_media.py` removes from each deck
  the figures and stills of the other decks.
* **Another host**: set the repository variable `VIDEO_BASE_URL` (Settings → Secrets and variables → Actions → Variables) to its address.
  `utils/asset.ts` then loads the videos from there (`VIDEO_FLAT=1` for a host without folders).

## How a lecture is built

All ten lectures follow one invented product, a motor controller in an aluminium enclosure
that is 8 dB above the CISPR 32 Class B limit at 30 MHz. All its numbers are calculated.

* **Cover**: one line drawing (`figure:`) and the topics of the lecture.
* **Introduction** (one or two slides): the example that the lecture calculates.
* **Content slides**: the title, the content and the slide number, and nothing else: no name of the part above the title, no course code, no map
  of the lecture and no colour bar. Only a task has one more line, in the corner opposite the slide number, with the way of working and
  the time: `<div class="task-note">In pairs, 3 minutes</div>` before the title.
* **Hardware demonstration** in each lecture, 5 or 6 minutes with its poll, and a **bench test** of one design from the design task (1 or 2 minutes,
  marked "Measurement" on the slide). One or two **polls** for a show of hands. The speaker notes carry the kit, the settings and the expected
  values, and the last page of `handouts/board-notes.tex` lists the kit of all lectures. Tutorial 2 measures a match with two coaxial cables. Slides have no tags: the time for a task or the marks of an exam question stand in
  the `task-note`, and the front matter says `class: task` or `class: exam`.
* **Summary**: a table of results and one learning outcome, the topics of the next lecture, then an
  **exam practice** question.
* **Backup** (after the closing slide): the derivations of the lecture line by line, and in Lectures 4 to 8 the live notebook.

## Structure of a lecture

1. **Learning outcomes** and **outline** (`<Outline />`), together 1 minute, 2 in Lecture 1.
2. **The parts**, as many as the content needs (two to four). Each starts with a **section slide** (`layout: section`, `part: N`, and the name of the part as the title):
   a full page in one of the light University colours with University Blue text. `colour: yellow | pink | cyan | green` in the frontmatter of
   the slide selects it. Each lecture uses three different colours, in an order that changes from lecture to lecture.
3. **Summary**, with the answer to the question in the title and one row for each part, and the closing slide with the topic of the next lecture.
4. Slides **after the lecture**: review question, extra examples and videos. They are outside the 50 minutes.

**Whiteboard.** Each lecture has two pieces of board work, marked "On the board" in the speaker notes and listed on the outline
slide. Their minutes allow for writing by hand. The slide shows the figure or the given values first, and one line of the solution with
each click, so the complete solution is also in the PDF. The speaker notes say what to write, and `handouts/board-notes.tex` has one A4
page for each lecture with the lines, a sketch and the timetable, to take to the board.

## Discussion and design

Each lecture has two parts without a single answer, about 14 of the 50 minutes. They use the template of Lecture 6:

1. **Discussion** (`class: task`, 4 minutes): two engineers interpret the same facts. Students make one short calculation first, then write a
   claim, a calculation that supports it, and what is missing. Both statements can be supported under a condition.
2. **Result and open point** (2 minutes): the condition for each statement, the research paper, and one question that stays open.
3. **Design task** (5 minutes): a requirement with a number, the formula of the lecture, and "ways to begin", as many as are useful.
4. **Comparison of designs** (3 minutes, or 4 with the bench test): a table with a value and a disadvantage for each design, and what the formula shows. At least one design
   misses the requirement. The notes ask for one sentence of reflection.

The slides that gave the time for this are after the closing slide, and all of it is in the handout (section "Discussion and design").

| Lecture | Discussion | Design task | Research paper |
|---|---|---|---|
| 1 | A clock with a varying frequency | 8 dB less at 30 MHz | F. Di Vruno et al., *Astron. Astrophys.* 676, A75 (2023) |
| 2 | The magnetic field in the gap of a capacitor | A lower voltage in the sensor lead | E. Boto et al., *Nature* 555, 657 (2018) |
| 3 | Kirchhoff's voltage law and two voltmeters | A lower voltage along the ground | T. Yokouchi et al., *Nature* 586, 232 (2020); S. Furuta et al., arXiv:2407.00309 |
| 4 | The beginning of the far field | A coated window for phone signals | A. Kurs et al., *Science* 317, 83 (2007) |
| 5 | The frequency for an implant | A radio link to a sensor in the body | J. S. Ho et al., *PNAS* 111, 7974 (2014) |
| 6 | Absorption and reflection in a thin film | A ventilation opening | F. Shahzad et al., *Science* 353, 1137 (2016) |
| 7 | One ground plane or two | Placing the parts of a board | M. J. Turner et al., *Phys. Rev. Applied* 14, 014097 (2020) |
| 8 | The bandwidth of a matching network | A match that also filters | H. Li et al., *Phys. Rev. Lett.* 123, 164102 (2019) |
| 9 | An antenna designed by a program | 20 dB less from one trace | E. A. Karahan et al., *Nat. Commun.* 15 (2024) |
| 10 | The cable or the board | 14 dB at the lowest cost | E. Petroff et al., *MNRAS* 451, 3933 (2015) |

## Style of the slides

The rules for the text itself, with the list of terms, are in [`WRITING.md`](../WRITING.md). `python3 scripts/check-writing.py lecture8`
lists the places in one session that may break them.

* **The title of a lecture is a question** that can be answered with "no" (Betteridge's law of headlines), in plain words:
  "Does an aluminium wall stop every field?" The topic is in the line below it, and the summary gives the answer with the reason.
* **Titles of slides name the topic** ("Mutual inductance of two parallel leads", "Exercise: antenna factor"). They are not statements,
  slogans or questions.
* **No panels**: no cards, tiles, tinted boxes, frames or shadows round text or figures. The white background of a clip or a still is
  made transparent (`no-white` filter in `global-bottom.vue`), so it stands directly on the page.
* **Text is aligned left** and is normal text. No slide shows a single number or sentence in the centre.
* **Results are tables** or sentences next to the calculation. The summary has one row for each part of the lecture.
* **Neutral wording**: describe what is calculated and what the result is. A level is "8 dB above the limit"; a path is "negligible" or
  "small". Do not write about failure, blame or mistakes, and do not tell the lecture as a detective story.

## Sources and checks

- The text, the exercises, the figures (`figures/`, `components/`) and the clips (`../eng3023/`,
  `../notebooks/blender/`) were made for this course. Every picture has its source in this repository.
- Data that comes from others is named on the slide: the ground plane voltages (Ott 2009, Table 16-1) and the
  tissue values (S. Gabriel et al., 1996), and the results of the papers in the table above. Tutorials 3 and 4 name the
  papers that they are based on.
- The papers of the discussions were read as abstracts, open versions or publisher pages, not all in full. Prices in Lecture 10, and the
  effect of the clamped shield there, are assumed for the exercise.
- Limits: CISPR 32 Class B at 3 m is 40 dBuV/m from 30 to 230 MHz and 47 dBuV/m up to 1 GHz (quasi-peak), and
  50 dBuV/m average or 70 dBuV/m peak from 1 to 3 GHz.
- Signs that are easy to get wrong in a new figure: J_s = n x H, rho_s = n . D, E x H points along the direction of
  travel, a current that is anticlockwise seen from above gives B upwards inside the loop, and x, y, z must be
  right-handed.

## Adding a lecture

1. Copy the headmatter of `lecture1.md` into `lectureN.md`; change `title`, `lectureTag`,
   `parts`, `topics`, `board` and `exportFilename`.
2. Put figures in `figures/lectureN/` and run `sh figures/build.sh lectureN`.
3. Copy videos into `public/videos/lectureN/` (or add them to `scripts/collect-videos.sh`
   and `scripts/extract-captions.py`) and generate posters (`--posters`) and captions.
4. Add `dev:lN`, `build:lN` and `export:lN` scripts to `package.json`, and link the deck in
   `site/index.html`.

## Live 3D figures

`components/FieldProbe.vue` shows a calculated field on a plate, with a small box (net outflow, divergence) or a paddle wheel
(circulation, curl) in it. With `drag` the lecturer moves the probe with the mouse, by a click on the plate, or with the arrow keys.
`CurlScan.vue` adds a graph on the same axis, and `LoopToPoint.vue` shrinks a loop to a point. The scenes, with their exact fields, are in
`utils/fieldScenes.ts`; the drawing code, on three.js, is in `utils/field3d.ts`. After a change to a
scene, build the deck, serve it, and run `node scripts/field-stills.mjs http://localhost:4173/ public/figures3d/lecture3`: it makes a still
image of every state, for light and for dark slides. Names after the folder (`... lecture3 meters helix`) make only those.

`components/LiveFigure.vue` shows all other figures. Each lecture has its own set in `utils/live/lectureN.ts` and its own component, and
each tutorial has `utils/live/tutorialN.ts` and `LiveT1.vue` to `LiveT6.vue`, so
`<Live4 name="fronts" :step="$clicks" :height="365" alt="..." />` shows the figure `fronts` of Lecture 4 in the state of the current click.
An entry has a view, a `make` function that draws the figure from the formula, and in most cases a dial: `step` sets the dial with the
clicks of the slide, and the slider below the figure lets the lecturer set any value. `utils/live/kit.ts` has the parts (wires, arrows, boxes,
surfaces, a plane wave, labels) and the types. E is red, H is blue, and current, power and positive charge are gold.

Rules for a new figure:

- Calculate it from the formula on the slide, and write the formula or the source in a comment.
- The question comes first: `step` 0 and the text of the dial must not show the answer of a poll.
- List the still images of each state in the entry, with the full path in one string: `scripts/prune_media.py` deletes a picture whose
  path is not in the code. `paper` is the state for print. Then make the images with `scripts/field-stills.mjs`.
- Use `calm(c)` of the kit for large gold areas: the gold of the lines is too bright for them on a dark slide.
- No `fetch`, no web worker, no script or font from a web address: students also open the slides from a folder, without internet.
- Put the longer algebra on a slide "Derivation: ..." after the closing slide, and only the result on the slide with the figure.

A phone has little graphics memory, and shows a white box when a page asks for too much. `utils/liveStage.ts` therefore starts only the
figure of the open slide, and removes it when the slide closes. The still image stands behind it: it shows until the figure is ready, in the
PDF, in a browser without WebGL, and after the browser has taken the memory back. Test a change at phone size and in dark mode.

`utils/textZoom.ts` (started in `setup/main.ts`, for all decks) removes the text enlargement of Android apps. They multiply every font size by
the font size of the phone settings, and the text then no longer fits the slide.

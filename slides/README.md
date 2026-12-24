# ENG3023 Electromagnetic Compatibility: lecture slides (Slidev)

The ENG3023 lectures as [Slidev](https://sli.dev) decks, in the theme of the UESTC(HN) 1005
programming decks (Slidev 53, Noto Sans, University of Glasgow colours, light and dark modes,
footer with a map of the lecture). Figures are TikZ, built to SVG; videos are the
Manim and Blender animations of this repository.

| Deck | File | Slides | Videos | Script suffix |
|---|---|---|---|---|
| Lecture 1: Introduction to EMC | `lecture1.md` | 22 | 2 | `l1` |
| Lecture 2: Maxwell's equations, integral form | `lecture2.md` | 18 | 4 | `l2` |
| Lecture 3: Maxwell's equations, differential form, phasors | `lecture3.md` | 21 | 1 | `l3` |
| Lecture 4: Plane waves in lossless media | `lecture4.md` | 18 | 2 | `l4` |
| Lecture 5: Lossy media and skin depth | `lecture5.md` | 16 | 1 | `l5` |
| Lecture 6: Reflection and shielding | `lecture6.md` | 19 | 2 | `l6` |
| Tutorial 1: Plane waves and shielding | `tutorial1.md` | 17 | 0 | `t1` |
| Lecture 7: Boundary value problems | `lecture7.md` | 22 | 2 | `l7` |
| Tutorial 3: EMC inside a quantum processor (case study) | `tutorial3.md` | 21 | 4 | `t3` |
| Lecture 8: Smith chart and matching | `lecture8.md` | 17 | 2 | `l8` |
| Tutorial 2: Smith chart | `tutorial2.md` | 14 | 1 | `t2` |
| Lecture 9: Antennas I, current to radiation | `lecture9.md` | 23 | 2 | `l9` |
| Lecture 10: Antennas II, dipoles to cables | `lecture10.md` | 18 | 2 | `l10` |
| Tutorial 4: USB 3.0 meets Wi-Fi (case study) | `tutorial4.md` | 22 | 4 | `t4` |
| Revision 1: worked problems | `revision1.md` | 11 | 0 | `r1` |
| Revision 2: mock exam | `revision2.md` | 12 | 0 | `r2` |

## Run

From the **repository root**, use the [`Makefile`](../Makefile) to build videos, figures, slides, and Moodle PDFs for any lecture in one command:

```bash
make l1             # render Lecture 1 videos + build figures + compile slides
make dev-l1         # present Lecture 1 live at http://localhost:3030 (o = overview, p = presenter view)
make pdf-l1         # export tagged accessible PDF slides/lecture1.pdf
make site           # build the 14 published decks + landing page + handouts into slides/dist/
make help           # full target list (l1..l10, t1..t4, r1, r2, QUALITY=l, BLENDER=1, etc.)
```

Or run Slidev directly inside `slides/` (`npm run dev:l1`, `npm run build:l1`, `npm run export:l1`, `npm run check:contrast`).

Every slide's speaker notes begin with its clock window; the windows of a lecture add up to 50 minutes.

## University theme

The Slidev theme follows the GOSIM Shenzhen 2026 talk by Neko Ayaka: dark cover, vivid glow, blurred reveals, gradient bar, lecture map,
pills and markers. Only its colours, font, logo and wording follow the University.

* **Colours**: four palette colours per deck, tinted where needed: University Blue for text, the cover and the
  closing slide, light yellow for the markers and half of the glow, and one dark and one light colour for the course block, chosen by
  `block:` in the headmatter (tokens at the top of `style.css`).
* **Glow**: `glow: left | right | top | bottom | center` in a slide's frontmatter places it; `glowOpacity` sets its
  strength (0.36 by default). It is also in the PDF export.
* **Dark mode**: follows the device; press `d` to switch. SVG figures carry both palettes (rerun
  `python3 scripts/figures-dark.py public/figures/*/*.svg` after building figures). White-background clips are
  recoloured live by the `uog-dark` filter in `global-bottom.vue`; E stays red and H stays blue.
* **Logo**: official boxed artwork on the cover.
* **Text size**: `text: large` in the headmatter sets body text to about 18 pt on a 13.33 inch slide. Use it when a
  deck is rebuilt; older decks need shorter text first. Slides for home study (`class: exam`) keep the normal size.
* **Gauge**: `node scripts/gauge.mjs dist/lecture6` runs axe-core (WCAG 2.2 A and AA) on every slide and counts titles,
  alt texts, words, text size, figures, motion, steps and student tasks. It counts; a person must still judge.
* **Language**: `python3 scripts/house-style.py` applies the University language guide to titles and labels.
* **Moodle**: `python3 scripts/build-moodle.py lecture2` makes one self-contained zip.

## Layout

* `lecture1.md` ... `lecture10.md`, `tutorial1.md` ... `tutorial4.md`, `revision1.md`, `revision2.md`: one file per deck.
  The headmatter sets the footer: `lectureTag` and `parts` (the four-step map).
* `figures/emc-style.tex`: shared TikZ look (navy ink, field colours: electric RED `#C62828`,
  magnetic BLUE `#1565C0`; other accents teal and gold so they never read as fields).
  `figures/lectureN/*.tex` and `figures/tutorial1/*.tex` build to `public/figures/` with `figures/build.sh`.
* `figures/covers.py`: draws the line figure on each lecture cover, `public/figures/lectureN/cover.svg`
  (`python3 figures/covers.py`; needs numpy).
* `figures/handouts/`: LaTeX sources for printable A4 student handouts compiled to `public/handouts/`:
  * `formula-sheet.pdf` — one-page ENG3023 equations and constants reference.
  * `smith-chart-blank.pdf` — compass-ready printable impedance/admittance Smith chart for Lecture 8 and Tutorial 2.
  * `video-transcripts.html` — searchable text captions for all 61 animations (generated by `scripts/extract-captions.py`).
* `public/videos/lecture1/` and `public/videos/part2/` ... `part6/`: the MP4s (renders of
  `eng3023/`, Blender versions where they exist), their poster frames in `posters/`, and
  their WebVTT caption tracks in `captions/`. Only posters and captions are tracked in git;
  run `make videos` (or unzip `slides-videos.zip` into `public/videos/`) before presenting
  locally. For **online video streaming on GitHub Pages**, upload the 61 MP4s to a GitHub
  Release, Cloudflare R2, or university media server and set the repository Actions variable
  `VIDEO_BASE_URL` (in **Settings → Secrets and variables → Actions → Variables**);
  `utils/asset.ts` automatically resolves flat GitHub Release URLs as well as nested folder
  hosts (`VITE_VIDEO_FLAT=1` forces flat filenames on other hosts). If an MP4 is absent,
  `Video.vue` keeps the poster frame visible with a subtle badge rather than an empty box.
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

## How a lecture is built

All ten lectures follow one invented product, a motor controller in an aluminium enclosure
that is 8 dB over the CISPR 32 Class B limit at 30 MHz. All its numbers are calculated.

* **Cover**: one line drawing (`figure:`) and the question the lecture answers.
* **Problem** (one to three slides): what is tested, the limit, and what the numbers mean.
* **Content slides**: the label above each title reads "Topic · Kind" (Derivation,
  Mathematics, Worked example, Exercise, Experiment). Mathematics slides state a result and explain what it means physically.
* **Live demo** and one or two **votes** for a show of hands. The speaker notes carry the
  kit and the procedure. Slides have no tags: the time for a task or the marks of an exam question stand at the
  end of the line above the title, and the front matter says `class: task` or `class: exam`.
* **Summary**: the result for the product and the question of the next lecture, then an
  **exam practice** question.
* **Backup** (Lectures 4 to 8, after the closing slide): the live notebook of the lecture.

## Showcase slides

Keynote conventions in University colours. Use them for the two or three results that a lecture is about.

* **One number per slide**: `layout: hero` with `chrome: false`, an `h1` of class `hero-title` and the number in `hero-num`.
* **Carry an element to the next slide**: `class="carry"` on both, and `transition: view-transition` on the first
  slide. Chrome, Edge, Safari and recent Firefox animate it; other browsers show the normal transition.
* **Results as tiles**: a `bento` grid of `tile`s, `half` or `full` for the width and `night` for the most important one.
* All of these stand still in print and for people who asked their system for reduced motion.

## Adding a lecture

1. Copy the headmatter of `lecture1.md` into `lectureN.md`; change `title`, `lectureTag`,
   `parts` and `exportFilename`.
2. Put figures in `figures/lectureN/` and run `sh figures/build.sh lectureN`.
3. Copy videos into `public/videos/lectureN/` (or add them to `scripts/collect-videos.sh`
   and `scripts/extract-captions.py`) and generate posters (`--posters`) and captions.
4. Add `dev:lN`, `build:lN` and `export:lN` scripts to `package.json`, and link the deck in
   `site/index.html`.

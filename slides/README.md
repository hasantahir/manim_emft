# ENG3023 Electromagnetic Compatibility: lecture slides (Slidev)

The ENG3023 lectures as [Slidev](https://sli.dev) decks, in the theme of the UESTC(HN) 1005
programming decks (Slidev 53, Quicksand, navy and cream, glow backgrounds, Li brocade
covers, footer with a map of the lecture). Figures are TikZ, built to SVG; videos are the
Manim and Blender animations of this repository.

| Deck | File | Status |
|---|---|---|
| Lecture 1: Introduction to EMC | `lecture1.md` | first draft, 36 slides, 6 videos, 13 TikZ figures |

## Run

    npm install
    npm run dev:l1          # present from http://localhost:3030 (o = overview, p = presenter view)
    npm run build:l1        # static site in dist/lecture1
    npm run export:l1       # tagged accessible PDF lecture1.pdf (needs python3 + pikepdf)
    npm run figures         # rebuild every TikZ figure (needs pdflatex and pdf2svg)

Every slide's speaker notes begin with its clock window (50-minute lecture).

## Layout

* `lecture1.md`, later `lecture2.md`, ...: one file per lecture, sharing everything below.
  The headmatter sets the footer: `lectureTag` and `parts` (the four-step map).
* `figures/emc-style.tex`: shared TikZ look (navy ink, field colours: electric RED `#C62828`,
  magnetic BLUE `#1565C0`; other accents teal and gold so they never read as fields).
  `figures/lectureN/*.tex` build to `public/figures/lectureN/*.svg` with `figures/build.sh`.
* `public/videos/lectureN/`: the MP4s (copied from the renders of `eng3023/`) and their
  poster frames in `posters/`. The PDF shows the poster.
* `components/Video.vue`: a video with poster; if the file is missing it draws a
  placeholder with the title, so a slide can be written before its video exists.
* `public/videos/external/` is git-ignored: third-party clips (for example the "EMI story
  550" cartoon used in Lecture 1) go there on the lecture machine only.
* `layouts/`, `components/`, `style.css`, `uno.config.ts`, `setup/`, `global-bottom.vue`,
  `brocade/`, `scripts/`: the theme, unchanged from the programming decks apart from the
  footer reading its labels from the headmatter and the figure/video helpers.

## Adding a lecture

1. Copy the headmatter of `lecture1.md` into `lectureN.md`; change `title`, `lectureTag`,
   `parts` and `exportFilename`.
2. Put figures in `figures/lectureN/` and run `sh figures/build.sh lectureN`.
3. Copy videos into `public/videos/lectureN/` and make posters, for example
   `ffmpeg -ss 22 -i X.mp4 -frames:v 1 -vf scale=1280:-1 posters/X.jpg`.
4. Add `dev:lN`, `build:lN` and `export:lN` scripts to `package.json`.

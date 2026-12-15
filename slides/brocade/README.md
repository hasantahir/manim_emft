# ENG3023 Li Brocade Slide Backgrounds & Section Motifs

The per-block title covers (`brocade-block1.png`–`brocade-block6.png`), closing/break background (`brocade-break.png`), showcase (`brocade-pattern.png`), and navy section-divider motif tiles (`motif-block1.png`–`motif-block6.png`) in `slides/public/assets/` are woven with [`librocade` v3.4.0](https://github.com/hasantahir/LiBrocade/tree/artisan-feedback) in LuaLaTeX (`eng3023-brocade.tex`).

## Per-block EMC motifs

| Block | Decks | Woven motif |
| --- | --- | --- |
| Block 1 · EMC Introduction | `lecture1` | `spectrum` (harmonic line spectrum) |
| Block 2 · Maxwell's Equations | `lecture2`, `lecture3` | `phasor` (rotating phasor & sine wave) |
| Block 3 · Plane Waves, Loss & Shielding | `lecture4`–`lecture6`, `tutorial1` | `zoneplate` (concentric wave fronts) |
| Block 4 · Boundary Value Problems | `lecture7` | `srr` (nested boundary contours) |
| Block 5 · Smith Chart & Matching | `lecture8`, `tutorial2` | `smith` (Smith chart) |
| Block 6 · Antennas & Radiation | `lecture9`, `lecture10` | `mast` (radiating antenna mast) |

## Design choices (for real lecture-theatre projectors)

- **Warm cream matte-cotton ground (`#FFFCEE`)** matching interior slides: deep navy typography (`#093867`) retains >10:1 contrast even on dim, low-contrast classroom projectors with ambient lighting on.
- **Coarse matte stitch gauge (`0.065 cm`, `yarn-finish=matte`, `fringe=none`):** stays crisp at 720p/XGA projector resolutions without dark-band washout.
- **Matching navy section-divider tiles (`motif-blockN.png`):** woven on `#093867` navy with high-contrast cream/gold/coral/teal threads to echo each block's cover motif on every Part 1–4 divider slide.

## Rebuilding

```bash
LIBROCADE_DIR=/path/to/LiBrocade bash slides/brocade/build-librocade.sh
```

The earlier Python prototypes (`li_brocade_glasgow.py`, `li_brocade_photo.py`) remain in this folder for reference.

## Quiet covers (Dec 2026)

The cover and end slides no longer use the full brocade backgrounds, which competed with the title. They show plain course paper, the block's motif (`cover-motif-blockN.png`) beside the title and one slim woven band (`cover-band.png`) along the foot. Both are cut from the brocade PNGs by `python3 brocade/make-cover-crops.py` (run from `slides/`); rerun it after rebuilding the brocade.

# Brocade pages for the deck

Lecture 9 uses new artwork drawn from photographs of real Li brocade from Hainan (three photographs supplied by the lecturer, November 2026): a near-black ground in plain weave with visible grain, dark plum bands, salmon warp stripes with green ticks, borders of sky-blue lines, a brown band with orange and green dots, a navy band with a pink diamond lattice, lilac sawtooth teeth, a short fringe, and motifs in supplementary weft (every edge stepped, every motif built from short floats of thread): an ancestor figure with two peaks, a hexagonal eye and sawtooth flanks; a frog figure with lozenge eyes; a family of two adults and a child with birds above, on a rust panel; a spreading tree with a diamond pendant; and a fern.

    python3 li_brocade_glasgow.py

(the version used in the deck: the layout, Glasgow colours and story motifs of Lectures 7 and 8, woven with the stepped floats of the photographs, and a family under one roof as the centre motif) writes `brocade-pattern.png`, `brocade-title.png` and `brocade-break.png` (1920 x 1080) into `public/assets/`. Change the seeds, colours (dictionary `C`) or the motif functions to vary them. `li_brocade_photo.py` is the first, closer copy of the photographs (black ground, magenta, cyan and rust); it is kept as an alternative and supplies the weaving functions that the Glasgow version uses.

The earlier generator (`slide-covers.tex`, `li-brocade.lua`, `build.sh`, LuaLaTeX) is kept for reference; Lectures 7 and 8 still use its navy line-drawn artwork.

#!/usr/bin/env python3
"""Remove the media that a built deck does not use.   python3 scripts/prune_media.py dist/lecture2

Slidev copies all of public/ (the figures, stills and clips of every deck) into each build.
Used by build-site.sh (folders in SITE only) and build-moodle.py (everything from public/).
"""
import pathlib, re, sys

SITE = ('figures', 'figures3d', 'videos', 'videos3d')


def prune(out, folders=None):
    """Delete the files copied from public/ that the code of the deck in `out` never names; return (kept, removed) bytes."""
    pub = pathlib.Path(__file__).resolve().parent.parent / 'public'
    code = deck_code(out)
    kept = drop = 0
    for f in list(out.rglob('*')):
        if not f.is_file(): continue
        rel = f.relative_to(out)
        if folders and rel.parts[0] not in folders: continue
        if not (pub / rel).exists(): continue               # built by Vite, always needed
        # Posters and captions have the name of their video: videos/part2/posters/X.jpg -> videos/part2/X.mp4
        r = rel.as_posix(); stem = re.sub(r'/(posters|captions)/', '/', r); stem = stem[:stem.rfind('.')]
        if r in code or stem + '.mp4' in code: kept += f.stat().st_size
        else: drop += f.stat().st_size; f.unlink()
    return kept, drop


def deck_code(out):
    return ''.join(p.read_text('utf8', 'ignore') for p in [*out.glob('assets/*.js'), *out.glob('assets/slidev/*.js'), *out.glob('assets/*.css'), out / 'index.html'])


if __name__ == '__main__':
    kept, drop = prune(pathlib.Path(sys.argv[1]).resolve(), SITE)
    print(f'{sys.argv[1]}: media kept {kept / 1e6:.1f} MB, media of other decks removed {drop / 1e6:.1f} MB')

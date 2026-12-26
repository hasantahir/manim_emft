#!/usr/bin/env python3
"""Pack one deck as a single self-contained zip for Moodle.   python3 scripts/build-moodle.py lecture2

Builds the deck, keeps only the media that this deck uses, puts its MP4s, posters and captions
inside, copies the tagged PDF next to it, and adds a SCORM 1.2 manifest. The same zip works as a
Moodle "SCORM package", or unzipped as a "File" resource with index.html as the main file.
The cover has the University logo if public/assets/UoG_logo_boxed.svg is there (not in git, see README.md).
"""
import html, os, pathlib, re, shutil, subprocess, sys, zipfile
from prune_media import deck_code, prune


def add_notebooks(deck, out):
    """Put the live notebooks that the deck embeds, with their stills, in out/notebooks/ (Notebook.vue builds these paths at run time, so prune() can't see them)."""
    src = root / 'public' / 'notebooks'
    for name in sorted(set(re.findall(r'<Notebook\s[^>]*name="(\w+)"', (root / f'{deck}.md').read_text('utf8')))):
        nb = out / 'notebooks'; (nb / 'posters').mkdir(parents=True, exist_ok=True)
        for p in (src / 'posters').glob(f'{name}*.png'): shutil.copy(p, nb / 'posters')
        if not (src / f'{name}.html').exists():
            print(f'warning: {name} is not built (run notebooks/build.sh); the slide shows its still image', file=sys.stderr); continue
        shutil.copy(src / f'{name}.html', nb)
        shutil.copytree(src / 'assets', nb / 'assets', dirs_exist_ok=True)
        frames = src / 'public' / name.split('_')[0]
        if frames.is_dir(): shutil.copytree(frames, nb / 'public' / frames.name, dirs_exist_ok=True)


deck=sys.argv[1]; root=pathlib.Path(__file__).resolve().parent.parent; out=root/'dist'/f'moodle-{deck}'
shutil.rmtree(out,ignore_errors=True)
logo=(root/'public/assets/UoG_logo_boxed.svg').exists()
subprocess.run(['npx','slidev','build',f'{deck}.md','--out',str(out),'--base','./','--without-notes'],cwd=root,env={**os.environ,'VITE_UOG_LOGO':'1' if logo else '0'},check=True,stdout=subprocess.DEVNULL)
kept,drop=prune(out); code=deck_code(out)
add_notebooks(deck,out)
for f in ('_redirects','404.html'): (out/f).unlink(missing_ok=True)
ix=out/'index.html'; s=ix.read_text('utf8')
s=re.sub(r'<link rel="icon"[^>]*>','',s).replace('<html lang="en">','<html lang="en-GB">').replace(' - Slidev</title>','</title>'); ix.write_text(s,'utf8')
if (root/f'{deck}.pdf').exists(): shutil.copy(root/f'{deck}.pdf',out/f'{deck}.pdf')
title=html.unescape(re.search(r'<title>(.*?)</title>',s,re.S).group(1))
files=sorted(p.relative_to(out).as_posix() for p in out.rglob('*') if p.is_file())
(out/'imsmanifest.xml').write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="ENG3023-{deck}" version="1.0" xmlns="http://www.imsproject.org/xsd/imscp_rootv1p1p2" xmlns:adlcp="http://www.adlnet.org/xsd/adlcp_rootv1p2">
<metadata><schema>ADL SCORM</schema><schemaversion>1.2</schemaversion></metadata>
<organizations default="org"><organization identifier="org"><title>{html.escape(title)}</title><item identifier="i1" identifierref="r1"><title>{html.escape(title)}</title></item></organization></organizations>
<resources><resource identifier="r1" type="webcontent" adlcp:scormtype="asset" href="index.html">{''.join(f'<file href="{html.escape(f)}"/>' for f in files)}</resource></resources>
</manifest>''','utf8')
z=out.with_suffix('.zip'); z.unlink(missing_ok=True)
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as a:
    for p in sorted(out.rglob('*')):
        if p.is_file(): a.write(p,p.relative_to(out).as_posix())
need=sorted({m for m in re.findall(r'videos/[\w/.-]+\.mp4',code)}); miss=[m for m in need if not (out/m).exists()]
print(f'{z.name}: {z.stat().st_size/1e6:.1f} MB; media kept {kept/1e6:.1f} MB, unused media removed {drop/1e6:.1f} MB; clips inside: {len(need)-len(miss)} of {len(need)}'+(f'; MISSING {miss}' if miss else '')+('' if logo else '; no University logo on the cover'))

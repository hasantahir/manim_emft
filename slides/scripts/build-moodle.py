#!/usr/bin/env python3
"""Pack one deck as a single self-contained zip for Moodle.   python3 scripts/build-moodle.py lecture2

Builds the deck, keeps only the media that this deck uses, puts its MP4s, posters and captions
inside, copies the tagged PDF next to it, and adds a SCORM 1.2 manifest. The same zip works as a
Moodle "SCORM package", or unzipped as a "File" resource with index.html as the main file.
"""
import html, pathlib, re, shutil, subprocess, sys, zipfile
deck=sys.argv[1]; root=pathlib.Path(__file__).resolve().parent.parent; out=root/'dist'/f'moodle-{deck}'
shutil.rmtree(out,ignore_errors=True)
subprocess.run(['npx','slidev','build',f'{deck}.md','--out',str(out),'--base','./','--without-notes'],cwd=root,check=True,stdout=subprocess.DEVNULL)
code=''.join(p.read_text('utf8','ignore') for p in [*out.glob('assets/*.js'),*out.glob('assets/slidev/*.js'),*out.glob('assets/*.css'),out/'index.html'])
pub=root/'public'; kept=drop=0
for f in list(out.rglob('*')):
    if not f.is_file(): continue
    rel=f.relative_to(out)
    if not (pub/rel).exists(): continue                     # built by Vite, always needed
    r=rel.as_posix(); stem=re.sub(r'/(posters|captions)/','/',r); stem=stem[:stem.rfind('.')]
    if r in code or stem+'.mp4' in code: kept+=f.stat().st_size
    else: drop+=f.stat().st_size; f.unlink()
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
print(f'{z.name}: {z.stat().st_size/1e6:.1f} MB; media kept {kept/1e6:.1f} MB, unused media removed {drop/1e6:.1f} MB; clips inside: {len(need)-len(miss)} of {len(need)}'+(f'; MISSING {miss}' if miss else ''))

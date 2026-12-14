#!/usr/bin/env python3
"""Make the exported PDF accessible after Chromium has tagged it.

Usage: python3 scripts/postprocess-pdf.py in.pdf out.pdf

Chromium writes the structure tree, the language and the bookmarks. This script
adds what it leaves out:
  * decorative drawing and text (backgrounds, rules, the glow picture, the
    running footer) that sit outside any tag are wrapped as /Artifact, so a
    screen reader skips them
  * the PDF/UA identifier and the document title in the XMP metadata
  * /Tabs /S (tab order follows the structure) on every page
"""
import sys
import pikepdf
from pikepdf import Name, Operator

src, dst = sys.argv[1], sys.argv[2]
pdf = pikepdf.open(src)

PATH_OPS = {'m', 'l', 'c', 'v', 'y', 'h', 're'}
PAINT_OPS = {'f', 'F', 'f*', 'B', 'B*', 'b', 'b*', 'S', 's'}
STAND_ALONE = {'Do', 'sh'}   # image or shading drawn at once
TEXT_OPS = {'Tj', 'TJ', "'", '"'}

wrapped = 0
for page in pdf.pages:
    ops = list(pikepdf.parse_content_stream(page))
    out = []
    depth = 0
    pending = []          # path construction waiting for its paint operator
    text = None           # a text object (BT ... ET) outside any tag

    def flush_pending():
        out.extend(pending)
        pending.clear()

    def artifact(seq):
        global wrapped
        wrapped += 1
        out.append(pikepdf.ContentStreamInstruction([Name.Artifact], Operator('BMC')))
        out.extend(seq)
        out.append(pikepdf.ContentStreamInstruction([], Operator('EMC')))

    for ins in ops:
        o = str(ins.operator)
        if text is not None:
            text.append(ins)
            if o == 'ET':
                artifact(text)
                text = None
            continue
        if depth == 0 and o == 'BT':
            flush_pending()
            text = [ins]
            continue
        if o in ('BDC', 'BMC'):
            flush_pending()
            depth += 1
            out.append(ins)
        elif o == 'EMC':
            flush_pending()
            depth -= 1
            out.append(ins)
        elif depth == 0 and o in PATH_OPS:
            pending.append(ins)
        elif depth == 0 and o in PAINT_OPS and pending:
            artifact(pending + [ins])
            pending.clear()
        elif depth == 0 and o in STAND_ALONE:
            flush_pending()
            artifact([ins])
        elif depth == 0 and o in ('W', 'W*', 'n') and pending:
            # a clip path: keep as it is
            pending.append(ins)
            flush_pending()
        else:
            flush_pending()
            out.append(ins)
    flush_pending()
    page.Contents = pdf.make_stream(pikepdf.unparse_content_stream(out))
    page['/Tabs'] = Name.S

title = str(pdf.docinfo.get('/Title', '')).strip()
with pdf.open_metadata(set_pikepdf_as_editor=False) as meta:
    if title:
        meta['dc:title'] = title
    meta['dc:language'] = ['en-GB']
    meta['pdfuaid:part'] = '1'
pdf.Root.Lang = pikepdf.String('en-GB')
vp = pdf.Root.get('/ViewerPreferences')
if vp is None:
    pdf.Root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
else:
    vp['/DisplayDocTitle'] = True
pdf.save(dst)
print(f'wrapped {wrapped} decorative drawing operations as artifacts -> {dst}')

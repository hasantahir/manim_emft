#!/usr/bin/env python3
"""Structural accessibility checks for the exported lecture PDF.

Usage: python3 scripts/check-pdf-accessibility.py lecture1.pdf [--dump]

Checks (after PDF/UA and Adobe's accessibility checker):
  document   tagged flag, structure tree, language, title shown in the title bar,
             bookmarks, fonts embedded
  content    every page has a heading, headings do not skip a level, every figure
             has alternative text, tables have header cells, links are tagged,
             no text or image drawn outside the tags (except marked artifacts)
This does not replace a manual check with a screen reader or Acrobat's checker,
and it does not test colour contrast (see check-contrast.py).
"""
import sys
from collections import Counter
import pikepdf

path = sys.argv[1]
dump = '--dump' in sys.argv
pdf = pikepdf.open(path)
root = pdf.Root
fails, warns, notes = [], [], []

def need(ok, msg):
    (notes if ok else fails).append(('OK  ' if ok else 'FAIL ') + msg)

mark = root.get('/MarkInfo')
need(bool(mark and mark.get('/Marked')), 'tagged PDF (MarkInfo /Marked true)')
need('/StructTreeRoot' in root, 'structure tree present')
need(bool(root.get('/Lang')), f"document language set ({root.get('/Lang')})")
vp = root.get('/ViewerPreferences')
need(bool(vp and vp.get('/DisplayDocTitle')), 'title shown in the title bar (DisplayDocTitle)')
title = str(pdf.docinfo.get('/Title', '')).strip()
need(bool(title), f'document title set ({title!r})')
need('/Outlines' in root and len(root.Outlines.get('/First', [])) > 0 if '/Outlines' in root else False, 'bookmarks present')

# fonts embedded
unembedded = set()
for page in pdf.pages:
    fonts = page.get('/Resources', {}).get('/Font', {})
    for _, f in fonts.items():
        d = f
        if d.get('/Subtype') == '/Type0':
            d = d.DescendantFonts[0]
        if d.get('/Subtype') == '/Type3':
            if '/CharProcs' not in d or '/ToUnicode' not in d:
                unembedded.add(str(f.get('/Name')) + ' (Type3 without ToUnicode)')
            continue
        fd = d.get('/FontDescriptor')
        if fd is None or not any(k in fd for k in ('/FontFile', '/FontFile2', '/FontFile3')):
            unembedded.add(str(d.get('/BaseFont')))
need(not unembedded, 'all fonts embedded' + (f' (missing: {sorted(unembedded)})' if unembedded else ''))

# structure walk
tags = Counter()
figs = []
tables = Counter()
page_heads = {}
pages_obj = [p.objgen for p in pdf.pages]
page_index = {og: i + 1 for i, og in enumerate(pages_obj)}
heading_seq = []
empty_leaf = 0
link_tags = 0

def own_page(node):
    """Page of the first piece of content inside a tag. A heading often has no /Pg of its own."""
    if not isinstance(node, pikepdf.Dictionary):
        return None
    pg = node.get('/Pg')
    if pg is not None and pg.objgen in page_index:
        return page_index[pg.objgen]
    k = node.get('/K')
    for c in (list(k) if isinstance(k, pikepdf.Array) else [k]):
        found = own_page(c)
        if found:
            return found
    return None

def walk(node, depth, page_hint, out):
    global empty_leaf, link_tags
    if isinstance(node, pikepdf.Dictionary) or isinstance(node, pikepdf.Object):
        try:
            t = node.get('/S')
        except Exception:
            return
    else:
        return
    if t is None:
        return
    t = str(t)[1:]
    tags[t] += 1
    pg = node.get('/Pg')
    if pg is not None and pg.objgen in page_index:
        page_hint = page_index[pg.objgen]
    if t in ('H1', 'H2', 'H3', 'H4', 'H5', 'H6', 'H'):
        page_hint = own_page(node) or page_hint
        heading_seq.append((page_hint, t))
        page_heads.setdefault(page_hint, []).append(t)
    if t == 'Figure':
        alt = node.get('/Alt')
        figs.append((page_hint, str(alt) if alt is not None else None))
    if t in ('TH', 'TD', 'TR', 'Table'):
        tables[t] += 1
    if t == 'Link':
        link_tags += 1
    if dump:
        print('  ' * depth + t + (f"  [{node.get('/Alt')}]" if node.get('/Alt') else ''))
    k = node.get('/K')
    if k is None:
        return
    kids = list(k) if isinstance(k, pikepdf.Array) else [k]
    for c in kids:
        if isinstance(c, pikepdf.Dictionary) or (isinstance(c, pikepdf.Object) and c._type_code == pikepdf.ObjectType.dictionary):
            if '/S' in c:
                walk(c, depth + 1, page_hint, out)

st = root.get('/StructTreeRoot')
if st is not None:
    top = st.get('/K')
    for c in (list(top) if isinstance(top, pikepdf.Array) else [top]):
        walk(c, 0, None, None)

print('Tags:', dict(tags))
no_alt = [f for f in figs if not f[1]]
need(not no_alt, f'{len(figs)} figures, all with alternative text' + (f' (missing on pages {[p for p,_ in no_alt]})' if no_alt else ''))
if tables['Table']:
    need(tables['TH'] > 0, f"{tables['Table']} table(s) with header cells (TH x{tables['TH']})")

n = len(pdf.pages)
missing_h = [i for i in range(1, n + 1) if i not in page_heads]
need(not missing_h, 'every page has a heading' + (f' (missing on pages {missing_h})' if missing_h else ''))
skips = []
prev = 0
for pg, t in heading_seq:
    lvl = int(t[1]) if len(t) > 1 and t[1].isdigit() else 1
    if prev and lvl > prev + 1:
        skips.append((pg, t))
    prev = lvl
need(not skips, 'no skipped heading levels' + (f' ({skips[:6]})' if skips else ''))

# untagged content: operators drawing outside marked content
TEXT_OPS = {'Tj', 'TJ', "'", '"'}
PAINT_OPS = {'f', 'F', 'f*', 'B', 'B*', 'b', 'b*', 'S', 's', 'sh', 'Do', 'BI'}
bad_pages = {}
for i, page in enumerate(pdf.pages, 1):
    depth_stack = []
    untagged = 0
    try:
        ops = pikepdf.parse_content_stream(page)
    except Exception as e:
        warns.append(f'page {i}: cannot parse content ({e})')
        continue
    for operands, op in ops:
        o = str(op)
        if o == 'BDC' or o == 'BMC':
            tag = str(operands[0]) if operands else ''
            depth_stack.append(tag)
        elif o == 'EMC':
            if depth_stack:
                depth_stack.pop()
        elif o in TEXT_OPS or o in PAINT_OPS:
            if not depth_stack:
                untagged += 1
    if untagged:
        bad_pages[i] = untagged
need(not bad_pages, 'no content drawn outside tags or artifacts' + (f' (pages {dict(list(bad_pages.items())[:8])})' if bad_pages else ''))

# links
for i, page in enumerate(pdf.pages, 1):
    annots = page.get('/Annots', [])
    links = [a for a in annots if a.get('/Subtype') == '/Link']
    if links and link_tags == 0:
        fails.append(f'FAIL page {i}: link annotations without Link tags')
    if links and '/Tabs' not in page:
        warns.append(f'WARN page {i}: no /Tabs /S (tab order)')

print()
print('\n'.join(notes))
print('\n'.join(warns))
print('\n'.join(fails))
print(f"\n{len(fails)} failure(s), {len(warns)} warning(s)")
sys.exit(1 if fails else 0)

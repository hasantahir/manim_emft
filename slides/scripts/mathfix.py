#!/usr/bin/env python3
"""Make $...$ maths inside one-line HTML elements render.

Slidev's KaTeX runs on Markdown only, so `<p>... $x$ ...</p>` stays as raw
text. This rewrites every such one-line element as
    <p ...>
    (blank)
    ... $x$ ...
    (blank)
    </p>
so the content is parsed as Markdown. Idempotent.  Usage: mathfix.py lectureN.md
"""
import re, sys
pat = re.compile(r'^(\s*)<(p|li|div|td|span)(\s[^>]*)?>(.*\$.*)</\2>(\s*(?:</div>)*)\s*$')
for path in sys.argv[1:]:
    out, n = [], 0
    in_comment = False
    for line in open(path).read().split('\n'):
        if '<!--' in line: in_comment = True
        if '-->' in line: in_comment = False; out.append(line); continue
        m = None if in_comment else pat.match(line)
        if m and '<' not in m.group(4).replace('<span', '').replace('</span>', '').replace('<b>', '').replace('</b>', '').replace('<br>', '').replace('<i>', '').replace('</i>', ''):
            ind, tag, attrs, body, tail = m.groups()
            tag2 = 'div' if tag in ('span',) else tag
            out += [f'{ind}<{tag2}{attrs or ""}>', '', body.strip(), '', f'</{tag2}>{tail.strip()}']
            n += 1
        else:
            out.append(line)
    # a closing tag indented 4+ spaces after a blank line would be a code block
    for i in range(1, len(out)):
        if out[i-1].strip() == '' and re.match(r'^ {4,}<', out[i]):
            out[i] = out[i].lstrip()
    open(path, 'w').write('\n'.join(out))
    print(f'{path}: {n} elements rewritten')

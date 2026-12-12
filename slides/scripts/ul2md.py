#!/usr/bin/env python3
"""Turn HTML <ul>/<li> lists that contain $maths$ into Markdown lists (KaTeX
only runs on Markdown, and Markdown inside <li> breaks Vue's parser)."""
import re, sys
for path in sys.argv[1:]:
    s = open(path).read()
    def conv(m):
        block = m.group(0)
        if '$' not in block: return block
        items = re.findall(r'<li>\s*(.*?)\s*</li>', block, flags=re.S)
        return '\n' + '\n'.join('- ' + re.sub(r'\s*\n\s*', ' ', it) for it in items) + '\n'
    s2 = re.sub(r'<ul[^>]*>.*?</ul>', conv, s, flags=re.S)
    def conv_ol(m):
        block = m.group(0)
        if '$' not in block: return block
        items = re.findall(r'<li>\s*(.*?)\s*</li>', block, flags=re.S)
        return '\n' + '\n'.join(f'{i+1}. ' + re.sub(r'\s*\n\s*', ' ', it) for i, it in enumerate(items)) + '\n'
    s2 = re.sub(r'<ol[^>]*>.*?</ol>', conv_ol, s2, flags=re.S)
    open(path, 'w').write(s2)

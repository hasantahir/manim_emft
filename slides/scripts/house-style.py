#!/usr/bin/env python3
"""Apply the University language guide to the headings and labels of the decks (idempotent).

  python3 scripts/house-style.py            rewrite all decks and print every heading that changed
  python3 scripts/house-style.py --check    only report

Sentence case for titles, part names and the label above each title; "and" instead of "&"; lower-case
email addresses; ie and eg without full stops. Body text, mathematics and speaker notes are not touched.
Add new proper nouns to KEEP.
"""
import glob, re, sys
KEEP=set('''Maxwell Gauss Ampère Faraday Kirchhoff Stokes Laplace Poisson Smith Friis Hertzian Hertz Poynting Teflon Intel
Wi Fi Copilot Glasgow University Moodle Python Bluetooth Hz Np Wb Pa Cu Al Ga As Si'''.split())
NUMBERED={'Section','Block','Blocks','Lecture','Tutorial','Part','Problem','Class','Table','Figure'}   # capital only before a number or letter
check='--check' in sys.argv; changed=[]

def word(w):
    core=w.strip('.,:;?!()“”"\'’')
    base=re.sub(r"['’]s$",'',core)
    if not core or not core[0].isupper() or base in KEEP or any(c.isupper() or c.isdigit() for c in core[1:]) or (len(core)==1 and core!='A') or core[0] in 'ΓΩ':
        return w
    return w.replace(core, core[0].lower()+core[1:],1)

def sentence(t):
    t=t.replace('&amp;','and').replace(' & ',' and ')
    t=re.sub(r'\bvs\.\s','vs ',t)
    toks=re.split(r'(\$[^$]*\$|<[^>]*>|\s+|[-–—])',t); out=[]; first=True
    for n,k in enumerate(toks):
        if not k or k.isspace() or k in '-–—' or k[0] in '$<':
            out.append(k)
            if k and k[0]=='$': first=False
            continue
        nxt=next((x for x in toks[n+1:] if x and not x.isspace()),'')
        keep=first or (k.strip('(') in NUMBERED and re.match(r'\d|[A-Z]\b',nxt))
        out.append(k if keep else word(k))
        plain=re.sub(r'<[^>]*>','',''.join(out)).strip()
        # a new sentence, or a numbered label such as "Tutorial 3:", keeps its capital; "Section A" keeps A
        first=bool(re.search(r'[.?!]$|\d:$',plain))
        if out[-1].lower()=='a' and len(out)>2 and out[-3] in ('Section','Class'): out[-1]=k
    return ''.join(out)

def label(t):  return ' · '.join((lambda s:s[:1].upper()+s[1:])(sentence(p)) for p in t.split(' · '))

for f in sorted(glob.glob('lecture*.md')+glob.glob('tutorial*.md')+glob.glob('revision*.md')):
    s=o=open(f,encoding='utf8').read()
    def rep(fn):
        def g(m):
            n=m.group(1)+fn(m.group(2))+m.group(3)
            if n!=m.group(0): changed.append((f,m.group(2),fn(m.group(2))))
            return n
        return g
    head,sep,body=s.partition('\n---\n')
    head=re.sub(r"(?m)^(parts: \[)(.*)(\])$",lambda m:m.group(1)+re.sub(r'''(["'])(.*?)\1(?=,|$)''',lambda k:k.group(1)+sentence(k.group(2))+k.group(1),m.group(2))+m.group(3),head)
    head=re.sub(r"""(?m)^(title: ['"].*?(?:Lecture|Tutorial|Revision) \d+: )(.*)(['"])$""",rep(sentence),head)
    s=head+sep+body
    s=re.sub(r'(?m)^(# )(.*?)(\s*)$',rep(sentence),s)
    s=re.sub(r'(<h1 class="cv-title">)(.*?)(</h1>)',rep(sentence),s)
    s=re.sub(r'(<h1(?! class)[^>]*>)(.*?)(</h1>)',rep(sentence),s,flags=re.S)
    s=re.sub(r'(<div class="eyebrow"[^>]*>)(.*?)(</div>)',rep(label),s)
    s=s.replace('ENG3023 - Electromagnetic Compatibility','ENG3023 Electromagnetic Compatibility').replace('ENG3023 · Electromagnetic Compatibility','ENG3023 Electromagnetic Compatibility')
    s=s.replace('Hasan.Abbas@glasgow.ac.uk','hasan.abbas@glasgow.ac.uk').replace('your UofG account','your University account')
    s=re.sub(r'\bi\.e\. ','ie ',s); s=re.sub(r'\be\.g\. ','eg ',s)
    s=re.sub(r'(<span class="cue[^"]*">)(.*?)(</span>)',rep(label),s)
    s=re.sub(r'(?<=[\w)}$.]) &amp; (?=[\w($∂])',' and ',s)                     # running text
    s=re.sub(r'\buppercase tracking-\S+|\buppercase\b(?=[^<>]*")','',s)          # no all-capitals labels
    s=re.sub(r'(<div text-sm font-semibold)[^>]*>(.*?)(</div>)',lambda m:m.group(1)+'>'+label(m.group(2))+m.group(3),s)
    # the closing summary of each lecture sits on a panel in the block colour
    k=s.find('<div class="eyebrow">Summary')
    if k>0:
        end=s.rfind('\n---\n',0,k); start=s.rfind('\n---\n',0,end)
        fm=s[start+5:end]
        if start>0 and 'class:' not in fm and all(re.match(r'\w+:',l) for l in fm.split('\n') if l):
            s=s[:start]+'\n---\nclass: tone-panel'+('\n'+fm if fm else '')+s[end:]
        elif 'class: tone-panel' not in fm:
            s=s[:end]+'\n\n---\nclass: tone-panel\n---\n'+s[end+5:]
    if s!=o and not check: open(f,'w',encoding='utf8').write(s)
for f,a,b in changed: print(f'{f:13} {a}  ->  {b}')
print(len(changed),'headings and labels changed')

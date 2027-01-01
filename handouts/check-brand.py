#!/usr/bin/env python3
"""List what breaks the University brand rules in the handouts and the reference sheets. It changes nothing.

  python3 handouts/check-brand.py            the sources, and every PDF that is built
  python3 handouts/check-brand.py lecture8   one handout

The rules are in handouts/README.md, "Brand rules". A finding is a question: read the place before you change it.
Lines with "brand: ok" in a comment are skipped. The fonts of the PDFs are read with pdffonts (poppler-utils).
"""
import glob, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SHEETS = f'{ROOT}/slides/figures/handouts'
NAMES = '''ENG3023|EMC|Maxwell|Faraday|Amp|Gauss|Stokes|Kirchhoff|Poisson|Laplace|Lenz|Smith|Friis|Hertz|Babinet|Poynting|Larmor|Lecture|Tutorial|Lab|
Section|Paul|Ott|Sevgi|Scully|Steffka|University|Glasgow|Helmholtz|Lorentz|Fourier|CISPR|FCC|TEM|LC|USB|II?|VSWR|A|B|C|D|E|H|P|T|L|V|Z|Q|S|Li|Fresnel|
Bessel|Taylor|Green|Cartesian|Coulomb|Jefimenko|Wheeler|FR|PCB|AC|DC|RF|UHF|IEC|Uniqueness'''.replace('\n', '')
WORDS = [
    (r'\b(?:e\.g|i\.e|etc|et al|vs|Fig|Figs|Eq|Eqs|Sec|approx|ed|eds|Ch|Chap|App|No|pp|p|cf|Dr|Prof|Mr|Ms|Ref|Refs|Vol)\.(?=[~\s,;)\\]|$)(?!\s+[A-Z])', 'no full stop in an abbreviation'),
    (r'\b(?:e\.g|i\.e)\b', 'eg and ie have no full stops'),
    (r'\b[A-Z]\.[~ ]?(?:[A-Z]\.[~ ]?)*[A-Z][a-z]', 'initials have no full stops: CR Paul'),
    (r'\bWi-?Fi\b|\bWiFi\b', 'wi-fi has no capitals'),
    (r'\bGauss\'s|\bStokes\'s|\bMaxwell-Amp', "Gauss' law, Stokes' theorem, Maxwell--Amp\\`ere"),
    (r'\b(?:whilst|amongst|thus|hence|therein|hereby|upon)\b', 'old word'),
    (r'\b(?:can|do|does|is|are|was|were|would|should|won|has|have)n\'t\b|\b(?:it|that|there|let)\'s\b|\b(?:we|you|they)\'(?:re|ll|ve)\b', 'contraction'),
    (r'(?<!\\)\b(?:color|center(?!ing)|meter(?=s? (?:away|long|high|of cable))|analy[z]e\w*|normali[z]e\w*|polari[z]\w+|minimi[z]\w+|maximi[z]\w+|optimi[z]\w+|reali[z]\w+|ioni[z]\w+|summari[z]\w+)\b', 'British spelling, -ise'),
    (r'(?<![\d.,:/{^~-])\b(?!1[89]\d\d|20\d\d)\d{4,}\b(?![}:)-])', 'a number above 999 has a comma, unless it is a name'),
    (r'\d(?:~|\\,|\\ | )(?:[kMGmnp]?(?:Hz|V|A|W|m|F|H|s)|dB\w*|mm|cm|km|kg)(?![\w\'])', 'a value with a unit: use \\SI'),
    (r'(?<![\w.{=])\d+(?:\.\d+)?(?:[kMGmnp]?Hz|dB|[mnp]?F|[mnp]H|[kmn]?V|m?A|mW|cm|mm|km)(?![\w\'(])', 'a value with a unit: use \\SI, which sets the space'),
    (r'\w+, \w+(?: \w+)?, (?:and|or) ', 'comma before "and" in a list: only if the list needs it'),
    (r' --- |---', 'use a comma, a colon or a new sentence'),
    (r'\w!(?=\s|$)', 'exclamation mark'),
]
STYLE = [
    (r'\\definecolor|\\color\[|\{(?:red|blue|green|orange|cyan|magenta|yellow|brown|violet)[!,}\]]', 'a colour that is not in the palette of uog-brand.sty'),
    (r'\\usepackage(?:\[[^]]*\])?\{(?:lmodern|times|helvet|mathptmx|newtxtext|cm-super|inputenc|fontenc)\}|\\fontfamily|\\setmainfont', 'another typeface'),
    (r'\\begin\{tcolorbox\}|\\colorbox|\\fcolorbox', 'a coloured box'),
    (r'\\includegraphics(?!\[[^]]*\]\{\\logofile)', 'a picture: check its colours and its typeface'),
]

def text_only(t):
    blank = lambda m: re.sub(r'[^\n]', ' ', m.group(0))
    t = re.sub(r'(?s)\\begin\{(tikzpicture|circuitikz|equation\*?|align\*?|gather\*?|tabular|verbatim|lstlisting)\}.*?\\end\{\1\}', blank, t)
    t = re.sub(r'(?s)\\\[.*?\\\]|\$\$.*?\$\$|\$[^$]*\$', blank, t)
    t = re.sub(r'(?m)^ *\\item.*(?:doi|arXiv|\\textbf\{\d+\}).*$', blank, t)   # references keep the wording of their titles
    t = re.sub(r'\\(?:label|ref|eqref|input|usepackage|vspace|hspace|begin|end|video)\{[^}]*\}|\\(?:SI|SIrange|num)\{[^}]*\}', blank, t)
    return t

def check(path):
    src = open(path, encoding='utf8').read(); lines = src.split('\n'); found = []
    skip = lambda n: 'brand: ok' in lines[n - 1]
    code = re.sub(r'(?<!\\)%.*', '', src)
    for rx, why in STYLE:
        for m in re.finditer(rx, code): found.append((code.count('\n', 0, m.start()) + 1, why, m.group(0)))
    t = text_only(code)
    for rx, why in WORDS:
        for m in re.finditer(rx, t, 0 if 'initials' in why or 'wi-fi' in why or 'abbrev' in why or 'unit' in why else re.I):
            found.append((t.count('\n', 0, m.start()) + 1, why, re.sub(r'\s+', ' ', t[max(0, m.start() - 30):m.end() + 30]).strip()))
    for m in re.finditer(r'\\(?:handouttitle|sheettitle|section|subsection|subsubsection|plainsection|lecturepage\{\d+\})\*?\{((?:[^{}]|\{[^{}]*\})*)\}', code):
        words = re.sub(r'\\texorpdfstring(?:\{[^{}]*\}){2}|\\texorpdfstring\{.*?\}\{\w*\}|\$[^$]*\$|\\[a-z]+|[{}]', ' ', m.group(1)).split()
        after = [w for prev, w in zip(words, words[1:]) if re.match(r'[A-Z][a-z]', w) and not prev.endswith((':', '.')) and not prev.isdigit() and not re.match(r'(?:%s)' % NAMES, w)]
        if after: found.append((code.count('\n', 0, m.start()) + 1, 'heading in sentence case', m.group(1)))
    found = [f for f in found if not skip(f[0])]
    for line, why, ctx in sorted(found): print(f'{os.path.relpath(path, ROOT)}:{line}: {why} | {ctx}')
    return len(found)

def fonts(pdf):
    out = subprocess.run(['pdffonts', pdf], capture_output=True, text=True).stdout.split('\n')[2:]
    names = {l.split()[0].split('+')[-1] for l in out if l.strip()}
    other = sorted(n for n in names if not n.startswith('NotoSans'))
    if other: print(f'{os.path.relpath(pdf, ROOT)}: other typefaces: {", ".join(other)}')
    return len(other)

if __name__ == '__main__':
    only = sys.argv[1:]
    want = lambda p: not only or re.sub(r'-questions$', '', os.path.splitext(os.path.basename(p))[0]) in only
    tex = [p for p in sorted(glob.glob(f'{HERE}/*.tex') + glob.glob(f'{SHEETS}/*.tex')) if want(p) and not p.endswith('board-times.tex')]   # that one is written by lecture-times.py
    pdf = [p for p in sorted(glob.glob(f'{HERE}/*.pdf')) + [f'{ROOT}/slides/public/handouts/{os.path.basename(p)[:-4]}.pdf' for p in glob.glob(f'{SHEETS}/*.tex')]
           if want(p) and os.path.exists(p) and not p.endswith('uog-logo.pdf')]
    total = sum(check(p) for p in tex)
    if shutil.which('pdffonts'): total += sum(fonts(p) for p in pdf)
    else: print('pdffonts is not installed, so the fonts are not checked')
    print(f'{total} places to read in {len(tex)} files, fonts of {len(pdf)} PDFs read')

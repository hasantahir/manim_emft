#!/usr/bin/env python3
"""List wording in the slides, the figure texts and the handouts that breaks the rules in WRITING.md. It changes nothing.

  python3 scripts/check-writing.py                      all decks and handouts
  python3 scripts/check-writing.py lecture8 tutorial2   these sessions only (slides, live figures and handout)
  python3 scripts/check-writing.py --notes              also read the speaker notes
  python3 scripts/check-writing.py --long               also list the sentences with more than 28 words
  python3 scripts/check-writing.py --threes             also list the lists of three, to read each one

A finding is a question, not an error: read the sentence before you change it. Lines with "writing: ok" in a comment are skipped.
"""
import glob, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SLIDES = os.path.dirname(HERE); ROOT = os.path.dirname(SLIDES)

# One word for one thing: (pattern, use this instead)
WORDS = [
    (r'\bshunt(?:s|ed|-first)?\b', 'in parallel'),
    (r'\btracks?\b(?! record)', 'trace'),
    (r'\bdifferential[- ]form', 'point form'),
    (r'\bshares? of (?:the |its )?(?:incident |transmitted |radiated )?(?:power|energy|current)', 'fraction of the power'),
    (r'\bFSPL\b', 'path loss'),
    (r'\bL-(?:match|section|network)\w*', 'matching network (explained once in Lecture 8)'),
    (r'\bvictims?\b|\baggressors?\b|\bculprits?\b', 'source, receptor'),
    (r'\bingredients?\b|\brecipes?\b|\btoolkit\b', 'name the quantities or the steps'),
    (r'\bmetrics?\b|\bfigures? of merit\b', 'name the quantity'),
]
# Words and phrases that are typical of generated text, or that say little
LEXICON = r'''delv\w+|crucial\w*|pivotal|underscor\w+|showcas\w+|foster\w*|tapestry|testament|intricate\w*|vibrant|enhanc\w+|leverag\w+|
seamless\w*|robust\w*|comprehensive\w*|holistic\w*|nuanced?|realm|embark\w*|unlock\w*|unleash\w*|elevat(?:e|es|ing)|empower\w*|
cutting-edge|state[- ]of[- ]the[- ]art|game[- ]chang\w+|groundbreaking|transformative|paradigm|synerg\w+|streamlin\w+|demystif\w+|
myriad|plethora|journey|insights?|insightful|landscape|notabl[ey]|moreover|furthermore|additionally|importantly|ultimately|
overall,|in conclusion|in essence|at its core|at the heart of|in other words|when it comes to|in today's|
it is (?:important|worth|crucial) (?:to )?not\w+|note that|notice that|serves? as|stands? as|plays? an? \w+ role|plays? the role|
not only|not just|not merely|more than just|is more than an? |utili[sz]\w+|facilitat\w+|ensur\w+|highlights?|highlighting|vital|
powerful|elegant\w*|beautiful\w*|remarkabl\w+|dramatic\w*|surprising\w*|striking\w*|famous\w*|magic\w*|tricks?|liberating|
story|stories|hero|secret|lever|levers|simply|obviously|clearly|of course|tiny|huge|enormous\w*|vast|
deep dive|dive into|key (?:takeaway|insight|idea|point|role|factor)s?|the key|bounces?|bouncing|feels?|wants?|happy|fights?|sees|loves?|kills?|eats?|swallow\w*'''.replace('\n', '')
SHAPES = [
    (r'(?<=\w)\s*—\s*(?=\w)|(?<=\w) ?--- ?(?=\w)', 'em dash: use a comma, a colon or a new sentence'),
    (r"\b(?:is|are|was|does|do|it's|isn't|aren't) (?:not|n't) (?:about |a |an |the )?[^.,;:?!|]{2,45}[,;.:] (?:it is|it's|they are|but|this is)\b", '"not this, it is that": say what it is'),
    (r'\bfrom [^.,;]{3,40} to [^.,;]{3,40}, (?:and )?(?:everything|all)\b', 'false range'),
]
KNOWN = set('''EMC EMI PCB USB UK EU US USA AI AC DC FR PDF GHz MHz kHz Hz IEEE ENG3023 II III IV TV TVs CISPR IEC ITU LC RL RC TEM TE TM OK
PTFE AM FM MIT PNAS EDN IET EMP P MNRAS L C R V I SLYT512 RA SKA LOFAR HFSS CST FEKO RG'''.split())

# Titles and names that contain a listed word
NAMES = ['RF Circuit Design', 'Non-Foster', 'systems demystified', 'CRC Press']

def slide_text(path, notes):
    t = open(path, encoding='utf8').read()
    out = []
    # keep the line numbers: blank out what is not text
    blank = lambda m: re.sub(r'[^\n]', ' ', m.group(0))
    end = t.find('\n---\n', 4)
    head = t[:end]; body = t[end:]
    head = '\n'.join(l if re.match(r'(parts|topics|board|title|  - \[)', l) else '' for l in head.split('\n'))
    if notes: body = re.sub(r'<!--|-->', '    ', body)
    else: body = re.sub(r'<!--.*?-->', blank, body, flags=re.S)
    body = re.sub(r'<style.*?</style>|<script.*?</script>', blank, body, flags=re.S)
    keep = lambda m: ''.join('|' + s for s in re.findall(r'(?<=\s)(?:alt|label|vtitle|title|options|names)="([^"]*)"', m.group(0))) + '\n' * m.group(0).count('\n') + ('|' if re.match(r'</?(?:div|img|h\d|br|Live|Smith|[A-Z])', m.group(0)) else ' ')
    body = re.sub(r'<[A-Za-z/][^<>]*(?:"[^"]*"[^<>]*)*>', keep, body)
    body = re.sub(r'\$\$.*?\$\$', blank, body, flags=re.S)
    body = re.sub(r'\$[^$\n]*\$', 'M', body)
    body = re.sub(r'(?m)^\|[-| :]+\|$', '', body)
    body = re.sub(r'\*\*|(?<!\w)\*(?=\w)|(?<=[\w.])\*(?!\w)', '', body)
    return head + body

def ts_text(path):
    t = open(path, encoding='utf8').read()
    t = re.sub(r'(?m)//.*$', '', t)
    keep = lambda l: ' | '.join(s for q in re.findall(r"'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\"|`([^`]*)`", l) for s in q if ' ' in s and '/' not in s[:12])
    return '\n'.join(keep(l) for l in t.split('\n'))

def py_text(path):
    # Notebooks: the text of the strings, without the code
    import io, tokenize
    lines = [''] * (open(path, encoding='utf8').read().count('\n') + 2)
    for tok in tokenize.generate_tokens(io.StringIO(open(path, encoding='utf8').read()).readline):
        if tok.type == tokenize.STRING or tokenize.tok_name[tok.type] == 'FSTRING_MIDDLE':
            for i, l in enumerate(re.sub(r'\$[^$]*\$', 'M', tok.string).split('\n')):
                if ' ' in l.strip() and '{' not in l and ':' not in l[:14]: lines[tok.start[0] - 1 + i] += ' ' + l
    return '\n'.join(lines)

def tex_text(path):
    t = open(path, encoding='utf8').read()
    blank = lambda m: re.sub(r'[^\n]', ' ', m.group(0))
    i = t.find(r'\begin{document}'); t = re.sub(r'[^\n]', ' ', t[:i]) + t[i:]
    t = re.sub(r'(?<!\\)%.*', '', t)
    for e in ('axis', 'equation', r'align\*?', 'gather', 'aligned'):
        t = re.sub(r'\\begin\{%s\}.*?\\end\{%s\}' % (e, e), blank, t, flags=re.S)
    t = re.sub(r'(?s)\\begin\{(tikzpicture|circuitikz)\}.*?\\end\{\1\}', lambda m: '\n'.join(' '.join(re.findall(r'(?<=\{)[A-Za-z][^{}\\$]{6,}(?=[}$\\])', l)) for l in m.group(0).split('\n')), t)
    t = re.sub(r'(?s)\\begin\{tabular\}.*?\\end\{tabular\}', lambda m: re.sub(r'&|\\\\', '|', m.group(0)), t)
    t = re.sub(r'\\\[.*?\\\]', blank, t, flags=re.S)
    t = re.sub(r'\$[^$]*\$', lambda m: 'M' + '\n' * m.group(0).count('\n'), t)
    t = re.sub(r'\\SI\{([^}]*)\}\{[^}]*\}', r'\1 u', t); t = re.sub(r'\\si\{[^}]*\}', 'u', t)
    t = re.sub(r'\\(?:label|ref|eqref|usepackage|input|begin|end|needspace)\{[^}]*\}(?:\[[^\]]*\])?', ' ', t)
    t = re.sub(r'\\item', ' ', t)
    t = re.sub(r'\\[a-zA-Z]+\*?', ' ', t)
    return re.sub(r'[{}~]', ' ', t)

def sentences(t):
    whole = t; t = re.sub(r'\n(?=[ \t]*\n)|(?<=\n)[-#](?= )', '|', t)   # a blank line, a heading and a list item end a sentence
    for m in re.finditer(r'[^.?!|]+(?:[.?!](?!\s)[^.?!|]*)*[.?!|]?', t, re.S):
        s = re.sub(r'\s+', ' ', m.group(0)).strip()
        if s: yield whole.count('\n', 0, m.start() + len(m.group(0)) - len(m.group(0).lstrip())) + 1, s

def check(name, path, text, flags):
    found = []; src = open(path, encoding='utf8').read().split('\n')
    def add(pos, what, a, b):
        line = text.count('\n', 0, pos) + 1
        if 'writing: ok' in src[line - 1] or any(n in text[max(0, a - 30):b + 30] and text[a:b] in n for n in NAMES): return
        found.append((line, what, re.sub(r'\s+', ' ', text[max(0, a - 55):b + 55]).strip()))
    for rx, use in WORDS:
        for m in re.finditer(rx, text, re.I): add(m.start(), f'"{m.group(0)}": {use}', m.start(), m.end())
    for m in re.finditer(r'\b(?:%s)(?!\w)' % LEXICON, text, re.I): add(m.start(), f'"{m.group(0)}"', m.start(), m.end())
    for rx, why in SHAPES:
        for m in re.finditer(rx, text, re.I): add(m.start(), why, m.start(), m.end())
    if not path.endswith('.ts'):
        seen = set()
        for m in re.finditer(r'\b[A-Z][A-Z]{1,6}\b', text):
            a = m.group(0)
            if a in KNOWN or a in seen or re.match(r'[A-Z]{2} [A-Z][a-z]', text[m.start():]): continue   # CR Paul: initials of an author
            seen.add(a)
            if not re.search(r'\(\s*%s\s*\)|%s \(|%s,? (?:is|are|means|stands)' % (a, a, a), text): add(m.start(), f'"{a}" is not written out in this file', m.start(), m.end())
    if '--long' in flags:
        for line, s in sentences(text):
            if len(s.split()) > 28 and 'writing: ok' not in src[line - 1]: found.append((line, f'{len(s.split())} words', s))
    if '--threes' in flags:
        for m in re.finditer(r"\b[a-z][\w'’-]+(?: [\w'’-]+){0,3}, (?!which |where |so |and |but )[a-z][\w'’-]+(?: [\w'’-]+){0,3},? (?:and|or) [a-z][\w'’-]+(?: [\w'’-]+){0,2}", text): add(m.start(), 'list of three', m.start(), m.end())
    for line, what, ctx in sorted(found): print(f'{os.path.relpath(path, ROOT)}:{line}: {what} | {ctx}')
    return len(found)

if __name__ == '__main__':
    flags = [a for a in sys.argv[1:] if a.startswith('--')]; only = [a for a in sys.argv[1:] if not a.startswith('--')]
    total = 0
    decks = only or [f'{k}{n}' for k, r in (('lecture', 10), ('tutorial', 6), ('revision', 2)) for n in range(1, r + 1)]
    for d in decks:
        for path, read in ((f'{SLIDES}/{d}.md', lambda p: slide_text(p, '--notes' in flags)), (f'{SLIDES}/utils/live/{d}.ts', ts_text), (f'{ROOT}/handouts/{d}.tex', tex_text), *((p, py_text) for p in glob.glob(f'{ROOT}/notebooks/l{d[7:]}_*.py') if d.startswith('lecture'))):
            if os.path.exists(path): total += check(d, path, read(path), flags)
    print(f'{total} places to read')

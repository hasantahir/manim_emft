"""Make every TikZ SVG follow the slide theme: one file, light by default, dark when the page is.

Each colour in the figure is read as a tint of a course colour (xcolor mixes with white or paper)
and a prefers-color-scheme rule with the matching dark tint is appended. Also moves the light
figure to the brand palette. Idempotent. Usage: python3 scripts/figures-dark.py public/figures/*/*.svg
"""
import re, sys
import numpy as np
h=lambda s: np.array([int(s[i:i+2],16) for i in (1,3,5)],float)
#            old        brand light   brand dark
P={'ink':('#093867','#011451','#FFFFFF'),'soft':('#32506E','#34436F','#D3DAEA'),'e':('#C62828','#C62828','#FF9493'),
   'h':('#1565C0','#005398','#7FBBFF'),'teal':('#19595B','#4C2683','#A5A1CE'),'tealL':('#4FA3A5','#4DBBC6','#4DBBC6'),
   'gold':('#B07D10','#8A5A00','#F2D25C'),'goldL':('#E0A82E','#F2D25C','#F2D25C'),'sky':('#8FB8DE','#8FB8DE','#5C86C9'),
   'black':('#000000','#011451','#FFFFFF')}
WHITE=np.array([255,255,255.]); PAPER=h('#FFFCEE'); BG=h('#011451')
def parse(c):
    if c[0]=='#': return h(c)
    v=re.findall(r'[\d.]+',c); return np.array([float(x)*(2.55 if '%' in c else 1) for x in v[:3]])
def fit(rgb):
    best=(1e9,None)
    for name,(o,l,d) in P.items():
        for base in (WHITE,PAPER):
            a=h(o)-base; t=float(np.clip(np.dot(rgb-base,a)/np.dot(a,a),0,1)); r=np.linalg.norm(base+t*a-rgb)
            if r+0.5*(name=='black')<best[0]: best=(r+0.5*(name=='black'),(l,d,t))
    l,d,t=best[1]
    hx=lambda v:'#%02X%02X%02X'%tuple(int(round(x)) for x in np.clip(v,0,255))
    return hx(WHITE+t*(h(l)-WHITE)), hx(BG+max(t,0)*(h(d)-BG))
n=0
SCALE={'skin-wires'}  # the gradients of these figures are the colour scale of a rendered picture: keep them as they are
# These figures are pictures of circuit boards. Only the text and lines beside the board change (eng3023/pcb/figures.py).
BOARDS='tutorial5/board-'; BESIDE={'#093868':('#011451','#FFFFFF'),'#8A5A01':('#8A5A00','#F2D25C')}
def beside(c):
    return next((v for k,v in BESIDE.items() if np.abs(parse(c)-h(k)).max()<0.6),None)
for f in sys.argv[1:]:
    s=open(f,encoding='utf8').read(); board=BOARDS in f
    kinds=('fill|stroke' if f.rsplit('/',1)[-1][:-4] in SCALE else 'fill|stroke|stop-color')
    s=re.sub(r'<style id="theme">.*?</style>','',s,flags=re.S)
    L,D=[],[]
    for a,q,c in sorted(set(re.findall(r'\b('+kinds+r')=(["\'])(#[0-9a-fA-F]{6}|rgb\([^)]*\))\2',s))):
        if board and not beside(c): continue
        l,d=beside(c) if board else fit(parse(c)); L.append(f'[{a}="{c}"]{{{a}:{l}}}'); D.append(f'[{a}="{c}"]{{{a}:{d}}}')
    for a,c in sorted(set(re.findall(r'\b('+kinds+r')\s*:\s*(#[0-9a-fA-F]{6}|rgb\([^)]*\))',s))):
        if board and not beside(c): continue
        l,d=beside(c) if board else fit(parse(c)); L.append(f'[style*="{a}:{c}"]{{{a}:{l}!important}}'); D.append(f'[style*="{a}:{c}"]{{{a}:{d}!important}}')
    st='<style id="theme">'+''.join(L)+'@media (prefers-color-scheme:dark){svg{color:#fff}'+''.join(D)+'}</style>'
    s=re.sub(r'(<svg\b[^>]*>)',lambda m:m.group(1)+st,s,count=1,flags=re.S)
    open(f,'w',encoding='utf8').write(s); n+=1
print(n,'figures themed')

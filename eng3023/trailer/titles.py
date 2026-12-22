"""All words of the trailer, typeset by XeLaTeX (Inter) as white on black 1920 x 1080 pages, whose brightness
edit.py uses as opacity.   python titles.py outdir   -> outdir/words-NN.png, tags-NN.png, notes-NN.png, card-00.png"""

import os
import subprocess
import sys

import timeline as T

HEAD = r"""\documentclass{article}
\usepackage[paperwidth=1920bp,paperheight=1080bp,margin=0bp]{geometry}
\usepackage{fontspec,xcolor,tikz}
\newfontfamily\D[UprightFont=* SemiBold]{Inter Display}
\newfontfamily\M[UprightFont=* Medium]{Inter}
\newfontfamily\R[UprightFont=* Regular]{Inter}
\pagestyle{empty}\pagecolor{black}\color{white}\parindent0pt
\begin{document}
"""


def esc(s):
    return s.replace("%", r"\%")


def size(p):
    return r"\fontsize{%dbp}{%dbp}\selectfont " % (p, round(1.2 * p))


def put(anchor, x, y, body):
    return r"\begin{tikzpicture}[remember picture,overlay]\node[anchor=%s,inner sep=0,align=center] at ([xshift=%dbp,yshift=%dbp]current page.south west) {%s};\end{tikzpicture}" % (anchor, x, y, body)


def main(out):
    os.makedirs(out, exist_ok=True)
    pages = []
    for i, (_, _, s, pos) in enumerate(T.WORDS):
        pages.append((f"words-{i:02d}", put("base", 960, 150, r"\D" + size(68) + esc(s)) if pos == "low" else
                      put("center", 960, 540, r"\D" + size(200 if len(s) < 6 else 104) + esc(s))))
    for i, (_, _, a, b) in enumerate(T.TAGS):
        pages.append((f"tags-{i:02d}", put("base west", 90, 982, r"\M" + size(32) + a + r"\quad{\color{white!74!black}\R " + b + "}")))
    for i, (_, _, s) in enumerate(T.NOTES):
        pages.append((f"notes-{i:02d}", put("base", 960, 92, r"\R\color{white!76!black}" + size(28) + esc(s))))
    pages.append(("card-00", put("center", 960, 590, r"\D" + size(108) + "Electromagnetic Compatibility")
                  + put("center", 960, 470, r"\M" + size(44) + "ENG3023")
                  + put("center", 960, 400, r"\R\color{white!66!black}" + size(32) + "James Watt School of Engineering, University of Glasgow")))
    tex = HEAD + "\n\\newpage\n".join(r"\mbox{}" + p for _, p in pages) + "\n\\end{document}\n"
    with open(os.path.join(out, "titles.tex"), "w") as fh:
        fh.write(tex)
    for _ in range(2):  # tikz needs a second run for page positions
        subprocess.run(["xelatex", "-interaction=batchmode", "-halt-on-error", "titles.tex"], cwd=out, check=True, stdout=subprocess.DEVNULL)
    subprocess.run(["pdftoppm", "-r", "72", "-gray", "-png", "titles.pdf", "p"], cwd=out, check=True)
    made = sorted(f for f in os.listdir(out) if f.startswith("p-"))
    assert len(made) == len(pages), (len(made), len(pages))
    for f, (name, _) in zip(made, pages):
        os.replace(os.path.join(out, f), os.path.join(out, name + ".png"))


if __name__ == "__main__":
    main(sys.argv[1])

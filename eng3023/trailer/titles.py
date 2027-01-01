"""All words of the trailer, typeset by XeLaTeX (Inter) as white on black 1920 x 1080 pages, whose brightness
edit.py uses as opacity.   python titles.py outdir   -> outdir/scene-NN.png (lecture number and words), card-00.png"""

import os
import subprocess
import sys

import timeline as T

LEFT, BASE = 96, 112  # start of the line of words, from the lower left corner
DIGIT, WORDS = 330, 96  # sizes of the lecture number and of the words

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
    for i, (_, _, _, digit, words) in enumerate(T.SCENES):
        body = r"\D" + size(DIGIT) + str(digit) + r"\hspace{44bp}" if digit else ""
        lines = r"\begin{tabular}[b]{@{}l@{}}" + esc(words).replace("|", r"\\") + r"\end{tabular}"
        pages.append((f"scene-{i:02d}", put("base west", LEFT, BASE, body + r"\D" + size(WORDS) + lines)))
    pages.append(("card-00", put("center", 960, 590, r"\D" + size(108) + "Electromagnetic Compatibility")
                  + put("center", 960, 470, r"\M" + size(48) + "ENG3023")
                  + put("center", 960, 395, r"\R\color{white!72!black}" + size(36) + "James Watt School of Engineering, University of Glasgow")
                  + put("base", 960, 60, r"\R\color{white!55!black}" + size(24) + T.CREDIT)))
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

# EMFT Teaching Materials

This repository contains source files used to build lecture assets for the EMFT course.

## Contents

There are two main kinds of source files:

1. manim python files
2. TikZ LaTeX files (for diagram generation)

## 1) Manim Python Files

Manim scenes are defined in Python files and rendered with Manim Community Edition.

### Example command

```bash
uv run manim -pqh --format=mp4 magnetic_materials_white.py MagneticMaterialsClear --disable_caching
```

### Command breakdown

- `uv run`: Runs the command in the project-managed Python environment.
- `manim`: Invokes Manim Community Edition.
- `-p`: Automatically opens the rendered output when done.
- `-q h`: Uses high quality render settings.
- `--format=mp4`: Exports the animation as an MP4 video.
- `magnetic_materials_white.py`: The Python source file containing one or more Manim scenes.
- `MagneticMaterialsClear`: The scene class name to render from that file.
- `--disable_caching`: Forces a fresh render instead of reusing cached intermediate results.

### General pattern

```bash
uv run manim [flags] <filename.py> <SceneName> [more flags]
```

## 2) TikZ LaTeX Files

TikZ sources are used to generate static diagrams used in slides.

### Compile a TikZ file

```bash
pdflatex your_diagram.tex
```

This produces a PDF (for example, `your_diagram.pdf`).

### Convert PDF output to SVG for Marp

Marp works best with SVG assets, so convert the generated PDF to SVG:

```bash
pdf2svg your_diagram.pdf your_diagram.svg
```

## Tooling Requirements

- `uv` and Python (for Manim workflows)
- Manim Community Edition
- A LaTeX distribution that provides `pdflatex`
- `pdf2svg` for PDF to SVG conversion

## Notes

- For Manim, always verify the scene name matches the class in the Python file.
- Use `--disable_caching` when you need reproducible clean renders during iteration.
- Keep generated SVGs in the assets path used by the slide markdown files.

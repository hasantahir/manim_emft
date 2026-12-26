#!/usr/bin/env python3
"""Extract WebVTT caption tracks and a searchable HTML transcript from the
ENG3023 Manim animation scripts.

Usage:
    python3 slides/scripts/extract-captions.py

Reads every scene's `self.say(...)` calls (and Lecture 1's `S.caption(...)`
calls) in `eng3023/`, converts LaTeX math into clean Unicode text, and writes:
  - slides/public/videos/<part>/captions/<VideoStem>.vtt  (one WebVTT file per video)
  - slides/public/handouts/video-transcripts.html         (every video with its transcript)
"""

from __future__ import annotations

import ast
import html
import importlib
import re
import sys
from pathlib import Path

SLIDES_DIR = Path(__file__).resolve().parent.parent
REPO_DIR = SLIDES_DIR.parent
ENG_DIR = REPO_DIR / "eng3023"

MANIFEST = [
    ("lecture1", "L1-1-CommonImpedanceCoupling", "l1_coupling.py", "CommonImpedanceCoupling", "Common-impedance coupling"),
    ("lecture1", "L1-2-ElectricFieldCoupling", "l1_coupling.py", "ElectricFieldCoupling", "Electric-field (capacitive) coupling"),
    ("lecture1", "L1-3-MagneticFieldCoupling", "l1_coupling.py", "MagneticFieldCoupling", "Magnetic-field (inductive) coupling"),
    ("lecture1", "L1-4-RadiatedCoupling", "l1_coupling.py", "RadiatedCoupling", "Radiated coupling"),
    ("lecture1", "L1-5-TrapezoidSpectrum", "l1_spectrum.py", "TrapezoidSpectrum", "Spectrum of a trapezoidal clock"),
    ("lecture1", "L1-6-RiseTimeEffect", "l1_spectrum.py", "RiseTimeEffect", "Effect of rise time on the spectrum"),
    ("part2", "P2-07-FluxIntegral-Blender", "l2_gauss.py", "FluxIntegral", "Flux as a surface integral"),
    ("part2", "P2-08-GaussLaw", "l2_gauss.py", "GaussLaw", "Gauss's law: enclosed charge"),
    ("part2", "P2-09-LineChargeGauss-Blender", "l2_gauss.py", "LineChargeGauss", "Line charge with a Gaussian cylinder"),
    ("part2", "P2-10-GaussMagnetic", "l2_gauss.py", "GaussMagnetic", "Gauss's law for B"),
    ("part2", "P2-11-AmpereCirculation", "l2_laws.py", "AmpereCirculation", "Ampère's law: circulation"),
    ("part2", "P2-12-FaradayLaw-Blender", "l2_laws.py", "FaradayLaw", "Faraday's law and loop area"),
    ("part2", "P2-13-DisplacementCurrent-Blender", "l2_laws.py", "DisplacementCurrent", "Displacement current"),
    ("part2", "P2-14-Divergence", "l2_operators.py", "Divergence", "Divergence as flux per volume"),
    ("part2", "P2-15-Curl", "l2_operators.py", "Curl", "Curl as local rotation"),
    ("part2", "P2-16-IntegralTheorems", "l2_operators.py", "IntegralTheorems", "Stokes and divergence theorems"),
    ("part2", "P2-17-Phasors", "l2_frequency.py", "Phasors", "Phasors: d/dt becomes jω"),
    ("part2", "P2-18-ConductionDisplacement", "l2_frequency.py", "ConductionDisplacement", "Conduction vs displacement current"),
    ("part2", "P2-19-MaxwellCouplingMap", "l2_frequency.py", "MaxwellCouplingMap", "Maxwell terms behind each coupling path"),
    ("part3", "P3-20-LeapfrogWave-Blender", "l3_waves.py", "LeapfrogWave", "E and H regenerate each other"),
    ("part3", "P3-21-WaveEquationBeads", "l3_waves.py", "WaveEquationBeads", "The wave equation bead by bead"),
    ("part3", "P3-22-TravellingWave", "l3_waves.py", "TravellingWave", "Phase velocity and wavelength"),
    ("part3", "P3-23-IntrinsicImpedance-Blender", "l3_waves.py", "IntrinsicImpedance", "Intrinsic impedance η = E/H"),
    ("part3", "P3-24-PoyntingVector-Blender", "l3_waves.py", "PoyntingVector", "Poynting vector E × H"),
    ("part3", "P3-25-PropagationSpiral-Blender", "l3_lossy.py", "PropagationSpiral", "Propagation factor e^(-γz) as a helix"),
    ("part3", "P3-26-LossTangent", "l3_lossy.py", "LossTangent", "Loss tangent and frequency"),
    ("part3", "P3-27-SkinDepth", "l3_lossy.py", "SkinDepth", "Skin depth in copper"),
    ("part3", "P3-28-ReflectionBoundary", "l3_shielding.py", "ReflectionBoundary", "Reflection at a boundary"),
    ("part3", "P3-28-ReflectionWall-Blender", "l3_overlays.py", "ReflectionWallOverlay", "Reflection at a metal wall"),
    ("part3", "P3-29-ReflectionLoss", "l3_shielding.py", "ReflectionLoss", "Reflection loss of a copper sheet"),
    ("part3", "P3-30-AbsorptionLoss", "l3_shielding.py", "AbsorptionLoss", "Absorption loss in decibels"),
    ("part3", "P3-31-ShieldingEffectiveness", "l3_shielding.py", "ShieldingEffectiveness", "Shielding effectiveness SE = R + A + B"),
    ("part3", "P3-32-SlotLeakage-Blender", "l3_shielding.py", "SlotLeakage", "Slot leakage"),
    ("part4", "P4-33-PillboxBoundary", "l4_boundary.py", "PillboxBoundary", "Pillbox and loop at an interface"),
    ("part4", "P4-34-FieldLineRefraction", "l4_boundary.py", "FieldLineRefraction", "Refraction of field lines"),
    ("part4", "P4-35-ConductorBoundary", "l4_boundary.py", "ConductorBoundary", "Fields at a perfect conductor"),
    ("part4", "P4-36-LaplaceRelaxation", "l4_boundary.py", "LaplaceRelaxation", "Laplace's equation by relaxation"),
    ("part4", "P4-37-Uniqueness", "l4_boundary.py", "Uniqueness", "Uniqueness: two methods, one answer"),
    ("part4", "P4-38-MethodOfImages", "l4_boundary.py", "MethodOfImages", "Method of images"),
    ("part4", "P4-39-SeparationOfVariables", "l4_boundary.py", "SeparationOfVariables", "Separation of variables"),
    ("part4", "P4-40-PoissonCurvature", "l4_boundary.py", "PoissonCurvature", "Poisson's equation as curvature"),
    ("part5", "P5-41-ReflectionOnLine", "l5_smith.py", "ReflectionOnLine", "Reflection coefficient on a line"),
    ("part5", "P5-42-MobiusMap", "l5_smith.py", "MobiusMap", "The Möbius map from z to Γ"),
    ("part5", "P5-43-ReadingTheChart", "l5_smith.py", "ReadingTheChart", "Reading |Γ|, VSWR and return loss"),
    ("part5", "P5-44-LineRotation", "l5_smith.py", "LineRotation", "Moving along a line rotates Γ"),
    ("part5", "P5-45-AdmittanceChart", "l5_smith.py", "AdmittanceChart", "The admittance chart"),
    ("part5", "P5-46-ElementMoves", "l5_smith.py", "ElementMoves", "Series and shunt moves on the chart"),
    ("part5", "P5-47-LNetworkMatch", "l5_smith.py", "LNetworkMatch", "L-network match (two solutions)"),
    ("part5", "P5-48-SingleStubMatch", "l5_smith.py", "SingleStubMatch", "Single-stub match"),
    ("part5", "P5-49-MatchBandwidth", "l5_smith.py", "MatchBandwidth", "Bandwidth of a match"),
    ("part5", "P5-50-TutorialMatch", "l5_smith.py", "TutorialMatch", "Tutorial example worked on the chart"),
    ("part6", "P6-51-KinkRadiation", "l6_antennas.py", "KinkRadiation", "Radiation from an accelerated charge"),
    ("part6", "P6-52-RetardedPotential", "l6_antennas.py", "RetardedPotential", "Retarded potential"),
    ("part6", "P6-53-NearFarField", "l6_antennas.py", "NearFarField", "Near field and far field of a short dipole"),
    ("part6", "P6-54-DipoleFieldLines", "l6_antennas.py", "DipoleFieldLines", "Field lines detaching from a dipole"),
    ("part6", "P6-55-RadiationPattern-Blender", "l6_antennas.py", "RadiationPattern", "Radiation pattern in 3D and in dB"),
    ("part6", "P6-56-RadiatedPower-Blender", "l6_antennas.py", "RadiatedPower", "Radiated power and radiation resistance"),
    ("part6", "P6-57-HalfWaveDipole-Blender", "l6_antennas.py", "HalfWaveDipole", "The half-wave dipole"),
    ("part6", "P6-58-Directivity", "l6_antennas.py", "Directivity", "Directivity"),
    ("part6", "P6-59-TwoElementArray-Blender", "l6_antennas.py", "TwoElementArray", "Two-element array"),
    ("part6", "P6-60-CommonModeRadiation-Blender", "l6_antennas.py", "CommonModeRadiation", "Differential- and common-mode cable radiation"),
    ("part6", "P6-61-FriisLink", "l6_antennas.py", "FriisLink", "Friis link budget"),
    ("tutorial3", "T3-1-BoxMode", "t3_package.py", "BoxMode", "The package box as a resonant cavity"),
    ("tutorial3", "T3-2-DifferentialPickup", "t3_package.py", "DifferentialPickup", "Two pads pick up the field difference"),
    ("tutorial3", "T3-3-CouplingMap", "t3_package.py", "CouplingMap", "Coupling map across the qubit array"),
    ("tutorial3", "T3-4-AvoidedCrossing", "t3_package.py", "AvoidedCrossing", "Avoided crossing: the gap is 2g"),
    ("tutorial4", "T4-1-DataSpectrum-Blender", "t4_overlays.py", "DataSpectrumOverlay", "Spectrum of USB 3.0 data across the 2.4 GHz band"),
    ("tutorial4", "T4-2-NoiseFloor-Blender", "t4_overlays.py", "NoiseFloorOverlay", "In-band noise cannot be filtered out"),
    ("tutorial4", "T4-3-ConnectorLeak-Blender", "t4_overlays.py", "ConnectorLeakOverlay", "A poor connector bond drives the cable shield"),
    ("tutorial4", "T4-4-RangeLoss-Blender", "t4_overlays.py", "RangeLossOverlay", "A higher noise floor shortens the range"),
    ("tutorial6", "T6-1-SatelliteCable-Blender", "t6_overlays.py", "SatelliteCableOverlay", "A cable on a satellite radiates at 150 MHz"),
    ("tutorial6", "T6-2-ConstellationSum-Blender", "t6_overlays.py", "ConstellationSumOverlay", "The noise of 4,408 satellites adds up at a telescope"),
    ("tutorial6", "T6-3-BeamCrossing-Blender", "t6_overlays.py", "BeamCrossingOverlay", "Satellites cross the main beam of a radio telescope"),
    ("tutorial6", "T6-4-DataLoss-Blender", "t6_overlays.py", "DataLossOverlay", "What satellites leave in a telescope's data"),
]

# Videos whose captions start at the times in a shared Blender timeline module: stem -> (module, class),
# or (module, None) when the module holds the times of one video
TIMELINES = {
    "P3-28-ReflectionWall-Blender": ("tl_reflection", None),
    "T4-1-DataSpectrum-Blender": ("tl_t4", "Spectrum"),
    "T4-2-NoiseFloor-Blender": ("tl_t4", "Noise"),
    "T4-3-ConnectorLeak-Blender": ("tl_t4", "Leak"),
    "T4-4-RangeLoss-Blender": ("tl_t4", "Range"),
    "T6-1-SatelliteCable-Blender": ("tl_t6", "Cable"),
    "T6-2-ConstellationSum-Blender": ("tl_t6", "Sky"),
    "T6-3-BeamCrossing-Blender": ("tl_t6", "Beam"),
    "T6-4-DataLoss-Blender": ("tl_t6", "Data"),
}

# Numbers that a scene calculates and writes into its captions, in order, as they are shown in the video.
VALUES = {
    "P2-09-LineChargeGauss-Blender": ["180"],
    "P3-27-SkinDepth": ["0.11", "15"],
    "P3-31-ShieldingEffectiveness": ["6"],
}

TEX_MAP = [
    (r"\\tfrac12", "½ "),
    (r"\\nabla\s*\\cdot", "∇·"),
    (r"\\nabla\s*\\times", "∇×"),
    (r"\\nabla\^2", "∇²"),
    (r"\\nabla", "∇"),
    (r"\\partial", "∂"),
    (r"\\oint", "∮"),
    (r"\\int", "∫"),
    (r"\\times", "×"),
    (r"\\cdot", "·"),
    (r"\\approx", "≈"),
    (r"\\propto", "∝"),
    (r"\\le(?![A-Za-z])", "≤"),
    (r"\\ge(?![A-Za-z])", "≥"),
    (r"\\ll(?![A-Za-z])", "≪"),
    (r"\\gg(?![A-Za-z])", "≫"),
    (r"\\ne(?![A-Za-z])", "≠"),
    (r"\\pm(?![A-Za-z])", "±"),
    (r"\\to(?![A-Za-z])", "→"),
    (r"\\Rightarrow", "⇒"),
    (r"\\perp", "⊥"),
    (r"\\infty", "∞"),
    (r"\\angle", "∠"),
    (r"\\alpha(?![A-Za-z])", "α"),
    (r"\\beta(?![A-Za-z])", "β"),
    (r"\\gamma(?![A-Za-z])", "γ"),
    (r"\\Gamma(?![A-Za-z])", "Γ"),
    (r"\\delta(?![A-Za-z])", "δ"),
    (r"\\Delta(?![A-Za-z])", "Δ"),
    (r"\\varepsilon(?![A-Za-z])", "ε"),
    (r"\\epsilon(?![A-Za-z])", "ε"),
    (r"\\eta(?![A-Za-z])", "η"),
    (r"\\theta(?![A-Za-z])", "θ"),
    (r"\\lambda(?![A-Za-z])", "λ"),
    (r"\\mu(?![A-Za-z])", "μ"),
    (r"\\pi(?![A-Za-z])", "π"),
    (r"\\rho(?![A-Za-z])", "ρ"),
    (r"\\sigma(?![A-Za-z])", "σ"),
    (r"\\tau(?![A-Za-z])", "τ"),
    (r"\\phi(?![A-Za-z])", "φ"),
    (r"\\Phi(?![A-Za-z])", "Φ"),
    (r"\\psi(?![A-Za-z])", "ψ"),
    (r"\\omega(?![A-Za-z])", "ω"),
    (r"\\`e", "è"),
    (r"\\'e", "é"),
    (r"\\\{", "{"),
    (r"\\\}", "}"),
    (r"--", "–"),
    (r"\\Omega(?![A-Za-z])", "Ω"),
    (r"\\ell(?![A-Za-z])", "l"),
    (r"\\circ(?![A-Za-z])", "°"),
    (r"\\(sin|cos|tan|cot|log|ln|exp|Re|Im)(?![A-Za-z])", r" \1"),
    (r"\\%", "%"),
    (r"\\left|\\right", ""),
    (r"\\lvert|\\rvert", "|"),
    (r"\\quad|\\qquad", " "),
    (r"\\,\s*", " "),
    (r"\\;\s*", " "),
    (r"\\\s+", " "),
]


def clean_tex(raw: str) -> str:
    s = raw
    for _ in range(3):
        s = re.sub(r"\\(?:mbox|text|textbf|mathrm|hat|vec|tilde|bar|operatorname)\{([^{}]*)\}", r"\1", s)
        s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)", s)
        s = re.sub(r"\\sqrt\{([^{}]*)\}", r"√(\1)", s)
    s = re.sub(r"\\log_\{10\}", "log₁₀ ", s)
    s = s.replace(r"\{", "(").replace(r"\}", ")")
    for pat, rep in TEX_MAP:
        s = re.sub(pat, rep, s)
    s = s.replace("$", "")
    s = s.replace("{", "").replace("}", "")
    s = s.replace("^°", "°")
    s = re.sub(r"\^([23])(?!\d)", lambda m: "²³"[int(m[1]) - 2], s)
    s = re.sub(r"\\([a-zA-Z]+)", r"\1", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def extract_str(node: ast.AST) -> str | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.JoinedStr):
        parts = []
        for v in node.values:
            if isinstance(v, ast.Constant) and isinstance(v.value, str):
                parts.append(v.value)
            else:
                parts.append("…")
        return "".join(parts)
    return None


def extract_scene_captions(py_path: Path, scene_name: str) -> list[tuple[float, str]]:
    """Return list of (approx_duration_sec, caption_text) for `scene_name`."""
    tree = ast.parse(py_path.read_text(encoding="utf-8"))
    target_cls = None
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name == scene_name:
            target_cls = node
            break
    if target_cls is None:
        return []

    cues: list[tuple[float, str]] = []
    for node in ast.walk(target_cls):
        if not isinstance(node, ast.Call):
            continue
        fn = node.func
        is_say = isinstance(fn, ast.Attribute) and fn.attr == "say"
        is_cap = isinstance(fn, ast.Attribute) and fn.attr == "caption"
        if not (is_say or is_cap) or not node.args:
            continue
        raw = extract_str(node.args[0])
        if not raw:
            continue
        txt = clean_tex(raw)
        if not txt:
            continue
        hold = 4.5
        for kw in node.keywords:
            if kw.arg == "hold" and isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, (int, float)):
                hold = max(float(kw.value.value) + 1.5, 3.0)
        cues.append((hold, txt))
    return cues


def fmt_ts(sec: float) -> str:
    ms = int(round((sec % 1) * 1000))
    total = int(sec)
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"


def write_vtt(out_path: Path, cues: list[tuple[float, str]]) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["WEBVTT", ""]
    t = 0.5
    for dur, text in cues:
        lines.append(f"{fmt_ts(t)} --> {fmt_ts(t + dur)}")
        lines.append(text)
        lines.append("")
        t += dur + 0.4
    out_path.write_text("\n".join(lines), encoding="utf-8")


def write_vtt_timed(out_path: Path, texts: list[str], stem: str) -> None:
    """Exact cue times: each caption runs until the next one starts."""
    sys.path.insert(0, str(ENG_DIR / "blender"))
    module, cls = TIMELINES[stem]
    tl = importlib.import_module(module)
    if cls:
        tl = getattr(tl, cls)
    starts = [t + 0.5 for t in tl.CAPS]
    assert len(starts) == len(texts), f"{stem}: {len(texts)} captions but {len(starts)} start times"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["WEBVTT", ""]
    for a, b, text in zip(starts, [t - 0.1 for t in starts[1:]] + [tl.FADE[0]], texts):
        lines += [f"{fmt_ts(a)} --> {fmt_ts(b)}", text, ""]
    out_path.write_text("\n".join(lines), encoding="utf-8")


PART_TITLES = {
    "lecture1": "Part 1 · Introduction to EMC",
    "part2": "Part 2 · Maxwell's Equations",
    "part3": "Part 3 · Plane Waves, Loss and Shielding",
    "part4": "Part 4 · Boundary Value Problems",
    "part5": "Part 5 · Smith Chart and Matching",
    "part6": "Part 6 · Antennas and Radiation",
    "tutorial3": "Tutorial 3 · EMC Inside a Quantum Processor",
    "tutorial4": "Tutorial 4 · USB 3.0 Meets Wi-Fi",
    "tutorial6": "Tutorial 6 · Satellites and Radio Astronomy",
}


def collect(write: bool = True) -> dict[str, list[tuple[str, str, list[str]]]]:
    """Return folder -> [(stem, title, transcript)] for every video; with `write`, also write its WebVTT file."""
    sections: dict[str, list[tuple[str, str, list[str]]]] = {}
    for folder, stem, py_file, scene, title in MANIFEST:
        cues = extract_scene_captions(ENG_DIR / py_file, scene)
        if not cues:
            cues = [(5.0, title)]
        for value in VALUES.get(stem, []):
            i = next(k for k, (_, text) in enumerate(cues) if "…" in text)
            cues[i] = (cues[i][0], cues[i][1].replace("…", value, 1))
        assert not any("…" in text for _, text in cues), f"{stem}: add the calculated numbers to VALUES"
        sections.setdefault(folder, []).append((stem, title, [c for _, c in cues]))
        if not write:
            continue
        vtt_path = SLIDES_DIR / "public" / "videos" / folder / "captions" / f"{stem}.vtt"
        if stem in TIMELINES:
            write_vtt_timed(vtt_path, [c for _, c in cues], stem)
        else:
            write_vtt(vtt_path, cues)
    return sections


def page(sections: dict[str, list[tuple[str, str, list[str]]]], title: str, intro: str, videos: str) -> str:
    """The HTML page with a player and a transcript for each video; `videos` is the path to the folder of the MP4s.
    A page with one section has no menu and no section heading."""
    menu = len(sections) > 1
    body_parts = []
    for folder, items in sections.items():
        cards = []
        for stem, name, texts in items:
            lis = "".join(f"<li>{html.escape(t)}</li>" for t in texts)
            name, base = html.escape(name), f"{videos}/{folder}"
            cards.append(
                f'<article class="card"><h3>{name} <code>{html.escape(stem)}</code></h3><div class="pair">'
                f'<video controls playsinline preload="none" src="{base}/{stem}.mp4" '
                f'data-poster="{base}/posters/{stem}.jpg" aria-label="Video: {name}">'
                f'<track kind="captions" src="{base}/captions/{stem}.vtt" srclang="en" label="Captions"></video>'
                f"<ol>{lis}</ol></div></article>"
            )
        body_parts.append(
            f'<section id="{folder}">'
            + (f"<h2>{html.escape(PART_TITLES.get(folder, folder))}</h2>" if menu else "")
            + f'{"".join(cards)}</section>'
        )

    nav = "".join(f'<a href="#{k}">{html.escape(PART_TITLES[k])}</a>' for k in sections) if menu else ""
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>
  :root {{ --ink: #093867; --paper: #fffcee; --teal: #19595b; --gold: #e0a82e; --line: #d9dfe8; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: var(--paper); color: var(--ink); font: 16px/1.55 system-ui, -apple-system, sans-serif; }}
  header {{ background: var(--ink); color: #fffcee; padding: 28px max(5vw, 20px); border-bottom: 6px solid var(--gold); }}
  header h1 {{ margin: 0 0 6px; font-size: clamp(24px, 3.5vw, 36px); }}
  header p {{ margin: 0; color: #d6e2f0; max-width: 72ch; }}
  main {{ max-width: 1020px; margin: 0 auto; padding: 24px max(5vw, 20px) 60px; }}
  nav {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 0 0 24px; }}
  nav a {{ padding: 6px 12px; border: 1px solid var(--line); border-radius: 999px; background: #fff; color: var(--ink); text-decoration: none; font-weight: 600; font-size: 14px; }}
  nav a:hover {{ border-color: var(--teal); color: var(--teal); }}
  h2 {{ margin: 32px 0 12px; padding-bottom: 6px; border-bottom: 2px solid var(--ink); color: var(--ink); }}
  .card {{ background: #fff; border: 1px solid var(--line); border-radius: 10px; padding: 14px 18px; margin-bottom: 12px; }}
  .card h3 {{ margin: 0 0 8px; font-size: 17px; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px; align-items: baseline; }}
  .card code {{ font-size: 12px; color: var(--teal); font-weight: 600; }}
  .pair {{ display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr); gap: 18px; align-items: start; }}
  .pair video {{ display: block; width: 100%; aspect-ratio: 16 / 9; background: #fff; border: 1px solid var(--line); }}
  .pair.text-only {{ grid-template-columns: 1fr; }}
  @media (max-width: 720px) {{ .pair {{ grid-template-columns: 1fr; }} }}
  .card ol {{ margin: 0; padding-left: 1.3rem; }}
  .card li {{ margin: 4px 0; }}
</style>
</head>
<body>
<header>
  <h1>{html.escape(title)}</h1>
  <p>{html.escape(intro)}</p>
</header>
<main>
  {f"<nav>{nav}</nav>" if nav else ""}
  {"".join(body_parts)}
</main>
<script>
  // Stills load as the reader scrolls to them. Only one video plays at a time, and if a video file is
  // missing, its transcript stays.
  const videos = [...document.querySelectorAll('video')]
  const near = new IntersectionObserver((entries) => entries.forEach((e) => {{
    if (e.isIntersecting) {{ e.target.poster = e.target.dataset.poster; near.unobserve(e.target) }}
  }}), {{ rootMargin: '600px' }})
  for (const v of videos) {{
    near.observe(v)
    v.addEventListener('play', () => videos.forEach((o) => {{ if (o !== v) o.pause() }}))
    v.addEventListener('error', () => {{ v.parentElement.classList.add('text-only'); v.remove() }})
  }}
</script>
</body>
</html>
"""


def main() -> None:
    sections = collect()
    written = sum(len(items) for items in sections.values())
    out_html = SLIDES_DIR / "public" / "handouts" / "video-transcripts.html"
    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(
        page(
            sections,
            "ENG3023 Course Videos & Transcripts",
            f"All {written} videos of the course, about 30 seconds each and without sound. Each video has its transcript.",
            "../videos",
        ),
        encoding="utf-8",
    )
    print(f"Wrote {written} WebVTT caption files and {out_html.relative_to(REPO_DIR)}")


if __name__ == "__main__":
    main()

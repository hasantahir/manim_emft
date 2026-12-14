#!/usr/bin/env python3
"""One-off: add a "Go further with AI" slide before the summary of each lecture.

GenAI is treated as a tool students are expected to use. Each slide gives one
task that is bigger than students could code by hand in the time, an example
prompt to start from, and how to verify the result (hand check, a printed
Smith chart, or the live demo). Run once from slides/: python3 scripts/add_genai.py
It refuses to run twice (it looks for the marker).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from add_active_learning import find_heading, slide_start  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MARK = "<!-- genai -->"


def slide(title, task, prompt, verify, note):
    checks = "\n".join(f"- {v}" for v in verify)
    return f"""---
glow: right
---

{MARK}

<div class="eyebrow">Go further with AI</div>

# {title}

<div class="say small" mt-3>{task}</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“{prompt}”

</div>
<div class="verify">

**Then verify it**

{checks}

</div>
</div>

<div class="ai-foot">Copilot is free with your UofG account. Note the tool and the prompt that worked, and add good prompts to the class library.</div>

<!--
2 minutes in class; the task itself is after the lecture. {note}
-->

"""


DECKS = {
    "lecture1": slide(
        "Your Own Spectrum Plotter",
        "Build a tool that shows how rise time shapes the spectrum of any clock.",
        "Write a Python script that plots the spectrum envelope of a trapezoidal clock with frequency f, duty cycle 50% and rise time tr, on log-log axes, with both corner frequencies marked. Let me change tr with a slider.",
        ["Corners at 1/(πτ) and 1/(πtr), slopes −20 and −40 dB/decade",
         "Halve tr: the second corner moves up by 2×",
         "Compare with the tinySA trace from today's demo"],
        "Point out that the script would take an hour by hand and five minutes with AI; the learning is in the checks."),
    "lecture2": slide(
        "Model the Motor Cable",
        "Sweep loop area and distance to see how much EMF a nearby motor cable induces.",
        "Write Python that computes the EMF induced in a rectangular loop of width w and length l, at distance d from a long wire carrying 10 A at 50 Hz, and plots EMF against loop area and against d.",
        ["Hand-calculate one point with Faraday's law",
         "Doubling the area doubles the EMF; check the code agrees",
         "Compare with the loop-area demo"],
        "Students often forget the field falls as 1/d; the hand check catches a uniform-field shortcut."),
    "lecture3": slide(
        "AI as Your Vector-Calculus Tutor",
        "Use AI as a patient tutor, then check its algebra with SymPy.",
        "Act as a Socratic tutor. Don't give me the answer: ask me questions until I can explain why the field (−y, x, 0) has curl but no divergence. Then show SymPy code that checks it.",
        ["Run the SymPy code yourself",
         "Check Stokes' theorem on a unit circle by hand",
         "Explain it to a neighbour without notes"],
        "The Socratic instruction matters: without it, AI simply hands over the answer."),
    "lecture4": slide(
        "Simulate the Leapfrog",
        "Have AI write a 1D FDTD simulation of E and H stepping past each other.",
        "Write a 1D FDTD simulation in Python of a Gaussian pulse travelling in free space and then into a dielectric with εr = 4. Animate E in red and H in blue, and print the measured speed in each region.",
        ["Measured speed in the dielectric is c/2",
         "η changes from 377 Ω to 188 Ω: check E/H",
         "Compare with the leapfrog video"],
        "If the pulse blows up, ask the AI about the Courant condition; that is a good learning moment."),
    "lecture5": slide(
        "A Skin-Depth Explorer",
        "Build a tool that compares skin depth for any metal from 50 Hz to 10 GHz.",
        "Write a Python tool that plots skin depth against frequency, on log-log axes, for copper, aluminium, steel (μr = 200) and stainless steel, and tells me the thickness needed for 5 skin depths at a frequency I choose.",
        ["Copper at 1 MHz: about 66 μm",
         "Slope of −1/2 on log-log axes",
         "Steel is thinner than copper despite lower σ: explain why"],
        "The steel result surprises students; it is μr doing the work."),
    "lecture6": slide(
        "Draft a Shielding Budget",
        "Let AI draft a shielding budget for a laptop case with ventilation slots.",
        "Draft a shielding effectiveness budget at 2.4 GHz for a 1 mm aluminium laptop enclosure with a 30 mm ventilation slot. Show absorption, reflection and the slot leakage separately, with assumptions listed.",
        ["Check R and A by hand with the formulas from today",
         "Is the slot a half wavelength? (6.25 cm at 2.4 GHz)",
         "Which term dominates, and is that plausible?"],
        "Expect the AI to over-rate the metal and under-rate the slot; the slot usually decides it."),
    "lecture7": slide(
        "Solve Laplace Numerically",
        "Have AI code a relaxation solver for the potential in a trough or around a strip.",
        "Write a Python relaxation solver for Laplace's equation in a rectangular trough with the lid at 1 V and the other walls at 0 V. Plot equipotentials and compare with the separation-of-variables series.",
        ["Numerical and series solutions agree to 1%",
         "Field lines meet the walls at right angles",
         "Compare with the conductive-paper measurement"],
        "A good extension: ask the AI to add a grounded plane and compare with the method of images."),
    "lecture8": slide(
        "Match Across a Band",
        "Design an L-network that works over a band, not just at one frequency.",
        "Design an L-network to match a 25 − j15 Ω load to 50 Ω at 2.4 GHz, then write Python to plot |Γ| and VSWR from 2.3 to 2.5 GHz. Suggest how to widen the bandwidth.",
        ["Follow the same path on a printed Smith chart",
         "|Γ| = 0 at 2.4 GHz",
         "Check the sweep on the NanoVNA"],
        "Have students compare the two L-network solutions; one is usually broader."),
    "lecture9": slide(
        "Patterns for Any Dipole",
        "Plot radiation patterns for any dipole length and watch the doughnut change.",
        "Write Python that plots the far-field pattern of a centre-fed dipole of length L (from 0.1λ to 2λ), in polar and 3D, and reports directivity.",
        ["Short dipole: sin θ and D = 1.5",
         "Half-wave dipole: D ≈ 1.64",
         "Compare with the doughnut demo"],
        "Beyond L = 1.25λ the main lobe splits; let students find it themselves."),
    "lecture10": slide(
        "Plan a Pre-Compliance Test",
        "Let AI draft a pre-compliance test plan and link budget for an IoT sensor node.",
        "Draft a radiated-emissions pre-compliance test plan for a battery IoT node with a USB cable, using a near-field probe and a tinySA. Then compute a Friis link budget at 868 MHz for 1 km with 14 dBm transmit power.",
        ["Free-space path loss by hand: about 91 dB",
         "Are the cable and ferrite steps in the plan?",
         "Compare with the RSSI measurement from class"],
        "This is close to what a graduate EMC engineer would be asked to draft in week one."),
}


def process(name, block):
    path = ROOT / f"{name}.md"
    text = path.read_text()
    if MARK in text:
        print(f"{name}: already done, skipped")
        return
    lines = text.split("\n")
    i = slide_start(lines, find_heading(lines, "What to Remember"))
    lines[i:i] = block.rstrip("\n").split("\n") + [""]
    path.write_text("\n".join(lines))
    print(f"{name}: added")


if __name__ == "__main__":
    only = sys.argv[1:]
    for name, block in DECKS.items():
        if not only or name in only:
            process(name, block)

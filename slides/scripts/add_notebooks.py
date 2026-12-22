"""Insert one "Explore · Live notebook" slide per deck, after a named anchor slide.

Each slide embeds a marimo notebook with the <Notebook> component (see
components/Notebook.vue and notebooks/README.md). Idempotent: a deck that already
has the notebook is skipped. Run from slides/: python3 scripts/add_notebooks.py
"""
import re
from pathlib import Path

SLIDES = [
    dict(deck="lecture4", after="# A Magnetic Dielectric", name="l4_fdtd_wave",
         title="A Pulse Meets a Dielectric", nbtitle="1D FDTD leapfrog wave entering a dielectric",
         notes="3 to 5 minutes, after Exercise L4.1. Step the clock with the Step / play control until the pulse "
               "hits the slab. Ask first: will the reflected pulse be upright or inverted, and how tall? Then read "
               "Gamma = -1/3 and tau = 2/3 off the dotted lines. Point out that eta0 H is twice E inside the slab "
               "(eta = 188 ohm). Last: set the Courant number to 1.02 and run to n = 600 to show the instability. "
               "Students extend this notebook in the Go further with AI task."),
    dict(deck="lecture5", after="# Copper at 1 MHz", name="l5_lossy_wave",
         title="Explore a Lossy Medium", nbtitle="Plane wave in a lossy medium",
         notes="3 to 5 minutes. Start on seawater at 100 MHz (quasi-conductor). Drag the frequency down to 1 kHz: "
               "the loss tangent rises past 100 and the angle of eta goes to 45 degrees. Switch to copper and read "
               "66 um at 1 MHz, matching the previous slide. Drag omega t to show H lagging E. Ask: at what "
               "frequency does seawater stop being a conductor?"),
    dict(deck="lecture6", after="# The Seams, Not the Metal", name="l6_shielding_budget",
         title="Build a Shielding Budget", nbtitle="Shielding effectiveness R + A + B with a slot",
         notes="3 to 5 minutes. Aluminium 0.5 mm, plane wave: A overtakes R near 4 MHz. Switch to a magnetic source "
               "at 10 cm: R collapses at low frequency; switch to steel to show mu doing the work through A. Then add "
               "a 50 mm slot and move the readout to 1 GHz and 2.4 GHz: the slot sets the shielding."),
    dict(deck="lecture7", after="# Relax a Grid by Hand", name="l7_laplace_relaxation",
         title="Relax the Grid Yourself", nbtitle="Laplace relaxation against the series solution",
         notes="3 to 5 minutes, right after the hand exercise. Step the sweeps from 0: the potential creeps in from "
               "the lid and the red E arrows appear. Read the centre value approaching 0.25 V0. Switch to SOR: the "
               "same answer in a few per cent of the sweeps. Ask why it must be the same answer (uniqueness)."),
    dict(deck="lecture8", after=r"# $20 + j40\ \Omega$ to $50\ \Omega$ at 1 GHz", name="l8_smith_match",
         title="Design the Match Yourself", nbtitle="Smith chart L-network design",
         notes="3 to 5 minutes. Shunt C then series L. Drag the shunt C until the teal arc lands on the r = 1 circle "
               "(about 4.8 pF), then the series L to the centre (about 8 nH). Read the 10 dB band on the right. "
               "Switch the reveal on to show all four textbook solutions; ask which one passes DC."),
    dict(deck="tutorial1", after="# Now Add the Slot", name="l6_shielding_budget", params="t=1000&slot=100&f=1e9", poster="l6_shielding_budget-t1",
         title="Check It in the Notebook", nbtitle="Shielding budget for the aluminium enclosure",
         notes="Preset to Problems 5 and 6: 1 mm aluminium, 10 cm slot, readout at 1 GHz. Students check their hand "
               "answers: about 213 dB for the solid wall at 1 MHz, about 3.5 dB with the slot at 1 GHz. Then find "
               "the slot length for 20 dB."),
    dict(deck="tutorial2", after=r"# Both Solutions for $60 + j30\ \Omega$", name="l8_smith_match", params="R=60&X=30", poster="l8_smith_match-t2",
         title="Check Both Solutions", nbtitle="Smith chart L-network for 60 + j30 ohm",
         notes="Preset to Problem 3: 60 + j30 ohm. Students set the element types and values from their own answers "
               "and check that the point lands at the centre, then switch on the textbook solutions."),
]


def block(s, part):
    params = f' params="{s["params"]}"' if s.get("params") else ""
    if s.get("poster"):
        params += f' poster="{s["poster"]}"'
    return (
        f"---\npart: {part}\nglow: bottom\n---\n\n"
        f'<div class="eyebrow">Explore · Live notebook</div>\n\n'
        f'# {s["title"]}\n\n'
        f'<Notebook name="{s["name"]}"{params} title="{s["nbtitle"]}" />\n\n'
        f"<!--\n{s['notes']}\nClick into the notebook to use it; PageDown/PageUp still change slides, Escape returns focus "
        f"to the deck. Python starts one slide ahead; the first load needs internet (about 10 s). Offline fallback: "
        f"marimo run notebooks/{s['name']}.py on the lecture PC.\n-->\n\n"
    )


for s in SLIDES:
    path = Path(f"{s['deck']}.md")
    lines = path.read_text().split("\n")
    if any(f'<Notebook name="{s["name"]}"' in ln for ln in lines):
        print(f"{s['deck']}: already has {s['name']}")
        continue
    t = lines.index(s["after"])
    # part of the anchor slide: nearest "part:" above the title
    part = next((re.sub(r"\D", "", lines[i]) for i in range(t, 0, -1) if lines[i].startswith("part:")), "1")
    nxt = next(i for i in range(t + 1, len(lines)) if lines[i] == "---")
    lines[nxt:nxt] = block(s, part).rstrip("\n").split("\n") + [""]
    path.write_text("\n".join(lines))
    print(f"{s['deck']}: added {s['name']} after {s['after']!r} (part {part})")

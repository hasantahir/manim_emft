#!/usr/bin/env python3
"""One-off: add the active-learning slides to the ENG3023 decks.

For each lecture it inserts (where defined):
  * a warm-up slide right after the cover: two recall questions on last lecture
    plus a "You asked" panel to fill from last week's Menti "still unclear" answers;
  * a "Today's Problem" slide that anchors the lecture in a real application;
  * one or two predict-observe-explain demo slides before the linked video;
  * a "Back to the Problem" slide before the summary;
  * a "Skills you used today" line on the summary slide.

Run once from slides/: python3 scripts/add_active_learning.py
It refuses to run twice (it looks for the warm-up marker).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK = "<!-- active-learning -->"


def warmup(q1, a1, q2, a2, asked):
    items = "\n".join(f"- {a}" for a in asked)
    return f"""---
glow: right
clicks: 1
---

{MARK}

<div class="cues"><span class="cue">Warm-up · no notes</span><Countdown :seconds="120" label="recall" /></div>

<div class="eyebrow">Warm-up</div>

# Two Questions from Last Time

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-6">
<div class="flex flex-col gap-5">
<div class="try">

**1.** {q1}

<div v-click="1" class="ans">

{a1}

</div>
</div>
<div class="try">

**2.** {q2}

<div v-click="1" class="ans">

{a2}

</div>
</div>
</div>
<div>

<div class="label">You asked</div>

{items}

</div>
</div>

<!--
Clock: first 3 minutes. Retrieval practice: students answer both on paper with no notes (2 min), then click to reveal.
"You asked": replace these with the top two answers to last lecture's Menti question "What is still unclear?", one line of response each. The ones here are the usual sticking points.
-->

"""


def problem(title, body, note):
    return f"""---
glow: left
---

<div class="eyebrow">Today's Problem</div>

# {title}

<div class="say" mt-8>

{body}

</div>

<p class="say small" mt-8>Keep it in mind: we solve it with today's ideas before the end of the lecture.</p>

<!--
1 minute. {note}
-->

"""


def back(title, body, note):
    return f"""---
glow: right
---

<div class="eyebrow">Back to the Problem</div>

# {title}

<div class="mt-6" text-lg>

{body}

</div>

<!--
2 minutes. {note}
-->

"""


def demo(part, eyebrow, title, setup, options, answer, explain, note, seconds=60):
    opts = ", ".join(f"'{o}'" for o in options)
    for o in options:
        assert "'" not in o and '"' not in o, o
    p = f"part: {part}\n" if part else ""
    return f"""---
{p}glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="{seconds}" label="predict" /></div>

<div class="eyebrow">Demo · {eyebrow} · Predict</div>

# {title}

<div class="say small" mt-4 mr-32>

{setup}

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="[{opts}]" :answer="{answer}" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

{explain}

</div>
</div>

<!--
Live demo, about 8 minutes, run as predict, observe, explain: vote on Menti (1 min); if 30 to 70 percent are right, two minutes with a neighbour and re-vote; run the demo; a pair who changed their mind explains; click to reveal. {note}
To make room, set the video that follows as pre-lecture viewing and spend less time on it in class.
-->

"""


def skills(text):
    return f"""<div class="skills"><b>Skills you used today:</b> {text}</div>

"""


# ---------------------------------------------------------------------------
# Content, per deck. "before" = the "# Heading" line of the slide the new one goes in front of.
# ---------------------------------------------------------------------------
DECKS = {
    "lecture1": dict(
        demos=[
            ("Four Coupling Paths", None, demo(
                None, "Coupling Paths", "Which One Is Loudest?",
                "A cheap AM radio, tuned between stations, meets three everyday devices at 10 cm. Which will it hear loudest?",
                ["Laptop charger", "LED driver", "Microcontroller board", "None of them"], -1,
                "There is no single right answer: it depends on the device. For the loudest one, name the **source** (switching node), the **path** (radiated, or conducted along the cable) and the **receptor** (the radio's ferrite rod).",
                "Kit: AM radio, laptop charger, LED lamp or driver, microcontroller board toggling a pin. No reveal: the discussion is the point. Use only sealed commercial chargers.")),
            ("Slower Edges, Quieter Spectrum", None, demo(
                4, "Spectra", "Double the Rise Time",
                "A square wave from a microcontroller on the scope's FFT. I switch in an RC filter that doubles the rise time. Well above $1/\\pi t_r$, the harmonics change by about:",
                ["0 dB", "-3 dB", "-6 dB", "-20 dB"], 2,
                "Above $f_2 = 1/\\pi t_r$ the envelope falls at $-40$ dB/decade and scales as $1/t_r$. Doubling $t_r$ halves the amplitude there: $20\\log_{10}(1/2) \\approx -6$ dB.",
                "Kit: microcontroller or signal generator, scope with FFT or tinySA, switchable RC low-pass (1 kOhm with 100 pF or 1 nF).")),
        ],
        skills="diagnosing a problem as source, path and receptor; reading a spectrum; explaining a technical risk to a non-specialist.",
    ),
    "lecture2": dict(
        warm=("Name the four coupling paths.",
              "Common impedance, electric field (capacitive), magnetic field (inductive), radiated.",
              "Doubling the rise time changes the spectrum above $1/\\pi t_r$ by about how much?",
              "About $-6$ dB: the envelope there scales as $1/t_r$.",
              ["Why does a faster edge matter if the clock frequency is the same? *The edge sets the high harmonics, not the clock.*",
               "Is crosstalk electric or magnetic? *Both: capacitive couples on $dV/dt$, inductive on $dI/dt$.*"]),
        problem=("A Motor Cable Next to a Sensor",
                 "A motor cable carrying 10 A switches in 1 $\\mu$s. A sensor cable runs alongside it for 2 m, 5 cm away, its two wires 1 cm apart. **How many volts appear in the sensor loop?**",
                 "Leave it open; students often guess microvolts."),
        back=("About 0.7 V in a Millivolt Sensor",
              "Flux from the motor wire through the 2 m by 1 cm sensor loop:\n\n$\\Phi = \\dfrac{\\mu_0 I \\ell}{2\\pi}\\ln\\dfrac{6}{5} = \\dfrac{(4\\pi\\times10^{-7})(10)(2)}{2\\pi}(0.182) = 0.73\\ \\mu$Wb\n\n$|\\mathcal{E}| = \\Delta\\Phi/\\Delta t = 0.73\\ \\mu\\text{Wb} / 1\\ \\mu\\text{s} \\approx 0.7$ V\n\nFaraday's law gives the three cures: **smaller loop** (twist the pair), **more distance**, **slower edges**.",
              "Long straight wire, B = mu0 I / 2 pi r integrated from 5 to 6 cm."),
        demos=[("Flux, EMF and Loop Area", None, demo(
            3, "Faraday", "Drop It from Higher",
            "A magnet falls through a coil on the scope. I drop it again from twice the height. What happens to the voltage pulse?",
            ["Same peak, same area", "Larger peak, same area", "Larger peak, larger area", "Smaller peak, larger area"], 1,
            "$\\mathcal{E} = -N\\,d\\Phi/dt$: a faster magnet changes the flux faster, so the peak rises. But $\\int \\mathcal{E}\\,dt = N\\Delta\\Phi$ is fixed by the magnet and the coil, so the area stays the same.\n\nThen: twist the pair and watch the 50 Hz pickup fall.",
            "Kit: coil of a few hundred turns on a clear tube, neodymium magnet, scope on single shot on the visualiser; part 2, a sealed low-voltage transformer and a straight and a twisted lead. Magnets pinch: keep them away from phones and cards."))],
        skills="order-of-magnitude estimation; testing a prediction with an instrument; turning a law into a design rule (keep loops small).",
    ),
    "lecture3": dict(
        warm=("Which of Maxwell's equations says magnetic field lines have no ends?",
              "Gauss's law for magnetism, $\\oint \\vec{B}\\cdot d\\vec{S} = 0$.",
              "Why did Maxwell add the displacement current?",
              "Without it, Ampère's law gives two different answers for two surfaces on the same loop round a charging capacitor.",
              ["Is displacement current a real current? *No charge moves, but it makes $\\vec{H}$ just like a conduction current.*",
               "When do I use Gauss's law? *Only when symmetry makes $\\vec{D}$ constant over the surface.*"]),
        problem=("Is Seawater a Conductor?",
                 "A chemist says seawater conducts. A microwave engineer says it is a lossy dielectric. **Who is right?**",
                 "Both, at different frequencies: today's ratio sigma / omega epsilon settles it."),
        back=("Both, at Different Frequencies",
              "Seawater: $\\sigma \\approx 4$ S/m, $\\varepsilon_r \\approx 81$. Compare conduction with displacement current:\n\n$\\dfrac{\\sigma}{\\omega\\varepsilon} \\approx 9\\times10^{5}$ at 1 kHz: a **conductor**.\n\n$\\dfrac{\\sigma}{\\omega\\varepsilon} \\approx 0.09$ at 10 GHz: a **lossy dielectric**.\n\nThe material has not changed; the frequency decides which term in $\\nabla\\times\\vec{H} = \\sigma\\vec{E} + j\\omega\\varepsilon\\vec{E}$ wins.",
              "4 / (2 pi 1e3 x 81 x 8.854e-12) = 8.9e5; at 1e10 Hz, 0.089."),
        demos=[("Curl: Where Does the Paddle Wheel Turn?", None, demo(
            1, "Curl", "Curl Outside a Wire",
            "A ring of compasses round a wire carrying a few amps: the needles form a circle. Outside the wire, the curl of $\\vec{H}$ is:",
            ["Positive", "Zero", "Negative", "Depends on the distance"], 1,
            "The lines circle the wire, but curl measures **local** rotation. Outside the wire $\\vec{J} = 0$, so $\\nabla\\times\\vec{H} = 0$; a tiny paddle wheel there would not turn. Only inside the wire is the curl non-zero.\n\nReverse the current: every needle flips.",
            "Kit: thick vertical wire through a card, current-limited bench supply (pulse it, the wire heats), 6 to 8 small compasses, iron filings in a sealed case. Fallback: a phone magnetometer app."))],
        skills="moving between pictures and equations; checking units and limiting cases; choosing which approximation applies.",
    ),
    "lecture4": dict(
        warm=("What does $\\nabla\\cdot\\vec{D} = \\rho_v$ say at a point?",
              "Electric flux leaves a point only where there is free charge there.",
              "Write $E(t) = 5\\cos(\\omega t - 30^\\circ)$ V/m as a phasor.",
              "$E = 5e^{-j30^\\circ}$ V/m.",
              ["Why phasors? *They turn $\\partial/\\partial t$ into $j\\omega$, so the equations become algebra.*",
               "Divergence or curl? *Divergence: does the field spread from here? Curl: does it circulate here?*"]),
        problem=("Fields Round a Wi-Fi Router",
                 "A router radiates 100 mW, equally in all directions. **How strong are $E$ and $H$ 3 m away, and which way does the energy flow?**",
                 "Students rarely have a feel for V/m; this gives one."),
        back=("About 0.8 V/m and 2 mA/m",
              "Power density: $S = \\dfrac{P}{4\\pi r^2} = \\dfrac{0.1}{4\\pi(3)^2} = 0.88$ mW/m$^2$\n\nPeak fields: $E = \\sqrt{2\\eta_0 S} \\approx 0.82$ V/m, $H = E/\\eta_0 \\approx 2.2$ mA/m\n\nThe energy flows along $\\vec{E}\\times\\vec{H}$, straight out from the router.",
              "Uses S = E^2 / 2 eta for peak amplitudes."),
        demos=[("Phase Velocity and Wavelength", None, demo(
            3, "Polarisation", "A Third Grid",
            "A 10 GHz transmitter and receiver are crossed at 90°, so the meter reads zero. I slide a wire grid at 45° between them. The reading will:",
            ["Stay at zero", "Rise", "Fall below zero"], 1,
            "A grid passes the $\\vec{E}$ component across its wires. At 45° it turns $\\vec{E}$ halfway, so part of it lines up with the receiver: $\\cos 45^\\circ\\cos 45^\\circ = 0.5$ of the field.\n\nThen: a metal plate makes a standing wave; minima every $\\lambda/2 \\approx 1.4$ cm give $c = 2 \\times \\text{spacing} \\times f$.",
            "Kit: 10.5 GHz microwave teaching kit (borrow from Physics): Gunn transmitter, horn receiver with meter, wire grid, reflector. Fallback: a filmed microwave-oven chocolate test (lambda / 2 about 6 cm at 2.45 GHz); never run an oven in the theatre."))],
        skills="back-of-envelope field estimates; reading vector directions; checking a result against physical intuition.",
    ),
    "lecture5": dict(
        warm=("What is $\\eta$ for a lossless medium with $\\varepsilon_r = 4$, $\\mu_r = 1$?",
              "$\\eta = 377/\\sqrt{4} \\approx 188\\ \\Omega$.",
              "$\\vec{E}$ points along $\\hat{x}$ and $\\vec{H}$ along $\\hat{y}$. Which way does power flow?",
              "Along $\\vec{E}\\times\\vec{H}$, that is $+\\hat{z}$.",
              ["Why is $\\eta$ a resistance if nothing is dissipated? *It is the ratio $E/H$ in a travelling wave, like $Z_0$ of a line.*",
               "Peak or RMS in the Poynting vector? *With peak phasors, $S_{av} = \\tfrac{1}{2}\\mathrm{Re}(\\vec{E}\\times\\vec{H}^*)$.*"]),
        problem=("Foil Stops a Phone but Not a Hum",
                 "Wrap a phone in kitchen foil (16 $\\mu$m of aluminium) and calls drop. Hold the same foil next to a 50 Hz transformer and its magnetic field goes straight through. **Why does the same sheet behave so differently?**",
                 "This sets up the skin-depth idea and the demo."),
        back=("Skin Depth Decides",
              "$\\delta = 1/\\sqrt{\\pi f \\mu \\sigma}$ for aluminium ($\\sigma = 3.5\\times10^7$ S/m):\n\nAt 900 MHz, $\\delta \\approx 2.8\\ \\mu$m: the foil is about 6 skin depths, roughly 50 dB of absorption alone.\n\nAt 50 Hz, $\\delta \\approx 12$ mm: the foil is a thousand times too thin.\n\nLow-frequency magnetic shielding needs thick or high-$\\mu$ material (next lecture).",
              "A = 8.686 t / delta = 8.686 x 16 / 2.8 = 50 dB."),
        demos=[("A Wave Entering Copper", None, demo(
            3, "Eddy Currents", "Three Pipes",
            "The same strong magnet is dropped down 1 m pipes of copper, aluminium and plastic. Rank the fall times.",
            ["Copper slowest, plastic fastest", "Aluminium slowest, plastic fastest", "All the same", "Plastic slowest"], 0,
            "The moving magnet induces eddy currents that oppose its motion (Lenz). Larger $\\sigma$ means larger currents and more drag: copper ($5.8\\times10^7$ S/m), then aluminium ($3.5\\times10^7$), then plastic (free fall, about 0.45 s).\n\nThe same induced currents are what stop a wave entering a conductor within a few $\\delta$.",
            "Kit: 1 m copper, aluminium and plastic pipes of the same bore (about 15 mm), N52 cylinder magnet, a non-magnetic slug of the same size. Catch the magnet at the bottom. Part 2: phone in several layers of foil; if it still rings, the seams leak, which leads into next lecture."))],
        skills="choosing an approximation from a ratio (σ/ωε); working in dB and nepers; connecting material data to a design decision.",
    ),
    "lecture6": dict(
        warm=("Skin depth of copper at 1 MHz?",
              "$\\delta = 1/\\sqrt{\\pi f\\mu_0\\sigma} \\approx 66\\ \\mu$m.",
              "How many decibels is one neper?",
              "1 Np $= 8.686$ dB.",
              ["Why does loss make $\\eta$ complex? *$\\vec{E}$ and $\\vec{H}$ fall out of phase when conduction current flows.*",
               "Good conductor or full expressions? *Compute $\\sigma/\\omega\\varepsilon$ first: much greater than 1, good conductor.*"]),
        problem=("A Metal Box That Fails",
                 "A laptop's enclosure is 1 mm of aluminium, yet the laptop fails a radiated-emissions test at 1 GHz. **The metal should give well over 100 dB. Where is the field getting out?**",
                 "Students will say the metal is too thin; today shows it is the openings."),
        back=("The Seams, Not the Metal",
              "A 10 cm ventilation slot or seam at 1 GHz ($\\lambda = 30$ cm):\n\n$SE \\approx 20\\log_{10}\\dfrac{\\lambda}{2\\ell} = 20\\log_{10}\\dfrac{30}{20} \\approx 3.5$ dB\n\nThe weakest opening sets the shielding. Keep every opening below $\\lambda/20 = 1.5$ cm, or use many small holes, gaskets and conductive tape.",
              "Ties to the slot-leakage video and the explorer's slot control."),
        demos=[("A Slot Acts as an Antenna", None, demo(
            4, "Apertures", "Short Slot or Long Slot?",
            "A 2.4 GHz Bluetooth beacon sits inside a metal tin. A phone outside reads its signal strength. Which slot in the lid leaks more?",
            ["A 1 cm slot", "A 6 cm slot", "The same: both are only 3 mm wide"], 1,
            "A slot behaves as a slot antenna, resonant near $\\ell = \\lambda/2$ ($\\lambda = 12.5$ cm):\n\n1 cm: $SE \\approx 20\\log_{10}(12.5/2) \\approx 16$ dB\n\n6 cm: $SE \\approx 0.4$ dB, no shield at all.\n\nLength, not area, sets the leakage.",
            "Kit: metal tin with a 6 cm x 3 mm slot in the lid covered with conductive copper tape; battery ESP32 advertising over BLE inside; phone with a BLE scanner app (for example nRF Connect) on the visualiser. Peel the tape to open 1 cm, then 6 cm. File the cut edges."))],
        skills="building an estimate from parts (R + A + B); finding the weakest link in a design; using a calculator tool critically.",
    ),
    "lecture7": dict(
        warm=("A wave in air meets glass ($\\varepsilon_r = 4$) at normal incidence. What is $\\Gamma$?",
              "$\\Gamma = (188.5 - 377)/(188.5 + 377) = -1/3$.",
              "Name the three terms of shielding effectiveness.",
              "Reflection $R$, absorption $A$, multiple re-reflections $B$.",
              ["Why is a magnetic field near a source hard to shield? *Low wave impedance means little reflection loss.*",
               "When can I drop $B$? *When $A$ exceeds about 10 dB.*"]),
        problem=("Where Does the Return Current Flow?",
                 "A PCB trace runs 1 mm above a solid ground plane. **Where in the plane does its return current flow, and what happens if we cut a slot in the plane under the trace?**",
                 "Leads into the image method and the EMC image slide."),
        back=("Right Under the Trace",
              "By images, the plane's current density follows the field of the trace and its image:\n\n$J_s(x) \\propto \\dfrac{h}{h^2 + x^2}$, so half the return current flows within $\\pm h = \\pm 1$ mm of the trace.\n\nA slot under the trace forces the current round it: a big loop, more inductance, more emission. Never route a fast trace across a split plane.",
              "Lorentzian current distribution from the image of a line current."),
        demos=[("The Method of Images", None, demo(
            3, "Laplace", "Where Is the 50% Line?",
            "Conductive paper: a small dot electrode at 10 V, 10 cm from a straight bar at 0 V. Where does the 5 V line cross between them?",
            ["About halfway", "Closer to the bar", "Much closer to the dot"], 2,
            "In 2D the dot is a line charge and the bar a ground plane; by images $V \\propto \\ln(r_2/r_1)$. The 50% line needs $r_2/r_1 = \\sqrt{2d/a} \\approx 10$, about 1.8 cm from the dot.\n\nThe potential drops steeply near a small electrode: sharp points have strong fields.",
            "Kit: Teledeltos paper with silver-paint electrodes (two bars; dot and bar; bars with a floating circle), 10 V supply, a multimeter per group. Groups mark 2, 5 and 8 V points. Fallback: pre-marked photographed sheets."))],
        skills="modelling a real geometry with an idealised one; numerical thinking (relaxation); mapping a field experimentally and comparing with theory.",
    ),
    "lecture8": dict(
        warm=("Why are we allowed to replace a ground plane by an image charge?",
              "The image keeps the same sources and boundary conditions in the region, and by uniqueness the solution there is the same.",
              "In a finite-difference Laplace solution, what is each interior node?",
              "The average of its four neighbours.",
              ["Why does the image disappear below the plane? *It only reproduces the field above; below, the field is zero.*",
               "Poisson or Laplace? *Poisson where there is charge, Laplace in charge-free regions.*"]),
        problem=("An Antenna That Wastes Power",
                 "A 2.4 GHz chip antenna on a battery-powered sensor measures $20 + j40\\ \\Omega$. **What fraction of the transmitter's power never leaves, and how can two small parts fix it?**",
                 "Battery life ties matching to sustainability."),
        back=("38% Reflected, Fixed with Two Parts",
              "$\\Gamma = \\dfrac{(20 + j40) - 50}{(20 + j40) + 50} = \\dfrac{-30 + j40}{70 + j40}$, $|\\Gamma| = 50/80.6 = 0.62$\n\n$|\\Gamma|^2 = 0.38$: 38% of the power is reflected, a mismatch loss of about 2.1 dB.\n\nAn L-network (the worked example today, at 1 GHz) moves the point to the centre of the chart; at 2.4 GHz the same method gives new values.",
              "Mismatch loss = -10 log(1 - 0.385) = 2.1 dB."),
        demos=[("Each Part Moves the Point Along One Circle", None, demo(
            3, "Lumped Matching", "Add a Shunt Capacitor",
            "A NanoVNA on the projector shows a 200 Ω load at $r = 4$. I solder a capacitor across it. The point moves:",
            ["Clockwise along its constant-g circle", "Up along its constant-r circle", "Straight to the centre", "Anticlockwise round the chart"], 0,
            "A shunt element adds susceptance, so $g$ stays at 0.25 and the point swings clockwise onto the $r = 1$ circle at $1 - j1.73$.\n\nA series inductor then climbs the $r = 1$ circle to the centre: $Q = \\sqrt{200/50 - 1} \\approx 1.73$, so 138 pF and 1.38 $\\mu$H at 10 MHz (150 pF and 1.5 $\\mu$H fit).",
            "Kit: NanoVNA calibrated at the end of an SMA cable, NanoVNA-Saver on a laptop for a big display, SMA open, short and load, 1 m open coax, 200 Ohm on an SMA proto board, 150 pF and 1.5 uH. Start by sweeping the open coax: it rotates clockwise with frequency."))],
        skills="graphical problem solving; designing with standard component values; using a vector network analyser.",
    ),
    "lecture9": dict(
        warm=("Where on the Smith chart is a short circuit?",
              "At the left end of the real axis, $\\Gamma = -1$.",
              "Along which circle does a series inductor move a point?",
              "Clockwise (upwards) along its constant-$r$ circle.",
              ["Why go to admittance for shunt parts? *Shunt susceptances add, just as series reactances add in impedance.*",
               "Which L-network do I pick? *Either; the one with fewer or more practical parts, or the better bandwidth.*"]),
        problem=("Does a Short Wire Fail the Test?",
                 "A 15 cm wire on a board carries just 10 mA of a 100 MHz harmonic. **Is that enough to fail a radiated-emissions limit 3 m away?**",
                 "Solved in the exercise near the end of the lecture (A Short Wire at 100 MHz)."),
        demos=[("The Doughnut", None, demo(
            4, "Radiation Pattern", "Point It at the Receiver",
            "Two identical dipoles on a NanoVNA, 1 m apart, side by side. I rotate the transmitting one until it points straight at the receiver. The signal will:",
            ["Rise", "Fall by about 3 dB", "Fall to almost nothing"], 2,
            "The far field goes as $\\sin\\theta$, so the power as $\\sin^2\\theta$: down about 3 to 4 dB at 45°, a null along the axis. Charges accelerate along the wire, so nothing radiates along it.\n\nThen: turn the receiver 90° about the line between them: $\\vec{E}$ lies along the wire, so another deep drop.",
            "Kit: NanoVNA as a two-port (CH0 to the transmitter, CH1 to the receiver), two 30 cm wire dipoles (15 cm arms on SMA, resonant near 475 MHz), ferrites on both cables; show |S21| at 475 MHz. Step 15 degrees at a time and have a student call out readings. Room reflections fill the null; move closer if needed."))],
        skills="estimating emissions against a regulatory limit; interpreting radiation patterns; experimental technique (controlling reflections).",
    ),
    "lecture10": dict(
        warm=("How does a short dipole's radiated power scale with its length?",
              "As $(d\\ell/\\lambda)^2$: double the length, four times the power.",
              "Where does the near field give way to the far field?",
              "Around $r = \\lambda/2\\pi$.",
              ["Why do accelerated charges radiate but steady currents do not? *Only a change in velocity sends a kink out along the field lines.*",
               "Why is $R_{rad}$ so small for a short wire? *It scales as $(d\\ell/\\lambda)^2$.*"]),
        problem=("Passes Bare, Fails with a Cable",
                 "A product passes its radiated-emissions test with nothing plugged in, then fails by 8 dB once its 1 m USB cable is attached. **Nothing inside changed. Why?**",
                 "Solved in the exercise Which Current Fails the Test?"),
        demos=[
            ("Many Short Elements, One Pattern", None, demo(
                1, "Half-Wave Dipole", "Trim the Dipole",
                "A 30 cm wire dipole on the NanoVNA shows a dip in $S_{11}$ near 475 MHz. I cut 1 cm off each arm. The dip will:",
                ["Move down", "Move up about 7%", "Move up about 25%", "Stay put"], 1,
                "Resonance sits near $\\ell = \\lambda/2$: $f \\approx 0.95\\,c/2\\ell \\approx 475$ MHz for 30 cm. $f \\propto 1/\\ell$, so 28 cm gives about 510 MHz.\n\nAt resonance $Z_{in} \\approx 73\\ \\Omega$, so in 50 Ω the dip bottoms out near $-14$ dB.",
                "Kit: NanoVNA, 30 cm wire dipole on SMA with a ferrite on the cable, side cutters; sweep 300 to 700 MHz. 3 minutes. Point cut ends down. Fallback: a pre-cut 28 cm dipole.", seconds=45)),
            ("Why Common Mode Dominates", None, demo(
                4, "Common Mode", "Clip On a Ferrite",
                "A spectrum analyser 30 cm from a 1 m USB cable powering a noisy board. I clip a ferrite onto the cable. The emission peak falls by about:",
                ["1 dB", "10 dB", "40 dB"], 1,
                "Typically 5 to 15 dB from 30 to 300 MHz. The ferrite adds series impedance to the **common-mode** current only; the differential signal current passes untouched.\n\nCommon-mode current flows the same way on both wires, so its fields add: microamps on a 1 m cable can fail a test.",
                "Kit: tinySA with a small whip or near-field loop, 1 m USB cable to a DC-DC converter board or a microcontroller with a fast clock, clip-on ferrites. Try the ferrite near the noisy end, then mid-cable."))],
        skills="diagnosing emissions with a spectrum analyser; trading off a link budget; applying emission limits (FCC, CISPR).",
    ),
    "tutorial1": dict(skills="structured problem solving; checking an answer by a second method; explaining your reasoning to a peer."),
    "tutorial2": dict(skills="graphical design on the Smith chart; checking a design numerically; explaining your reasoning to a peer."),
}

SUMMARY = {"tutorial1": "Habits Worth Keeping", "tutorial2": None}


def slide_start(lines, h):
    """Index of the line that starts the slide whose heading is at line h."""
    a = h - 1
    while lines[a].strip() != "---":
        a -= 1
    # frontmatter block?  lines between b and a are all `key: value`
    b = a - 1
    fm = True
    while b >= 0 and lines[b].strip() != "---":
        if not re.match(r"^[A-Za-z_][\w-]*:\s*\S", lines[b]):
            fm = False
            break
        b -= 1
    return b if fm and b >= 0 and b < a - 0 and a - b > 1 else a


def slide_end(lines, h):
    """Index of the first line of the next slide (its opening ---)."""
    i = h + 1
    in_comment = False
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("<!--"):
            in_comment = True
        if in_comment and s.endswith("-->"):
            in_comment = False
        elif not in_comment and s == "---":
            return i
        i += 1
    return len(lines)


def find_heading(lines, title):
    for i, l in enumerate(lines):
        if l.rstrip() == f"# {title}":
            return i
    raise SystemExit(f"heading not found: {title}")


def first_heading_after_cover(lines):
    # The cover lives in the headmatter; the first "# " heading after it belongs to slide 2.
    seen = 0
    for i, l in enumerate(lines):
        if l.strip() == "---":
            seen += 1
        if seen >= 3 and l.startswith("# "):
            return i
    raise SystemExit("no slide 2")


def process(name, spec):
    path = ROOT / f"{name}.md"
    text = path.read_text()
    if MARK in text or 'class="skills"' in text:
        print(f"{name}: already done, skipped")
        return
    lines = text.split("\n")
    inserts = []  # (index, text)

    # Skills line on the summary slide, before its speaker notes.
    title = SUMMARY.get(name, "What to Remember")
    if name == "tutorial2":
        heads = [i for i, l in enumerate(lines) if l.startswith("# ")]
        h = heads[-1]
    else:
        h = find_heading(lines, title)
    end = slide_end(lines, h)
    j = end - 1
    while j > h and not lines[j].strip().startswith("<!--"):
        j -= 1
    if j == h:
        j = end
    inserts.append((j, skills(spec["skills"])))

    if "back" in spec:
        hs = find_heading(lines, "What to Remember")
        inserts.append((slide_start(lines, hs), back(*spec["back"])))
        # A Try It slide right before the summary? put Back before it instead.
    for before, _part, block in spec.get("demos", []):
        hb = find_heading(lines, before)
        inserts.append((slide_start(lines, hb), block))
    if "warm" in spec or "problem" in spec:
        h2 = first_heading_after_cover(lines)
        s2 = slide_start(lines, h2)
        block = ""
        if "warm" in spec:
            block += warmup(*spec["warm"])
        if "problem" in spec:
            block += problem(*spec["problem"])
        if MARK not in block:
            block = block.replace("glow: left\n---\n", f"glow: left\n---\n\n{MARK}\n", 1)
        inserts.append((s2, block))

    for idx, blk in sorted(inserts, key=lambda t: t[0], reverse=True):
        lines[idx:idx] = blk.rstrip("\n").split("\n") + [""]
    path.write_text("\n".join(lines))
    print(f"{name}: {len(inserts)} insertions")


if __name__ == "__main__":
    only = sys.argv[1:]
    for name, spec in DECKS.items():
        if not only or name in only:
            process(name, spec)

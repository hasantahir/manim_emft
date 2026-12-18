---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Tutorial 3: EMC Inside a Quantum Processor'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Tutorial 3: a research case study. The metal
  package around a superconducting quantum chip is a resonant cavity; each qubit picks up the
  difference of the cavity field across its two pads. Based on Molavi et al., arXiv:2609.22442.
  Hasan T Abbas, University of Glasgow.
block: 4
lectureTag: 'ENG3023 · Tutorial 3'
parts: ['The Box', 'The Pickup', 'The Map', 'The Measurement']
highlighter: shiki
colorSchema: light
transition: fade-out
lineNumbers: false
drawings:
  persist: false
mdc: true
routerMode: hash
preload: false
fonts:
  provider: none
exportFilename: ENG3023-Tutorial-3-Quantum-Package
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 · Electromagnetic Compatibility</div>

<h1 class="cv-title">Tutorial 3: <span>A Box of Qubits</span></h1>

<div class="cv-sub">A research case study for Lectures 1, 6 and 7</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes). Students work in pairs; each problem has a timer, then the answer is revealed with a click.
Today's problem and toolkit, 0:00 to 0:05.
Part 1, the box is a cavity, 0:05 to 0:16 (video T3-1, Problems 1 and 2).
Part 2, differential pickup, the core concept, 0:16 to 0:28 (predict, video T3-2, Problem 3).
Part 3, the coupling map, 0:28 to 0:38 (video T3-3, Problem 4).
Part 4, measuring the coupling, 0:38 to 0:46 (video T3-4, Problem 5, critical reading).
Close, 0:46 to 0:50.
Source: R. Molavi et al., "Extracting Electromagnetic Bare Mode Couplings in Large Superconducting Quantum Processors", arXiv:2609.22442. Students need only Sections I and IV.
-->

---
glow: right
---

<div class="eyebrow">Today · Motivating Problem</div>

# One Metal Box, One Hundred Circuits

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-start">
<div>

A superconducting quantum processor is a silicon chip carrying an array of **qubits**. For this tutorial each qubit is simply a small **LC resonator near 6.5 GHz**: two metal pads (the capacitor) joined by a junction (the inductor).

The chip sits inside a metal box that shields it from the outside world. The box is $30 \times 30 \times 3$ mm; the chip is 0.5 mm of silicon ($\varepsilon_r = 11.9$) carrying a $10 \times 10$ qubit array at 3 mm pitch.

</div>
<div>
<div class="try" text-base>

**Today's problem:** the shield is supposed to protect the qubits. **Why does it couple every qubit to every other one, and which qubits suffer most?**

</div>
<p class="say small" mt-5>The core idea: <span class="mark">a two-pad circuit feels the difference of a field across it, not the field itself.</span></p>
</div>
</div>

<!--
Clock 0:00 to 0:03. Source, coupling path, receptor from Lecture 1: one qubit is the source, the box mode is the path, any other qubit is the receptor. No quantum mechanics is needed today.
-->

---
glow: left
---

<div class="eyebrow">Toolkit</div>

# The Results You Need

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

**Rectangular cavity, lowest mode** ($d \ll a, b$; Lecture 7)

$$E_z = E_0\sin\frac{\pi x}{a}\,\sin\frac{\pi y}{b},\qquad f_{110} = \frac{c}{2}\sqrt{\frac{1}{a^2}+\frac{1}{b^2}}$$

**Layered dielectric, field normal to the layers** (series capacitors)

$$\varepsilon_{\text{eff}} = \frac{d}{\sum_i d_i/\varepsilon_{ri}},\qquad f \approx \frac{f_{\text{empty}}}{\sqrt{\varepsilon_{\text{eff}}}}$$

</div>
<div>

**Two coupled resonators**

$$g = \tfrac12\,k\,\sqrt{\omega_m\omega_n},\qquad \Delta f_{\min} = 2|g|$$

$k$ is the coupling coefficient, as for coupled coils ($k = M/\sqrt{L_1L_2}$) or capacitively coupled tanks.

**Induced voltage across a gap** (Lecture 2)

$$V = \int_{\text{pad 1}}^{\text{pad 2}} \vec{E}\cdot d\vec{l}$$

</div>
</div>

<!--
Clock 0:03 to 0:05. Frequencies quoted as g mean g/2pi throughout, in MHz.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · The Box</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Every shield<br><span text="[#E0A82E]">is also a cavity.</span>
</h1>

---
layout: video
part: 1
video: /videos/tutorial3/T3-1-BoxMode.mp4
vtitle: The lowest resonance of the package
---

<div class="eyebrow">The Box</div>

# The Box Rings at 6.5 GHz

::right::

<div class="label">Idea</div>

The box's lowest resonance is a standing wave of vertical <span class="efield">$\vec{E}$</span>, zero at every wall, with <span class="hfield">$\vec{H}$</span> circling the centre a quarter period later. Its frequency is set by the box size; the chip pulls it down to about 6.5 GHz, inside the qubits' band.

<div class="label">Learning outcome</div>

Predict an enclosure's lowest resonance and judge whether it falls in an operating band.

<!--
Clock 0:05 to 0:07 (2 min).
-->

---
part: 1
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="180" label="click to start" /></div>

<div class="eyebrow">The Box · Problem 1</div>

# Resonances of the Empty Box

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

For the empty $30 \times 30 \times 3$ mm box, find

1. the frequency of the lowest mode, TM$_{110}$,
2. the frequency of the next mode, TM$_{210}$,
3. the largest square box whose lowest mode stays above 10 GHz.

</div>
<div v-click="1">

$$f_{110} = \frac{3\times10^8}{2}\sqrt{\frac{2}{(0.03)^2}} = 7.07\ \text{GHz}$$

$$f_{210} = \frac{3\times10^8}{2}\sqrt{\frac{5}{(0.03)^2}} = 11.2\ \text{GHz}$$

$$a < \frac{c}{\sqrt{2}\times10^{10}} = 21.2\ \text{mm}$$

<div class="say small">

A $10\times10$ array at 3 mm pitch needs 27 mm. The box cannot be made small enough, which is exactly why the problem exists.

</div>
</div>
</div>

<!--
Clock 0:07 to 0:11. The 3 mm height does not enter: with d much smaller than a and b, the lowest modes have no variation along z.
-->

---
part: 1
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">The Box · Problem 2</div>

# Loading the Box with a Chip

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

The chip is 0.5 mm of silicon ($\varepsilon_r = 11.9$) on the floor of the 3 mm box; the rest is vacuum.

1. Estimate the lowest resonance with the chip in place.
2. What would it be if the whole box were filled with silicon?
3. The full-wave simulation in the paper gives 6.49 GHz. How good is your estimate?

</div>
<div v-click="1">

$E_z$ is normal to the layers, so they act as capacitors in series:

$$\varepsilon_{\text{eff}} = \frac{3}{2.5 + 0.5/11.9} = 1.18,\qquad f \approx \frac{7.07}{\sqrt{1.18}} = 6.51\ \text{GHz}$$

Completely filled: $7.07/\sqrt{11.9} = 2.05$ GHz, a lower bound.

<div class="say small">

Within 0.3% of the simulation. A thin, high-permittivity layer moves the mode a little, and straight into the qubits' band.

</div>
</div>
</div>

<!--
Clock 0:11 to 0:16. Ask why series and not parallel: the field crosses the layers one after the other, like D through stacked capacitor plates.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · The Pickup</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
A qubit feels<br><span text="[#E0A82E]">the slope, not the field.</span>
</h1>

---
part: 2
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">The Pickup · Predict</div>

# Where Is a Qubit Safest?

<div class="say small" mt-4 mr-32>

Each qubit has two pads side by side along $x$. Where in the box should a qubit sit so that the box mode cannot couple to it?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Near the middle of a side wall, where Ez is weak', 'At the centre, where Ez is strongest', 'Nowhere: the box couples to every qubit equally']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

At the **centre**. The field is at its peak there, so it is **flat**: both pads see the same field and the junction sees no difference.

Near the middle of the left and right walls the field is weak but changes fastest, and the coupling is largest.

</div>
</div>

<!--
Clock 0:16 to 0:19. Vote first; if 30 to 70 percent are right, a minute with a neighbour and re-vote. Most students pick A. Reveal after the video if you prefer.
-->

---
layout: video
part: 2
video: /videos/tutorial3/T3-2-DifferentialPickup.mp4
vtitle: Two pads pick up the difference of the mode field
---

<div class="eyebrow">The Pickup · Core Concept</div>

# Differential Pickup

::right::

<div class="label">Idea</div>

Each pad takes on a potential set by the local <span class="efield">$E_z$</span>; the junction feels only the difference. Sliding the qubit across the box traces the slope of the mode: zero at the centre, largest near the walls.

$$\Delta V \approx s\,\frac{\partial E_z}{\partial x}\ \Rightarrow\ g \propto \cos\frac{\pi x}{a}$$

<div class="label">Learning outcome</div>

Explain why a two-terminal circuit couples to the gradient of a field.

<!--
Clock 0:19 to 0:21. Link to Lecture 1: a balanced pair rejects what is common to both conductors (common mode) and responds to the difference (differential mode). The paper's induced-EMF method is exactly this: integrate the mode's in-plane E across the junction gap.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="300" label="click to start" /></div>

<div class="eyebrow">The Pickup · Problem 3</div>

# From Field to Coupling

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

Along the line $y = b/2$, take $E_z = E_0\sin(\pi x/a)$. A qubit's pads are centred at $x \pm s/2$.

1. Show that the difference in field between the pads is $2E_0\cos(\pi x/a)\sin(\pi s/2a)$.
2. Simplify it for $s \ll a$.
3. Compare the coupling of a qubit at $x = 1.5$ mm with one at $x = 13.5$ mm.

</div>
<div v-click="1">

$$\sin\frac{\pi(x+s/2)}{a} - \sin\frac{\pi(x-s/2)}{a} = 2\cos\frac{\pi x}{a}\,\sin\frac{\pi s}{2a}$$

$$\approx \frac{\pi s}{a}\cos\frac{\pi x}{a} = \frac{s}{E_0}\frac{\partial E_z}{\partial x}$$

$$\frac{g(1.5)}{g(13.5)} = \frac{\cos(0.05\pi)}{\cos(0.45\pi)} = \frac{0.988}{0.156} = 6.3$$

<div class="say small">

Two qubits only 12 mm apart differ six-fold in coupling. Position is the designer's strongest lever.

</div>
</div>
</div>

<!--
Clock 0:21 to 0:28. Ask what happens to a qubit whose pads are stacked along y instead (Part 3 answers it).
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · The Map</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
The mode shape<br><span text="[#E0A82E]">maps the crosstalk.</span>
</h1>

---
layout: video
part: 3
video: /videos/tutorial3/T3-3-CouplingMap.mp4
vtitle: Coupling map across the 10 by 10 qubit array
---

<div class="eyebrow">The Map</div>

# Coupling Across the Array

::right::

<div class="label">Idea</div>

Over the whole array the coupling follows the $x$-derivative of the mode: a quiet band down the middle and strong coupling by the left and right walls. Turn the qubits by $90^\circ$ and the map turns with them.

$$g = A\cos\frac{\pi x}{a}\,\sin\frac{\pi y}{b},\quad \frac{A}{2\pi} = 15.6\ \text{MHz}$$

<div class="label">Learning outcome</div>

Use the solution of a boundary value problem to predict where coupling is strong or zero.

<!--
Clock 0:28 to 0:30. A = 15.6 MHz is the value fitted to the paper's simulations (Eq. 14).
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="300" label="click to start" /></div>

<div class="eyebrow">The Map · Problem 4</div>

# Predicting the Simulation

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

Qubit $(i, j)$ sits at $x = (i + \tfrac12)\cdot 3$ mm, $y = (j + \tfrac12)\cdot 3$ mm, with pads along $x$. Using $g = A\cos(\pi x/a)\sin(\pi y/b)$ and $A = 15.6$ MHz, find $g$ for

1. qubit $(0,0)$ in the corner,
2. qubit $(1,1)$,
3. qubit $(0,4)$, by the middle of the left wall.

Which qubit position in the array is worst?

</div>
<div v-click="1" class="compact mt-2">

| Qubit | $x$, $y$ (mm) | $\cos\frac{\pi x}{a}\sin\frac{\pi y}{b}$ | $g$ (MHz) |
|---|---|---|---|
| (0,0) | 1.5, 1.5 | 0.155 | 2.41 |
| (1,1) | 4.5, 4.5 | 0.405 | 6.31 |
| (0,4) | 1.5, 13.5 | 0.976 | 15.2 |

<div class="say small mt-4">

The paper's full simulation gives 2.42 MHz for qubit (0,0). The worst qubits are (0,4), (0,5), (9,4) and (9,5), halfway along the left and right walls. Corners are quiet because $E_z$ vanishes at the walls.

</div>
</div>
</div>

<!--
Clock 0:30 to 0:38. The sign of g flips between the left and right halves; only the magnitude matters for crosstalk, but the sign matters when two paths add.
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · The Measurement</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Coupled resonators<br><span text="[#E0A82E]">never cross.</span>
</h1>

---
layout: video
part: 4
video: /videos/tutorial3/T3-4-AvoidedCrossing.mp4
vtitle: Avoided crossing of the qubit and the box mode
---

<div class="eyebrow">The Measurement</div>

# The Gap Is 2g

::right::

<div class="label">Idea</div>

Tune the qubit through the box mode. Without coupling the two lines would cross; with coupling they repel, and the smallest gap between the branches is $2g$. The same happens with any two coupled LC tanks.

<div class="label">Learning outcome</div>

Extract a coupling strength from an avoided crossing.

<!--
Clock 0:38 to 0:40. In the paper the qubit is tuned by sweeping the junction inductance in the simulation.
-->

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="180" label="click to start" /></div>

<div class="eyebrow">The Measurement · Problem 5</div>

# Closing the Loop

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

The simulated avoided crossing for qubit $(1,1)$ has a minimum gap of 12.6 MHz at 6.48 GHz.

1. Find $|g|$ and compare it with your answer to Problem 4.
2. Find the coupling coefficient $k$ and express it in dB, as you would a crosstalk figure.

</div>
<div v-click="1">

$$|g| = \frac{12.6}{2} = 6.3\ \text{MHz}\quad\text{(Problem 4: 6.31 MHz)}$$

$$k = \frac{2g}{\omega} = \frac{2\times6.3}{6480} = 1.9\times10^{-3}$$

$$20\log_{10}k = -54\ \text{dB}$$

<div class="say small">

A pencil-and-paper model of the mode and the pads agrees with a full-wave simulation to better than 1%.

</div>
</div>
</div>

<!--
Clock 0:40 to 0:43. For qubit (0,0): k = 7.5e-4, about -62 dB. Compare with the crosstalk measured in the lab.
-->

---
part: 4
glow: right
clicks: 2
---

<div class="eyebrow">Reading the Paper Critically</div>

# What Did the Authors Leave Out?

<div class="grid grid-cols-2 gap-10 mt-5">
<div>

The paper extracts $g$ in **four** ways and they agree within 5%:

- **Avoided crossing:** the gap between branches (Problem 5)
- **Induced EMF:** $\int\vec{E}\cdot d\vec{l}$ across the junction gap (Part 2)
- **Energy participation:** the share of mode energy stored in the junction
- **Impedance fit:** poles and residues of $Z(\omega)$ fitted to an LC model

</div>
<div>

<div class="try" text-base>

The simulated chip has **no ground-plane metal** on its surface. Are the computed couplings too large or too small for a real processor? Why?

</div>

<div v-click="1" class="say mt-4">

**Too large.** A metal ground plane forces tangential $\vec{E}$ to zero at the chip surface (Lecture 7), so the pads see a smaller field difference. The authors say so themselves.

</div>
<div v-click="2" class="say small mt-2">

Agreement between four methods checks the numerics, not the model. Always ask what the model leaves out.

</div>
</div>
</div>

<!--
Clock 0:43 to 0:46. Think, pair, share. Jigsaw option: give each pair one of the four methods and ask them to name the course law it rests on (Faraday, stored energy, impedance poles, coupled resonators).
-->

---
part: 4
glow: left
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# Map the Coupling Yourself

<div class="say small" mt-3>Have AI write a short script that computes and plots the coupling of every qubit in the array.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Write a Python script for a 30 mm square box with a 10 by 10 array of two-pad qubits at 3 mm pitch. Compute the difference in $E_z = \sin(\pi x/a)\sin(\pi y/b)$ between the pads of each qubit and plot it as a heat map, for pads along $x$ and along $y$.”

</div>
<div class="verify">

**Then verify it**

- Qubit (0,0) gives 2.4 MHz with $A = 15.6$ MHz
- The centre column is a null for pads along $x$
- Rotating the pads rotates the map by $90^\circ$

</div>
</div>

<div class="ai-foot">Copilot is available with your UofG account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
1 minute in class; the task itself is after the tutorial. Extension: ask which orientation each qubit should have to minimise the total coupling.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

A shielded enclosure is a resonant cavity; check $f_{110}$ against every operating band inside it.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

A two-terminal circuit feels the **difference** of a field across it, so its coupling follows the **slope** of the mode.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

The mode shape from a boundary value problem is a map of where coupling is strong, weak or zero.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

Coupled resonators repel; the minimum gap is $2g$.

</div></div>
</div>

<div class="skills"><b>Skills you used today:</b> reading a research paper; reducing a complex system to a simple model; checking a model against simulation; judging what a model leaves out.</div>

<!--
Clock 0:46 to 0:50. Back to the problem: the shield couples every qubit because its lowest mode sits in band and reaches the whole chip; the qubits halfway along the left and right walls suffer most.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Tutorial 3</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Reading: Molavi et al., arXiv:2609.22442, Sections I and IV</div>

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

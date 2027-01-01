---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Tutorial 3: EMC inside a quantum processor'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Tutorial 3: a research case study. The metal
  package around a superconducting quantum chip is a resonant cavity; the voltage on
  each qubit follows from the difference of the cavity field between its two pads. Based on Molavi et al., arXiv:2609.22442.
  Hasan T Abbas, University of Glasgow.
block: 4
parts: ['Cavity resonance', 'Differential coupling', 'Coupling map', 'Coupling strength']
topics:
  - ["Problem 1: resonances of the empty box", "Problem 2: resonance of the box with a chip"]
  - ["position of a qubit in the box", "Problem 3: from the field to the coupling"]
  - ["Problem 4: comparison with the full simulation"]
  - ["Problem 5: coupling from the avoided crossing"]
highlighter: shiki
colorSchema: auto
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

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Tutorial 3: EMC in a quantum processor</h1>

<div class="cv-sub">A research case study for Lectures 1, 6 and 7</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering, University of Glasgow</div>

<!--
THE PLAN (50 minutes). Students work in pairs; each problem has a timer, then the answer is revealed with a click.
Today's problem and the equations, 0:00 to 0:05.
Part 1, the box is a cavity, 0:05 to 0:16 (live figures, Problems 1 and 2).
Part 2, the voltage between two pads, the main concept, 0:16 to 0:28 (predict, live figure, Problem 3).
Part 3, the coupling map, 0:28 to 0:38 (live figures, Problem 4).
Part 4, measuring the coupling, 0:38 to 0:46 (live figure, Problem 5, critical reading).
Close, 0:46 to 0:50.
The four videos are after the closing slide.
Source: R. Molavi et al., "Extracting Electromagnetic Bare Mode Couplings in Large Superconducting Quantum Processors", arXiv:2609.22442. Students need only Sections I and IV.
-->

---
glow: right
---

# Superconducting quantum processor in a metal box

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-start">
<div>

A superconducting quantum processor is a silicon chip carrying an array of **qubits**. For this tutorial each qubit is a small **LC resonator near 6.5 GHz**. Two metal pads form its capacitor, and a junction between them acts as its inductor.

The chip sits inside a metal box that shields it from the outside world. The box is $30 \times 30 \times 3$ mm; the chip is 0.5 mm of silicon ($\varepsilon_r = 11.9$) with an array of $10 \times 10$ qubits, 3 mm apart.

</div>
<div>
<div class="try" text-base>

**Problem:** the metal box shields the qubits from outside, but its resonance couples them to each other. **Calculate this coupling, and find the positions where it is largest.**

</div>
<p class="say small" mt-5>Main result: <b>the voltage between the two pads is proportional to the difference of the field between them. If the field is equal at both pads, the voltage is zero.</b></p>
</div>
</div>

<!--
Clock 0:00 to 0:03. Source, coupling path, receptor from Lecture 1: one qubit is the source, the box mode is the path, any other qubit is the receptor. No quantum mechanics is needed today.
-->

---
glow: left
---

# Equations for this tutorial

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

$k$ is the coupling coefficient, as for coupled coils, $k = M/\sqrt{L_1L_2}$.

**Induced voltage across a gap** (Lecture 2)

$$V = \int_{\text{pad 1}}^{\text{pad 2}} \vec{E}\cdot d\vec{l}$$

</div>
</div>

<!--
Clock 0:03 to 0:05. Frequencies quoted as g mean g/2pi throughout, in MHz.
-->

---
layout: section
part: 1
colour: pink
chrome: false
---

# Cavity resonance

<!--
Section slide, a few seconds.
-->

---
part: 1
glow: left
clicks: 1
---

# Lowest resonance of the package

<div class="grid grid-cols-[520px_1fr] gap-9 mt-2 items-center">
<LiveT3 name="mode" :step="$clicks" :height="385" alt="The metal box from above, 30 by 30 millimetres, with its height drawn larger. Red arrows of E stand between the floor and the lid, longest in the centre and zero at the walls. After the click blue arrows of H run in circles round the centre. E and H are largest a quarter of a period apart." />
<div>

<div class="label">Idea</div>

The lowest resonance of the box is a standing wave of vertical <span class="efield">$\vec{E}$</span>, zero at every wall.

<div v-click="1" class="mt-3">

<span class="hfield">$\vec{H}$</span> circles the centre a quarter period later. The energy goes from one field to the other and back.

</div>
<div v-click="1" class="mt-3">

The size of the box sets the frequency. The chip lowers it to about 6.5 GHz, into the band of the qubits.

</div>
<div class="label mt-5">Learning outcome</div>

Predict the lowest resonance of an enclosure, and check if it is in the frequency band that the circuit uses.

</div>
</div>

<!--
Clock 0:05 to 0:07 (2 min).
Step 0: ask why E is zero at the walls. It is parallel to them, and tangential E is zero at a metal (Lecture 6). The simplest field that fits is one half sine wave in each direction.
Click: H runs round the changing E, as in the capacitor of Lecture 2. When E is zero everywhere, H is largest. Stop the motion with the button to show one moment.
The height of the box is 3 mm; it is drawn about two times larger.
-->

---
part: 1
glow: right
clicks: 3
class: task
---

<div class="task-note">Problem 1 · In pairs, about 3 minutes</div>

# Resonances of the empty box

<div class="grid grid-cols-[480px_1fr] gap-9 mt-1 items-start">
<LiveT3 name="size" :step="$clicks" :height="365" alt="The empty box with the field of its lowest mode. After the first click its frequency is given, 7.07 gigahertz. After the second click the next mode is shown, with two halves of opposite sign, at 11.2 gigahertz. After the third click the box is smaller, 21.2 millimetres, and its lowest mode is at 10 gigahertz." />
<div>

For the empty $30 \times 30 \times 3$ mm box, find:

1. the resonance of the lowest mode, $\text{TM}_{110}$
2. the resonance of the next mode, $\text{TM}_{210}$
3. the largest square box whose lowest mode stays above 10 GHz

<div v-click="1">

$$f_{110} = \frac{3\times10^8}{2}\sqrt{\frac{2}{(0.03)^2}} = 7.07\ \text{GHz}$$

</div>
<div v-click="2">

$$f_{210} = \frac{3\times10^8}{2}\sqrt{\frac{5}{(0.03)^2}} = 11.2\ \text{GHz}$$

</div>
<div v-click="3">

$$a < \frac{c}{\sqrt{2}\times10^{10}} = 21.2\ \text{mm}$$

</div>
</div>
</div>

<!--
Clock 0:07 to 0:11. One click for each answer. Before the second click, ask how the field of the next mode looks: two halves with opposite signs, so half a wavelength fits twice into one side.
With the slider: a smaller box has a higher resonance. A box that is large enough for the array, 27 mm, has its lowest resonance at 7.9 GHz, below 10 GHz.
The 3 mm height does not enter: with d much smaller than a and b, the lowest modes have no variation along z.
-->

---
part: 1
glow: left
clicks: 2
class: task
---

<div class="task-note">Problem 2 · In pairs, about 4 minutes</div>

# Resonance of the box with a chip

<div class="grid grid-cols-[490px_minmax(0,1fr)] gap-8 mt-3 items-start">
<LiveT3 name="layers" :step="$clicks" :height="355" alt="A cut through the box, with half a millimetre of silicon on its floor. Red arrows of E are 11.9 times shorter in the silicon than in the vacuum above it. A frequency scale beside the box has a mark for the qubits near 6.5 gigahertz. After the first click the resonance of the box moves from 7.07 down to 6.51 gigahertz, to the qubits. After the second click the whole box is filled, and the resonance is at 2.05 gigahertz." />
<div>

The chip is 0.5 mm of silicon ($\varepsilon_r = 11.9$) on the floor of the 3 mm box.

1. Estimate the lowest resonance with the chip.
2. Find it for a box full of silicon.
3. The full-wave simulation in the paper gives 6.49 GHz. How good is your estimate?

<div v-click="1" class="mt-2 text-[15px]">

**1.** $E_z$ is normal to the layers: capacitors in series

$$\varepsilon_{\text{eff}} = \frac{3}{2.5 + 0.5/11.9} = 1.18$$

$$f \approx 7.07/\sqrt{1.18} = 6.51\ \text{GHz}$$

</div>
<div v-click="2" class="mt-2 text-[15px]">

**2.** $7.07/\sqrt{11.9} = 2.05$ GHz, a lower bound<br>**3.** Within 0.3% of the simulation

</div>
</div>
</div>

<!--
Clock 0:11 to 0:16.
The figure: D is the same in both layers, so E in the silicon is 11.9 times smaller. Ask before the click: does the frequency rise or fall? The gold mark then moves from the empty box to 6.51 GHz, next to the qubits. The thin layer of high permittivity moves the mode into their band.
With the slider: the first half millimetre changes little, and the last one changes most, because the remaining vacuum gap has the smallest capacitance of the series.
Ask why series and not parallel: the field crosses the layers one after the other, like D through stacked capacitor plates.
-->

---
layout: section
part: 2
colour: yellow
chrome: false
---

# Differential coupling

<!--
Section slide, a few seconds.
-->

---
part: 2
glow: right
clicks: 1
class: task
---

# Position of a qubit in the box

<div class="grid grid-cols-[470px_1fr] gap-9 mt-1 items-start">
<LiveT3 name="poll" :step="$clicks" bare :height="380" alt="The field of the box mode drawn as a hill over the floor of the box, highest in the centre. A qubit with two pads side by side stands near the wall. After the click it moves to the centre, where the field is the same at both pads and the difference is zero." />
<div>

Each qubit has two pads, side by side along the <span class="whitespace-nowrap">$x$ axis</span>. Where should a qubit sit so that the box mode cannot couple to it?

<div class="mt-3">
<Predict :mono="false" :options="['Near a side wall', 'At the centre', 'Nowhere']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div v-click="1" class="mt-4">

The field is strongest at the centre, but there it is **the same at both pads**. The voltage between them is zero.

By the left and right walls the field is weak but changes fastest. The coupling is largest there.

</div>
</div>
</div>

<!--
Clock 0:16 to 0:19. Poll first; if 30 to 70 percent choose B, give a minute with a neighbour and repeat the poll. The picture shows the field as a height over the floor of the box; half of the hill is cut away, so that the line through the middle can be seen. Ask the class to imagine the two pads as two feet on the hill. The click moves the qubit to the centre and shows the difference.
-->

---
part: 2
glow: right
clicks: 1
---

# Voltage between the two pads

<div class="grid grid-cols-[520px_1fr] gap-9 mt-2 items-center">
<LiveT3 name="pads" :step="$clicks" :height="365" alt="The two pads of a qubit stand on the hill of the field, with a vertical line from each pad to the field above it. In the centre both lines have the same length. Near the wall one is much longer than the other, and a bar shows the difference." />
<div>

<div class="label">Idea</div>

The potential of each pad follows from <span class="efield">$E_z$</span> at its position. The voltage across the junction is the difference, so it is proportional to the **slope** of the mode.

<div v-click="1">

$$\Delta V \approx s\,\frac{\partial E_z}{\partial x}\ \Rightarrow\ g \propto \cos\frac{\pi x}{a}$$

Zero at the centre, largest near the walls.

</div>
<div class="label mt-5">Learning outcome</div>

Explain why the voltage between two pads depends on the slope of a field.

</div>
</div>

<!--
Clock 0:19 to 0:21.
Let a student move the slider from wall to wall, and let the class say when the bar is largest. The bar is the difference of the two heights. It follows the slope of the red line, not its height.
The distance between the pads is drawn larger than it is, so that the difference can be seen.
Link to Lecture 1: a balanced pair rejects what is common to both conductors (common mode) and responds to the difference (differential mode). The paper's induced-EMF method is exactly this: integrate the mode's in-plane E across the junction gap.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

<div class="task-note">Problem 3 · In pairs, about 5 minutes</div>

# From the field to the coupling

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

These two qubits are 12 mm apart, and one couples six times more than the other. The coupling depends strongly on the position of a qubit.

</div>
</div>
</div>

<!--
Clock 0:21 to 0:28. Ask what happens to a qubit whose pads are stacked along y instead (Part 3 answers it).
-->

---
layout: section
part: 3
colour: green
chrome: false
---

# Coupling map

<!--
Section slide, a few seconds.
-->

---
part: 3
glow: left
clicks: 1
---

# Coupling across the qubit array

<div class="grid grid-cols-[520px_1fr] gap-9 mt-2 items-center">
<LiveT3 name="array" :step="$clicks" :height="365" alt="The floor of the box with 10 by 10 qubits. The height of a bar is the coupling of the qubit below it. With pads along x the bars are high along the left and right walls and low down the middle. After the click the pads point along y, and the bars are high along the front and back walls." />
<div>

<div class="label">Idea</div>

Over the whole array the coupling follows the $x$-derivative of the mode. It is weak along the middle and strong along the left and right walls.

$$g = A\cos\frac{\pi x}{a}\,\sin\frac{\pi y}{b},\quad \frac{A}{2\pi} = 15.6\ \text{MHz}$$

<div v-click="1">

If the qubits are turned by $90^\circ$, the map also turns by $90^\circ$.

</div>
<div class="label mt-5">Learning outcome</div>

Use the solution of a boundary value problem to predict where coupling is strong or zero.

</div>
</div>

<!--
Clock 0:28 to 0:30. Before the click, ask what changes when all qubits are turned by 90 degrees. The two dots over each bar show the direction of the pads. With the slider at 45 degrees two opposite corners are strong and the other two are weak: the difference then follows the slope along the diagonal.
A = 15.6 MHz is the value fitted to the paper's simulations (Eq. 14).
-->

---
part: 3
glow: right
clicks: 1
class: task
---

<div class="task-note">Problem 4 · In pairs, about 5 minutes</div>

# Comparison with the full simulation

<div class="grid grid-cols-[440px_1fr] gap-8 mt-1 items-start">
<LiveT3 name="few" :step="$clicks" :height="370" alt="The array of qubits from above, with three of them marked: (0,0) in the corner, (1,1), and (0,4) by the middle of the left wall. After the click all couplings appear as bars, with the values 2.41, 6.31 and 15.2 megahertz for the three." />
<div>

Qubit $(i, j)$ sits at $x = (i + \tfrac12)\cdot 3$ mm, $y = (j + \tfrac12)\cdot 3$ mm, with pads along $x$. With $A = 15.6$ MHz, find $g$ for the three qubits. Which position in the array has the largest coupling?

<div class="compact mt-3 text-[15px]">

| Qubit | $x$, $y$ (mm) | $\cos\frac{\pi x}{a}\sin\frac{\pi y}{b}$ | $g$ (MHz) |
|---|---|---|---|
| (0,0) | <span v-click="1">1.5, 1.5</span> | <span v-click="1">0.155</span> | <span v-click="1">2.41</span> |
| (1,1) | <span v-click="1">4.5, 4.5</span> | <span v-click="1">0.405</span> | <span v-click="1">6.31</span> |
| (0,4) | <span v-click="1">1.5, 13.5</span> | <span v-click="1">0.976</span> | <span v-click="1">15.2</span> |

</div>
<div v-click="1" class="say small mt-3">

The paper's full simulation gives 2.42 MHz for qubit (0,0). The largest coupling is halfway along the left and right walls. In the corners it is small, because $E_z$ is zero at the walls.

</div>
</div>
</div>

<!--
Clock 0:30 to 0:38. The figure marks the three qubits first and shows all values after the click. The largest values belong to qubits (0,4), (0,5), (9,4) and (9,5). The sign of g flips between the left and right halves; only the magnitude matters for crosstalk, but the sign matters when two paths add.
-->

---
layout: section
part: 4
colour: cyan
chrome: false
---

# Coupling strength

<!--
Section slide, a few seconds.
-->

---
part: 4
glow: right
clicks: 1
---

# Avoided crossing of two resonators

<div class="grid grid-cols-[530px_1fr] gap-9 mt-2 items-center">
<LiveT3 name="crossing" :step="$clicks" :height="365" alt="The two resonances of a qubit and a box mode, drawn against the tuning of the qubit. Without coupling the two lines cross. After the click the coupling is 10 megahertz: the two lines bend away from each other, and the smallest gap between them is 20 megahertz. Two transparent surfaces show the lines for every coupling." />
<div>

<div class="label">Idea</div>

Tune the qubit through the box mode. Without coupling the two lines cross.

<div v-click="1">

With coupling the lines do not cross, and the smallest gap between them is $2g$. This is true for any two coupled LC resonators.

</div>
<div class="label mt-5">Learning outcome</div>

Find the coupling of two resonators from their avoided crossing.

</div>
</div>

<!--
Clock 0:38 to 0:40. The bold lines are a slice through the two surfaces at the coupling of the slider. Follow the upper line from left to right: it starts as the box mode and ends as the qubit. At the smallest gap both resonators swing together, in phase on one line and in opposite phase on the other.
In the paper the qubit is tuned by sweeping the junction inductance in the simulation.
-->

---
part: 4
glow: left
clicks: 1
class: task
---

<div class="task-note">Problem 5 · In pairs, about 3 minutes</div>

# Coupling from the avoided crossing

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

The simulated avoided crossing for qubit $(1,1)$ has a minimum gap of 12.6 MHz at 6.48 GHz.

1. Find $|g|$ and compare it with your answer to Problem 4.
2. Find the coupling coefficient $k$, and give it in dB, as for crosstalk.

</div>
<div v-click="1">

$$|g| = \frac{12.6}{2} = 6.3\ \text{MHz}\quad\text{(Problem 4: 6.31 MHz)}$$

$$k = \frac{2g}{\omega} = \frac{2\times6.3}{6480} = 1.9\times10^{-3}$$

$$20\log_{10}k = -54\ \text{dB}$$

<div class="say small">

This calculation by hand agrees with a full-wave simulation to better than 1%.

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

# Assumptions of the published model

<div class="grid grid-cols-2 gap-10 mt-5">
<div>

The paper calculates $g$ in **four** ways, and the results agree within 5%:

- **Avoided crossing:** the smallest gap between the two lines (Problem 5)
- **Induced voltage:** $\int\vec{E}\cdot d\vec{l}$ across the junction gap (Part 2)
- **Energy:** the fraction of the energy of the mode that is stored in the junction
- **Impedance:** an LC circuit with the same $Z(\omega)$ as the simulation

</div>
<div>

<div class="try" text-base>

The simulated chip has **no ground-plane metal** on its surface. Are the computed couplings too large or too small for a real processor? Why?

</div>

<div v-click="1" class="say mt-4">

**Too large.** A metal ground plane forces tangential $\vec{E}$ to zero at the chip surface (Lecture 6), so the field difference between the pads is smaller. The authors state this in the paper.

</div>
<div v-click="2" class="say small mt-2">

All four methods use the same model of the chip. Their agreement confirms the calculation. The assumptions of the model need a separate check.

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

# Script for the coupling map

<div class="say small" mt-3>Have AI write a short script that computes and plots the coupling of every qubit in the array.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Write a Python script for a 30 mm square box with a 10 by 10 array of two-pad qubits at 3 mm pitch. Compute the difference in $E_z = \sin(\pi x/a)\sin(\pi y/b)$ between the pads of each qubit and plot it as a heat map, for pads along $x$ and along $y$.”

</div>
<div class="verify">

**Then verify it**

- Qubit (0,0) gives 2.4 MHz with $A = 15.6$ MHz
- With pads along $x$, the coupling is zero along the middle of the box
- Rotating the pads rotates the map by $90^\circ$

</div>
</div>

<div class="ai-foot">Copilot is available with your University account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
1 minute in class; the task itself is after the tutorial. Extension: ask which orientation each qubit should have to minimise the total coupling.
-->

---
part: 4
glow: right
---

# Summary

<div class="steps mt-4">

1. A metal enclosure is a resonant cavity. Compare $f_{110}$ with the frequencies that the circuits inside it use.
2. The voltage between two pads follows the **slope** of the field, so it is zero where the field is largest.
3. The solution of a boundary value problem shows where the coupling is strong and where it is zero.
4. The resonances of two coupled resonators do not cross. The smallest gap between them is $2g$.

</div>

<div class="skills"><b>Skills in this tutorial:</b> reading a research paper, and checking a simple model against a full simulation.</div>

<!--
Clock 0:46 to 0:50. Back to the problem: the shield couples every qubit because its lowest mode sits in band and reaches the whole chip; the coupling is largest halfway along the left and right walls.
-->

---
layout: end
chrome: false
---

<h1 class="cv-title">End of Tutorial 3</h1>

<div class="cv-sub">Reading: Molavi et al., arXiv:2609.22442, Sections I and IV</div>

<div class="cv-by cv-contact">hasan.abbas@glasgow.ac.uk</div>

---
layout: video
video: /videos/tutorial3/T3-1-BoxMode.mp4
vtitle: The lowest resonance of the package
---

# Example: field of the box mode

::right::

The box from above, with <span class="hfield">$\vec{H}$</span> in circles round the centre and the formula for the frequency.

<!--
Not part of the 50 minutes. A video of 30 seconds for revision, or a replacement for the live figure.
-->

---
layout: video
video: /videos/tutorial3/T3-2-DifferentialPickup.mp4
vtitle: Voltage between two pads in the field of the box mode
---

# Example: a qubit that moves across the box

::right::

The voltage between the pads, recorded while the qubit moves from one wall to the other.

<!--
Not part of the 50 minutes. A video of 30 seconds for revision, or a replacement for the live figure.
-->

---
layout: video
video: /videos/tutorial3/T3-3-CouplingMap.mp4
vtitle: Coupling map across the 10 by 10 qubit array
---

# Example: from the mode to the coupling map

::right::

The derivative of the mode gives the map, here for pads along $y$.

<!--
Not part of the 50 minutes. A video of 30 seconds for revision, or a replacement for the live figure.
-->

---
layout: video
video: /videos/tutorial3/T3-4-AvoidedCrossing.mp4
vtitle: Avoided crossing of the qubit and the box mode
---

# Example: tuning a qubit through the box mode

::right::

The gap of 12.6 MHz of qubit (1,1), as in Problem 5.

<!--
Not part of the 50 minutes. A video of 30 seconds for revision, or a replacement for the live figure.
-->

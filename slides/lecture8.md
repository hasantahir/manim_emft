---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 8: The Smith chart and matching'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 8: the Smith chart and impedance matching,
  used to match a 2.4 GHz radio to its antenna.
  Hasan T Abbas, University of Glasgow.
block: 5
text: large
parts: ['The Smith chart', 'Reading the chart and adding components', 'Matching networks']
topics:
  - ["mapping of the impedance plane", "circles of constant resistance and reactance"]
  - ["reading a load of 60 + j30 Ω", "effect of series and parallel components"]
  - ["two solutions for the antenna", "response at the harmonics", "impedance along a transmission line", "matching with a line and a stub", "design of a network that filters", "limit of the bandwidth"]
board: "the circles of constant resistance, and the component values of the network."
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
exportFilename: ENG3023-Lecture-8-Smith-Chart-Matching
layout: cover
figure: figures/lecture8/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Does an antenna accept all the power sent to it?</h1>

<div class="cv-sub">Lecture 8: The Smith chart and matching</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering, University of Glasgow<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The example of this lecture is the 2.4 GHz radio of the product. Its antenna reflects 38 percent of the power, and we design a network of two components to match it.
- 0:00 to 0:03  Learning outcomes, outline and introduction.
- 0:03 to 0:09  Part 1, The Smith chart: Mapping of the impedance plane; circles of constant resistance and reactance.
- 0:09 to 0:19  Part 2, Reading the chart and adding components: Reading a load of 60 + j30 Ω; effect of series and parallel components.
- 0:19 to 0:49  Part 3, Matching networks: Two solutions for the antenna; response at the harmonics; impedance along a transmission line; matching with a line and a stub; design of a network that filters; limit of the bandwidth.
- 0:49 to 0:50  Next lecture, and questions.
On the board: the circles of constant resistance, and the component values of the network. The sheet "Board notes" has the lines to write.
Bring blank Smith charts, or ask students to bring the printed handout. Tutorial 2 continues with worked problems.
Two parts have no single answer: the design of a network that also filters, and the discussion of the bandwidth. Let students speak first, and ask for the calculation behind each statement.
-->

---
glow: left
---

# Learning outcomes

After this lecture you will be able to:

<div class="outcomes">

- Explain how the Smith chart relates impedance and reflection coefficient
- Read the reflection coefficient, the return loss, the voltage standing wave ratio (VSWR) and the admittance from the chart
- Design a matching network of two components, and compare designs at the harmonics
- Match a load with a length of line and a stub
- State the limit of the bandwidth of a passive network, and its assumptions

</div>

<!--
Clock 0:00 to 0:01 (1 min), for this slide and the next one.
Start with the question in the title of the lecture: ask for a show of hands, and do not give the answer yet. The summary answers it.
Read the outcomes aloud. The summary at the end returns to them.
-->

---
glow: right
---

# Outline

<Outline />

<!--
Within the first minutes. Name the three parts, and tell students which derivations are written on the board, so that they have paper ready.
-->

---
glow: right
clicks: 1
class: task
---

<div class="task-note">On your own, 1 minute</div>

# Exercise: reflected power at the antenna

<div class="mt-2">
<img :src="'figures/lecture8/mismatch-question.svg'" v-show="!($nav.isPrintMode || $clicks >= 1)" class="fig" style="height: 200px" alt="A 2.4 GHz radio with 50 ohm output impedance feeds an antenna of 20 plus j40 ohm through a 50 ohm cable. A part of the power is reflected and the rest is radiated. The two fractions are not given.">
<img :src="'figures/lecture8/mismatch.svg'" v-show="$nav.isPrintMode || $clicks >= 1" class="fig" style="height: 200px" alt="The same radio and antenna. Of the power that arrives, 38 percent is reflected and 62 percent is radiated.">
</div>

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-4 items-center">
<div class="try">

Calculate $|\Gamma|^2$ for this antenna:

$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}$$

</div>
<div v-click="1">

$|\Gamma| = \left|\dfrac{-30 + j40}{70 + j40}\right| = \dfrac{50}{80.6} = 0.62$

$|\Gamma|^2 =$ $38\%$ of the power is reflected.

</div>
</div>

<!--
Clock 0:01 to 0:03 (2 min).
The reflection coefficient has the same form as in Lecture 6, with the impedances of the cable and of the antenna.
Reflected power is also an EMC topic: it changes the load of the power amplifier, which can raise its harmonics.
The figure assumes an antenna without loss, so all the power that it accepts is radiated.
Other names for the same mismatch: VSWR 4.3, return loss 4.1 dB.
Then say why the lecture uses inductors, capacitors and lines: a resistor of 30 ohm in series could also remove the reflection, but it would turn 60 percent of the power into heat. The other three dissipate almost nothing.
-->

---
layout: section
part: 1
colour: green
chrome: false
---

# The Smith chart

<!--
Section slide, a few seconds. Where the circles come from, and what each region means.
-->

---
part: 1
glow: left
clicks: 2
---

# Mapping of the impedance plane

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-start">
<Live8 name="sphere" :step="$clicks" :height="380" alt="The half-plane of all impedances with a positive resistance, with straight lines of constant resistance and reactance. After the first click the plane is folded onto a sphere, and infinity becomes one point at its top. After the second click the sphere turns by 90 degrees and becomes flat again: the straight lines are now the circles of the Smith chart. The short circuit is on the left, the matched load in the centre and the open circuit on the right." />
<div class="math">

$$z = \frac{Z}{Z_0} = r + jx, \qquad \Gamma = \frac{z - 1}{z + 1}$$

All loads with $r \ge 0$ lie in an **infinite half-plane**.

<div v-click="1" class="mt-4">

**Fold it onto a sphere:** infinity becomes one point.

</div>
<div v-click="2" class="mt-4">

**Turn the sphere by $90°$** and look from the top: the half-plane fits into the circle $|\Gamma| = 1$.

The colour is the fraction of the power that the load accepts, $1 - |\Gamma|^2$. The match is in the centre.

</div>
</div>
</div>

<!--
Clock 0:03 to 0:05 (2 min).
Give the handout with the chart out now.
Step 0: a point in the half-plane is a load. The straight lines are constant r and constant x. A short circuit is at 0, a matched load at 1, and an open circuit is infinitely far away in every direction.
Click 1: along the lines to the top of the sphere, every point of the plane gets a place on the sphere. The open circuit is now one point, like the short circuit.
Click 2: the sphere turns, so that the matched load is at the bottom, and we look from the top. With the slider you can stop at any moment and follow one line.
This is exactly the formula for Gamma. The map is conformal: angles do not change, so the two sets of circles still cross at right angles. Circles and lines on a sphere become circles or lines in the plane, so every curve on the chart is a circle.
Upper half: inductive. Lower half: capacitive. A real part r above zero absorbs power, which means that the magnitude of Gamma is below 1.
-->

---
part: 1
glow: left
clicks: 3
---

# Circles of constant resistance and reactance

<div class="grid grid-cols-[410px_1fr] gap-9 mt-1 items-start">
<Live8 name="sphere" :step="2" bare small :height="375" alt="The Smith chart with circles of constant resistance in blue, all through the right end of the chart, and arcs of constant reactance in white." />
<div>

Write $z = r + jx$ and $\Gamma = u + jv$.

<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$r + jx = \frac{1 + \Gamma}{1 - \Gamma} = \frac{(1 + u) + jv}{(1 - u) - jv}$$

</div>
<div class="dwhy">

**1. Solve for $z$**, then multiply by the complex conjugate

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$r = \frac{1 - u^2 - v^2}{(1-u)^2 + v^2}, \qquad x = \frac{2v}{(1-u)^2 + v^2}$$

</div>
<div class="dwhy">

**2. Separate** the real and the imaginary part

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\begin{aligned}\left(u - \tfrac{r}{1+r}\right)^2 + v^2 &= \left(\tfrac{1}{1+r}\right)^2 \\[4pt] (u - 1)^2 + \left(v - \tfrac{1}{x}\right)^2 &= \left(\tfrac{1}{x}\right)^2\end{aligned}$$

</div>
<div class="dwhy">

**3. Complete the square:** one circle for each $r$, one for each $x$

</div>
</div>
</div>

</div>
</div>

<!--
Clock 0:05 to 0:09 (4 min).
On the board (4 min): lines 1 and 2 are on the slide. Write line 3 for r in full: multiply out, collect the terms in u, divide by 1 + r and complete the square. Then draw the circle for r = 1: centre 0.5, radius 0.5.
The circles for x follow in the same way and are in the handout.
The Smith chart is only a graph of the reflection coefficient, with the impedance written on it.
Every step is in the handout, section 6.1.
Check: the circle r = 1 has its centre at 0.5 and radius 0.5, so it passes through the centre of the chart. It is the one that we use for matching.
Reading: Paul et al. Ch. 4, sections 4.4 and 4.5.
-->

---
layout: section
part: 2
colour: cyan
chrome: false
---

# Reading the chart and adding components

<!--
Section slide, a few seconds. How to read a load, and how components move the point.
-->

---
part: 2
glow: right
---

# Reading the chart: a load of 60 + j30 Ω

<div class="grid grid-cols-[1fr_1.15fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture8/smith-read.svg'" class="fig" style="height: 310px" alt="Normalised load z = 1.2 + j0.6 plotted on the Smith chart showing radius |Gamma| = 0.28 at 56 degrees and dashed circle crossing the real axis at VSWR = 1.77.">
</div>
<div>

$z = 1.2 + j0.6$

- **Reflection:** the radius, $|\Gamma| = 0.28$
- **Voltage standing wave ratio (VSWR):** follow the circle to the right, $1.77$. It is the largest voltage on the line divided by the smallest.
- **Return loss:** $-20\log_{10}|\Gamma| = 11.1\ \text{dB}$

<div class="dcheck mt-4">

**Admittance** $y = 1/z$ is the point opposite the centre, at $-\Gamma$.

</div>
</div>
</div>

<!--
Clock 0:09 to 0:12 (3 min).
Students plot the point on their own chart first, then we read the three values together. 7.7 percent of the power is reflected.
VSWR is (1 + |Gamma|) / (1 - |Gamma|).
Then read our antenna, 0.4 + j0.8, in the same way: |Gamma| 0.62, VSWR 4.3, return loss 4.1 dB.
Replacing Gamma by minus Gamma turns the fraction (1 + Gamma)/(1 - Gamma) upside down. That is the whole proof for the admittance.
-->

---
part: 2
glow: left
clicks: 2
class: task
---

# Experiment: capacitor in parallel with a resistor

<div class="grid grid-cols-[0.78fr_1.25fr] gap-10 mt-3 items-center">
<SmithMove :start="[4, 0]" :moves="[{ k: 'b', d: 0.433, t: 'C' }, { k: 'x', d: 1.732, t: 'L' }]" :step="$clicks" name="200 Ω" label="Smith chart with a 200 ohm resistor at r = 4 on the right. A parallel capacitor moves the point down along the circle of constant conductance 0.25 to the circle r = 1. A series inductor then moves it up along r = 1 to the centre." />
<div>

The analyser shows a $200\ \Omega$ resistor. We add a capacitor in parallel. **The point moves**

<div class="mt-2">
<Predict :mono="false" :options="['up', 'down, constant r', 'down, constant g']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>

<div class="try mt-4" text-base>

**Write down:** &nbsp; R ______ &nbsp; R, C ______ &nbsp; R, C, L ______ Ω

</div>
<div v-click="1" class="mt-3" text-lg>

A parallel component changes only $b$ in $y = g + jb$.

</div>
</div>
</div>

<!--
Clock 0:12 to 0:18 (6 min).
Poll first (1 min). If 30 to 70 percent choose C, give a minute with a neighbour and repeat the poll. Then connect the capacitor. Click once for the capacitor and once more for the inductor.
Kit: NanoVNA with NanoVNA-Saver on the projector, sweep 1 to 30 MHz, calibrated at the end of the cable; board with 200 ohm, 150 pF, and 1.2 uH plus 100 nH in series.
Expected at 10 MHz: 200 ohm; then 44 - j83 ohm with the capacitor; then 44 - j1 ohm with the inductor, a return loss of about 24 dB. The figure shows the ideal values, 138 pF and 1.38 uH.
Optional start: a 1 m open cable from 1 to 100 MHz makes one clockwise turn.
-->

---
part: 2
glow: right
---

# Effect of series and parallel components

<div class="mt-5">

| | In series | In parallel |
|---|---|---|
| **Inductor** | Moves up on a circle of constant $r$ | Moves up on a circle of constant $g$ |
| **Capacitor** | Moves down on a circle of constant $r$ | Moves down on a circle of constant $g$ |

</div>

<div class="mt-8">

**Matching with two components**

1. Move the load onto the circle $r = 1$ or $g = 1$.
2. Move along this circle to the centre.

</div>

<div class="small mt-6">

Textbooks and network analysers often call a component in parallel a **shunt** component.

</div>

<!--
Clock 0:18 to 0:19 (1 min).
The experiment has shown the right column. Series components change z: plus j omega L / Z0, or minus j / (omega C Z0). Parallel components change y: plus j omega C Z0, or minus j Z0 / (omega L).
The slides, the handout and Tutorial 2 say "in parallel". Students will read "shunt" in Pozar and on the network analyser.
-->

---
layout: section
part: 3
colour: yellow
chrome: false
---

# Matching networks

<!--
Section slide, a few seconds. The design of a network for our 2.4 GHz antenna.
-->

---
part: 3
glow: left
clicks: 3
---

# Matching network: first solution

<div class="grid grid-cols-[0.8fr_1.3fr] gap-9 mt-2 items-center">
<SmithMove :start="[0.4, 0.8]" :moves="[{ k: 'b', d: 1.5, t: 'C' }, { k: 'x', d: 1, t: 'L' }]" :step="$clicks - 1" label="Smith chart with the antenna at 0.4 + j0.8. A parallel capacitor moves the point along the circle g = 0.5 to 1 - j1 on the circle r = 1. A series inductor then moves it along r = 1 to the centre." />
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$z_L = 0.4 + j0.8 \;\implies\; y_L = 0.5 - j1$$

</div>
<div class="dwhy">

**1. The antenna** has $g = 0.5$, below $1$: start in parallel

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\Delta b = +1.5 \;\implies\; C = \frac{1.5}{\omega Z_0} = 1.99\ \text{pF}$$

</div>
<div class="dwhy">

**2. Capacitor in parallel:** along $g = 0.5$ to $z = 1 - j1$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\Delta x = +1 \;\implies\; L = \frac{Z_0}{\omega} = 3.32\ \text{nH}$$

</div>
<div class="dwhy">

**3. Inductor in series:** along $r = 1$ to the centre

</div>
</div>
</div>
</div>

<!--
Clock 0:19 to 0:25 (6 min).
On the board (6 min): the chart is on the screen, the numbers are on the board. (1) y = 1/z = (0.4 - j0.8) / 0.8 = 0.5 - j1. (2) The step in b from -1 to +0.5, and C = 1.5 / (omega Z0). (3) The step in x from -1 to 0, and L = Z0 / omega.
Students move the point on their own chart. Click after each line.
Students follow on their own chart. The point moves with each click.
omega at 2.4 GHz is 1.51e10 rad/s. The nearest standard values are 2.0 pF and 3.3 nH, both available as 0402 parts.
Where do the circles cross? On r = 1 the conductance is 1/(1 + x squared). It is 0.5 for x = 1 and for x = -1. So there are two crossings, and two solutions.
Why the parallel component is next to the antenna: the antenna is outside the circle r = 1 and its conductance is below 1, so a circle of constant g reaches r = 1.
-->

---
part: 3
glow: right
clicks: 3
class: task
---

<div class="task-note">In pairs, 2 minutes</div>

# Exercise: second solution

<div class="grid grid-cols-[0.8fr_1.3fr] gap-9 mt-2 items-center">
<SmithMove :start="[0.4, 0.8]" :moves="[{ k: 'b', d: 0.5, t: 'C', inside: true }, { k: 'x', d: -1, t: 'C', inside: true }]" :step="$clicks - 1" label="Smith chart with the antenna at 0.4 + j0.8. A small parallel capacitor moves the point along the circle g = 0.5 to 1 + j1. A series capacitor then moves it down along r = 1 to the centre." />
<div>
<div class="try">

The circle $g = 0.5$ also meets $r = 1$ at $z = 1 + j1$, where $y = 0.5 - j0.5$.

**1.** Which $\Delta b$ brings the antenna there?

**2.** Which $\Delta x$ then leads to the centre?

**3.** Name both components.

</div>
<div v-click="1" class="mt-4">

$\Delta b = +0.5$, a capacitor of $0.66\ \text{pF}$ in parallel

$\Delta x = -1$, a capacitor of $1.33\ \text{pF}$ in series

</div>
</div>
</div>

<!--
Clock 0:25 to 0:28 (3 min): 2 in pairs, 1 together.
First click: the answers. Second and third click: the two moves on the chart.
0.5 / (omega Z0) is 0.66 pF. For the series capacitor, 1 / (omega Z0) is 1.33 pF.
Both networks remove the reflection at 2.4 GHz. They differ at other frequencies, and that decides which one we choose.
-->

---
part: 3
glow: left
clicks: 1
class: task
---

# Response of the two networks at the harmonics

<div class="grid grid-cols-[1.25fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture8/match-response.svg'" class="fig" style="height: 320px" alt="Power at the antenna against frequency from 1 to 8 GHz. Both networks deliver all power at 2.4 GHz. At the harmonics 4.8 and 7.2 GHz, solution 1 delivers 15 and 27 dB less, solution 2 only 5 and 11 dB less.">
</div>
<div>

The transmitter also produces $4.8$ and $7.2\ \text{GHz}$. The network should attenuate them. **Compare the two solutions.**

<div v-click="1" class="mt-4">

| At $4.8\ \text{GHz}$ | |
|---|---|
| **Solution 1**, C and L | $-15.5\ \text{dB}$ |
| **Solution 2**, C and C | $-5\ \text{dB}$ |

Solution 1 also works as an EMC filter.

</div>
</div>
</div>

<!--
Clock 0:28 to 0:30 (2 min).
Give them a minute with the graph before the click.
Solution 1 is a low-pass filter. At 7.2 GHz it gives 27 dB, the other one 11 dB.
Both networks have a return loss better than 10 dB over more than 800 MHz, much more than the 83.5 MHz of the Wi-Fi band. The bandwidth does not decide here.
Solution 2 has one advantage: its series capacitor blocks a DC voltage.
The calculation assumes that the antenna is 20 ohm in series with 2.65 nH at every frequency. A real antenna is more complicated, so this must be measured.
Reading: Sevgi (2017) sections 4.8 and 10.7.4.
-->

---
part: 3
glow: right
clicks: 2
---

# Impedance along a transmission line

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-center">
<Live8 name="line" :step="$clicks" :height="375" alt="A Smith chart stands across a line from the transmitter to the antenna and can be moved along the line. The reflection coefficient is an arrow on the chart. As the chart moves away from the antenna, the arrow turns clockwise and its tip draws a helix round the line. After 9 millimetres the impedance is 213 ohms, and after 34 millimetres, half a wavelength, it is 20 plus j40 ohms again." />
<div>

The wave travels to the antenna **and back**, so its phase changes by $2\beta d$. The magnitude of $\Gamma$ does not change.

- $\lambda/2$: one full turn
- $\lambda/4$: half a turn, $z \to 1/z$

<div v-click="1" class="dcheck mt-4">

After $9\ \text{mm}$ of trace the impedance is $213\ \Omega$. Place the network **at the antenna**.

</div>
<div v-click="2" class="mt-4">

After $34\ \text{mm}$, half a wavelength, it is $20 + j40\ \Omega$ **again**.

</div>
</div>
</div>

<!--
Clock 0:30 to 0:32 (2 min).
A longer line changes the phase of the reflection, not its size. The next slide uses this for a match without components.
The chart stands across the line, and we look from the transmitter to the antenna. Move it with the slider: the arrow turns, and its length stays the same. The tip draws a helix. Clockwise is towards the transmitter. The full circle is half a wavelength, 34 mm of trace here.
Physical meaning: at 9 mm the incident and the reflected voltage are in phase, so the voltage is large, the current is small, and the ratio is 213 ohm.
Numbers: the wavelength on the board is about 68 mm (a 50 ohm trace is wide, with an effective permittivity of about 3.3). The antenna is at 97 degrees on the chart. 97/720 of 68 mm is 9.2 mm, and there the point is on the real axis at 50 x 4.27 = 213 ohm.
Quarter-wave transformer: a line of impedance sqrt(Z1 Z2) matches Z1 to Z2. From 213 ohm to 50 ohm it needs 103 ohm.
Measurement: a network analyser at the end of a cable sees the turned impedance. Calibrate at the connector of the antenna.
-->

---
part: 3
glow: right
clicks: 3
---

# Matching with a line and a stub

<div class="grid grid-cols-[0.72fr_1.38fr] gap-9 mt-2 items-center">
<SmithMove :start="[0.4, 0.8]" :moves="[{ k: 'd', d: 0.31313, t: 'line' }, { k: 'b', d: -1.5811, t: 'stub', inside: true }]" :step="$clicks" label="Smith chart with the antenna at 0.4 + j0.8. A line of 0.313 wavelengths moves the point clockwise on the circle of constant reflection coefficient 0.62 to the circle g = 1. A shorted stub in parallel then moves it along g = 1 to the centre." />
<div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$d = 0.313\,\lambda = 21\ \text{mm} \;\implies\; y = 1 + j1.58$$

</div>
<div class="dwhy">

**1. Line:** clockwise, until the point is on the circle $g = 1$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$-\cot\beta\ell = -1.58 \;\implies\; \ell = 0.090\,\lambda = 6\ \text{mm}$$

</div>
<div class="dwhy">

**2. Stub in parallel,** with a shorted end: along $g = 1$ to the centre

</div>
</div>
</div>
<div v-click="3" class="rows-ten mt-4">

| Match | Band below $-10\ \text{dB}$ | At $4.8\ \text{GHz}$ |
|---|---|---|
| $2\ \text{pF}$ and $3.3\ \text{nH}$ | $820\ \text{MHz}$ | $-15.5\ \text{dB}$ |
| Line $21\ \text{mm}$, shorted stub $6\ \text{mm}$ | $290\ \text{MHz}$ | $-4\ \text{dB}$ |
| Line $31\ \text{mm}$, **open** stub $11\ \text{mm}$ | $210\ \text{MHz}$ | $-10\ \text{dB}$ |

</div>
</div>
</div>

<!--
Clock 0:32 to 0:35 (3 min).
Students follow on their own chart: first round the centre, then along the circle g = 1. One click for each move.
Where is the circle g = 1? It is the circle r = 1 mirrored to the left half, because y is the point opposite z.
The value 1.58: on the circle g = 1 the magnitude of Gamma is |b| / sqrt(4 + b squared). With 0.62 this gives b = +1.58 or -1.58. So there are two crossings, and two solutions, as before.
A stub is a short piece of line in parallel. Its input is a pure susceptance: -cot(beta l) with a shorted end, tan(beta l) with an open end.
Third click: the second crossing is at y = 1 - j1.58, after 0.457 wavelengths. There b must rise by 1.58, which an open stub of 0.160 wavelengths gives. It needs no via to ground.
The wavelength on the board is 68 mm, as on the last slide.
Tutorial 2 measures a match of this kind, with two coaxial cables and the network analyser of the experiment.
Compare the rows. The stub costs nothing to buy, but a longer line gives a narrower band. All three are wider than the 83.5 MHz of the Wi-Fi band. A shorter total length is one reason to prefer the shorted stub.
The table uses the same antenna model as before, 20 ohm in series with 2.65 nH, and lines without losses.
At several gigahertz small inductors no longer behave as inductors (Lecture 3), so a printed match becomes the usual choice.
Reading: Pozar, sections 5.1 and 5.2.
-->

---
part: 3
glow: left
class: task
---

<div class="task-note">Design, in pairs, 4 minutes</div>

# Design task: a match that also filters

<div class="grid grid-cols-[1.12fr_1fr] gap-11 mt-3 items-start">
<div text-lg>

Another antenna has $60 + j30\ \Omega$ at $2.4\ \text{GHz}$. The usual network is $1.1\ \text{pF}$ in parallel and $2.3\ \text{nH}$ in series. It matches, but it attenuates the harmonic at $4.8\ \text{GHz}$ by only $3\ \text{dB}$.

**Design a network** that matches at $2.4\ \text{GHz}$ and attenuates $4.8\ \text{GHz}$ by at least $15\ \text{dB}$.

**Given:** an open stub of length $\lambda/8$ has $b = 50\ \Omega/Z_{\text{stub}}$. An open stub of length $\lambda/4$ is a short circuit at its input.

</div>
<div class="try" text-lg>

**Write down**

**1.** the circuit, with the antenna on the right

**2.** what each component does at $2.4$ and at $4.8\ \text{GHz}$

**3.** one disadvantage

**4.** the assumption that you would test first

<div class="mt-6">

**Ways to begin:** use three components, or find a circuit that is a capacitor at $2.4\ \text{GHz}$ and a short circuit at $4.8\ \text{GHz}$.

</div>
</div>
</div>

<!--
Clock 0:35 to 0:40 (5 min): 1 to explain, 4 in pairs.
There is no single answer. Accept any design that has a calculation or a clear reason. The exact component values are not needed here.
The first antenna gave 15.5 dB because its network needed large steps on the chart. This antenna is closer to the centre, so the steps are smaller and the filter is weaker.
Walk round and look for designs that differ. Choose three for the board: one with three components, one with a resonance, and one with a stub.
If a pair is stuck: a component that is a capacitor at 2.4 GHz can be a short circuit at 4.8 GHz. What do you put in series with a capacitor for that?
-->

---
part: 3
glow: right
clicks: 2
---

# Comparison of designs

<div class="rows-ten mt-3">

| | Network, beginning at the antenna | At $4.8\ \text{GHz}$ | Disadvantage |
|---|---|---|---|
| **1** | $1.1\ \text{pF}$ in parallel, $2.3\ \text{nH}$ in series | $3\ \text{dB}$ | Not sufficient |
| **2** | $24\ \text{nH}$ in parallel, $1.9\ \text{pF}$ in series | $1\ \text{dB}$ | Passes harmonics |
| **3** | $1.9\ \text{pF}$ in parallel, $3.8\ \text{nH}$ in series, $1.6\ \text{pF}$ in parallel | $18\ \text{dB}$ | Narrower band |
| **4** | $0.8\ \text{pF}$ and $1.4\ \text{nH}$ as one branch in parallel, $2.3\ \text{nH}$ in series | About $25\ \text{dB}$ | Needs exact values |
| **5** | Open stub of $62\ \Omega$ and $8.5\ \text{mm}$, $2.3\ \text{nH}$ in series | About $25\ \text{dB}$ | Space on the board |

</div>

<div v-click="1" class="mt-3" text-lg>

**From the chart:** all five end at the centre at $2.4\ \text{GHz}$, and the chart shows this frequency only. The attenuation at $4.8\ \text{GHz}$ is a **second requirement**, so the designer must be able to choose one more value.

</div>
<div v-click="2" class="mt-2" text-lg>

**To discuss:** design 5 needs only one component. Why could it still be the most expensive?

</div>

<!--
Clock 0:40 to 0:43 (3 min).
Start with the designs on the board, and use the table to compare them. These are examples, not the answers.
Design 4: 0.8 pF and 1.4 nH in series resonate at 4.8 GHz and are a short circuit there. At 2.4 GHz the branch acts as 1.1 pF.
Design 5: the stub is one eighth of a wavelength long at 2.4 GHz and acts as 1.1 pF. At 4.8 GHz it is a quarter wavelength long and is a short circuit.
Without losses and with exact values, designs 4 and 5 stop 4.8 GHz completely. The table shows about what is left with an error of 3 to 5 percent in the values and with usual losses. At 7.2 GHz both give only 12 to 14 dB.
To discuss: 8.5 mm of board has a price too, a stub cannot be changed after production, and it can radiate.
Ask for one sentence of reflection: which part of your design came from the chart, and which part did not?
-->

---
part: 3
glow: left
clicks: 1
class: task
---

<div class="task-note">In pairs, 2 minutes</div>

# Discussion: the bandwidth of a matching network

<div class="grid grid-cols-[1fr_1.12fr] gap-11 mt-3 items-start">
<div text-lg>

A match is exact at one frequency only. For a passive network, Bode and Fano derived a limit:

$$\frac{\Delta f}{f_0} \le \frac{\pi}{Q\,\ln(1/|\Gamma|)}$$

**1.** A small antenna at $30\ \text{MHz}$ has $Q = 100$. We accept $|\Gamma| = 0.32$, or $-10\ \text{dB}$. Find $\Delta f$.

<div v-click="1" class="ans">

$\Delta f \le 30\ \text{MHz} \times 0.027 =$ $0.8\ \text{MHz}$

</div>
</div>
<div text-lg>

**2.** Two engineers need $8\ \text{MHz}$.

**Engineer A:** the limit is a proof. No network can do this, so we need a larger antenna.

**Engineer B:** the proof assumes a **passive network that does not change with time**. An active or a switched network does not have to obey it.

Which statement can you support? Write your **claim**, a **reason**, and one **disadvantage** of this solution.

</div>
</div>

<div class="footnote mt-3">

S. E. Sussman-Fort and R. M. Rudish, *IEEE Trans. Antennas Propag.* 57, 2230 (2009)

</div>

<!--
Clock 0:43 to 0:46 (3 min): 2 in pairs, 1 to collect the claims.
Click after about one minute. The natural logarithm of 1/0.316 is 1.15.
Q is the ratio of reactance to resistance here. An antenna that is much smaller than the wavelength has a high Q. Our antenna at 2.4 GHz has a Q of 2, so it has no such problem.
Both statements are correct within their conditions. The question is which condition can be given up, and with which disadvantage.
Disadvantages to listen for: power supply, noise, stability, distortion, cost, and new frequencies.
Collect one argument for each statement before the next slide.
-->

---
part: 3
glow: right
clicks: 1
---

# Networks that change with time

<div class="mt-4" text-lg>

The limit is valid only under its **assumptions**. Engineer A keeps the assumptions and changes the antenna. Engineer B keeps the antenna and gives up one assumption.

</div>
<div class="rows-ten mt-3">

| Without the assumption | Method | Disadvantage |
|---|---|---|
| Passive | Transistors that act as a negative capacitor | Noise, possible oscillation |
| Constant in time | A component changes periodically | A second source, new frequencies |

</div>
<div class="mt-4" text-lg>

**In research:** Li, Mekawy and Alù calculated a network that changes periodically. For a small loop antenna the bandwidth is $11.3\ \text{MHz}$, and $2.7\ \text{MHz}$ with a passive network.

</div>
<div v-click="1" class="mt-4" text-lg>

**Open point:** the paper contains calculations and simulations, and no value for the noise. The new frequencies are also emissions. **What would you measure first?**

</div>

<div class="footnote mt-3">

H. Li, A. Mekawy and A. Alù, *Phys. Rev. Lett.* 123, 164102 (2019)

</div>

<!--
Clock 0:46 to 0:48 (2 min).
Return to both statements. The limit of Bode and Fano is not wrong, and it is not broken. It does not apply when one assumption is missing.
Sussman-Fort and Rudish built active networks of the first kind and measured them with small antennas.
A component that changes at one frequency mixes with the signal and produces sums and differences of the two. For an EMC engineer this is the first question.
Click for the open point. Good answers: the noise of the receiver with and without the network, the spectrum round the signal, or the stability with a real antenna near a person.
-->

---
part: 3
glow: right
---

# Summary

<div class="answer">

**Does an antenna accept all the power sent to it?** No. Our antenna reflects $38\%$ of the power if there is no matching network.

</div>

<div class="recap">

| Part | Main result |
|---|---|
| The Smith chart | The chart shows the reflection coefficient $\Gamma$ and the impedance $z$ together. The match is at the centre. |
| Reading the chart and adding components | The distance from the centre is $\lvert\Gamma\rvert$. An inductor moves the point up, and a capacitor moves it down. |
| Matching networks | A capacitor of $2\ \text{pF}$ and an inductor of $3.3\ \text{nH}$, placed next to the antenna, remove the reflection at $2.4\ \text{GHz}$. A line of $21\ \text{mm}$ and a shorted stub of $6\ \text{mm}$ also remove it. |

</div>

<!--
Clock 0:48 to 0:49 (1 min).
Return to the question in the title of the lecture and ask for the answer. Go through the three rows, then ask which learning outcome needs more practice.
Ask one student to describe the design in two sentences: which circle first, which circle second?
The reflection is zero only for ideal components, and only at 2.4 GHz.
The antenna radiates on purpose. Lecture 9 calculates the field that the board radiates without intention.
-->

---
layout: end
chrome: false
---

<h1 class="cv-title">Next lecture</h1>

<div class="cv-sub">Lecture 9: Does every current radiate?</div>

<div class="cv-by">Antennas I, radiation, after Tutorial 2</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
-->

---
glow: left
clicks: 1
---

# Options for removing the reflection

<div class="grid grid-cols-[1fr_1.2fr] gap-12 mt-8 items-start">
<div>
<Predict :mono="false" :options="['a resistor', 'a longer cable', 'L and C']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div v-click="1">

**Resistor:** it removes the reflection, but turns $60\%$ of the power into heat.

**Longer cable:** only the phase of the reflection changes.

**Inductor and capacitor:** they remove the reflection and dissipate almost no power.

</div>
</div>

<!--
Not part of the 50 minutes. A poll for a lecture that ends early, or for students at home.
Poll by show of hands, then discuss the resistor: 30 ohm in series, with a capacitor to cancel the +j40, would remove the reflection. But then 60 percent of the power heats the resistor, and only 40 percent is radiated. That is less than the 62 percent without the resistor.
The rest of the lecture selects the values of L and C. The Smith chart shows it without long calculations.
-->

---
glow: left
---

# Regions of the chart

<div class="grid grid-cols-[1.05fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture8/smith-chart.svg'" class="fig" style="height: 330px" alt="Smith chart showing constant resistance circles r = 0.2 to 5, constant reactance arcs +/- j0.2 to j5, short circuit at left, match at centre, open circuit at right.">
</div>
<div>

The distance from the centre is $|\Gamma|$.

- **Upper half:** inductive
- **Lower half:** capacitive
- **Horizontal line:** a pure resistance
- **Outer circle (rim):** all power is reflected

<div class="lab mt-5">

**Lab 2:** a network analyser measures $\Gamma$ and shows it on this chart.

</div>
</div>
</div>

<!--
Not part of the 50 minutes. For students to read at home, with the chart of the handout.
Give the handout out now. Ask students to mark the short circuit, the open circuit, the match, and our antenna at 0.4 + j0.8.
The network analyser calls Gamma "S11" (Sevgi, section 4.8). At radio frequencies we measure reflection and not voltage and current, because a true open or short circuit is hard to make: an open end radiates and a short has inductance.
-->

---
part: 3
glow: right
clicks: 3
class: exam
---

<div class="task-note">Exam practice, Section B, 10 marks</div>

# Review question: matching

<div class="try mt-3" text-base>

A resistive load $Z_L = 100\ \Omega$ is connected to a coaxial cable with $Z_0 = 50\ \Omega$. The frequency is $500\ \text{MHz}$. **(a)** Calculate $\Gamma_L$, the VSWR and the return loss in dB. *(4 marks)* **(b)** Design a matching network with a capacitor $C_p$ in parallel with the load and an inductor $L_s$ in series. *(6 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$z_L = 2.0 \;\Rightarrow\; \Gamma_L = \frac{2-1}{2+1} = \mathbf{\frac{1}{3}}, \quad \text{VSWR} = \mathbf{2.0}, \quad \text{return loss} = \mathbf{9.5\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) Reflection at the load:** $|\Gamma_L|^2 = 1/9$, so $11.1\%$ of the power is reflected *(4 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$y_L = 0.5 \;\xrightarrow{\;\Delta b = +0.5\;}\; y_1 = 0.5 + j0.5 \iff z_1 = 1 - j1 \;\xrightarrow{\;\Delta x = +1\;}\; z = 1$$

</div>
<div class="dwhy">

**(b) Smith chart path:** follow $g = 0.5$ to $r = 1$ at $1 - j1$, then cancel $-j1$ with $+j1$ *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**Component values ($\omega = 2\pi\cdot 500\ \text{MHz}$):** $C_p = \dfrac{0.5}{\omega Z_0} = \mathbf{3.18\ \text{pF}}$, $L_s = \dfrac{Z_0}{\omega} = \mathbf{15.9\ \text{nH}}$ *(3 marks)*. Because $r_L = 2 > 1$, the component in **parallel** is next to the load.

</div>
</div>

<div class="reading mt-3">

**Before Lecture 9:** Tutorial 2 and this question. **Reading:** Paul et al. (3rd ed.) Ch. 4 §4.4–4.5, Ch. 7 §7.4.5; Ott (2009) §5.6; Sevgi (2017) §4.8, §10.7.4.

</div>

<!--
Not part of the 50 minutes.
-->

---
part: 3
glow: bottom
glowOpacity: 0
---

# Matching at 2.4 GHz

<Notebook name="l8_smith_match" params="R=20&X=40&f0=2.4" poster="l8_smith_match-l8" title="Smith chart matching of 20 + j40 ohm at 2.4 GHz" />

<!--
Not part of the 50 minutes.
For questions, for a lecture that ends early, or for students at home.
It opens with the antenna of this lecture, 20 + j40 ohm at 2.4 GHz, and the first network almost matched: 2 pF in parallel and 3 nH in series. Set the inductor to 3.3 nH to reach the centre.
Then change the second element to a series capacitor and design the other network: 0.66 pF in parallel and 1.33 pF in series. Compare the bandwidth of the two on the right.
Click into the notebook to use it. PageDown and PageUp still change slides, and Escape returns to the slides. Python starts one slide earlier. The first start needs the internet and takes 10 to 20 seconds. Without internet: marimo run notebooks/l8_smith_match.py on the lecture PC.
-->

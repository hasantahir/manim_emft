---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 8: The Smith chart and matching'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 8: the Smith chart and impedance matching,
  used to match a 2.4 GHz radio to its antenna.
  Hasan T Abbas, University of Glasgow.
block: 5
text: large
lectureTag: 'ENG3023 · Lecture 8'
parts: ['The Smith chart', 'Reading and moving', 'Matching networks']
topics:
  - ["circles of constant resistance and reactance", "regions of the chart"]
  - ["reading a load of 60 + j30 Ω", "effect of series and parallel components"]
  - ["two solutions for the antenna", "response at the harmonics", "impedance along a transmission line", "stub matching and bandwidth"]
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

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The example of this lecture is the 2.4 GHz radio of the product. Its antenna reflects 38 percent of the power, and we design a network of two components to match it.
- 0:00 to 0:06  Learning outcomes, outline and introduction.
- 0:06 to 0:16  Part 1, The Smith chart: Circles of constant resistance and reactance; regions of the chart.
- 0:16 to 0:28  Part 2, Reading and moving: Reading a load of 60 + j30 Ω; effect of series and parallel components.
- 0:28 to 0:49  Part 3, Matching networks: Two solutions for the antenna; response at the harmonics; impedance along a transmission line; stub matching and bandwidth.
- 0:49 to 0:50  Next lecture, and questions.
On the board: the circles of constant resistance, and the component values of the network. The sheet "Board notes" has the lines to write.
Bring blank Smith charts, or ask students to bring the printed handout. Tutorial 2 continues with worked problems.
-->

---
glow: left
---

<div class="eyebrow">Introduction</div>

# Learning outcomes

After this lecture you will be able to:

<div class="outcomes">

- Explain how the Smith chart relates impedance and reflection coefficient
- Read the reflection coefficient, VSWR, return loss and admittance from the chart
- Design a matching network of two components
- Explain how the length of a line changes the impedance

</div>

<!--
Clock 0:00 to 0:01 (1 min), for this slide and the next one.
Start with the question in the title of the lecture: ask for a show of hands, and do not give the answer yet. The summary answers it.
Read the outcomes aloud. The summary at the end returns to them.
-->

---
glow: right
---

<div class="eyebrow">Introduction</div>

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

<div class="eyebrow">Introduction · On your own, 1 minute</div>

# Exercise: reflected power at the antenna

<div class="mt-2">
<img :src="'figures/lecture8/mismatch-question.svg'" v-show="!($nav.isPrintMode || $clicks >= 1)" class="fig" style="height: 200px" alt="A 2.4 GHz radio with 50 ohm output impedance feeds an antenna of 20 plus j40 ohm through a 50 ohm cable. A part of the power is reflected and the rest is radiated. The two shares are not given.">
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
Clock 0:01 to 0:04 (3 min).
The reflection coefficient has the same form as in Lecture 6, with the impedances of the cable and of the antenna.
Reflected power is also an EMC topic: it changes the load of the power amplifier, which can raise its harmonics.
The figure assumes an antenna without loss, so all the power that it accepts is radiated.
Other names for the same mismatch: VSWR 4.3, return loss 4.1 dB.
-->

---
glow: left
clicks: 1
class: task
---

<div class="eyebrow">Introduction · Poll</div>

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
Clock 0:04 to 0:06 (2 min).
Poll by show of hands, then discuss the resistor: 30 ohm in series, with a capacitor to cancel the +j40, would remove the reflection. But then 60 percent of the power heats the resistor, and only 40 percent is radiated. That is less than the 62 percent without the resistor.
The rest of the lecture selects the values of L and C. The Smith chart shows it without long calculations.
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
clicks: 3
---

<div class="eyebrow">The Smith chart · Derivation · On the board</div>

# Circles of constant resistance and reactance

<div class="mt-1">

Write $z = Z/Z_0 = r + jx$ and $\Gamma = u + jv$.

</div>

<div class="deriv mt-1">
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

<!--
Clock 0:06 to 0:12 (6 min).
On the board (6 min): lines 1 and 2 are on the slide. Write line 3 for r in full: multiply out, collect the terms in u, divide by 1 + r and complete the square. Then draw the circle for r = 1: centre 0.5, radius 0.5.
The circles for x follow in the same way and are in the handout.
The Smith chart is only a graph of the reflection coefficient, with the impedance written on it.
Every step is in the handout, section 6.1.
Check: the circle r = 1 has its centre at 0.5 and radius 0.5, so it passes through the centre of the chart. It is the one that we use for matching.
Reading: Paul et al. Ch. 4, sections 4.4 and 4.5.
-->

---
layout: video
part: 1
video: /videos/part5/P5-42-MobiusMap.mp4
vtitle: Mapping of the z-plane to the Smith chart
---

<div class="eyebrow">The Smith chart</div>

# Mapping of the impedance plane

::right::

<div class="label">In the video</div>

The half-plane $r \ge 0$ bends into the circle $|\Gamma| = 1$. The lines still cross at **$90°$**.

<div class="label" mt-4>Three reference points</div>

- **Left:** short circuit
- **Centre:** matched
- **Right:** open circuit

<!--
Clock 0:12 to 0:14 (2 min).
Play once without talking. The map is conformal: angles do not change, so the two sets of circles cross at right angles.
A real part r above zero absorbs power, which means that the magnitude of Gamma is below 1.
-->

---
part: 1
glow: left
---

<div class="eyebrow">The Smith chart</div>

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
- **Outer circle:** all power is reflected

<div class="lab mt-5">

**Lab 2:** a network analyser measures $\Gamma$ and shows it on this chart.

</div>
</div>
</div>

<!--
Clock 0:14 to 0:16 (2 min).
Give the handout out now. Ask students to mark the short circuit, the open circuit, the match, and our antenna at 0.4 + j0.8.
The network analyser calls Gamma "S11" (Sevgi, section 4.8). At radio frequencies we measure reflection and not voltage and current, because a true open or short circuit is hard to make: an open end radiates and a short has inductance.
-->

---
layout: section
part: 2
colour: cyan
chrome: false
---

# Reading and moving

<!--
Section slide, a few seconds. How to read a load, and how components move the point.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Reading and moving</div>

# Reading the chart: a load of 60 + j30 Ω

<div class="grid grid-cols-[1fr_1.15fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture8/smith-read.svg'" class="fig" style="height: 310px" alt="Normalised load z = 1.2 + j0.6 plotted on the Smith chart showing radius |Gamma| = 0.28 at 56 degrees and dashed circle crossing the real axis at VSWR = 1.77.">
</div>
<div>

$z = 1.2 + j0.6$

- **Reflection:** the radius, $|\Gamma| = 0.28$
- **VSWR:** follow the circle to the right, $1.77$
- **Return loss:** $-20\log_{10}|\Gamma| = 11.1\ \text{dB}$

<div class="dcheck mt-4">

**Admittance** $y = 1/z$ is the point opposite the centre, at $-\Gamma$.

</div>
</div>
</div>

<!--
Clock 0:16 to 0:20 (4 min).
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

<div class="eyebrow">Reading and moving · Poll · 10 MHz</div>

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
Clock 0:20 to 0:26 (6 min).
Poll first (1 min). If 30 to 70 percent choose C, give a minute with a neighbour and repeat the poll. Then connect the capacitor. Click once for the capacitor and once more for the inductor.
Kit: NanoVNA with NanoVNA-Saver on the projector, sweep 1 to 30 MHz, calibrated at the end of the cable; board with 200 ohm, 150 pF, and 1.2 uH plus 100 nH in series.
Expected at 10 MHz: 200 ohm; then 44 - j83 ohm with the capacitor; then 44 - j1 ohm with the inductor, a return loss of about 24 dB. The figure shows the ideal values, 138 pF and 1.38 uH.
Optional start: a 1 m open cable from 1 to 100 MHz makes one clockwise turn.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Reading and moving</div>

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

<!--
Clock 0:26 to 0:28 (2 min).
Series components change z: plus j omega L / Z0, or minus j / (omega C Z0). Parallel components change y: plus j omega C Z0, or minus j Z0 / (omega L).
"Shunt" is another word for parallel. Tutorial 2 uses both.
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

<div class="eyebrow">Matching networks · On the board</div>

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
Clock 0:28 to 0:35 (7 min).
On the board (7 min): the chart is on the screen, the numbers are on the board. (1) y = 1/z = (0.4 - j0.8) / 0.8 = 0.5 - j1. (2) The step in b from -1 to +0.5, and C = 1.5 / (omega Z0). (3) The step in x from -1 to 0, and L = Z0 / omega.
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

<div class="eyebrow">Matching networks · In pairs, 3 minutes</div>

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
Clock 0:35 to 0:39 (4 min): 3 in pairs, 1 together.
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

<div class="eyebrow">Matching networks</div>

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
Clock 0:39 to 0:42 (3 min).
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
clicks: 1
---

<div class="eyebrow">Matching networks</div>

# Impedance along a transmission line

<div class="grid grid-cols-[1.12fr_1fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture8/line-rotation.svg'" class="fig" style="width: 470px" alt="A Smith chart with a dashed circle of constant reflection coefficient 0.62. The antenna, 20 plus j40 ohm, is at the top of the circle. Moving clockwise along the circle, towards the transmitter, the point reaches 213 ohm on the real axis after 9 mm of trace and 25 minus j50 ohm after 17 mm, a quarter wavelength.">
</div>
<div>

The wave travels to the antenna **and back**, so its phase changes by $2\beta d$. The magnitude of $\Gamma$ does not change.

- $\lambda/2$: one full turn
- $\lambda/4$: half a turn, $z \to 1/z$

<div v-click="1" class="dcheck mt-4">

The antenna looks like $213\ \Omega$ after $9\ \text{mm}$ of trace. Place the network **at the antenna**.

</div>
</div>
</div>

<!--
Clock 0:42 to 0:45 (3 min).
This explains the second option of the poll at the start: a longer cable changes the phase of the reflection, not its size.
Follow the arrow with a finger. Clockwise is towards the transmitter. The full circle is half a wavelength, 34 mm of trace here.
Numbers: the wavelength on the board is about 68 mm (a 50 ohm trace is wide, with an effective permittivity of about 3.3). The antenna is at 97 degrees on the chart. 97/720 of 68 mm is 9.2 mm, and there the point is on the real axis at 50 x 4.27 = 213 ohm.
Quarter-wave transformer: a line of impedance sqrt(Z1 Z2) matches Z1 to Z2. From 213 ohm to 50 ohm it needs 103 ohm.
Measurement: a network analyser at the end of a cable sees the turned impedance. Calibrate at the connector of the antenna.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Matching networks</div>

# Stub matching and bandwidth

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
<div>

<div class="label">Stub matching</div>

First, a **line** turns the point until it is on the circle $g = 1$.

Then a **stub**, a short trace with an open or shorted end, moves it to the centre.

</div>
<div>

<div class="label">Bandwidth</div>

A match is exact at **one frequency** only.

A common requirement is $S_{11} < -10\ \text{dB}$ in the whole band: at least $90\%$ of the power arrives.

</div>
</div>

<div class="dcheck mt-8">

**Tutorial 2** practises both designs: two components, and a single stub.

</div>

<!--
Clock 0:45 to 0:47 (2 min).
Keep this light. Show the two moves on the chart with a finger: around the centre, then along the circle g = 1.
At several gigahertz, small inductors no longer behave as inductors (Lecture 3), and a trace costs nothing.
On FR-4 at 2.4 GHz a quarter wavelength is about 17 mm, so a stub fits on a board.
A load with a large ratio of reactance to resistance gives a narrow bandwidth.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Lecture 8</div>

# Summary

<div class="answer">

**Does an antenna accept all the power sent to it?** No. Our antenna reflects $38\%$ of the power if there is no matching network.

</div>

<div class="recap">

| Part | Main result |
|---|---|
| The Smith chart | The chart shows the reflection coefficient $\Gamma$ and the impedance $z$ together. The match is at the centre. |
| Reading and moving | The distance from the centre is $\lvert\Gamma\rvert$. An inductor moves the point up, and a capacitor moves it down. |
| Matching networks | A capacitor of $2\ \text{pF}$ and an inductor of $3.3\ \text{nH}$, placed next to the antenna, remove the reflection at $2.4\ \text{GHz}$. |

</div>

<!--
Clock 0:47 to 0:49 (2 min).
Return to the question in the title of the lecture and ask for the answer. Go through the three rows, then ask which learning outcome needs more practice.
Ask one student to describe the design in two sentences: which circle first, which circle second?
The reflection is zero only for ideal components, and only at 2.4 GHz.
The antenna radiates on purpose. Lecture 9 calculates the field that the board radiates without intention.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 8</div>

<h1 class="cv-title">Next lecture</h1>

<div class="cv-sub">Lecture 9: Does every current radiate?</div>

<div class="cv-by">Antennas I, radiation, after Tutorial 2</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
-->

---
part: 3
glow: right
clicks: 3
class: exam
---

<div class="eyebrow">After the lecture · Self-check · Exam practice, Section B, 10 marks</div>

# Review question: matching

<div class="try mt-3" text-base>

A $Z_0 = 50\ \Omega$ coaxial feed drives a resistive load $Z_L = 100\ \Omega$ at $f = 500\ \text{MHz}$. **(a)** Compute $\Gamma_L$, VSWR, and return loss in dB. *(4 marks)* **(b)** Design a **low-pass** L-network (shunt $C_p$ at the load + series $L_s$) to match $Z_L$ to $50\ \Omega$ at $500\ \text{MHz}$. *(6 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$z_L = 2.0 \;\Rightarrow\; \Gamma_L = \frac{2-1}{2+1} = \mathbf{\frac{1}{3}}, \quad \text{VSWR} = \mathbf{2.0}, \quad \text{RL} = \mathbf{9.5\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) Mismatch metrics:** $|\Gamma_L|^2 = 1/9 = 11.1\%$ power reflected *(4 marks)*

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

**Component values ($\omega = 2\pi\cdot 500\ \text{MHz}$):** $C_p = \dfrac{0.5}{\omega Z_0} = \mathbf{3.18\ \text{pF}}$, $L_s = \dfrac{Z_0}{\omega} = \mathbf{15.9\ \text{nH}}$ *(3 marks)*. Because $r_L = 2 > 1$, the **shunt** component is on the load side.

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

<div class="eyebrow">Backup · Live notebook</div>

# Matching at 2.4 GHz

<Notebook name="l8_smith_match" params="R=20&X=40&f0=2.4" poster="l8_smith_match-l8" title="Smith chart matching of 20 + j40 ohm at 2.4 GHz" />

<!--
Not part of the 50 minutes.
For questions, for a lecture that ends early, or for students at home.
It opens with the antenna of this lecture, 20 + j40 ohm at 2.4 GHz, and the first network almost matched: 2 pF shunt and 3 nH series. Set the inductor to 3.3 nH to reach the centre.
Then change the second element to a series capacitor and design the other network: 0.66 pF shunt and 1.33 pF series. Compare the bandwidth of the two on the right.
Click into the notebook to use it. PageDown and PageUp still change slides, and Escape returns to the slides. Python starts one slide earlier. The first start needs the internet and takes 10 to 20 seconds. Without internet: marimo run notebooks/l8_smith_match.py on the lecture PC.
-->

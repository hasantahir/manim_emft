---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Tutorial 2: Matching on the Smith chart'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Tutorial 2: reading loads on the Smith chart and
  matching a load with two components, with a quarter-wave line and with a stub.
  Hasan T Abbas, University of Glasgow.
block: 5
parts: ['Reading the chart', 'Parallel component next to the load', 'Series component next to the load', 'Matching with lines']
topics:
  - ["Problem 1: a capacitive load", "Problem 2: a dipole on a 50 Ω cable"]
  - ["Problem 3: both solutions for 60 + j30 Ω at 1 GHz"]
  - ["Problem 4: a small antenna at 2.4 GHz"]
  - ["Problem 5: a quarter-wave transformer", "Problem 6: a line and a stub, with a measurement"]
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
exportFilename: ENG3023-Tutorial-2-Smith-Chart
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Tutorial 2: <span>Smith chart</span></h1>

<div class="cv-sub">Matching networks on the chart</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering, University of Glasgow</div>

<!--
THE PLAN (50 minutes). Hand out printed Smith charts; students work in pairs with a compass.
Part 1, reading loads, 0:02 to 0:10 (Problems 1 and 2).
Part 2, parallel component next to the load, 0:10 to 0:21 (P5-50, Problem 3).
Part 3, series component next to the load, 0:21 to 0:30 (Problem 4).
Part 4, matching with lines: quarter-wave transformer, 0:30 to 0:35 (Problem 5); a line and a stub, with the hardware demonstration, 0:35 to 0:48 (Problem 6).
Close, 0:48 to 0:50.
-->

---
glow: right
---

# Smith chart rules for this tutorial

<div class="grid grid-cols-[1fr_1.1fr] gap-8 mt-2 items-center">
  <img :src="'figures/lecture8/smith-chart.svg'" class="fig" style="height: 270px" alt="A Smith chart with the short circuit at the left, the open circuit at the right and the match at the centre; the upper half is inductive and the lower half capacitive.">
  <div>

$\Gamma = \dfrac{z - 1}{z + 1}$, $\ \text{VSWR} = \dfrac{1 + |\Gamma|}{1 - |\Gamma|}$, $\ RL = -20\log_{10}|\Gamma|$

VSWR is the voltage standing wave ratio, and $RL$ is the return loss in dB.

- $y$ is the point $z$ turned through $180^\circ$.
- **In series:** along constant $r$ (L up, C down).
- **In parallel,** also called shunt: along constant $g$ (L up, C down).
- Next to the load: the parallel component if $g_L \le 1$, the series component if $r_L \le 1$.

In series: $\ L = \dfrac{xZ_0}{\omega}$, $\ C = \dfrac{1}{\omega|x|Z_0}$

In parallel: $\ C = \dfrac{b}{\omega Z_0}$, $\ L = \dfrac{Z_0}{\omega|b|}$

</div>
</div>

<!--
Clock 0:01 to 0:02. Z0 = 50 ohm throughout.
-->

---
layout: section
part: 1
colour: cyan
chrome: false
---

# Reading the chart

<!--
Section slide, a few seconds.
-->

---
part: 1
glow: left
clicks: 1
class: task
---

<div class="task-note">Problem 1 · In pairs, about 4 minutes</div>

# A capacitive load

<div class="grid grid-cols-[520px_1fr] gap-8 mt-2 items-start">
<LiveT2 name="load" :step="$clicks" :height="335" alt="The voltage along a 50 ohm line with a capacitive load at its end. At first only the wave to the load is drawn. After the click the reflected wave is added: the sum has a fixed envelope with a maximum of 1.62 and a minimum of 0.38." />
<div>

A load $Z_L = 25 - j50\ \Omega$ is connected to a $50\ \Omega$ system.

1. Plot $z_L$ and $y_L$.
2. Read $|\Gamma|$ and its angle.
3. Find the VSWR, the return loss and the fraction of the power that is delivered.

<div v-click="1" class="mt-4">

**1.** $z_L = 0.5 - j1$, in the lower (capacitive) half; $\ y_L = 1/z_L = 0.4 + j0.8$ is the opposite point

**2.** $\Gamma = 0.62\angle{-82.9^\circ}$

**3.** VSWR $= 1.62/0.38 = 4.27$, <span class="whitespace-nowrap">$RL = 4.1$ dB,</span> delivered: $1 - |\Gamma|^2 = 62\%$

</div>
</div>
</div>

<!--
Clock 0:02 to 0:06.
The figure shows what the numbers mean on the line. Before the click: only the wave that travels to the load. After it: the reflected wave with 62 percent of the amplitude is added. Where both are in phase the voltage is 1 + 0.62, and a quarter wavelength further it is 1 - 0.62. The ratio of the two is the VSWR. A slotted line measures exactly this envelope.
With the slider, change the reactance: the VSWR is smallest at X = 0, where 25 ohm on a 50 ohm line gives 2. The resistance still does not fit.
-->

---
part: 1
glow: right
clicks: 2
class: task
---

<div class="task-note">Problem 2 · In pairs, about 3 minutes</div>

# A dipole on a 50 Ω cable

<div class="grid grid-cols-[520px_1fr] gap-8 mt-2 items-start">
<LiveT2 name="dipole" :step="$clicks" :height="335" alt="The voltage along a 50 ohm cable with a half-wave dipole at its end. After the first click the envelope has a maximum of 1.37 and a minimum of 0.63. After the second click the dipole is resonant, and the envelope is flatter, from 1.17 to 0.83." />
<div>

A thin half-wave dipole has an input impedance of about $73 + j42.5\ \Omega$ (Lecture 10).

1. Find $\Gamma$ and the VSWR on a $50\ \Omega$ cable.
2. Which fraction of the power is delivered?
3. Is a match necessary?

<div v-click="1" class="mt-4">

**1.** $z = 1.46 + j0.85$, $\ \Gamma = 0.37\angle42.5^\circ$, VSWR $= 2.18$

**2.** $1 - |\Gamma|^2 = 86\%$. The other $14\%$ is reflected.

</div>
<div v-click="2" class="mt-3">

**3.** Not for most receivers. A slightly shorter dipole is resonant ($x = 0$, about $70\ \Omega$) and has a VSWR of $1.4$.

</div>
</div>
</div>

<!--
Clock 0:06 to 0:10. The first click adds the reflected wave. The second click removes the reactance, as a shorter dipole does: the envelope becomes flatter, and 97 percent of the power is delivered. The slider shows every value in between. Links forward to the antennas lectures.
A dipole without loss radiates all the power that is delivered to it. In practice a balun is fitted between the cable and the dipole, so that the outside of the cable carries no current.
-->

---
layout: section
part: 2
colour: green
chrome: false
---

# Parallel component next to the load

<!--
Section slide, a few seconds.
-->

---
layout: video
part: 2
video: /videos/part5/P5-50-TutorialMatch.mp4
vtitle: Example on the Smith chart
---

# Matching $60 + j30\ \Omega$ at 1 GHz

::right::

<div class="label">Idea</div>

The normalised load is $z_L = 1.2 + j0.6$, so $y_L = 0.667 - j0.333$. A capacitor in parallel moves the point along the circle $g = 0.667$ to the circle $r = 1$. An inductor in series then moves it to the centre.

<div class="label">Learning outcome</div>

Design a matching network of two components on the chart.

<!--
Clock 0:10 to 0:12. Pause the video at each move and let students do it on paper first.
-->

---
part: 2
glow: left
clicks: 2
class: task
---

<div class="task-note">Problem 3 · In pairs, about 8 minutes</div>

# Both solutions for $60 + j30\ \Omega$

<div class="grid grid-cols-[450px_1fr] gap-7 mt-1 items-start">
<LiveT2 name="shunt" :step="$clicks" :height="365" alt="The Smith chart as a funnel: the height is the size of the reflection coefficient, and the match is the lowest point in the centre. The load is at a height of 0.28. After the first click a capacitor in parallel moves the point along its circle of constant conductance up to the circle r = 1, and a series inductor moves it down to the centre. The second click shows the other network, with an inductor in parallel and a capacitor in series." />
<div>

Match $Z_L = 60 + j30\ \Omega$ to $50\ \Omega$ at 1 GHz.

1. Show that the parallel component must be next to the load.
2. Find where the circle of constant $g_L$ meets $r = 1$.
3. Give both networks with component values.

<div v-click="1" class="mt-3">

$r_L > 1$ but $g_L = 0.667 < 1$. The circle $g = 0.667$ meets $r = 1$ at $y = 0.667 \pm j0.471$.

</div>
<div class="compact mt-3 text-[15px]">

| | Parallel ($\Delta b$) | Series ($\Delta x$) |
|---|---|---|
| 1 | <span v-click="1">$+0.805$: C, $2.56$ pF</span> | <span v-click="1">$+0.707$: L, $5.63$ nH</span> |
| 2 | <span v-click="2">$-0.138$: L, $57.6$ nH</span> | <span v-click="2">$-0.707$: C, $4.50$ pF</span> |

</div>
<div v-click="2" class="say small mt-3">

Many 58 nH inductors have their self-resonance near 1 GHz.

</div>
</div>
</div>

<!--
Clock 0:12 to 0:21.
The figure: the chart is a funnel. The height is |Gamma|, so the match is the lowest point, and the colour is the fraction of the power that the load accepts. Each component moves the point along one circle.
First click: solution 1. Ask what the capacitor alone does. It makes the reflection larger, from 0.28 to 0.33; its purpose is to reach the circle r = 1. Then the inductor brings the point down to the centre. After the parallel component z = 1 - j0.707.
The video shows solution 1.
Second click: solution 2, on the other side. After the parallel component z = 1 + j0.707.
Slider: the middle is the load without a network, to the right are the parts of solution 1, to the left those of solution 2. Stop on the way: a wrong value ends beside the centre.
-->

---
part: 2
glow: bottom
glowOpacity: 0
---

# Matching on the Smith chart

<Notebook name="l8_smith_match" params="R=60&X=30" poster="l8_smith_match-t2" title="Matching network for 60 + j30 ohm on the Smith chart" />

<!--
Preset to Problem 3: 60 + j30 ohm. Students set the element types and values from their own answers and check that the point lands at the centre, then switch on the textbook solutions.
Click into the notebook to use it; PageDown/PageUp still change slides, Escape returns focus to the deck. Python starts one slide ahead; the first load needs internet (about 10 s). Offline fallback: marimo run notebooks/l8_smith_match.py on the lecture PC.
-->

---
layout: section
part: 3
colour: pink
chrome: false
---

# Series component next to the load

<!--
Section slide, a few seconds.
-->

---
part: 3
glow: right
clicks: 2
class: task
---

<div class="task-note">Problem 4 · In pairs, about 8 minutes</div>

# A small antenna at 2.4 GHz

<div class="grid grid-cols-[450px_1fr] gap-7 mt-1 items-start">
<LiveT2 name="series" :step="$clicks" :height="365" alt="The Smith chart as a funnel, with the load on its left side at a height of 0.45. After the first click a series inductor moves the point along its circle of constant resistance to the circle g = 1, and a capacitor in parallel moves it down to the centre. The second click shows the other network, with a capacitor in series and an inductor in parallel." />
<div>

A small printed antenna has $Z_L = 20 - j10\ \Omega$ at 2.4 GHz. Match it to $50\ \Omega$.

1. Which component is next to the load?
2. Find where the circle of constant $r_L$ meets $g = 1$.
3. Give both networks with component values.

<div v-click="1" class="mt-3">

$g_L = 2 > 1$ but $r_L = 0.4 < 1$, so it is the series component. The circle $r = 0.4$ meets $g = 1$ at $z = 0.4 \pm j0.490$.

</div>
<div class="compact mt-3 text-[15px]">

| | Series ($\Delta x$) | Parallel ($\Delta b$) |
|---|---|---|
| A | <span v-click="1">$+0.690$: L, $2.29$ nH</span> | <span v-click="1">$+1.22$: C, $1.62$ pF</span> |
| B | <span v-click="2">$-0.290$: C, $4.58$ pF</span> | <span v-click="2">$-1.22$: L, $2.71$ nH</span> |

</div>
<div v-click="2" class="say small mt-3">

Check one network on the chart.

</div>
</div>
</div>

<!--
Clock 0:21 to 0:30. The same figure as in Problem 3, with the order changed: the series part comes first, because the load is outside the circle g = 1 only in the r direction. After the series part y = 1 - j1.22 in network A and 1 + j1.22 in network B. Ask before the second click where the other path will run.
 omega = 2 pi 2.4e9 = 1.51e10 rad/s.
-->

---
layout: section
part: 4
colour: yellow
chrome: false
---

# Matching with lines

<!--
Section slide, a few seconds.
-->

---
part: 4
glow: left
clicks: 1
class: task
---

<div class="task-note">Problem 5 · In pairs, about 4 minutes</div>

# A quarter-wave transformer

<div class="grid grid-cols-[500px_1fr] gap-8 mt-1 items-start">
<LiveT2 name="quarter" :step="$clicks" :height="365" alt="A 50 ohm line, a line of 70.7 ohms and a load of 100 ohms. Three waves run back to the source: the one reflected at the input of the 70.7 ohm line, the one reflected at the load, and their sum. Without the line both add. After the click the line is a quarter of a wavelength long, the two waves have opposite signs, and their sum is zero." />
<div>

A $100\ \Omega$ resistive load must be matched to $50\ \Omega$ at 1 GHz with a length of line. The board has $\varepsilon_r = 4.4$.

1. Which impedance $Z_1$ must the line have, and how long is it?
2. Show the effect of the line on the chart.
3. Why does this work for resistive loads only?

<div v-click="1" class="mt-3 text-[15.5px]">

**1.** $Z_1 = \sqrt{50 \times 100} = 70.7\ \Omega$. On the board $\lambda = 14.3$ cm, so $\ell = \lambda/4 = 3.6$ cm.

**2.** Normalised to $70.7\ \Omega$: $z_L = 1.41$. Half a turn gives $1/1.41 = 0.707$, which is $50\ \Omega$.

**3.** After half a turn a real $z_L$ is real again. A complex load stays complex.

</div>
</div>
</div>

<!--
Clock 0:30 to 0:35.
The figure gives the physical reason. There are two steps of the impedance, 50 to 70.7 and 70.7 to 100 ohm, and each reflects 17 percent of the voltage. The wave from the second step travels the line twice. After a quarter wavelength each way it is half a period late, so it cancels the first one. An anti-reflection coating on glasses works in the same way.
With the slider: at 0.5 wavelengths the reflection is back at 11 percent, as without the line. So the match holds at one frequency only.
A complex load can be matched too, after a component or a length of line has removed its reactance.
The wavelength is c / (f sqrt(4.4)) = 14.3 cm (FR-4). The lengths ignore the fringing field of a real microstrip. The waves that come back are drawn 3 times larger than the incident wave.
-->

---
part: 4
glow: right
clicks: 2
class: task
---

<div class="task-note">Problem 6 · In pairs, about 8 minutes, then a measurement</div>

# A line and a stub made of two cables

<div class="grid grid-cols-[1.75fr_1fr] gap-9 mt-3 items-start">
<div>

A $25\ \Omega$ load is at the end of a $1\ \text{m}$ coaxial cable. A second cable of the same length, with an **open** end, is connected in parallel at the input. Both have $50\ \Omega$ and a wave speed of $0.66\,c$.

1. Which length of line, in wavelengths, brings the point to the circle $g = 1$?
2. Which length of open stub then gives the match?
3. At which frequency do these two cables match the load?

<div v-click="2" class="ans mt-3">

**1.** $z_L = 0.5$. A turn of $70.5^\circ$ gives $d = 0.098\,\lambda$ and $y = 1 - j0.71$.

**2.** $\tan\beta\ell = 0.71$, so $\ell = 0.098\,\lambda$, the **same length**.

**3.** $\lambda = 1\ \text{m}/0.098 = 10.2\ \text{m}$, so $f = \dfrac{1.98\times 10^8}{10.2} = 19.4\ \text{MHz}$

</div>
</div>
<div>
<SmithMove :start="[0.5, 0]" :moves="[{ k: 'd', d: 0.09797, t: 'line' }, { k: 'b', d: 0.7071, t: 'stub' }]" :step="$clicks" name="25 Ω" below label="Smith chart with a 25 ohm load at r = 0.5. A line of 0.098 wavelengths turns the point clockwise by 70.5 degrees to the circle g = 1. An open stub in parallel then moves it along g = 1 to the centre." />
<div class="mt-3">

**Measured:** ______ MHz

</div>
</div>
</div>

<!--
Clock 0:35 to 0:48: 8 minutes in pairs, 5 for the measurement and the discussion.
First click: the line on the chart. Second click: the stub and the answers. Measure before the second click if the class has an answer.
Kit: the NanoVNA of Lecture 8 with NanoVNA-Saver on the projector; two T-pieces; two equal 50 ohm cables of 1 m; two 50 ohm terminations, which give 25 ohm on the second T-piece; adaptors. Calibrate at the first T-piece. Sweep 1 to 100 MHz.
First measure the load through one cable only: S11 is -9.5 dB at every frequency (|Gamma| = 1/3), and the point runs round the chart at constant radius. Then connect the open cable.
Expected: a deep minimum near 19.4 MHz. The connectors add a few centimetres, so the measured value is a little lower, about 19 MHz. Other cables have another wave speed: 0.70 c for PTFE gives 20.5 MHz.
Questions for the discussion. Where is the next minimum? Near 79.6 MHz, where both cables are 0.402 wavelengths long; this is the other crossing. What happens at 49 MHz? The open cable is a quarter wavelength long and is a short circuit, so everything is reflected.
A match with lines repeats in frequency. A match with two components does not.
-->

---
part: 4
glow: right
---

# Method for a matching network

<div class="steps mt-4">

1. Normalise the impedance, and write down if you read $z$ or $y$.
2. Find which component can be next to the load: the parallel component if $g_L < 1$, the series component if $r_L < 1$. If both are true, there are four networks.
3. Calculate the solutions. Choose one by its component values, its bandwidth and its path for direct current.
4. Check that the input impedance of the network is $Z_0$.

</div>

<div class="skills"><b>Skills in this tutorial:</b> design on the Smith chart; checking a design by calculation and by measurement.</div>

<!--
Clock 0:48 to 0:50.
-->

---
layout: end
chrome: false
---

<h1 class="cv-title">End of Tutorial 2</h1>

<div class="cv-sub">Next: antennas, from current to radiation</div>

<div class="cv-by cv-contact">hasan.abbas@glasgow.ac.uk</div>

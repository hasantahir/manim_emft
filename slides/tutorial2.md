---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Tutorial 2: Matching on the Smith Chart'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Tutorial 2: reading loads on the Smith chart and
  designing L-network and quarter-wave matches.
  Hasan T Abbas, University of Glasgow.
block: 5
lectureTag: 'ENG3023 · Tutorial 2'
parts: ['Reading the Chart', 'Shunt First', 'Series First', 'Other Matches']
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
exportFilename: ENG3023-Tutorial-2-Smith-Chart
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 · Electromagnetic Compatibility</div>

<h1 class="cv-title">Tutorial 2: <span>Smith Chart</span></h1>

<div class="cv-sub">Matching networks, worked on the chart</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes). Hand out printed Smith charts; students work in pairs with a compass.
Part 1, reading loads, 0:02 to 0:12 (Problems 1 and 2).
Part 2, shunt-first L-network, 0:12 to 0:27 (P5-50, Problem 3).
Part 3, series-first L-network, 0:27 to 0:40 (Problem 4).
Part 4, quarter-wave transformer and discussion, 0:40 to 0:48 (Problem 5).
Close, 0:48 to 0:50.
-->

---
glow: right
---

<div class="eyebrow">Toolkit</div>

# The Rules on One Page

<div class="grid grid-cols-[1fr_1.1fr] gap-8 mt-2 items-center">
  <img :src="'figures/lecture8/smith-chart.svg'" class="fig" style="height: 270px" alt="A Smith chart with the short circuit at the left, the open circuit at the right and the match at the centre; the upper half is inductive and the lower half capacitive.">
  <div>

$\Gamma = \dfrac{z - 1}{z + 1}$, $\ \text{VSWR} = \dfrac{1 + |\Gamma|}{1 - |\Gamma|}$, $\ RL = -20\log_{10}|\Gamma|$

- $y$ is the point turned through $180^\circ$.
- Series L or C: along constant $r$ (L up, C down).
- Shunt C or L: along constant $g$ (C clockwise, L anticlockwise).
- $g_L \le 1$: shunt next to the load; $r_L \le 1$: series next to the load.

$L = \dfrac{xZ_0}{\omega}$, $C = \dfrac{1}{\omega|x|Z_0}$ (series); $C = \dfrac{b}{\omega Z_0}$, $L = \dfrac{Z_0}{\omega|b|}$ (shunt)

</div>
</div>

<!--
Clock 0:01 to 0:02. Z0 = 50 ohm throughout.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Reading the Chart</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Plot it,<br><span text="[#E0A82E]">then read it.</span>
</h1>

---
part: 1
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">Reading the Chart · Problem 1</div>

# A Capacitive Load

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

$Z_L = 25 - j50\ \Omega$ on a $50\ \Omega$ system.

1. Plot $z_L$ and $y_L$.
2. Read $|\Gamma|$ and its angle.
3. Find VSWR, return loss and the fraction of power delivered.

</div>
<div v-click="1">

$z_L = 0.5 - j1$, in the lower (capacitive) half

$y_L = 1/z_L = 0.4 + j0.8$, diametrically opposite

$\Gamma = 0.62\angle{-82.9^\circ}$

VSWR $= 4.27$, $RL = 4.2$ dB, power delivered $1 - |\Gamma|^2 = 62\%$

</div>
</div>

<!--
Clock 0:02 to 0:06.
-->

---
part: 1
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">Reading the Chart · Problem 2</div>

# A Dipole on a 50 Ω Cable

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

A thin half-wave dipole has an input impedance of about $73 + j42.5\ \Omega$ (Lecture 10).

1. Find $\Gamma$ and the VSWR on a $50\ \Omega$ cable.
2. What fraction of the transmitter power is radiated (ignoring losses)?
3. Would you match it?

</div>
<div v-click="1">

$z = 1.46 + j0.85$, $\Gamma = 0.37\angle42.5^\circ$, VSWR $= 2.18$

Delivered $1 - |\Gamma|^2 = 86\%$; the rest is reflected back towards the transmitter.

VSWR slightly above 2: in practice the dipole is shortened a little to make it resonant ($x = 0$, $Z \approx 70\ \Omega$, VSWR $\approx 1.4$), and a balun fitted.

</div>
</div>

<!--
Clock 0:06 to 0:12. Links forward to the antennas lectures.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Shunt First</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Inside the r = 1 circle?<br><span text="[#E0A82E]">Start with a shunt element.</span>
</h1>

---
layout: video
part: 2
video: /videos/part5/P5-50-TutorialMatch.mp4
vtitle: Tutorial example worked on the chart
---

<div class="eyebrow">Shunt First</div>

# Matching $60 + j30\ \Omega$ at 1 GHz

::right::

<div class="label">Idea</div>

Normalise to $z_L = 1.2 + j0.6$ and read $y_L = 0.667 - j0.333$. Since $g_L < 1$, a shunt capacitor slides the point along its $g$ circle onto $r = 1$; a series inductor then cancels the reactance and reaches the centre.

<div class="label">Learning outcome</div>

Carry out a complete L-network design on the chart.

<!--
Clock 0:12 to 0:15. Pause the video at each move and let students do it on paper first.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="600" label="click to start" /></div>

<div class="eyebrow">Shunt First · Problem 3</div>

# Both Solutions for $60 + j30\ \Omega$

<div class="grid grid-cols-[0.75fr_1.5fr] gap-8 mt-4">
<div>

Match $Z_L = 60 + j30\ \Omega$ to $50\ \Omega$ at 1 GHz.

1. Show that a shunt element must sit next to the load.
2. Find where the $g_L$ circle intersects $r = 1$.
3. Give both networks with component values.

</div>
<div v-click="1">

$y_L = 0.667 - j0.333$: $g_L < 1$, so shunt first. The $g = 0.667$ circle intersects $r = 1$ at $y = 0.667 \pm j0.471$.

| | Shunt ($\Delta b$) | Then $z$ | Series ($\Delta x$) |
|---|---|---|---|
| 1 | $+0.805$: C, $2.56$ pF | $1 - j0.707$ | $+0.707$: L, $5.63$ nH |
| 2 | $-0.138$: L, $57.6$ nH | $1 + j0.707$ | $-0.707$: C, $4.50$ pF |

<div class="say small">

Solution 1 is the one in the video. Solution 2 needs a large inductor, which at 1 GHz would be hard to build with a high self-resonant frequency.

</div>
</div>
</div>

<!--
Clock 0:15 to 0:27.
-->

---
part: 2
glow: bottom
---

<div class="eyebrow">Explore · Live notebook</div>

# Check Both Solutions

<Notebook name="l8_smith_match" params="R=60&X=30" poster="l8_smith_match-t2" title="Smith chart L-network for 60 + j30 ohm" />

<!--
Preset to Problem 3: 60 + j30 ohm. Students set the element types and values from their own answers and check that the point lands at the centre, then switch on the textbook solutions.
Click into the notebook to use it; PageDown/PageUp still change slides, Escape returns focus to the deck. Python starts one slide ahead; the first load needs internet (about 10 s). Offline fallback: marimo run notebooks/l8_smith_match.py on the lecture PC.
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Series First</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Inside the g = 1 circle?<br><span text="[#E0A82E]">Start with a series element.</span>
</h1>

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="600" label="click to start" /></div>

<div class="eyebrow">Series First · Problem 4</div>

# A Small Antenna at 2.4 GHz

<div class="grid grid-cols-[0.75fr_1.5fr] gap-8 mt-4">
<div>

A small printed antenna measures $Z_L = 20 - j10\ \Omega$ at 2.4 GHz. Match it to $50\ \Omega$.

1. Which element goes next to the load?
2. Find where the $r_L$ circle intersects the $g = 1$ circle.
3. Give both networks with component values.

</div>
<div v-click="1">

$z_L = 0.4 - j0.2$, $y_L = 2 + j1$: $g_L > 1$ but $r_L < 1$, so series first. The $r = 0.4$ circle intersects $g = 1$ at $z = 0.4 \pm j0.490$.

| | Series ($\Delta x$) | Then $y$ | Shunt ($\Delta b$) |
|---|---|---|---|
| A | $+0.690$: L, $2.29$ nH | $1 - j1.22$ | $+1.22$: C, $1.62$ pF |
| B | $-0.290$: C, $4.58$ pF | $1 + j1.22$ | $-1.22$: L, $2.71$ nH |

<div class="say small">

Check one on the chart: each path is two arcs, the first on the Z grid, the second on the Y grid.

</div>
</div>
</div>

<!--
Clock 0:27 to 0:40. omega = 2 pi 2.4e9 = 1.51e10 rad/s.
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · Other Matches</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
A quarter wave<br><span text="[#E0A82E]">inverts.</span>
</h1>

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="300" label="click to start" /></div>

<div class="eyebrow">Other Matches · Problem 5</div>

# A Quarter-Wave Transformer

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

A $100\ \Omega$ resistive load must be matched to $50\ \Omega$ at 1 GHz using a length of line.

1. What impedance $Z_1$ must the line have, and how long is it on FR4 ($\varepsilon_r = 4.4$)?
2. Show the move on the chart.
3. Why does this only work for real loads?

</div>
<div v-click="1">

$Z_1 = \sqrt{50 \times 100} = 70.7\ \Omega$

$\lambda = \dfrac{c}{f\sqrt{\varepsilon_r}} = \dfrac{0.3}{2.10} = 14.3$ cm, so $\ell = \lambda/4 = 3.6$ cm (ignoring the fringing in a real microstrip)

On a chart normalised to $70.7\ \Omega$: $z_L = 1.41$; a half-turn gives $z_{in} = 1/1.41 = 0.707$, which is $50\ \Omega$.

Only a real $Z_{in}$ comes out of the half-turn of a real $z_L$; a complex load first needs a line section or a part to make it real.

</div>
</div>

<!--
Clock 0:40 to 0:48.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Summary</div>

# Problem-Solving Checklist

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

Normalise first, and say which grid ($Z$ or $Y$) you are reading.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

Decide the order from where the load sits: inside $r = 1$ ($g_L < 1$) shunt first, inside $g = 1$ ($r_L < 1$) series first, outside both either works.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

Every L-network has two solutions; choose on part size, DC path and bandwidth.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

Check the answer: $Z_{in}$ of the finished network should be $Z_0$.

</div></div>
</div>

<div class="skills"><b>Skills you used today:</b> graphical design on the Smith chart; checking a design numerically; explaining your reasoning to a peer.</div>

<!--
Clock 0:48 to 0:50.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Tutorial 2</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: antennas, from current to radiation</div>

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

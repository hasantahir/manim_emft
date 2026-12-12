---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 8: The Smith Chart and Matching Networks'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 8: the reflection coefficient, the Smith
  chart as an impedance grid on the reflection-coefficient plane, and the design of L-network
  and single-stub matches.
  Hasan T Abbas, University of Glasgow.
lectureTag: 'ENG3023 · Lecture 8'
parts: ['Reflection Coefficient', 'The Chart', 'Lumped Matching', 'Lines and Bandwidth']
highlighter: shiki
colorSchema: light
transition: fade-out
lineNumbers: false
drawings:
  persist: false
mdc: true
routerMode: hash
fonts:
  provider: none
exportFilename: ENG3023-Lecture-8-Smith-Chart-Matching
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">The Smith Chart and <span>Matching</span></h1>

<div class="cv-sub">Lecture 8: designing a match with a compass instead of algebra</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes).
Part 1, the reflection coefficient, 0:02 to 0:09 (P5-41).
Part 2, building and reading the chart, 0:09 to 0:24 (P5-42, P5-43, P5-45).
Part 3, lumped L-network matching, 0:24 to 0:39 (P5-46, Predict, P5-47).
Part 4, lines, stubs and bandwidth, 0:39 to 0:48 (P5-44, P5-48, P5-49).
Close, 0:48 to 0:50. The worked tutorial example (P5-50) is in Tutorial 2.
-->

---
glow: right
clicks: 1
---

<!-- active-learning -->

<div class="cues"><span class="cue">Warm-up · no notes</span><Countdown :seconds="120" label="recall" /></div>

<div class="eyebrow">Warm-up</div>

# Two Questions from Last Time

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-6">
<div class="flex flex-col gap-5">
<div class="try">

**1.** Why are we allowed to replace a ground plane by an image charge?

<div v-click="1" class="ans">

The image keeps the same sources and boundary conditions in the region, and by uniqueness the solution there is the same.

</div>
</div>
<div class="try">

**2.** In a finite-difference Laplace solution, what is each interior node?

<div v-click="1" class="ans">

The average of its four neighbours.

</div>
</div>
</div>
<div>

<div class="label">You asked</div>

- Why does the image disappear below the plane? *It only reproduces the field above; below, the field is zero.*
- Poisson or Laplace? *Poisson where there is charge, Laplace in charge-free regions.*

</div>
</div>

<!--
Clock: first 3 minutes. Retrieval practice: students answer both on paper with no notes (2 min), then click to reveal.
"You asked": replace these with the top two answers to last lecture's Menti question "What is still unclear?", one line of response each. The ones here are the usual sticking points.
-->

---
glow: left
---

<div class="eyebrow">Today's Problem</div>

# An Antenna That Wastes Power

<div class="say" mt-8>

A 2.4 GHz chip antenna on a battery-powered sensor measures $20 + j40\ \Omega$. **What fraction of the transmitter's power never leaves, and how can two small parts fix it?**

</div>

<p class="say small" mt-8>Keep it in mind: we solve it with today's ideas before the end of the lecture.</p>

<!--
1 minute. Battery life ties matching to sustainability.
-->

---
glow: right
---

<div class="eyebrow">Today</div>

# Why Match?

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-6 items-center">
<div>

When a load $Z_L$ differs from the reference impedance $Z_0$ (usually $50\ \Omega$), part of the incident power is reflected.

- Less power reaches the load, an antenna for example.
- Reflections on interconnects cause ringing, which radiates and couples.
- Instruments, cables and filters are specified for $50\ \Omega$.

A **matching network** of lossless parts transforms $Z_L$ to $Z_0$ at the design frequency.

</div>
<div>
  <p class="say small">

Lecture 6 met $\Gamma = (\eta_2 - \eta_1)/(\eta_2 + \eta_1)$ for waves. Today the same ratio, for circuits.

</p>
  <p class="say small" mt-6>The Smith chart turns every matching calculation into <span class="mark">moves along circles</span>.</p>
</div>
</div>

<!--
Clock 0:01 to 0:02.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Reflection Coefficient</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
One complex number<br><span text="[#E0A82E]">describes a load.</span>
</h1>

---
part: 1
glow: left
---

<div class="eyebrow">Reflection Coefficient</div>

# The Reflection Coefficient of a Load

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

With the normalised impedance $z = Z_L/Z_0 = r + jx$:

$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0} = \frac{z - 1}{z + 1} = |\Gamma|\,e^{j\theta_\Gamma}$$

From $|\Gamma|$ follow the figures quoted on datasheets:

$$\text{VSWR} = \frac{1 + |\Gamma|}{1 - |\Gamma|},\qquad RL = -20\log_{10}|\Gamma|\ \text{dB}$$

and the fraction of power delivered, $1 - |\Gamma|^2$.

</div>
<div class="compact">

| Load | $z$ | $\Gamma$ | VSWR |
|---|---|---|---|
| Matched | $1$ | $0$ | $1$ |
| Short circuit | $0$ | $-1$ | $\infty$ |
| Open circuit | $\infty$ | $+1$ | $\infty$ |
| $100\ \Omega$ on $50\ \Omega$ | $2$ | $1/3$ | $2$ |
| Passive load | $r \ge 0$ | $\lvert\Gamma\rvert \le 1$ | $\ge 1$ |

</div>
</div>

<!--
Clock 0:02 to 0:06 (4 min). VSWR 2 means 11 percent of the power reflected, return loss 9.5 dB: a common specification.
-->

---
layout: video
part: 1
video: /videos/part5/P5-41-ReflectionOnLine.mp4
vtitle: Reflection coefficient on a line
---

<div class="eyebrow">Reflection Coefficient</div>

# $\Gamma$ Seen Along a Line

::right::

<div class="label">Idea</div>

A line of impedance $Z_0$ ends in $Z_L \ne Z_0$: part of the incident wave is reflected, and the ratio at the load is one complex number $\Gamma_L$. Seen a distance $d$ towards the generator, $\Gamma(d) = \Gamma_L e^{-j2\beta d}$ turns clockwise; half a wavelength is one full turn.

<div class="label">Learning outcome</div>

Treat $\Gamma$ as a point in the complex plane that moves as you move along a line.

<!--
Clock 0:06 to 0:09 (3 min). Only the idea is needed here; transmission lines are not examined beyond this.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · The Chart</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
An impedance grid<br><span text="[#E0A82E]">on the Γ plane.</span>
</h1>

---
part: 2
glow: right
---

<div class="eyebrow">The Chart</div>

# Building the Smith Chart

<div class="grid grid-cols-[1.3fr_1fr] gap-8 mt-2 items-center">
  <img src="/figures/lecture8/smith-chart.svg" class="fig" style="height: 300px" alt="A Smith chart: the unit circle with circles of constant resistance r = 0.2, 0.5, 1, 2, 5 all touching the open-circuit point on the right, and arcs of constant reactance plus and minus j0.2 to j5. The short circuit is at the left, the open circuit at the right, the match at the centre. The upper half is inductive, the lower half capacitive, and the rim is r = 0, magnitude of Gamma = 1.">
  <div>

Map every passive $z = r + jx$ through $\Gamma = (z - 1)/(z + 1)$:

- lines of constant $r$ become **circles**, centre $\left(\frac{r}{1+r}, 0\right)$, radius $\frac{1}{1+r}$;
- lines of constant $x$ become **arcs**, centre $\left(1, \frac{1}{x}\right)$, radius $\frac{1}{|x|}$;
- the whole right half-plane fits inside $|\Gamma| \le 1$.

</div>
</div>

<!--
Clock 0:09 to 0:13 (4 min). Derive one circle on the board if time allows.
-->

---
layout: video
part: 2
video: /videos/part5/P5-42-MobiusMap.mp4
vtitle: The map from the z plane to the disc
---

<div class="eyebrow">The Chart</div>

# Bending the $z$ Plane into a Disc

::right::

<div class="label">Idea</div>

The grid of the right half $z$-plane is mapped point by point through $\Gamma = (z - 1)/(z + 1)$: constant-$r$ lines curl into circles, constant-$x$ lines into arcs, the imaginary axis into the rim and $z = 1$ into the centre.

<div class="label">Learning outcome</div>

Explain the Smith chart as a coordinate grid, not a new kind of mathematics.

<!--
Clock 0:13 to 0:15 (2 min).
-->

---
part: 2
glow: left
---

<div class="eyebrow">The Chart</div>

# Reading the Chart

<div class="grid grid-cols-[1.35fr_1fr] gap-8 mt-2 items-center">
  <img src="/figures/lecture8/smith-read.svg" class="fig" style="height: 290px" alt="The load z = 1.2 + j0.6 is plotted where the r = 1.2 circle meets the x = 0.6 arc. A gold arrow from the centre to the point has length magnitude Gamma = 0.28 at 56 degrees; a dashed gold circle through it crosses the right-hand axis at VSWR = 1.77. Return loss is 11.1 dB.">
  <div>

$Z_L = 60 + j30\ \Omega$ on $50\ \Omega$:

1. Normalise: $z = 1.2 + j0.6$.
2. Plot it on the $r = 1.2$ circle and $x = 0.6$ arc.
3. The distance from the centre is $|\Gamma| = 0.28$; the angle is $56^\circ$.
4. The constant-$|\Gamma|$ circle crosses the right axis at $r = \text{VSWR} = 1.77$.

Every load on that circle shares $|\Gamma|$, VSWR and return loss.

</div>
</div>

<!--
Clock 0:15 to 0:18 (3 min). Check: Gamma = (0.2 + j0.6)/(2.2 + j0.6).
-->

---
layout: video
part: 2
video: /videos/part5/P5-43-ReadingTheChart.mp4
vtitle: Reading magnitude of Gamma, VSWR and return loss
---

<div class="eyebrow">The Chart</div>

# Compass and Ruler

::right::

<div class="label">Idea</div>

A short, a match and an open are plotted, then $Z_L = 60 + j30\ \Omega$. A compass at the centre gives $|\Gamma|$; where its circle crosses the right-hand axis, $r$ equals the VSWR.

<div class="label">Learning outcome</div>

Read $|\Gamma|$, VSWR and return loss from a plotted load.

<!--
Clock 0:18 to 0:20 (2 min).
-->

---
layout: video
part: 2
video: /videos/part5/P5-45-AdmittanceChart.mp4
vtitle: The admittance chart
---

<div class="eyebrow">The Chart</div>

# Admittances: a Half-Turn

::right::

<div class="label">Idea</div>

$y = 1/z$ sits at $-\Gamma$: a half-turn about the centre. Equivalently, keep the point and turn the whole grid by $180^\circ$: that is the admittance (Y) chart. The same dot reads $z$ on one grid and $y = g + jb$ on the other.

<div class="label">Learning outcome</div>

Convert between $z$ and $y$ on the chart, and know which grid each kind of part uses.

<!--
Clock 0:20 to 0:24 (4 min including discussion). Series parts add impedance (Z grid); shunt parts add admittance (Y grid).
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Lumped Matching</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Two parts,<br><span text="[#E0A82E]">two moves to the centre.</span>
</h1>

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">Demo · Lumped Matching · Predict</div>

# Add a Shunt Capacitor

<div class="say small" mt-4 mr-32>

A NanoVNA on the projector shows a 200 Ω load at $r = 4$. I solder a capacitor across it. The point moves:

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Clockwise along its constant-g circle', 'Up along its constant-r circle', 'Straight to the centre', 'Anticlockwise round the chart']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

A shunt element adds susceptance, so $g$ stays at 0.25 and the point swings clockwise onto the $r = 1$ circle at $1 - j1.73$.

A series inductor then climbs the $r = 1$ circle to the centre: $Q = \sqrt{200/50 - 1} \approx 1.73$, so 138 pF and 1.38 $\mu$H at 10 MHz (150 pF and 1.5 $\mu$H fit).

</div>
</div>

<!--
Live demo, about 8 minutes, run as predict, observe, explain: vote on Menti (1 min); if 30 to 70 percent are right, two minutes with a neighbour and re-vote; run the demo; a pair who changed their mind explains; click to reveal. Kit: NanoVNA calibrated at the end of an SMA cable, NanoVNA-Saver on a laptop for a big display, SMA open, short and load, 1 m open coax, 200 Ohm on an SMA proto board, 150 pF and 1.5 uH. Start by sweeping the open coax: it rotates clockwise with frequency.
To make room, set the video that follows as pre-lecture viewing and spend less time on it in class.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Lumped Matching</div>

# Each Part Moves the Point Along One Circle

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-4">
<div class="compact">

| Part | Adds | Moves along | Direction |
|---|---|---|---|
| Series L | $+jx$ | constant-$r$ circle | clockwise (up) |
| Series C | $-jx$ | constant-$r$ circle | anticlockwise (down) |
| Shunt C | $+jb$ | constant-$g$ circle | clockwise |
| Shunt L | $-jb$ | constant-$g$ circle | anticlockwise |

</div>
<div>

Component values at angular frequency $\omega$:

$$L_{\text{series}} = \frac{x Z_0}{\omega},\qquad C_{\text{series}} = \frac{1}{\omega |x| Z_0}$$

$$C_{\text{shunt}} = \frac{b}{\omega Z_0},\qquad L_{\text{shunt}} = \frac{Z_0}{\omega |b|}$$

<p class="say small" mt-2>

Lossless parts never change $r$ (series) or $g$ (shunt).

</p>

</div>
</div>

<!--
Clock 0:24 to 0:27 (3 min). x and b are the normalised changes.
-->

---
layout: video
part: 3
video: /videos/part5/P5-46-ElementMoves.mp4
vtitle: Series and shunt parts move along circles
---

<div class="eyebrow">Lumped Matching</div>

# Four Parts, Four Moves

::right::

<div class="label">Idea</div>

Starting from $z = 0.5$, each single lossless part (series L, series C, shunt L, shunt C) moves the point along one circle in a set direction.

<div class="label">Learning outcome</div>

Predict the path of a point when a series or shunt L or C is added.

<!--
Clock 0:27 to 0:29 (2 min).
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Vote by hand</span><Countdown :seconds="45" label="commit" /></div>

<div class="eyebrow">Lumped Matching</div>

# Predict: The Last Move

<div class="say small" mt-6>

An L-network ends with a **series** part next to the source. Along which circle must the point travel on its final move into the centre?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :options="['The g = 1 circle', 'The r = 1 circle', 'The constant-|Γ| circle', 'The x = 0 line']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

A series part keeps $r$ fixed, and the centre has $r = 1$, so the last move must run along the $r = 1$ circle.

The first (shunt) part must therefore bring the load onto the $r = 1$ circle.

</div>
</div>

<!--
Clock 0:29 to 0:31 (2 min).
-->

---
part: 3
glow: right
---

<div class="eyebrow">Lumped Matching</div>

# Designing an L-Network

<img src="/figures/lecture8/lnetwork.svg" class="fig mt-1" style="height: 150px" alt="A source with 50 ohm internal resistance drives a series reactance jX, then a shunt susceptance jB across the load Z L. The input impedance looking into the network is 50 ohms.">

<div class="grid grid-cols-2 gap-10 mt-2">
<div>

**If $g_L \le 1$** (load inside the $g = 1$ circle): shunt part next to the load.

1. Plot $y_L$; slide along its $g$ circle to meet the $r = 1$ circle (read as $z$).
2. Slide along $r = 1$ to the centre with a series part.

</div>
<div>

**If $r_L \le 1$**: mirror the steps, series part next to the load, then shunt.

- There are two crossings, so two solutions.
- Prefer the one with smaller parts, a DC path, or the better bandwidth.

</div>
</div>

<!--
Clock 0:31 to 0:33 (2 min).
-->

---
layout: video
part: 3
video: /videos/part5/P5-47-LNetworkMatch.mp4
vtitle: L-network match with two solutions
---

<div class="eyebrow">Lumped Matching</div>

# Matching $20 + j40\ \Omega$

::right::

<div class="label">Idea</div>

To match $Z_L = 20 + j40\ \Omega$ to $50\ \Omega$ at 1 GHz, the last move must run along $r = 1$. So the first, a shunt part, slides along the load's $g$ circle until it meets $r = 1$. There are two crossings, so two networks.

<div class="label">Learning outcome</div>

Find both L-network solutions and convert the moves to component values.

<!--
Clock 0:33 to 0:35 (2 min).
-->

---
part: 3
glow: left
clicks: 1
---

<div class="eyebrow">Lumped Matching · Worked Example</div>

# $20 + j40\ \Omega$ to $50\ \Omega$ at 1 GHz

<div class="grid grid-cols-[1fr_1.1fr] gap-6 mt-2 items-center">
  <img src="/figures/lecture8/smith-lmatch.svg" class="fig" style="height: 260px" alt="Smith chart with z L = 0.4 + j0.8 at the upper left. A dashed teal g = 0.5 circle and the r = 1 circle are drawn. Solution 1, gold: along the g circle clockwise down to 1 minus j1, then up along r = 1 to the centre. Solution 2, grey dashed: a short move along the g circle to 1 plus j1, then down along r = 1 to the centre.">
  <div>

$z_L = 0.4 + j0.8$, $y_L = 0.5 - j1.0$

The $g = 0.5$ circle meets $r = 1$ at $y = 0.5 \pm j0.5$.

<div v-click="1">

**Solution 1**: $\Delta b = +1.5$, then $z = 1 - j1$, $\Delta x = +1$

shunt $C = 4.77$ pF, series $L = 7.96$ nH

**Solution 2**: $\Delta b = +0.5$, then $z = 1 + j1$, $\Delta x = -1$

shunt $C = 1.59$ pF, series $C = 3.18$ pF

</div>
</div>
</div>

<!--
Clock 0:35 to 0:39 (4 min). Z0 = 50 ohm, omega = 2 pi 1e9. Solution 2 blocks DC; solution 1 passes it.
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · Lines and Bandwidth</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Rotate with a line,<br><span text="[#E0A82E]">match at one frequency.</span>
</h1>

---
layout: video
part: 4
video: /videos/part5/P5-44-LineRotation.mp4
vtitle: Moving along a line rotates Gamma
---

<div class="eyebrow">Lines and Bandwidth</div>

# A Line Rotates the Point

::right::

<div class="label">Idea</div>

Moving a distance $d$ towards the generator multiplies $\Gamma$ by $e^{-j2\beta d}$: a clockwise turn at constant $|\Gamma|$. A quarter wavelength is a half-turn, so $z_{in} = 1/z_L$; half a wavelength brings the point back.

<div class="label">Learning outcome</div>

Use a length of line as a matching element, including the quarter-wave transformer $Z_0 = \sqrt{Z_1Z_2}$.

<!--
Clock 0:39 to 0:41 (2 min).
-->

---
layout: video
part: 4
video: /videos/part5/P5-48-SingleStubMatch.mp4
vtitle: Single-stub match
---

<div class="eyebrow">Lines and Bandwidth</div>

# The Single-Stub Match

::right::

<div class="label">Idea</div>

For $Z_L = 100 + j50\ \Omega$ on $50\ \Omega$, plot $y_L = 0.4 - j0.2$. Move towards the generator until the point reaches the $g = 1$ circle ($d = 0.199\lambda$, $y = 1 + j1$), then cancel $+j1$ with a short-circuited stub, $y = -j\cot\beta\ell$, of length $\lambda/8$.

<div class="label">Learning outcome</div>

Design a single-stub match: find the distance and the stub length.

<!--
Clock 0:41 to 0:44 (3 min). The second solution is d = 0.375 lambda, y = 1 - j1, stub 3 lambda/8. Stubs suit printed circuits at microwave frequencies, where they are just copper.
-->

---
layout: video
part: 4
video: /videos/part5/P5-49-MatchBandwidth.mp4
vtitle: Bandwidth of a match
---

<div class="eyebrow">Lines and Bandwidth</div>

# A Match Holds Over a Band

::right::

<div class="label">Idea</div>

The L-network for $20 + j40\ \Omega$ is exact only at 1 GHz. Sweeping 0.6 to 1.4 GHz, the input impedance curls past the centre; the part of the trace inside the VSWR $\le 2$ circle ($|\Gamma| \le 1/3$) is the usable band.

<div class="label">Learning outcome</div>

Judge the bandwidth of a match from its frequency locus.

<!--
Clock 0:44 to 0:47 (3 min). More sections, or a path that stays close to the centre (low Q), widen the band.
-->

---
glow: left
---

<div class="eyebrow">Try It · Live</div>

# Smith Chart Explorer

<div class="mt-3">
<Explorer tab="smith" :w="880" :h="290" />
</div>

<div class="grid grid-cols-3 gap-5 mt-1 text-sm leading-snug">
<div class="try">

It opens on $20 + j40\ \Omega$ at 1 GHz. Match 1 is the network we just designed.

</div>
<div class="try">

Try $100 + j50\ \Omega$. Why are there only two matches now?

</div>
<div class="try">

Slide the line length. The point circles at constant $|\Gamma|$, so VSWR never changes.

</div>
</div>

<!--
Optional, 3 min. 100 + j50 has r = 2 > 1, so only the shunt-first networks exist.
-->

---
glow: right
---

<div class="eyebrow">Back to the Problem</div>

# 38% Reflected, Fixed with Two Parts

<div class="mt-6" text-lg>

$\Gamma = \dfrac{(20 + j40) - 50}{(20 + j40) + 50} = \dfrac{-30 + j40}{70 + j40}$, $|\Gamma| = 50/80.6 = 0.62$

$|\Gamma|^2 = 0.38$: 38% of the power is reflected, a mismatch loss of about 2.1 dB.

An L-network (the worked example today, at 1 GHz) moves the point to the centre of the chart; at 2.4 GHz the same method gives new values.

</div>

<!--
2 minutes. Mismatch loss = -10 log(1 - 0.385) = 2.1 dB.
-->

---
glow: right
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# Match Across a Band

<div class="say small" mt-3>Design an L-network that works over a band, not just at one frequency.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Design an L-network to match a 25 − j15 Ω load to 50 Ω at 2.4 GHz, then write Python to plot |Γ| and VSWR from 2.3 to 2.5 GHz. Suggest how to widen the bandwidth.”

</div>
<div class="verify">

**Then verify it**

- Follow the same path on the Smith chart tab
- |Γ| = 0 at 2.4 GHz
- Check the sweep on the NanoVNA

</div>
</div>

<div class="ai-foot">Copilot is free with your UofG account. Note the tool and the prompt that worked, and add good prompts to the class library.</div>

<!--
2 minutes in class; the task itself is after the lecture. Have students compare the two L-network solutions; one is usually broader.
-->

---
glow: right
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

$\Gamma = (z - 1)/(z + 1)$; VSWR and return loss follow from $|\Gamma|$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

The Smith chart is the $z$ grid drawn on the $\Gamma$ plane; $y$ is a half-turn away.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

Series parts move along constant $r$, shunt parts along constant $g$; an L-network is two such moves.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

A line rotates the point clockwise; a match is exact at one frequency and holds over a band.

</div></div>
</div>

<p class="say small" mt-6>Next: Tutorial 2, a full match on the chart.</p>

<div class="skills"><b>Skills you used today:</b> graphical problem solving; designing with standard component values; using a vector network analyser.</div>

<!--
Clock 0:48 to 0:50. Bring printed Smith charts and compasses to the tutorial.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 8</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Tutorial 2, matching on the Smith chart</div>

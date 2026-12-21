---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 8: The Smith Chart and Matching Networks'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 8: the reflection coefficient, the Smith
  chart as an impedance grid on the reflection-coefficient plane, and the design of L-network
  and single-stub matches.
  Hasan T Abbas, University of Glasgow.
block: 5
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
preload: false
fonts:
  provider: none
exportFilename: ENG3023-Lecture-8-Smith-Chart-Matching
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 · Electromagnetic Compatibility</div>

<h1 class="cv-title">The Smith Chart and <span>Matching</span></h1>

<div class="cv-sub">Lecture 8: designing a match with a compass instead of algebra</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering</div>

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

<div class="label">Common questions</div>

- Why does the image disappear below the plane? *It only reproduces the field above; below, the field is zero.*
- Poisson or Laplace? *Poisson where there is charge, Laplace in charge-free regions.*

</div>
</div>

<!--
Clock: first 3 minutes. Retrieval practice: students answer both on paper with no notes (2 min), then click to reveal.
"You asked": replace these with the top two answers to last lecture's Menti question "What is still unclear?", one line of response each. The ones here are the usual sticking points.
-->

---
glow: right
---

<div class="eyebrow">Today · Motivating Problem</div>

# Why Match?

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-start">
<div>

When a load $Z_L$ differs from the reference impedance $Z_0$ (typically $50\ \Omega$), part of the incident power is reflected—reducing power delivered to an antenna and causing ringing on interconnects.

A **matching network** of lossless reactive elements transforms $Z_L$ to $Z_0$ at the design frequency.

</div>
<div>
<div class="try" text-base>

**Today's problem:** A $2.4\ \text{GHz}$ chip antenna on a battery-powered sensor measures $Z_L = 20 + j40\ \Omega$. **What fraction of incident power is reflected, and how can two lumped reactive elements match it to $50\ \Omega$?**

</div>
<p class="say small" mt-5>The Smith chart turns impedance matching into <span class="mark">trajectories along circles</span>.</p>
</div>
</div>

<!--
Clock 0:03 to 0:05 (2 min). Link Lecture 6's wave reflection coefficient to circuit matching and introduce the 2.4 GHz chip-antenna problem.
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

<div class="lab">

<b>Labs 2 &amp; 3 connection:</b> the VNA measures $S_{11} = \Gamma$ directly in dB (return loss) and plots it straight onto the Smith chart.

</div>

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
  <img :src="'figures/lecture8/smith-chart.svg'" class="fig" style="height: 300px" alt="A Smith chart: the unit circle with circles of constant resistance r = 0.2, 0.5, 1, 2, 5 all touching the open-circuit point on the right, and arcs of constant reactance plus and minus j0.2 to j5. The short circuit is at the left, the open circuit at the right, the match at the centre. The upper half is inductive, the lower half capacitive, and the rim is r = 0, magnitude of Gamma = 1.">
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
  <img :src="'figures/lecture8/smith-read.svg'" class="fig" style="height: 290px" alt="The load z = 1.2 + j0.6 is plotted where the r = 1.2 circle meets the x = 0.6 arc. A gold arrow from the centre to the point has length magnitude Gamma = 0.28 at 56 degrees; a dashed gold circle through it crosses the right-hand axis at VSWR = 1.77. Return loss is 11.1 dB.">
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

<div class="cues"><span class="cue opt">Self-study clip</span></div>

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
Two reactive elements,<br><span text="[#E0A82E]">two trajectories to the centre.</span>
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
  <Predict :mono="false" :options="['Clockwise along its constant-g circle', 'Up along its constant-r circle', 'Straight to the centre', 'Anticlockwise around the chart']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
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

# Impedance Trajectories of Lumped Elements

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-4">
<div class="compact">

| Element | Adds | Trajectory | Direction |
|---|---|---|---|
| Series $L$ | $+jx$ | constant-$r$ circle | clockwise (up) |
| Series $C$ | $-jx$ | constant-$r$ circle | anticlockwise (down) |
| Shunt $C$ | $+jb$ | constant-$g$ circle | clockwise |
| Shunt $L$ | $-jb$ | constant-$g$ circle | anticlockwise |

</div>
<div>

Component values at angular frequency $\omega$:

$$L_{\text{series}} = \frac{x Z_0}{\omega},\qquad C_{\text{series}} = \frac{1}{\omega |x| Z_0}$$

$$C_{\text{shunt}} = \frac{b}{\omega Z_0},\qquad L_{\text{shunt}} = \frac{Z_0}{\omega |b|}$$

<p class="say small" mt-2>

Lossless elements leave $r$ invariant (series) or $g$ invariant (shunt).

</p>

</div>
</div>

<!--
Clock 0:24 to 0:27 (3 min). x and b are the normalised reactance and susceptance changes.
-->

---
layout: video
part: 3
video: /videos/part5/P5-46-ElementMoves.mp4
vtitle: Series and shunt elements move along circles
---

<div class="eyebrow">Lumped Matching</div>

# Four Lumped Elements, Four Trajectories

::right::

<div class="label">Idea</div>

Starting from $z = 0.5$, each lossless element (series $L$, series $C$, shunt $L$, shunt $C$) traces a distinct constant-$r$ or constant-$g$ arc.

<div class="label">Learning outcome</div>

Predict the Smith-chart trajectory when a series or shunt $L$ or $C$ is added.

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

# Predict: The Final Trajectory

<div class="say small" mt-6>

An L-network ends with a **series** element next to the source. Along which circle must the impedance travel on its final step to the centre?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :options="['The g = 1 circle', 'The r = 1 circle', 'The constant-|Γ| circle', 'The x = 0 line']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

A series element holds $r$ constant, and the matched centre lies on $r = 1$, so the final step must follow the $r = 1$ circle.

The first (shunt) element must therefore bring the load onto the $r = 1$ circle.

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

<img :src="'figures/lecture8/lnetwork.svg'" class="fig mt-1" style="height: 150px" alt="A source with 50 ohm internal resistance drives a series reactance jX, then a shunt susceptance jB across the load Z L. The input impedance looking into the network is 50 ohms.">

<div class="grid grid-cols-2 gap-10 mt-2">
<div>

**If $g_L \le 1$** (load **outside** the $g = 1$ circle, including inside $r = 1$): shunt element next to the load.

1. Plot $y_L$; trace along its constant-$g$ circle to intersect $r = 1$ (read as $z$).
2. Trace along $r = 1$ to the centre with a series element.

</div>
<div>

**If $r_L \le 1$** (load **outside** the $r = 1$ circle, including inside $g = 1$): mirror the steps—series element next to the load, then shunt.

- Loads **outside both** circles ($r_L \le 1$ and $g_L \le 1$) admit all four networks (two shunt-first, two series-first).
- Select by practical component values, DC path, or bandwidth.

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

To match $Z_L = 20 + j40\ \Omega$ to $50\ \Omega$ at 1 GHz, the final step runs along $r = 1$. The first (shunt) element therefore traces along the load's constant-$g$ circle until it intersects $r = 1$. Two intersections yield two matching networks.

<div class="label">Learning outcome</div>

Find both L-network solutions and convert the normalised trajectories to component values.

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
  <img :src="'figures/lecture8/smith-lmatch.svg'" class="fig" style="height: 260px" alt="Smith chart with z L = 0.4 + j0.8 at the upper left. A dashed teal g = 0.5 circle and the r = 1 circle are drawn. Solution 1, gold: along the g circle clockwise down to 1 minus j1, then up along r = 1 to the centre. Solution 2, grey dashed: a short move along the g circle to 1 plus j1, then down along r = 1 to the centre.">
  <div>

$z_L = 0.4 + j0.8$, $y_L = 0.5 - j1.0$

The $g = 0.5$ circle intersects $r = 1$ at $y = 0.5 \pm j0.5$.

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
part: 3
glow: bottom
---

<div class="eyebrow">Explore · Live notebook</div>

# Design the Match Yourself

<Notebook name="l8_smith_match" title="Smith chart L-network design" />

<!--
3 to 5 minutes. Shunt C then series L. Drag the shunt C until the teal arc lands on the r = 1 circle (about 4.8 pF), then the series L to the centre (about 8 nH). Read the 10 dB band on the right. Switch the reveal on to show all four textbook solutions; ask which one passes DC.
Click into the notebook to use it; PageDown/PageUp still change slides, Escape returns focus to the deck. Python starts one slide ahead; the first load needs internet (about 10 s). Offline fallback: marimo run notebooks/l8_smith_match.py on the lecture PC.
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

<div class="cues"><span class="cue opt">Self-study clip</span></div>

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
part: 4
glow: right
---

<div class="eyebrow">Back to the Problem</div>

# 38% Reflected, Matched with Two Elements

<div class="mt-6" text-lg>

$\Gamma = \dfrac{(20 + j40) - 50}{(20 + j40) + 50} = \dfrac{-30 + j40}{70 + j40}$, $|\Gamma| = 50/80.6 = 0.62$

$|\Gamma|^2 = 0.38$: 38% of the incident power is reflected, a mismatch loss of about 2.1 dB.

An L-network (worked at 1 GHz above) transforms the load to the centre of the chart; at 2.4 GHz the same procedure yields scaled component values.

</div>

<!--
2 minutes. Mismatch loss = -10 log(1 - 0.385) = 2.1 dB.
-->

---
part: 4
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

- Follow the same path on a printed Smith chart
- |Γ| = 0 at 2.4 GHz
- Check the sweep on the NanoVNA

</div>
</div>

<div class="ai-foot">Copilot is available with your UofG account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
2 minutes in class; the task itself is after the lecture. Have students compare the two L-network solutions; one is usually broader.
-->

---
part: 4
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

Series elements trace constant-$r$ circles, shunt elements trace constant-$g$ circles; an L-network combines two such trajectories.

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

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

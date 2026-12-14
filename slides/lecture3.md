---
theme: default
title: "ENG3023 Electromagnetic Compatibility, Lecture 3: Maxwell's Equations in Differential Form"
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 3: divergence and curl, the differential
  form of Maxwell's equations, materials, phasors, and the coupling map.
  Hasan T Abbas, University of Glasgow.
lectureTag: 'ENG3023 · Lecture 3'
parts: ['Divergence and Curl', 'Differential Form', 'Materials', 'Phasors']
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
exportFilename: ENG3023-Lecture-3-Maxwell-Differential-Form
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Maxwell's Equations, <span>Part 2</span></h1>

<div class="cv-sub">Lecture 3: the same four laws at a point</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes).
Opening, 0:00 to 0:02.
Part 1, divergence and curl, 0:02 to 0:16 (videos P2-14, P2-15, P2-16).
Part 2, differential form, 0:16 to 0:26 (Exercises L3.1 to L3.3).
Part 3, materials, 0:26 to 0:33.
Part 4, phasors and the coupling map, 0:33 to 0:48 (videos P2-17, P2-18, P2-19; seawater example).
Close, 0:48 to 0:50.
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

**1.** Which of Maxwell's equations says magnetic field lines have no ends?

<div v-click="1" class="ans">

Gauss's law for magnetism, $\oint \vec{B}\cdot d\vec{S} = 0$.

</div>
</div>
<div class="try">

**2.** Why did Maxwell add the displacement current?

<div v-click="1" class="ans">

Without it, Ampère's law gives two different answers for two surfaces on the same loop round a charging capacitor.

</div>
</div>
</div>
<div>

<div class="label">You asked</div>

- Is displacement current a real current? *No charge moves, but it makes $\vec{H}$ just like a conduction current.*
- When do I use Gauss's law? *Only when symmetry makes $\vec{D}$ constant over the surface.*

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

# Is Seawater a Conductor?

<div class="say" mt-8>

A chemist says seawater conducts. A microwave engineer says it is a lossy dielectric. **Who is right?**

</div>

<p class="say small" mt-8>Keep it in mind: we solve it with today's ideas before the end of the lecture.</p>

<!--
1 minute. Both, at different frequencies: today's ratio sigma / omega epsilon settles it.
-->

---
glow: right
---

<div class="eyebrow">Today</div>

# From a Region to a Point

<div class="grid grid-cols-2 gap-12 mt-8">
<div>

<div class="label">Integral form (Lecture 2)</div>

Fields over a finite surface or around a closed path: $\oint_S$ and $\oint_C$.

Global, averaged behaviour: total flux, total circulation.

</div>
<div>

<div class="label">Differential form (today)</div>

Fields at each point in space: $\nabla\cdot$ and $\nabla\times$.

Local behaviour: is there a source here? Is the field circulating here?

</div>
</div>

<p class="say" mt-10>Not new laws: the <span class="mark">same four equations</span>, written locally.</p>

<!--
Clock 0:01 to 0:02.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Divergence and Curl</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Does it spread out?<br><span text="[#E0A82E]">Does it swirl?</span>
</h1>

---
part: 1
glow: left
---

<div class="eyebrow">Divergence and Curl</div>

# Divergence and Curl: Physical Meaning

<img :src="'figures/lecture3/div-curl.svg'" class="fig mt-2" style="height: 250px" alt="Left: divergence, red arrows spreading out from a point source: net flux out of a point. Right: curl, blue arrows circulating around a point where a small paddle wheel turns: local rotation.">

<div class="grid grid-cols-2 gap-10 mt-2">
<div>

$\nabla\cdot\vec{A} = \lim_{\Delta V\to0}\dfrac{\oint_S \vec{A}\cdot d\vec{S}}{\Delta V}$: outward flux per unit volume. Gauss's laws use it.

</div>
<div>

$\nabla\times\vec{A}$: circulation per unit area, its direction the axis of rotation. Faraday and Maxwell–Ampère use it.

</div>
</div>

<!--
Clock 0:02 to 0:05 (3 min). Positive divergence is a local source, negative a sink, zero neither. Non-zero curl means a paddle wheel placed there would turn.
-->

---
layout: video
part: 1
video: /videos/part2/P2-14-Divergence.mp4
vtitle: Divergence as flux per volume
---

<div class="eyebrow">Divergence and Curl</div>

# Divergence: Shrink the Box

::right::

<div class="label">Idea</div>

For $\vec{E} = (0.9\sin(x/1.5),\ 0.3)$ the outward flux of a small 2D box divided by its area (the 2D analogue of volume) converges to $\nabla\cdot\vec{E} = 0.6\cos(x/1.5)$ as the box shrinks.

<div class="label">Learning outcome</div>

Interpret $\nabla\cdot\vec{E}$ as the flux leaving a tiny volume, and its sign as source or sink.

<!--
Clock 0:05 to 0:07 (2 min).
-->

---
part: 1
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">Demo · Curl · Predict</div>

# Curl Outside a Wire

<div class="say small" mt-4 mr-32>

A ring of compasses round a wire carrying a few amps: the needles form a circle. Outside the wire, the curl of $\vec{H}$ is:

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Positive', 'Zero', 'Negative', 'Depends on the distance']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

The lines circle the wire, but curl measures **local** rotation. Outside the wire $\vec{J} = 0$, so $\nabla\times\vec{H} = 0$; a tiny paddle wheel there would not turn. Only inside the wire is the curl non-zero.

Reverse the current: every needle flips.

</div>
</div>

<!--
Live demo, about 8 minutes, run as predict, observe, explain: vote on Menti (1 min); if 30 to 70 percent are right, two minutes with a neighbour and re-vote; run the demo; a pair who changed their mind explains; click to reveal. Kit: thick vertical wire through a card, current-limited bench supply (pulse it, the wire heats), 6 to 8 small compasses, iron filings in a sealed case. Fallback: a phone magnetometer app.
To make room, set the video that follows as pre-lecture viewing and spend less time on it in class.
-->

---
layout: video
part: 1
video: /videos/part2/P2-15-Curl.mp4
vtitle: Curl as local rotation
---

<div class="eyebrow">Divergence and Curl</div>

# Curl: Where Does the Paddle Wheel Turn?

::right::

<div class="label">Idea</div>

Inside a conductor carrying uniform $\vec{J}$, $H = Jr/2$ and $\nabla\times\vec{H} = \vec{J}$: the wheel turns. Outside, $H = Ja^2/2r$ still circles the wire, but $\nabla\times\vec{H} = 0$: the wheel does not turn.

<div class="label">Learning outcome</div>

Separate "the field circles round" from "the field has curl here".

<!--
Clock 0:07 to 0:09 (2 min). The classic misconception: field lines that circle do not mean curl at that point.
-->

---
part: 1
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Vote by hand</span><Countdown :seconds="30" label="commit" /></div>

<div class="eyebrow">Divergence and Curl</div>

# Predict: Curl Outside a Wire

<div class="say small" mt-6>

A long straight wire carries a steady current $I$. In the air **outside** the wire, $\vec{H}$ circles around it as $H_\phi = I/(2\pi r)$. What is $\nabla\times\vec{H}$ at a point in the air?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Zero', 'Points along the wire', 'Points radially outward', 'Circles with H']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

By Ampère's law $\nabla\times\vec{H} = \vec{J}$. There is **no current density** in the air outside the wire, so $\nabla\times\vec{H} = 0$ even though the field lines form closed circles.

</div>
</div>

<!--
Clock 0:09 to 0:11 (2 min). Directly reinforces P2-15-Curl: circulating field lines do not imply non-zero local curl.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Divergence and Curl</div>

# Two Mathematical Bridges

<img :src="'figures/lecture3/theorems.svg'" class="fig mt-4" style="height: 300px" alt="Left: divergence theorem. A closed surface S encloses volume V, with outward surface elements dS; the flux through S equals the volume integral of the divergence. Right: Stokes's theorem. An open surface S bounded by contour C, with normal dS by the right-hand rule; the circulation round C equals the surface integral of the curl.">

<div class="grid grid-cols-2 gap-10 mt-2 text-center">
  <p text-lg>Converts the two <b>Gauss</b> laws.</p>
  <p text-lg>Converts <b>Faraday</b> and <b>Maxwell–Ampère</b>.</p>
</div>

<!--
Clock 0:09 to 0:12 (3 min).
-->

---
layout: video
part: 1
video: /videos/part2/P2-16-IntegralTheorems.mp4
vtitle: Stokes and divergence theorems by tiling
---

<div class="eyebrow">Divergence and Curl</div>

# Why the Theorems Work: Tiling

::right::

<div class="label">Idea</div>

Tile a surface into small cells. Shared inner edges cancel, so the circulations of all cells add up to the circulation round the outer edge. The same cancellation over shared faces gives the divergence theorem.

<div class="label">Learning outcome</div>

Explain both theorems as "local pieces add up, inner boundaries cancel".

<!--
Clock 0:12 to 0:16 (4 min, with questions).
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Differential Form</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Four equations<br><span text="[#E0A82E]">at every point.</span>
</h1>

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="120" label="click to start" /></div>

<div class="eyebrow">Differential Form · Exercise L3.1</div>

# From Gauss's Law to $\nabla\cdot\vec{D} = \rho_v$

<div class="grid grid-cols-2 gap-12 mt-6">
<div>

Starting from

$$\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}} = \int_V \rho_v\,dV$$

show that $\nabla\cdot\vec{D} = \rho_v$.

*Hint:* use the divergence theorem.

</div>
<div v-click="1">

$$\oint_S \vec{D}\cdot d\vec{S} = \int_V \nabla\cdot\vec{D}\,dV$$

so

$$\int_V \left(\nabla\cdot\vec{D} - \rho_v\right)dV = 0$$

for **any** volume $V$. Hence $\nabla\cdot\vec{D} = \rho_v$ at every point.

</div>
</div>

<!--
Clock 0:16 to 0:20 (4 min). Review Question 2 on the next slide does the same with Stokes and Faraday.
-->

---
part: 2
glow: right
clicks: 1
---

<div class="eyebrow">Differential Form · Exercise L3.2</div>

# From Faraday's Law to $\nabla\times\vec{E}$

<div class="grid grid-cols-2 gap-12 mt-6">
<div>

Starting from

$$\oint_C \vec{E}\cdot d\vec{l} = -\frac{d}{dt}\int_S \vec{B}\cdot d\vec{S}$$

show that $\nabla\times\vec{E} = -\partial\vec{B}/\partial t$.

*Hint:* use Stokes's theorem; keep $S$ fixed in time.

</div>
<div v-click="1">

$$\int_S (\nabla\times\vec{E})\cdot d\vec{S} = -\int_S \frac{\partial\vec{B}}{\partial t}\cdot d\vec{S}$$

$$\int_S \left(\nabla\times\vec{E} + \frac{\partial\vec{B}}{\partial t}\right)\cdot d\vec{S} = 0$$

for **any** surface $S$, so $\nabla\times\vec{E} = -\partial\vec{B}/\partial t$.

</div>
</div>

<!--
Clock 0:20 to 0:23 (3 min).
-->

---
part: 2
glow: left
---

<div class="eyebrow">Differential Form</div>

# Maxwell's Equations: Differential Form

<div class="mt-6">

| Equation | Operator | Physical meaning |
|---|---|---|
| $\nabla\cdot\vec{D} = \rho_v$ | divergence | <span class="efield">Charge is the local source of electric flux</span> (Gauss, electric) |
| $\nabla\cdot\vec{B} = 0$ | divergence | <span class="hfield">No magnetic monopoles</span> (Gauss, magnetic) |
| $\nabla\times\vec{E} = -\dfrac{\partial\vec{B}}{\partial t}$ | curl | A changing $\vec{B}$ makes a circulating $\vec{E}$ (Faraday) |
| $\nabla\times\vec{H} = \vec{J} + \dfrac{\partial\vec{D}}{\partial t}$ | curl | Current and a changing $\vec{D}$ make a circulating $\vec{H}$ (Maxwell–Ampère) |

</div>

<p class="say small" mt-6>Gauss laws: <span class="mark">divergence</span>. Faraday and Maxwell–Ampère: <span class="mark">curl</span>.</p>

<!--
Clock 0:23 to 0:26 (3 min). This is Review Question 4 of the old deck: ask the room for the operator and meaning before revealing (cover the right two columns).
-->

---
part: 2
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="120" label="click to start" /></div>

<div class="eyebrow">Differential Form · Exercise L3.3</div>

# Divergence and Curl of a Field

<div class="grid grid-cols-2 gap-12 mt-6">
<div>

For $\vec{F} = F_m\sin x\,\sin t\;\hat{y}$, find

1. $\nabla\cdot\vec{F}$,
2. $\nabla\times\vec{F}$,

and say what they tell you about sources and circulation.

</div>
<div v-click="1">

$F_y$ does not depend on $y$, so $\nabla\cdot\vec{F} = \dfrac{\partial F_y}{\partial y} = 0$.

$$\nabla\times\vec{F} = \hat{z}\,\frac{\partial F_y}{\partial x} = F_m\cos x\,\sin t\;\hat{z}$$

No local source or sink, but local circulation wherever $\cos x \neq 0$.

</div>
</div>

<!--
Clock (spare, or set as homework).
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Materials</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
How real materials<br><span text="[#E0A82E]">answer the fields.</span>
</h1>

---
part: 3
glow: left
---

<div class="eyebrow">Materials</div>

# Constitutive Relations for EMC

<div class="grid grid-cols-3 gap-8 mt-6">
<div>

<div class="label">

Permittivity $\varepsilon$

</div>

$\vec{D} = \varepsilon\vec{E}$, $\ \varepsilon = \varepsilon_r\varepsilon_0$

How a material stores electric energy. Sets capacitance and <span class="efield">electric-field coupling</span>.

*Dielectrics:* FR4, plastics; $\varepsilon_r > 1$, $\sigma \approx 0$.

</div>
<div>

<div class="label">

Permeability $\mu$

</div>

$\vec{B} = \mu\vec{H}$, $\ \mu = \mu_r\mu_0$

How a material supports magnetic flux. Sets inductance and <span class="hfield">magnetic coupling</span>.

*Ferrites:* $\mu_r \gg 1$; beads and cores for EMI suppression.

</div>
<div>

<div class="label">

Conductivity $\sigma$

</div>

$\vec{J} = \sigma\vec{E}$

How readily current flows. Sets losses, skin depth and shielding.

*Conductors:* Cu, Al; very large $\sigma$; shields and grounds.

</div>
</div>

<!--
Clock 0:26 to 0:29 (3 min).
-->

---
part: 3
glow: right
---

<div class="eyebrow">Materials</div>

# Typical Values

<div class="grid grid-cols-2 gap-10 mt-4 compact">
<div>

| Conductor | $\sigma$ (S/m) |
|---|---|
| Silver | $6.1\times10^{7}$ |
| Copper | $5.8\times10^{7}$ |
| Aluminium | $3.5\times10^{7}$ |
| Brass | $1.1\times10^{7}$ |
| Iron | $1.0\times10^{7}$ |
| Seawater | $4$ |

</div>
<div>

| Dielectric | $\varepsilon_r$ |
|---|---|
| Air | 1.0006 |
| Teflon | 2.1 |
| FR4 glass-epoxy | about 4.5 |
| Silicon | 11.9 |
| Distilled water | 81 |
| Barium titanate | about 1200 to 10 000 |

</div>
</div>

<!--
Clock 0:29 to 0:33 (4 min). Values from Ulaby's tables in last year's deck; copper is 5.7 to 5.8 × 10^7 S/m depending on the source.
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · Phasors</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
At one frequency,<br><span text="[#E0A82E]">d/dt becomes jω.</span>
</h1>

---
part: 4
glow: left
---

<div class="eyebrow">Phasors</div>

# Sinusoidal Fields and Phasors

<img :src="'figures/lecture3/phasor.svg'" class="fig mt-2" style="height: 230px" alt="Left: the phasor F-tilde = F_m e^{j phi} drawn as an arrow in the complex plane at angle phi, rotating at omega; its projection on the real axis is F_m cos phi. Right: the corresponding time waveform F(t) = F_m cos(omega t + phi).">

<div class="grid grid-cols-2 gap-10 mt-2">
<div>

$$F(t) = F_m\cos(\omega t + \phi) = \mathrm{Re}\left\{\tilde{F}e^{j\omega t}\right\}$$

</div>
<div>

$$\frac{\partial F}{\partial t} = \mathrm{Re}\left\{j\omega\tilde{F}e^{j\omega t}\right\}\ \Rightarrow\ \frac{\partial}{\partial t}\to j\omega$$

</div>
</div>

<!--
Clock 0:33 to 0:35 (2 min). Any periodic signal is a sum of sinusoids (Lecture 1), so solving at one frequency is enough.
-->

---
layout: video
part: 4
video: /videos/part2/P2-17-Phasors.mp4
vtitle: Phasors
---

<div class="eyebrow">Phasors</div>

# The Rotating Arrow

::right::

<div class="label">Idea</div>

A sinusoid is the shadow of a rotating arrow. Differentiating in time rotates the arrow by $90^\circ$ and scales it by $\omega$: multiplication by $j\omega$.

<div class="label">Learning outcome</div>

Replace $\partial/\partial t$ by $j\omega$ and work with complex amplitudes.

<!--
Clock 0:35 to 0:37 (2 min).
-->

---
part: 4
glow: right
---

<div class="eyebrow">Phasors</div>

# Maxwell's Equations in Phasor Form

<div class="grid grid-cols-2 gap-10 mt-6 compact">
<div>

| Time domain | Phasor domain |
|---|---|
| $\nabla\cdot\vec{D} = \rho_v$ | $\nabla\cdot\tilde{\vec{D}} = \tilde{\rho}_v$ |
| $\nabla\cdot\vec{B} = 0$ | $\nabla\cdot\tilde{\vec{B}} = 0$ |
| $\nabla\times\vec{E} = -\partial\vec{B}/\partial t$ | $\nabla\times\tilde{\vec{E}} = -j\omega\mu\tilde{\vec{H}}$ |
| $\nabla\times\vec{H} = \vec{J} + \partial\vec{D}/\partial t$ | $\nabla\times\tilde{\vec{H}} = (\sigma + j\omega\varepsilon)\tilde{\vec{E}}$ |

</div>
<div>

<div class="say small">

In a conducting material the right side of Maxwell–Ampère has two parts:

</div>

$$\underbrace{\sigma\tilde{\vec{E}}}_{\text{conduction}} \quad + \quad \underbrace{j\omega\varepsilon\tilde{\vec{E}}}_{\text{displacement}}$$

Which one wins decides whether the material behaves as a conductor or a dielectric.

</div>
</div>

<!--
Clock 0:37 to 0:40 (3 min). The ratio sigma/(omega epsilon) becomes the loss tangent in Lecture 5.
-->

---
layout: video
part: 4
video: /videos/part2/P2-18-ConductionDisplacement.mp4
vtitle: Conduction against displacement current
---

<div class="eyebrow">Phasors</div>

# Conduction or Displacement?

::right::

$$\frac{|\vec{J}_c|}{|\vec{J}_d|} = \frac{\sigma}{\omega\varepsilon}$$

<div class="label">Idea</div>

$|J_c|/|E| = \sigma$ is flat in frequency; $|J_d|/|E| = \omega\varepsilon$ rises. They cross at $f = \sigma/2\pi\varepsilon$: about 0.9 GHz for seawater, beyond $10^{17}$ Hz for copper.

<div class="label">Learning outcome</div>

Decide from $\sigma/\omega\varepsilon$ whether a material is a conductor or a dielectric at a given frequency.

<!--
Clock 0:40 to 0:42 (2 min). Seawater: 4 / (2 pi × 80 × 8.854e-12) = 0.9 GHz.
-->

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="120" label="click to start" /></div>

<div class="eyebrow">Phasors · Exercise L3.4</div>

# Seawater at 1 kHz

<div class="grid grid-cols-2 gap-12 mt-6">
<div>

Seawater: $\sigma = 4$ S/m, $\varepsilon_r = 80$. At $f = 1$ kHz:

1. derive $|J_c|/|J_d|$,
2. calculate it,
3. say which current dominates.

</div>
<div v-click="1">

$$\frac{|J_c|}{|J_d|} = \frac{\sigma}{2\pi f\varepsilon_r\varepsilon_0} = \frac{4}{2\pi(10^3)(80)(8.854\times10^{-12})}$$

$$\approx 9.0\times10^{5}$$

Conduction current is about 900 000 times larger: seawater is a good conductor at 1 kHz.

</div>
</div>

<!--
Clock 0:42 to 0:45 (3 min).
-->

---
layout: video
part: 4
video: /videos/part2/P2-19-MaxwellCouplingMap.mp4
vtitle: Maxwell's equations behind each coupling path
---

<div class="eyebrow">Phasors</div>

# The Coupling Map

::right::

<div class="label">Idea</div>

Each coupling path of Lecture 1 is one term of Maxwell's equations: <span class="efield">capacitive</span> from $\nabla\cdot\vec{D} = \rho_v$, <span class="hfield">inductive</span> from Faraday, radiated from the two curl equations together.

<div class="label">Learning outcome</div>

Name the Maxwell term behind any coupling problem.

<!--
Clock 0:45 to 0:48 (3 min).
-->

---
glow: right
---

<div class="eyebrow">Back to the Problem</div>

# Both, at Different Frequencies

<div class="mt-6" text-lg>

Seawater: $\sigma \approx 4$ S/m, $\varepsilon_r \approx 81$. Compare conduction with displacement current:

$\dfrac{\sigma}{\omega\varepsilon} \approx 9\times10^{5}$ at 1 kHz: a **conductor**.

$\dfrac{\sigma}{\omega\varepsilon} \approx 0.09$ at 10 GHz: a **lossy dielectric**.

The material has not changed; the frequency decides which term in $\nabla\times\vec{H} = \sigma\vec{E} + j\omega\varepsilon\vec{E}$ wins.

</div>

<!--
2 minutes. 4 / (2 pi 1e3 x 81 x 8.854e-12) = 8.9e5; at 1e10 Hz, 0.089.
-->

---
glow: right
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# AI as Your Vector-Calculus Tutor

<div class="say small" mt-3>Use AI as a patient tutor, then check its algebra with SymPy.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Act as a Socratic tutor. Don't give me the answer: ask me questions until I can explain why the field (−y, x, 0) has curl but no divergence. Then show SymPy code that checks it.”

</div>
<div class="verify">

**Then verify it**

- Run the SymPy code yourself
- Check Stokes' theorem on a unit circle by hand
- Explain it to a neighbour without notes

</div>
</div>

<div class="ai-foot">Copilot is free with your UofG account. Note the tool and the prompt that worked, and add good prompts to the class library.</div>

<!--
2 minutes in class; the task itself is after the lecture. The Socratic instruction matters: without it, AI simply hands over the answer.
-->

---
glow: right
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

$\nabla\cdot$ is flux out of a point (a source); $\nabla\times$ is circulation at a point (a paddle wheel turns).

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

The divergence and Stokes theorems turn the integral laws into $\nabla\cdot\vec{D} = \rho_v$, $\nabla\cdot\vec{B} = 0$, $\nabla\times\vec{E} = -\partial\vec{B}/\partial t$, $\nabla\times\vec{H} = \vec{J} + \partial\vec{D}/\partial t$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

Materials enter through $\varepsilon$, $\mu$ and $\sigma$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

With phasors, $\partial/\partial t \to j\omega$; $\sigma/\omega\varepsilon$ decides conductor or dielectric.

</div></div>
</div>

<p class="say small" mt-6>Next lecture: the two curl equations become a <span class="mark">wave</span>.</p>

<div class="skills"><b>Skills you used today:</b> moving between pictures and equations; checking units and limiting cases; choosing which approximation applies.</div>

<!--
Clock 0:48 to 0:50.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 3</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: plane waves in lossless media</div>

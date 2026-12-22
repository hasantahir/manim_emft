---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 4: Plane Waves in Lossless Media'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 4: from Maxwell's equations to the wave
  equation; uniform plane waves, intrinsic impedance, phase velocity and the Poynting vector.
  Hasan T Abbas, University of Glasgow.
block: 3
lectureTag: 'ENG3023 · Lecture 4'
parts: ['The Wave Equation', 'Plane Waves', 'Impedance and Speed', 'Power Flow']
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
exportFilename: ENG3023-Lecture-4-Plane-Waves-Lossless
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 · Electromagnetic Compatibility</div>

<h1 class="cv-title">Plane Waves, <span>Lossless Media</span></h1>

<div class="cv-sub">Lecture 4: how a disturbance travels, and what it carries</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes).
Part 1, wave equation, 0:02 to 0:14 (P3-20 leapfrog, P3-21 beads).
Part 2, uniform plane waves, 0:14 to 0:24.
Part 3, intrinsic impedance and phase velocity, 0:24 to 0:40 (P3-23, P3-22, Exercises L4.1 and L4.2).
Part 4, Poynting vector, 0:40 to 0:48 (P3-24, Exercise L4.3).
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

**1.** What does $\nabla\cdot\vec{D} = \rho_v$ say at a point?

<div v-click="1" class="ans">

Electric flux leaves a point only where there is free charge there.

</div>
</div>
<div class="try">

**2.** Write $E(t) = 5\cos(\omega t - 30^\circ)$ V/m as a phasor.

<div v-click="1" class="ans">

$E = 5e^{-j30^\circ}$ V/m.

</div>
</div>
</div>
<div>

<div class="label">Common questions</div>

- Why phasors? *They turn $\partial/\partial t$ into $j\omega$, so the equations become algebra.*
- Divergence or curl? *Divergence: does the field spread from here? Curl: does it circulate here?*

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

# How Do Electric and Magnetic Fields Travel?

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-start">
<div>

In a homogeneous, source-free, lossless medium ($\rho_v = 0$, $\sigma = 0$, $\vec{J} = 0$):

$$\nabla\times\vec{E} = -\mu\frac{\partial\vec{H}}{\partial t}\qquad\text{(Faraday)}$$

$$\nabla\times\vec{H} = \varepsilon\frac{\partial\vec{E}}{\partial t}\qquad\text{(Maxwell–Ampère)}$$

<p class="say small" mt-4>A changing <span class="hfield">H</span> induces a circulating <span class="efield">E</span>; a changing <span class="efield">E</span> induces a circulating <span class="hfield">H</span>—together they <span class="mark">propagate</span>.</p>

</div>
<div>
<div class="try" text-base>

**Today's problem:** A Wi-Fi access point radiates $100\ \text{mW}$ isotropically. **What are the electric and magnetic field strengths $3\ \text{m}$ away, and in which direction does power flow?**

</div>
<div class="muted" text-base mt-4>

We will derive the wave equation, intrinsic impedance $\eta$, and Poynting vector $\vec{S}$ to answer this quantitatively before the end of the lecture.

</div>
</div>
</div>

<!--
Clock 0:03 to 0:05 (2 min). Introduce the Wi-Fi field-strength question (builds intuition for V/m and mA/m) and start from the coupled curl equations from Lecture 2.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · The Wave Equation</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Each field<br><span text="[#E0A82E]">regenerates the other.</span>
</h1>

---
layout: video
part: 1
video: /videos/part3/P3-20-LeapfrogWave-Blender.mp4
vtitle: E and H regenerate each other
---

<div class="eyebrow">The Wave Equation</div>

# Mutual Regeneration of $\vec{E}$ and $\vec{H}$

::right::

<div class="label">Idea</div>

A genuine 1D simulation of $\partial E_x/\partial t = -\frac{1}{\varepsilon}\partial H_y/\partial z$ and $\partial H_y/\partial t = -\frac{1}{\mu}\partial E_x/\partial z$: a change in <span class="efield">$\vec{E}$</span> drives <span class="hfield">$\vec{H}$</span> a step further on, which drives $\vec{E}$ further still.

<div class="label">Learning outcome</div>

Explain propagation as the two curl equations feeding each other.

<!--
Clock 0:02 to 0:04 (2 min). The scheme is the Yee (FDTD) algorithm used by commercial EMC solvers.
-->

---
part: 1
glow: left
---

<div class="eyebrow">The Wave Equation</div>

# Maxwell's Equations Lead to a Wave Equation

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-2">
<div>

Take the curl of Faraday's law and substitute Maxwell–Ampère:

$$\nabla\times(\nabla\times\vec{E}) = -\mu\frac{\partial}{\partial t}(\nabla\times\vec{H}) = -\mu\varepsilon\frac{\partial^2\vec{E}}{\partial t^2}$$

Use $\nabla\times(\nabla\times\vec{E}) = \nabla(\nabla\cdot\vec{E}) - \nabla^2\vec{E}$ with $\nabla\cdot\vec{E} = 0$:

$$\nabla^2\vec{E} - \mu\varepsilon\frac{\partial^2\vec{E}}{\partial t^2} = 0$$

and in the same way $\nabla^2\vec{H} - \mu\varepsilon\,\partial^2\vec{H}/\partial t^2 = 0$.

</div>
<div>

Compare with the standard wave equation $\nabla^2 F - \dfrac{1}{u^2}\dfrac{\partial^2 F}{\partial t^2} = 0$:

$$u = \frac{1}{\sqrt{\mu\varepsilon}}$$

In free space

$$c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} \approx 3\times10^8\ \text{m/s}$$

<p class="say small" mt-4>Maxwell predicted the speed of light from two lab constants.</p>

</div>
</div>

<!--
Clock 0:04 to 0:09 (5 min).
-->

---
layout: video
part: 1
video: /videos/part3/P3-21-WaveEquationBeads.mp4
vtitle: The wave equation bead by bead
---

<div class="eyebrow">The Wave Equation</div>

# Curvature Drives Acceleration

::right::

$$\frac{\partial^2 E}{\partial t^2} = u^2\,\frac{\partial^2 E}{\partial z^2}$$

<div class="label">Idea</div>

Each bead accelerates in proportion to how curved the string is at that point. Where the profile bends down, the bead is pulled down: the shape moves along.

<div class="label">Learning outcome</div>

Read the wave equation term by term.

<!--
Clock 0:09 to 0:14 (5 min, with questions).
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Plane Waves</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
The simplest wave,<br><span text="[#E0A82E]">and the most useful.</span>
</h1>

---
part: 2
glow: right
---

<div class="eyebrow">Plane Waves</div>

# Plane Waves and Spherical Waves

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-2 items-center">
  <img :src="'figures3d/lecture4/plane-spherical-3d.webp'" class="fig" style="height: 330px" alt="A 3D view of spherical wavefronts spreading from a point source, drawn as grey caps one wavelength apart over the same cone of directions. Near the source they are strongly curved; far away they are almost flat. A teal box on the outer two wavefronts holds a red E arrow, a blue H arrow and a dark arrow for the direction of travel, all at right angles: a patch of a spherical wave looks like a uniform plane wave.">
  <ul>
    <li>A <b>uniform plane wave</b> is the simplest form of propagation.</li>
    <li>Far from the source, a small patch of a spherical wavefront is almost flat.</li>
    <li>Waves on transmission lines, in waveguides and far from antennas look like it locally.</li>
  </ul>
</div>

<!--
Clock 0:14 to 0:16 (2 min).
-->

---
part: 2
glow: left
---

<div class="eyebrow">Plane Waves</div>

# Uniform Plane Waves in Lossless Media

<img :src="'figures3d/lecture4/plane-wave-3d.webp'" class="fig mt-2" style="height: 250px" alt="A 3D view of a uniform plane wave over two wavelengths, travelling along the dark axis. Red electric field arrows oscillate vertically and blue magnetic field arrows horizontally, in phase and at right angles to each other and to the direction of travel. Two grey square outlines mark wavefronts, planes of constant phase, one wavelength apart.">

<div class="grid grid-cols-2 gap-10 mt-2">
<div>

Fields constant over every plane perpendicular to the direction of travel. For travel along $+z$:

$\vec{E} = \hat{x}E_x(z,t)$, $\quad\vec{H} = \hat{y}H_y(z,t)$

</div>
<div>

$\vec{E}\perp\vec{H}\perp\hat{z}$: a **TEM** wave (transverse electromagnetic).

Power flows along $\vec{S} = \vec{E}\times\vec{H}$, in $+z$.

</div>
</div>

<!--
Clock 0:16 to 0:18 (2 min).
-->

---
part: 2
glow: right
---

<div class="eyebrow">Plane Waves</div>

# The Plane-Wave Equations

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

In phasor form ($e^{j\omega t}$, dropping the tilde on $\tilde{E}_x, \tilde{H}_y$ for brevity), with $E_x(z)$ and $H_y(z)$ only, the curls reduce to

$$\frac{dE_x}{dz} = -j\omega\mu H_y \qquad (1)$$

$$\frac{dH_y}{dz} = -j\omega\varepsilon E_x \qquad (2)$$

</div>
<div>

Differentiate (1) and substitute (2):

$$\frac{d^2E_x}{dz^2} = -\omega^2\mu\varepsilon E_x$$

$$\frac{d^2E_x}{dz^2} + \beta^2E_x = 0,\qquad \beta = \omega\sqrt{\mu\varepsilon}\ \ \text{rad/m}$$

$H_y$ satisfies the same equation.

</div>
</div>

<!--
Clock 0:18 to 0:21 (3 min). All other components vanish because nothing varies with x or y.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Plane Waves</div>

# Forward and Backward Waves

<div class="grid grid-cols-[1.1fr_1fr] gap-10 mt-6 items-center">
<div>

$$E_x(z) = E_0^+e^{-j\beta z} + E_0^-e^{+j\beta z}$$

$$H_y(z) = H_0^+e^{-j\beta z} + H_0^-e^{+j\beta z}$$

</div>
<div>

- $E_0^+e^{-j\beta z}$: travels in $+z$ (forward).
- $E_0^-e^{+j\beta z}$: travels in $-z$ (backward).

<p text-lg mt-4>Two waves, one each way. Reflection (Lecture 6) is exactly this pair.</p>

</div>
</div>

<!--
Clock 0:21 to 0:24 (3 min).
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">Demo · Polarisation · Predict</div>

# Wire-Grid Polariser at 45°

<div class="say small" mt-4 mr-32>

A 10 GHz transmitter and receiver are crossed at 90°, so the detector reads zero. Inserting a wire-grid polariser at 45° between them causes the reading to:

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Stay at zero', 'Rise', 'Fall below zero']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

A wire grid transmits the $\vec{E}$ component perpendicular to its wires. Oriented at $45^\circ$, it projects $\vec{E}$ onto the $45^\circ$ axis, which in turn has a non-zero component along the receiver: $\cos 45^\circ \cos 45^\circ = 0.5$ of the incident field amplitude.

</div>
</div>

<!--
Live demo (about 6 minutes, predict–observe–explain). Kit: 10.5 GHz microwave teaching kit (Gunn transmitter, horn receiver with detector, wire-grid polariser). Relocated into Part 2 so polarisation is demonstrated directly alongside TEM plane-wave geometry.
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Impedance and Speed</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
E over H is fixed<br><span text="[#E0A82E]">by the medium.</span>
</h1>

---
part: 3
glow: right
---

<div class="eyebrow">Impedance and Speed</div>

# Intrinsic Impedance

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

Put $E_x^+ = E_0^+e^{-j\beta z}$ into (1):

$$-j\beta E_x^+ = -j\omega\mu H_y^+$$

$$\eta = \frac{E_x^+}{H_y^+} = \frac{\omega\mu}{\beta} = \sqrt{\frac{\mu}{\varepsilon}}\ \ \Omega$$

For the backward wave $H_y^- = -E_x^-/\eta$.

</div>
<div>

In free space

$$\eta_0 = \sqrt{\frac{\mu_0}{\varepsilon_0}} \approx 377\ \Omega$$

- Forward wave: $\vec{E}$ and $\vec{H}$ in phase.
- Backward wave: $\vec{H}$ reversed, so $\vec{S}$ points to $-z$.
- In a lossless medium $\eta$ is real.

</div>
</div>

<!--
Clock 0:24 to 0:27 (3 min).
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Vote by hand</span><Countdown :seconds="30" label="commit" /></div>

<div class="eyebrow">Impedance and Speed</div>

# Predict: The Backward Wave

<div class="say small" mt-6>

A uniform plane wave travels in the **$-z$** direction. At some instant its electric field <span class="efield">$\vec{E}$</span> points along **$+\hat{x}$**. Which way does <span class="hfield">$\vec{H}$</span> point?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['+y', '−y', '+z', '−z']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

Power must flow in the direction of travel: $\vec{E}\times\vec{H}$ must point along $-\hat{z}$. Since $\hat{x}\times(-\hat{y}) = -\hat{z}$, <span class="hfield">$\vec{H}$</span> points along **$-\hat{y}$** ($H_y^- = -E_x^-/\eta$).

</div>
</div>

<!--
Clock 0:26 to 0:28 (2 min). Catches the single most common sign mistake in Tutorial 1 Problem 3 and on the exam.
-->

---
layout: video
part: 3
video: /videos/part3/P3-23-IntrinsicImpedance-Blender.mp4
vtitle: Intrinsic impedance
---

<div class="eyebrow">Impedance and Speed</div>

# $E/H = \eta$ Everywhere

::right::

<div class="label">Idea</div>

At every $z$ the ratio <span class="efield">$E$</span>$/$<span class="hfield">$H$</span> is the same number, $\eta$. Raise $\varepsilon_r$ to 4 and both $\eta$ and the wavelength halve.

<div class="label">Learning outcome</div>

Use $\eta = \sqrt{\mu/\varepsilon}$ to get $H$ from $E$ (or back) in any lossless medium.

$$\eta = \frac{\eta_0}{\sqrt{\varepsilon_r}}\quad(\mu_r = 1)$$

<!--
Clock 0:27 to 0:29 (2 min).
-->

---
part: 3
glow: left
---

<div class="eyebrow">Impedance and Speed</div>

# Phase Velocity and Wavelength

<div class="grid grid-cols-[1fr_1.1fr] gap-10 mt-2 items-center">
  <img :src="'figures/lecture4/snapshots.svg'" class="fig" style="height: 300px" alt="Three snapshots of a red cosine wave at t = 0, T/4 and T/2. A marked crest moves to the right by u_p times delta t; one wavelength lambda = 2 pi over beta is marked.">
  <div>

$$E_x(z,t) = E_m\cos(\omega t - \beta z)$$

A point of constant phase has $\omega t - \beta z$ constant, so

$$u_p = \frac{dz}{dt} = \frac{\omega}{\beta} = \frac{1}{\sqrt{\mu\varepsilon}}$$

$$\lambda = \frac{2\pi}{\beta} = \frac{u_p}{f}$$

<div class="lab">

<b>Lab 2 connection (EM transmission line):</b> you will measure the wavelength $\lambda$ and phase velocity $u_p$ on a guided line and confirm how dielectric loading slows the wave.

</div>

  </div>
</div>

<!--
Clock 0:29 to 0:32 (3 min).
-->

---
layout: video
part: 3
video: /videos/part3/P3-22-TravellingWave.mp4
vtitle: Phase velocity and wavelength
---

<div class="eyebrow">Impedance and Speed</div>

# Following a Crest

::right::

<div class="label">Idea</div>

Ride on one crest: it moves at $u_p = \omega/\beta$. One full turn of phase in space is $\lambda = 2\pi/\beta$. The numbers are Exercise L4.1: $f = 5$ GHz, $\lambda = 3$ cm.

<div class="label">Learning outcome</div>

Find $\beta$, $u_p$ and $\lambda$ from a field expression.

<!--
Clock 0:32 to 0:34 (2 min).
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="180" label="click to start" /></div>

<div class="eyebrow">Impedance and Speed · Exercise L4.1</div>

# A Wave in a Dielectric

<div class="grid grid-cols-2 gap-12 mt-4">
<div>

A plane wave in a lossless dielectric has $E_x = E_0\cos(\omega t - \beta z)$, $f = 5.0$ GHz, and wavelength 3.0 cm in the material. Find $\beta$, $u_p$, $\varepsilon_r$ and $\eta$.

</div>
<div v-click="1">

$\beta = \dfrac{2\pi}{\lambda} = \dfrac{2\pi}{0.03} = 209.4$ rad/m

$u_p = \lambda f = (0.03)(5\times10^9) = 1.5\times10^8$ m/s

$\varepsilon_r = \left(\dfrac{c}{u_p}\right)^2 = 4.0$

$\eta = \dfrac{\eta_0}{\sqrt{\varepsilon_r}} = \dfrac{377}{2} = 188.5\ \Omega$

</div>
</div>

<!--
Clock 0:34 to 0:38 (4 min).
-->

---
part: 3
glow: left
clicks: 1
---

<div class="eyebrow">Impedance and Speed · Exercise L4.2</div>

# A Magnetic Dielectric

<div class="grid grid-cols-2 gap-12 mt-4">
<div>

A 3 GHz plane wave travels in a material with $\varepsilon_r = 7$ and $\mu_r = 3$. Find $u_p$, $\lambda$ and $\eta$.

</div>
<div v-click="1">

$u_p = \dfrac{c}{\sqrt{\mu_r\varepsilon_r}} = \dfrac{3\times10^8}{\sqrt{21}} = 6.55\times10^7$ m/s

$\lambda = \dfrac{u_p}{f} = 2.18$ cm

$\eta = \eta_0\sqrt{\dfrac{\mu_r}{\varepsilon_r}} = 377\sqrt{3/7} = 246.8\ \Omega$

</div>
</div>

<!--
Clock 0:38 to 0:40 (2 min), or homework.
-->

---
part: 3
glow: bottom
---

<div class="eyebrow">Explore · Live notebook</div>

# A Pulse Meets a Dielectric

<Notebook name="l4_fdtd_wave" title="1D FDTD leapfrog wave entering a dielectric" />

<!--
3 to 5 minutes, after Exercise L4.1. Step the clock with the Step / play control until the pulse hits the slab. Ask first: will the reflected pulse be upright or inverted, and how tall? Then read Gamma = -1/3 and tau = 2/3 off the dotted lines. Point out that eta0 H is twice E inside the slab (eta = 188 ohm). Last: set the Courant number to 1.02 and run to n = 600 to show the instability. Students extend this notebook in the Go further with AI task.
Click into the notebook to use it; PageDown/PageUp still change slides, Escape returns focus to the deck. Python starts one slide ahead; the first load needs internet (about 10 s). Offline fallback: marimo run notebooks/l4_fdtd_wave.py on the lecture PC.
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · Power Flow</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
A wave carries<br><span text="[#E0A82E]">energy.</span>
</h1>

---
part: 4
glow: right
---

<div class="eyebrow">Power Flow</div>

# The Poynting Vector

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

Instantaneous power density:

$$\vec{S} = \vec{E}\times\vec{H}\ \ \text{W/m}^2$$

For a plane wave in $+z$: $\vec{S} = \hat{z}E_xH_y$.

Time average, with phasors:

$$\langle\vec{S}\rangle = \frac{1}{2}\mathrm{Re}\{\vec{E}\times\vec{H}^*\} = \hat{z}\,\frac{|E_0|^2}{2\eta}$$

</div>
<div>

- $\vec{S}$ gives the direction and size of power flow.
- In a lossless medium, power travels along $\hat{k}$ without loss.
- $\langle S\rangle \propto |E|^2$ (or $|H|^2$).

<p class="say small" mt-6>EMC limits on radiated fields are limits on this power density.</p>

</div>
</div>

<!--
Clock 0:40 to 0:43 (3 min).
-->

---
layout: video
part: 4
video: /videos/part3/P3-24-PoyntingVector-Blender.mp4
vtitle: Poynting vector
---

<div class="eyebrow">Power Flow</div>

# $\vec{E}\times\vec{H}$ Points Along the Wave

::right::

<div class="label">Idea</div>

<span class="efield">$\vec{E}$</span> and <span class="hfield">$\vec{H}$</span> rise and fall together, so $\vec{S}$ always points along $+z$, pulsing at twice the frequency. Its time average is $E_0^2/2\eta$.

<div class="label">Learning outcome</div>

Find the direction of power flow with the right-hand rule and its average from $E_0$ and $\eta$.

<!--
Clock 0:43 to 0:45 (2 min).
-->

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="180" label="click to start" /></div>

<div class="eyebrow">Power Flow · Exercise L4.3</div>

# A 1 GHz Wave in Free Space

<div class="grid grid-cols-2 gap-12 mt-4">
<div>

$E_x(z,t) = 10\cos(\omega t - \beta z)$ V/m, $f = 1$ GHz. Find

1. $\beta$,
2. $\lambda$,
3. $H_y(z,t)$,
4. $\langle S\rangle$.

</div>
<div v-click="1">

$\beta = \dfrac{2\pi f}{c} = 20.94$ rad/m

$\lambda = c/f = 0.3$ m

$H_y = \dfrac{E_x}{\eta_0} = 0.0265\cos(\omega t - \beta z)$ A/m

$\langle S\rangle = \dfrac{|E_0|^2}{2\eta_0} = \dfrac{100}{754} = 0.133$ W/m²

</div>
</div>

<!--
Clock 0:45 to 0:48 (3 min).
-->

---
part: 4
glow: right
---

<div class="eyebrow">Back to the Problem</div>

# About 0.8 V/m and 2 mA/m

<div class="mt-6" text-lg>

Power density: $S = \dfrac{P}{4\pi r^2} = \dfrac{0.1}{4\pi(3)^2} = 0.88$ mW/m$^2$

Peak fields: $E = \sqrt{2\eta_0 S} \approx 0.82$ V/m, $H = E/\eta_0 \approx 2.2$ mA/m

The energy flows along $\vec{E}\times\vec{H}$, straight out from the router.

</div>

<!--
2 minutes. Uses S = E^2 / 2 eta for peak amplitudes.
-->

---
part: 4
glow: right
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# Simulate a 1D FDTD Wave

<div class="say small" mt-3>Have AI write a 1D FDTD simulation of E and H stepping past each other.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Write a 1D FDTD simulation in Python of a Gaussian pulse travelling in free space and then into a dielectric with εr = 4. Animate E in red and H in blue, and print the measured speed in each region.”

</div>
<div class="verify">

**Then verify it**

- Measured speed in the dielectric is c/2
- η changes from 377 Ω to 188 Ω: check E/H
- Compare with the leapfrog video

</div>
</div>

<div class="ai-foot">Copilot is available with your UofG account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
2 minutes in class; the task itself is after the lecture. If the pulse blows up, ask the AI about the Courant condition; that is a good learning moment.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

The two curl equations give the wave equation; waves travel at $u = 1/\sqrt{\mu\varepsilon}$, $c$ in free space.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

A uniform plane wave is TEM: <span class="efield">$\vec{E}$</span> $\perp$ <span class="hfield">$\vec{H}$</span> $\perp$ direction of travel.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

$\beta = \omega\sqrt{\mu\varepsilon}$, $\lambda = 2\pi/\beta$, $u_p = \omega/\beta$, $\eta = \sqrt{\mu/\varepsilon}$ ($377\ \Omega$ in free space).

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

$\vec{S} = \vec{E}\times\vec{H}$; on average $|E_0|^2/2\eta$.

</div></div>
</div>

<p class="say small" mt-6>Next lecture: what happens when the medium <span class="mark">absorbs</span> the wave.</p>

<div class="skills"><b>Skills you used today:</b> back-of-envelope field estimates; reading vector directions; checking a result against physical intuition.</div>

<!--
Clock 0:48 to 0:50.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 4</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: lossy media and skin depth</div>

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

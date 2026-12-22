---
theme: default
title: "ENG3023 Electromagnetic Compatibility, Lecture 2: Maxwell's Equations in Integral Form"
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 2: Maxwell's equations in integral form,
  read as the physics behind capacitive, inductive and radiated coupling.
  Hasan T Abbas, University of Glasgow.
block: 2
lectureTag: 'ENG3023 · Lecture 2'
parts: ['Why Maxwell?', 'Gauss', 'Ampère and Faraday', 'Displacement Current']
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
exportFilename: ENG3023-Lecture-2-Maxwell-Integral-Form
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 · Electromagnetic Compatibility</div>

<h1 class="cv-title">Maxwell's Equations, <span>Part 1</span></h1>

<div class="cv-sub">Lecture 2: the integral form, and why circuits couple without touching</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes).
Opening, 0:00 to 0:04: the question, the four laws on one page.
Part 1, why Maxwell, 0:04 to 0:08: field and source quantities.
Part 2, Gauss's laws, 0:08 to 0:24: flux, Gauss for E, Exercise L2.1, Gauss for B.
Part 3, Ampère and Faraday, 0:24 to 0:38.
Part 4, displacement current, 0:38 to 0:48.
Close, 0:48 to 0:50.

Videos P2-07 to P2-13 (about 30 s each, silent). Play once, then say the learning outcome. Lecture 3 continues with the differential form.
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

**1.** Name the four coupling paths.

<div v-click="1" class="ans">

Common impedance, electric field (capacitive), magnetic field (inductive), radiated.

</div>
</div>
<div class="try">

**2.** Doubling the rise time changes the spectrum above $1/\pi t_r$ by about how much?

<div v-click="1" class="ans">

About $-6$ dB: the envelope there scales as $1/t_r$.

</div>
</div>
</div>
<div>

<div class="label">Common questions</div>

- Why does a faster edge matter if the clock frequency is the same? *The edge sets the high harmonics, not the clock.*
- Is crosstalk electric or magnetic? *Both: capacitive couples on $dV/dt$, inductive on $dI/dt$.*

</div>
</div>

<!--
Clock: first 3 minutes. Retrieval practice: students answer both on paper with no notes (2 min), then click to reveal.
"You asked": replace these with the top two answers to last lecture's Menti question "What is still unclear?", one line of response each. The ones here are the usual sticking points.
-->

---
glow: right
clicks: 3
---

<div class="eyebrow">Today · Motivating Problem</div>

# How Can One Circuit Disturb Another Without Touching It?

<div class="try mt-3" text-base>

**Today's problem:** A motor cable carrying $10\ \text{A}$ switches in $1\ \mu\text{s}$. A sensor cable runs parallel to it for $2\ \text{m}$, $5\ \text{cm}$ away, with conductor spacing $1\ \text{cm}$. **What voltage is induced in the sensor loop?** *(Solved before the end of the lecture.)*

</div>

<div class="grid grid-cols-3 gap-8 mt-6">
<div v-click="1">

<div class="label efield">Electric-field coupling</div>

**Charge and voltage** generate <span class="efield">$\vec{E}$</span>: capacitive coupling. *Gauss's law.*

</div>
<div v-click="2">

<div class="label hfield">Magnetic-field coupling</div>

**Current and loop area** generate <span class="hfield">$\vec{H}$</span>: inductive coupling. *Ampère and Faraday.*

</div>
<div v-click="3">

<div class="label">Radiated coupling</div>

**Time-varying $\vec{E}$ and $\vec{H}$** regenerate each other as waves. *Displacement current.*

</div>
</div>

<p class="say small" mt-6>Goal: link each EMC coupling mechanism to <span class="mark">one of Maxwell's equations</span>.</p>

<!--
Clock 0:03 to 0:05 (2 min). Introduce the motor/sensor problem (students often guess microvolts) and map Lecture 1's coupling paths onto Maxwell's laws.
-->

---
glow: left
---

<div class="eyebrow">Today</div>

# Maxwell's Equations: the Roadmap

<table mt-6>
  <thead><tr><th style="width:22%">Law</th><th style="width:40%">Integral form</th><th>In words</th></tr></thead>
  <tbody>
    <tr><td><b>Gauss (electric)</b></td><td>

$\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}} = \int_V \rho_v\,dV$

</td><td>Charge is a source or sink of electric flux.</td></tr>
    <tr><td><b>Gauss (magnetic)</b></td><td>

$\oint_S \vec{B}\cdot d\vec{S} = 0$

</td><td>Magnetic field lines always close.</td></tr>
    <tr><td><b>Faraday</b></td><td>

$\oint_C \vec{E}\cdot d\vec{l} = -\int_S \dfrac{\partial\vec{B}}{\partial t}\cdot d\vec{S}$

</td><td>A changing magnetic flux makes a circulating electric field.</td></tr>
    <tr><td><b>Maxwell–Ampère</b></td><td>

$\oint_C \vec{H}\cdot d\vec{l} = \int_S\left(\vec{J} + \dfrac{\partial\vec{D}}{\partial t}\right)\cdot d\vec{S}$

</td><td>Current and a changing electric flux make a circulating magnetic field.</td></tr>
  </tbody>
</table>

<p class="say small" mt-3>Today: fields over <span class="mark">surfaces</span> and around <span class="mark">closed paths</span>.</p>

<!--
Clock 0:03 to 0:04 (1 min). Show the whole map once. We take one row at a time. Lecture 3 writes the same four laws at a point.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Why Maxwell?</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Four fields,<br><span text="[#E0A82E]">two sources.</span>
</h1>

---
part: 1
glow: right
---

<div class="eyebrow">Why Maxwell?</div>

# Field and Source Quantities

<div class="grid grid-cols-[1.3fr_1fr] gap-10 mt-4 items-start">
<div class="compact">

| Quantity | Symbol | Unit |
|---|---|---|
| <span class="efield">Electric field intensity</span> | $\vec{E}$ | V/m |
| <span class="efield">Electric flux density</span> | $\vec{D}$ | C/m² |
| <span class="hfield">Magnetic field intensity</span> | $\vec{H}$ | A/m |
| <span class="hfield">Magnetic flux density</span> | $\vec{B}$ | T = Wb/m² |
| Volume charge density | $\rho_v$ | C/m³ |
| Current density | $\vec{J}$ | A/m² |

</div>
<div>
  <div class="label">How the fields are linked</div>

$$\vec{D} = \varepsilon\vec{E},\qquad \varepsilon = \varepsilon_r\varepsilon_0$$

$$\vec{B} = \mu\vec{H},\qquad \mu = \mu_r\mu_0$$

$$\vec{J} = \sigma\vec{E}$$

  <p text-base class="muted">

$\varepsilon_0 = 8.854\times10^{-12}$ F/m, $\mu_0 = 4\pi\times10^{-7}$ H/m

  </p>
</div>
</div>

<!--
Clock 0:04 to 0:08 (4 min). Colour code for the whole course: red is always the electric field, blue always the magnetic field. The constitutive relations return in Lecture 3 with real materials.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Gauss's Laws</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Count the field lines<br><span text="[#E0A82E]">leaving a closed surface.</span>
</h1>

---
layout: video
part: 2
video: /videos/part2/P2-07-FluxIntegral-Blender.mp4
vtitle: Flux as a surface integral
---

<div class="eyebrow">Gauss's Laws</div>

# Flux Is a Sum Over a Surface

::right::

<div class="label">Idea</div>

Flux adds up $\vec{E}\cdot\hat{n}\,\Delta A$ over small patches. Tilting a patch reduces its flux by $\cos\theta$.

<div class="label">Learning outcome</div>

Evaluate a flux integral and explain why only the normal component counts.

$$\Psi = \int_S \vec{D}\cdot d\vec{S}$$

<!--
Clock 0:08 to 0:10 (2 min). The integral is a bookkeeping device: chop the surface into patches, take the normal component times the area, add. This 3D version is rendered in Blender.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Gauss's Laws</div>

# Gauss's Law for the Electric Field

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-4 items-center">
  <Loop3D src="videos3d/lecture2/gauss-law.mp4" :height="330" alt="A looping 3D view of a positive point charge inside a closed surface drawn as a grey cage. Red electric flux density lines point radially outward and each crosses the surface once, marked by a dot. The surface slowly bends from a sphere into a lumpy shape and back; teal arrows show the outward surface elements dS tilting with it. The flux through it stays Q." />
  <div>
    <p class="say small">The electric flux through any closed surface equals the charge enclosed.</p>

$$\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}} = \int_V \rho_v\,dV$$


- Only the component of $\vec{D}$ normal to the surface contributes.
- The shape of the surface does not matter, only what it encloses.

<p class="efield" text-base mt-4><b>EMC link:</b> a conductor at a voltage carries charge; its field lines can end on a nearby conductor.</p>
  </div>
</div>

<!--
Clock 0:10 to 0:12 (2 min).
-->

---
layout: video
part: 2
video: /videos/part2/P2-08-GaussLaw.mp4
vtitle: Gauss's law
---

<div class="eyebrow">Gauss's Laws</div>

# Only the Enclosed Charge Counts

::right::

<div class="label">Idea</div>

Count field lines crossing a closed curve, outwards minus inwards. Charges outside add as many lines in as out.

<div class="label">Learning outcome</div>

Predict the net flux through any closed surface from the charge inside it alone.

<!--
Clock 0:12 to 0:13 (1 min). The readout in the video is a signed count of crossings, computed from the drawn lines.
-->

---
part: 2
glow: right
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="180" label="click to start" /></div>

<div class="eyebrow">Gauss's Laws · Exercise L2.1</div>

# The Field of an Overhead Line

<div class="grid grid-cols-[1.05fr_1fr] gap-8 mt-4 items-center">
  <div>
    <p text-lg>

An infinite line, $d = 10$ m above ground, carries a uniform line charge $\rho_l = 10^{-7}$ C/m. Neglect the ground.

</p>
    
1. Find $\vec{E}$ everywhere in space.
2. Find $|\vec{E}|$ at ground level, directly below the line.

<p text-base class="muted" mt-4>Overhead lines must keep the field at ground level low enough for safety.</p>
  </div>
  <img :src="'figures/lecture2/line-charge.svg'" class="fig" style="height: 270px" alt="An infinite horizontal line charge rho_l, drawn in red, ten metres above a ground plane. A teal Gaussian cylinder of length L and radius r surrounds part of the line; red arrows show the radial electric field.">
</div>

<!--
Clock 0:13 to 0:17 (4 min with the solution). Three minutes in pairs, then the next slide.
-->

---
layout: video
part: 2
video: /videos/part2/P2-09-LineChargeGauss-Blender.mp4
vtitle: Line charge and a Gaussian cylinder
clicks: 1
---

<div class="eyebrow">Gauss's Laws · Solution L2.1</div>

# Exploiting Cylindrical Symmetry with Gauss's Law

::right::

By symmetry $\vec{E}$ is radial, so only the curved side carries flux:

$$\oint_S \vec{E}\cdot d\vec{S} = E\,(2\pi r L) = \frac{\rho_l L}{\varepsilon_0}$$

$$\vec{E} = \hat{r}\,\frac{\rho_l}{2\pi\varepsilon_0 r}$$

<div v-click="1">

At the ground, $r = d = 10$ m:

$$E = \frac{10^{-7}}{2\pi(8.854\times10^{-12})(10)} \approx 180\ \text{V/m}$$

</div>

<!--
Clock 0:17 to 0:19 (2 min). Exact value 179.75 V/m. The end caps carry no flux because E is parallel to them. Ask: what would the ground do? (An image charge, Lecture 7: it doubles the field at the surface.)
-->

---
layout: video
part: 2
video: /videos/part2/P2-10-GaussMagnetic.mp4
vtitle: Gauss's law for the magnetic field
---

<div class="eyebrow">Gauss's Laws</div>

# Gauss's Law for the Magnetic Field

::right::

$$\oint_S \vec{B}\cdot d\vec{S} = 0$$

<div class="label">Idea</div>

Every magnetic field line closes on itself, so every line that leaves a closed surface comes back in.

<div class="label">Learning outcome</div>

Contrast the two Gauss laws: there is no magnetic charge.

<!--
Clock 0:19 to 0:21 (2 min).
-->

---
part: 2
glow: left
---

<div class="eyebrow">Gauss's Laws</div>

# Electric Against Magnetic

<table mt-8>
  <thead><tr><th style="width:50%"><span class="efield">Gauss's law, electric</span></th><th><span class="hfield">Gauss's law, magnetic</span></th></tr></thead>
  <tbody>
    <tr><td>

$\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}}$

</td><td>

$\oint_S \vec{B}\cdot d\vec{S} = 0$

</td></tr>
    <tr><td>Charge is a source or sink of electric flux</td><td>No isolated magnetic source or sink</td></tr>
    <tr><td>Field lines start and end on charges</td><td>Field lines form closed loops</td></tr>
    <tr><td>Couples through <b>mutual capacitance</b></td><td>Couples through <b>mutual inductance</b> (with Faraday)</td></tr>
  </tbody>
</table>

<!--
Clock 0:21 to 0:24 (3 min).
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Ampère and Faraday</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Currents make <span text="[#8FB8DE]">H</span>.<br><span text="[#E0A82E]">Changing B makes E.</span>
</h1>

---
part: 3
glow: right
---

<div class="eyebrow">Ampère and Faraday</div>

# Ampère's Law: Magnetic Fields of Currents

<div class="grid grid-cols-[1fr_1.1fr] gap-10 mt-4 items-center">
  <Loop3D src="videos3d/lecture2/ampere-law.mp4" :height="330" alt="A looping 3D view of a vertical copper wire carrying current I upward. Blue circles of magnetic field H surround it in two horizontal planes, anticlockwise seen from above, with arrowheads that move round more slowly further out. A dashed closed path C with teal elements dl wobbles and tilts around the wire while still linking it once." />
  <div>
    <p class="say small">

The circulation of $\vec{H}$ around a closed path equals the current through it.

</p>

$$\oint_C \vec{H}\cdot d\vec{l} = I_{\text{enc}} = \int_S \vec{J}\cdot d\vec{S}$$

For a long straight wire: $H_\phi = \dfrac{I}{2\pi r}$.

<p class="hfield" text-base mt-4>

<b>EMC link:</b> a time-varying current makes a time-varying $\vec{H}$ that can link a nearby loop.

</p>
  </div>
</div>

<!--
Clock 0:24 to 0:27 (3 min). Right-hand rule: thumb along I, fingers along H.
-->

---
layout: video
part: 3
video: /videos/part2/P2-11-AmpereCirculation.mp4
vtitle: Ampère's law, circulation
---

<div class="eyebrow">Ampère and Faraday</div>

# Any Path, Same Circulation

::right::

<div class="label">Idea</div>

The circulation of $\vec{H}$ is summed along the drawn path. Stretch or move the path: the sum stays $I$ while the wire is inside, and drops to zero outside.

<div class="label">Learning outcome</div>

Choose an Amperian path that makes $\vec{H}$ easy to find.

<!--
Clock 0:27 to 0:29 (2 min).
-->

---
part: 3
glow: left
---

<div class="eyebrow">Ampère and Faraday</div>

# Faraday's Law: Changing $\vec{B}$ Makes $\vec{E}$

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-4 items-center">
  <img :src="'figures/lecture2/faraday-loop.svg'" class="fig" style="height: 300px" alt="Blue magnetic flux density lines B(t), increasing with time, pass upward through a surface S bounded by contour C. A red induced electric field circulates around C, clockwise seen from above, opposing the change (Lenz).">
  <div>

$$\oint_C \vec{E}\cdot d\vec{l} = -\int_S \frac{\partial\vec{B}}{\partial t}\cdot d\vec{S}$$

$$V_{\text{ind}} = -\frac{d\Phi_B}{dt},\qquad \Phi_B = \int_S \vec{B}\cdot d\vec{S}$$

<ul>
<li>The minus sign is <b>Lenz's law</b>: the induced current opposes the change.</li>
<li>Bigger loop area, more flux, more induced voltage.</li>
</ul>
<p class="hfield" text-base mt-3><b>EMC link:</b> reducing the loop area reduces magnetic coupling.</p>
<div class="lab"><b>Lab 1 connection (Crosstalk):</b> inductive pickup between adjacent traces scales with the return-loop area and frequency.</div>
  </div>
</div>

<!--
Clock 0:29 to 0:32 (3 min).
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">Demo · Faraday · Predict</div>

# Induced EMF and Flux Change

<div class="say small" mt-4 mr-32>

A magnet falls through a coil on the scope. I drop it again from twice the height. What happens to the voltage pulse?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Same peak, same area', 'Larger peak, same area', 'Larger peak, larger area', 'Smaller peak, larger area']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

$\mathcal{E} = -N\,d\Phi/dt$: a faster magnet changes the flux faster, so the peak rises. But $\int \mathcal{E}\,dt = N\Delta\Phi$ is fixed by the magnet and the coil, so the area stays the same.

Then: twist the pair and watch the 50 Hz pickup fall.

</div>
</div>

<!--
Live demo, about 8 minutes, run as predict, observe, explain: vote on Menti (1 min); if 30 to 70 percent are right, two minutes with a neighbour and re-vote; run the demo; a pair who changed their mind explains; click to reveal. Kit: coil of a few hundred turns on a clear tube, neodymium magnet, scope on single shot on the visualiser; part 2, a sealed low-voltage transformer and a straight and a twisted lead. Magnets pinch: keep them away from phones and cards.
To make room, set the video that follows as pre-lecture viewing and spend less time on it in class.
-->

---
layout: video
part: 3
video: /videos/part2/P2-12-FaradayLaw-Blender.mp4
vtitle: Faraday's law and loop area
---

<div class="eyebrow">Ampère and Faraday</div>

# Flux, EMF and Loop Area

::right::

<div class="label">Idea</div>

With $\Phi = BA\sin\omega t$ the EMF is $-d\Phi/dt$: it peaks when the flux crosses zero. Halve the loop area and the EMF halves.

<div class="label">Learning outcome</div>

Estimate the voltage induced in a loop and explain why routing a signal close to its return reduces pickup.

<!--
Clock 0:32 to 0:34 (2 min). Point at the quarter-period shift between the flux trace and the EMF trace.
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Vote by hand</span><Countdown :seconds="30" label="commit" /></div>

<div class="eyebrow">Ampère and Faraday</div>

# Predict: The Induced Voltage

<div class="say small" mt-6>

A 10 cm² loop sits in a uniform field $B = 1\ \mu$T at 1 MHz, normal to the loop. What is the peak induced voltage?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :options="['6.3 µV', '63 µV', '6.3 mV', '63 mV']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

$V = \omega B A = 2\pi(10^6)(10^{-6})(10^{-3}) \approx 6.3$ mV.

The usual slip: $10\ \text{cm}^2 = 10^{-3}\ \text{m}^2$, not $10^{-1}$.

</div>
</div>

<!--
Clock 0:34 to 0:38 (4 min). Correct answer C, 6.3 mV. At 1 MHz a microtesla is a modest field near a switching power stage.
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · Displacement Current</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
A changing E field<br><span text="[#E0A82E]">acts like a current.</span>
</h1>

---
part: 4
glow: left
---

<div class="eyebrow">Displacement Current</div>

# Why Maxwell Corrected Ampère's Law

<div class="grid grid-cols-[1.15fr_1fr] gap-8 mt-2 items-center">
  <img :src="'figures/lecture2/displacement.svg'" class="fig" style="height: 230px" alt="A source V(t) charges a parallel-plate capacitor through wires carrying current I. Red electric field arrows fill the gap. A blue H ring surrounds the upper wire. Two surfaces share that ring: a flat one crossed by the wire current, and a dashed bulging one that passes through the gap and is crossed only by the changing D.">
  <div>
    <p text-lg>

A current $I$ charges the capacitor, but no charge crosses the gap. Yet $\vec{H}$ circles the wire.

</p>

$$C = \frac{\varepsilon A}{d},\quad I = C\frac{dV}{dt} = \varepsilon A\frac{dE}{dt} = A\frac{dD}{dt}$$

$$\vec{J}_{\text{disp}} = \frac{\partial\vec{D}}{\partial t}$$

  </div>
</div>

<p class="say small text-center" mt-2>Two surfaces, one ring: the answer must not depend on which surface you pick.</p>

<!--
Clock 0:38 to 0:41 (3 min). With Ampère's original law the flat surface gives I and the bulging surface gives 0. Maxwell's term makes both give I.
-->

---
layout: video
part: 4
video: /videos/part2/P2-13-DisplacementCurrent-Blender.mp4
vtitle: Displacement current
---

<div class="eyebrow">Displacement Current</div>

# One Ring, Two Surfaces

::right::

$$\oint_C \vec{H}\cdot d\vec{l} = \int_S\left(\vec{J} + \frac{\partial\vec{D}}{\partial t}\right)\cdot d\vec{S}$$

<div class="label">Idea</div>

The flat surface is crossed by the wire current; the bulging one by the changing $\vec{D}$ in the gap. Both give the same circulation.

<div class="label">Learning outcome</div>

Explain why the displacement-current term is needed for time-varying fields.

<!--
Clock 0:41 to 0:43 (2 min).
-->

---
part: 4
glow: right
---

<div class="eyebrow">Displacement Current</div>

# Time-Varying $\vec{E}$ and $\vec{H}$ Are Coupled

<div class="grid grid-cols-2 gap-10 mt-8">
<div>

<div class="label">Static fields</div>

$\partial/\partial t = 0$: electric and magnetic problems can be solved separately (electrostatics and magnetostatics).

</div>
<div>

<div class="label">Time-varying fields</div>

**Faraday:** <span class="hfield">changing $\vec{B}$</span> makes a circulating <span class="efield">$\vec{E}$</span>.

**Maxwell–Ampère:** <span class="efield">changing $\vec{D}$</span> makes a circulating <span class="hfield">$\vec{H}$</span>.

</div>
</div>

<p class="say" mt-10>Each field regenerates the other: that is an <span class="mark">electromagnetic wave</span>.</p>

<p text-lg class="muted" mt-4><b>EMC link:</b> this coupling is behind radiated emissions and radiated susceptibility (Lectures 4 to 6, and the antennas block).</p>

<!--
Clock 0:43 to 0:47 (4 min). The bridge to plane waves: Lecture 4 turns these two curl equations into the wave equation.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Back to the Problem</div>

# About 0.7 V in a Millivolt Sensor

<div class="mt-6" text-lg>

Flux from the motor wire through the 2 m by 1 cm sensor loop:

$\Phi = \dfrac{\mu_0 I \ell}{2\pi}\ln\dfrac{6}{5} = \dfrac{(4\pi\times10^{-7})(10)(2)}{2\pi}(0.182) = 0.73\ \mu$Wb

$|\mathcal{E}| = \Delta\Phi/\Delta t = 0.73\ \mu\text{Wb} / 1\ \mu\text{s} \approx 0.7$ V

Faraday's law identifies three mitigation levers: **reduce loop area** (twist the pair), **increase separation**, and **limit $di/dt$** (slower switching edges).

</div>

<!--
2 minutes. Long straight wire, B = mu0 I / 2 pi r integrated from 5 to 6 cm.
-->

---
part: 4
glow: right
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# Model the Motor Cable

<div class="say small" mt-3>Sweep loop area and distance to see how much EMF a nearby motor cable induces.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Write Python that computes the EMF induced in a rectangular loop of width w and length l, at distance d from a long wire carrying 10 A at 50 Hz, and plots EMF against loop area and against d.”

</div>
<div class="verify">

**Then verify it**

- Hand-calculate one point with Faraday's law
- Doubling the area doubles the EMF; check the code agrees
- Compare with the loop-area demo

</div>
</div>

<div class="ai-foot">Copilot is available with your UofG account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
2 minutes in class; the task itself is after the lecture. Students often forget the field falls as 1/d; the hand check catches a uniform-field shortcut.
-->

---
part: 4
glow: left
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

**Gauss (electric):** $\oint \vec{D}\cdot d\vec{S} = Q_{\text{enc}}$. Charge sources <span class="efield">electric flux</span>: capacitive coupling.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

**Gauss (magnetic):** $\oint \vec{B}\cdot d\vec{S} = 0$. <span class="hfield">Magnetic field lines</span> always close.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

**Ampère and Faraday:** currents make $\vec{H}$; a changing flux induces $V = -d\Phi/dt$. Smaller loops couple less.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

**Displacement current** $\partial\vec{D}/\partial t$ closes Ampère's law and makes waves possible.

</div></div>
</div>

<p class="say small" mt-6>Next lecture: the same four laws <span class="mark">at a point</span>: divergence, curl and phasors.</p>

<div class="skills"><b>Skills you used today:</b> order-of-magnitude estimation; testing a prediction with an instrument; turning a law into a design rule (keep loops small).</div>

<!--
Clock 0:48 to 0:50 (2 min).
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 2</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Maxwell's equations in differential form</div>

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

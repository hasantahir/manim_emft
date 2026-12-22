---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 9: Antennas I, from Current to Radiation'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 9: why accelerated charges radiate; retarded
  potentials; the fields of a Hertzian dipole, near and far; radiation pattern, radiated power and
  radiation resistance.
  Hasan T Abbas, University of Glasgow.
block: 6
lectureTag: 'ENG3023 · Lecture 9'
parts: ['Accelerated Charges', 'Retarded Potentials', 'The Hertzian Dipole', 'Radiated Power']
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
exportFilename: ENG3023-Lecture-9-Antennas-Current-to-Radiation
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 · Electromagnetic Compatibility</div>

<h1 class="cv-title">Antennas I: <span>Current to Radiation</span></h1>

<div class="cv-sub">Lecture 9: how a changing current launches a wave</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes).
Part 1, accelerated charges, 0:02 to 0:10 (P6-51).
Part 2, retarded potentials, 0:10 to 0:17 (P6-52).
Part 3, the Hertzian dipole: fields, near and far, pattern, 0:17 to 0:36 (P6-53, P6-54, P6-55).
Part 4, radiated power and radiation resistance, 0:36 to 0:48 (P6-56, exercise).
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

**1.** Where on the Smith chart is a short circuit?

<div v-click="1" class="ans">

At the left end of the real axis, $\Gamma = -1$.

</div>
</div>
<div class="try">

**2.** Along which circle does a series inductor move a point?

<div v-click="1" class="ans">

Clockwise (upwards) along its constant-$r$ circle.

</div>
</div>
</div>
<div>

<div class="label">Common questions</div>

- Why use admittance for shunt elements? *Shunt susceptances add directly, just as series reactances add in impedance.*
- Which L-network should I choose? *Prefer practical component values, a required DC path, or wider bandwidth.*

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

# Every Changing Current Is an Antenna

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-start">
<div>

Antennas are designed to radiate. In EMC, most radiators are **unintended**:

- cables carrying stray currents,
- PCB traces and their return paths,
- slots and seams in enclosures,
- heatsinks and mechanical brackets.

Radiated-emission tests measure the field at $3\ \text{m}$ or $10\ \text{m}$; predicting it starts from the current distribution.

</div>
<div>
<div class="try" text-base>

**Today's problem:** A $15\ \text{cm}$ conductor on a PCB carries $10\ \text{mA}$ (peak) at a $100\ \text{MHz}$ harmonic. **Is that sufficient to exceed a Class B radiated-emissions limit at $3\ \text{m}$?**

</div>
<p class="say small" mt-5>Lecture 1's radiated coupling path, now derived from its <span class="mark">current source</span>.</p>
</div>
</div>

<!--
Clock 0:03 to 0:05 (2 min). Introduce the 15 cm wire problem (resolved quantitatively in Part 4) and motivate radiation from currents.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Accelerated Charges</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Accelerating a charge<br><span text="[#E0A82E]">launches a disturbance at c.</span>
</h1>

---
part: 1
glow: left
---

<div class="eyebrow">Accelerated Charges</div>

# Why Accelerated Charges Radiate

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

- A charge **at rest**: radial field, falling as $1/r^2$. No radiation.
- A charge in **uniform motion**: the field moves with it. Still no radiation.
- An **accelerated** charge: the change in its field travels outward at $c$, leaving a transverse kink that falls only as $1/r$.

A field falling as $1/r$ gives a power density falling as $1/r^2$, so the power through any sphere stays the same: energy leaves for good.

</div>
<div>

The radiated power of a slow charge (Larmor):

$$P = \frac{q^2a^2}{6\pi\varepsilon_0c^3}$$

- proportional to the **acceleration** squared,
- strongest at right angles to the acceleration, zero along it ($\propto\sin^2\theta$).

</div>
</div>

<!--
Clock 0:02 to 0:05 (3 min).
-->

---
layout: video
part: 1
video: /videos/part6/P6-51-KinkRadiation.mp4
vtitle: Radiation from an accelerated charge
---

<div class="eyebrow">Accelerated Charges</div>

# Transverse Field Perturbation

::right::

<div class="label">Idea</div>

A charge at rest accelerates briefly and stops. Beyond $r = ct$ the field lines still point to the old position; inside they point to the new one. In the shell between, drawn from the exact Liénard–Wiechert field, the lines acquire a transverse component falling as $1/r$.

<div class="label">Learning outcome</div>

Explain radiation as an outward-propagating transverse field perturbation caused by charge acceleration.

<!--
Clock 0:05 to 0:07 (2 min).
-->

---
part: 1
glow: right
---

<div class="eyebrow">Accelerated Charges</div>

# From Charges to Currents

<div class="grid grid-cols-2 gap-10 mt-6">
<div>

A current is moving charge, $I = dq/dt$; a **changing** current is accelerating charge:

$$\frac{dI}{dt}\,\ell \;\leftrightarrow\; q\,a$$

So any conductor whose current changes radiates. A sinusoidal current at frequency $f$ radiates continuously at $f$.

</div>
<div>

- Faster edges mean larger $dI/dt$: more radiation, at higher frequencies (Lecture 1's spectrum).
- A DC current does not radiate.
- The radiated field grows with frequency, so the same current is far more troublesome at 100 MHz than at 1 MHz.

</div>
</div>

<!--
Clock 0:07 to 0:10 (3 min).
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Retarded Potentials</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Finite propagation delay:<br><span text="[#E0A82E]">retarded potentials.</span>
</h1>

---
part: 2
glow: left
---

<div class="eyebrow">Retarded Potentials</div>

# The Magnetic Vector Potential, Delayed

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

Since $\nabla\cdot\vec{B} = 0$ we may write $\vec{B} = \nabla\times\vec{A}$. For static currents

$$\vec{A} = \frac{\mu}{4\pi}\int_v \frac{\vec{J}}{R}\,dv$$

For changing currents each element's effect arrives after the travel time $R/c$:

$$\vec{A}(t) = \frac{\mu}{4\pi}\int_v \frac{\vec{J}(t - R/c)}{R}\,dv$$

</div>
<div>

In phasor form the delay is a phase factor:

$$\tilde{\vec{A}} = \frac{\mu}{4\pi}\int_v \frac{\tilde{\vec{J}}\,e^{-jkR}}{R}\,dv,\qquad k = \frac{2\pi}{\lambda}$$

General procedure for radiation analysis:

1. current $\to$ $\vec{A}$ (integrate),
2. $\vec{H} = \frac{1}{\mu}\nabla\times\vec{A}$,
3. $\vec{E} = \frac{1}{j\omega\varepsilon}\nabla\times\vec{H}$ (away from the source).

</div>
</div>

<!--
Clock 0:10 to 0:14 (4 min).
-->

---
layout: video
part: 2
video: /videos/part6/P6-52-RetardedPotential.mp4
vtitle: Retarded potential
---

<div class="eyebrow">Retarded Potentials</div>

# Nothing Arrives Before $r/c$

::right::

<div class="label">Idea</div>

A short current element switches on at $t = 0$. A point $P$ at distance $r$ sees nothing until the expanding front arrives, $r/c$ later; from then on its potential repeats the current with that delay, the retarded time $t - r/c$.

<div class="label">Learning outcome</div>

Explain the factor $e^{-jkr}$ in antenna formulas as a propagation delay.

<!--
Clock 0:14 to 0:17 (3 min).
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · The Hertzian Dipole</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
The elementary radiator:<br><span text="[#E0A82E]">the Hertzian dipole.</span>
</h1>

---
part: 3
glow: right
---

<div class="eyebrow">The Hertzian Dipole</div>

# Fields of a Short Current Element

<div class="grid grid-cols-[1fr_1.4fr] gap-8 mt-2 items-center">
  <img :src="'figures/lecture9/dipole-geometry.svg'" class="fig" style="height: 230px" alt="A short current element I d l at the origin along z. A point P at distance r and angle theta from the z axis has a red E theta vector, a blue H phi vector circulating around the z axis, and the Poynting vector S along a r.">
  <div>

A uniform current $I_0$ on a length $d\ell \ll \lambda$ along $z$ gives $A_z = \dfrac{\mu I_0\,d\ell}{4\pi r}e^{-jkr}$, and then

$$H_\phi = \frac{jkI_0\,d\ell\sin\theta}{4\pi r}\left[1 + \frac{1}{jkr}\right]e^{-jkr}$$

$$E_\theta = \frac{j\eta kI_0\,d\ell\sin\theta}{4\pi r}\left[1 + \frac{1}{jkr} - \frac{1}{(kr)^2}\right]e^{-jkr}$$

plus a radial $E_r$ that matters only close in.

</div>
</div>

<!--
Clock 0:17 to 0:21 (4 min). Do not derive the curls in class; give the result and read the terms.
-->

---
part: 3
glow: left
---

<div class="eyebrow">The Hertzian Dipole</div>

# Near Field and Far Field

<div class="grid grid-cols-[1.25fr_1fr] gap-8 mt-2 items-center">
  <img :src="'figures/lecture9/field-terms.svg'" class="fig" style="height: 260px" alt="Log-log plot of the three terms in the dipole field against k r: 1 over k r cubed (static, stored energy), 1 over k r squared (induction), and 1 over k r (radiation). All three are equal at k r = 1, r = lambda over 2 pi. The near field is to the left, the far field to the right.">
  <div>

The three terms are equal at $kr = 1$, i.e. $r = \lambda/2\pi$.

- **Near field**, $r \ll \lambda/2\pi$: the $1/r^3$ and $1/r^2$ terms dominate; energy is stored and returned each cycle; $|E|/|H| \ne \eta$ (Lecture 6).
- **Far field**, $r \gg \lambda/2\pi$: only $1/r$ survives; a local plane wave with $|E|/|H| = \eta$.

<p class="say small" mt-2>

At a 3 m test distance, $\lambda/2\pi = 3$ m at about 16 MHz: below that the test is in the near field.

</p>

</div>
</div>

<!--
Clock 0:21 to 0:24 (3 min).
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Vote by hand</span><Countdown :seconds="30" label="commit" /></div>

<div class="eyebrow">The Hertzian Dipole</div>

# Predict: Near or Far at 3 m?

<div class="say small" mt-6>

An EMC test measures a small product at $r = 3$ m. At **$100$ MHz** ($\lambda = 3$ m), where does the antenna sit?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Far field (r > λ/2π)', 'Near field (r < λ/2π)', 'Exactly on the boundary', 'Depends on the transmit power']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

The boundary is $\lambda/2\pi = 3/(2\pi) \approx 0.48$ m. Since $3\ \text{m} \gg 0.48\ \text{m}$, the 3 m chamber is in the **far field** at 100 MHz (it only drops into the near field below $\approx 16$ MHz).

</div>
</div>

<!--
Clock 0:23 to 0:25 (2 min). Reinforces the 3 m EMC test-distance rule of thumb before the exercise.
-->

---
layout: video
part: 3
video: /videos/part6/P6-53-NearFarField.mp4
vtitle: Near field and far field of a short dipole
---

<div class="eyebrow">The Hertzian Dipole</div>

# Three Terms, One Crossover

::right::

<div class="label">Idea</div>

The field of a short dipole has terms falling as $1/r^3$, $1/r^2$ and $1/r$. All three are equal at $kr = 1$. Closer in, $1/r^3$ dominates and mostly stores energy; further out only the radiated $1/r$ term survives.

<div class="label">Learning outcome</div>

Decide whether a measurement point is in the near or far field.

<!--
Clock 0:24 to 0:26 (2 min).
-->

---
layout: video
part: 3
video: /videos3d/lecture9/dipole-fields.mp4
vtitle: Field lines detaching from a dipole, in 3D
loop: true
---

<div class="eyebrow">The Hertzian Dipole</div>

# Field Lines Pinch Off

::right::

<div class="label">Idea</div>

Electric field lines of an oscillating dipole, drawn from the exact solution. Near the dipole they stretch and snap back as the charges swap ends; each half cycle a closed loop pinches off and travels outward at $c$. Far away the loops are half a wavelength apart and $\vec{E}$ is transverse; the blue arcs show $\vec{H}$ circling the wire.

<div class="label">Learning outcome</div>

Picture how stored near-field energy becomes a radiated wave.

<!--
Clock 0:26 to 0:28 (2 min).
-->

---
part: 3
glow: right
---

<div class="eyebrow">The Hertzian Dipole</div>

# The Far Field and the Radiation Pattern

<div class="grid grid-cols-[1fr_1.2fr] gap-8 mt-2 items-center">
<div>

For $kr \gg 1$:

$$E_\theta = \frac{j\eta kI_0\,d\ell}{4\pi r}\sin\theta\,e^{-jkr},\qquad H_\phi = \frac{E_\theta}{\eta}$$

- <span class="efield">$\vec{E}$</span> $\perp$ <span class="hfield">$\vec{H}$</span> $\perp$ $\hat{r}$: a spherical wave that looks plane locally.
- Falls as $1/r$; grows with frequency through $k$.
- Radiation intensity $U \propto \sin^2\theta$: nothing along the axis, maximum broadside.

</div>
  <img :src="'figures/lecture9/pattern.svg'" class="fig" style="height: 230px" alt="Left: E-plane polar pattern of a short dipole, a red figure of eight sin squared theta with nulls along the vertical dipole axis and half-power lines at 45 degrees either side of broadside, giving a 90 degree beamwidth. Right: H-plane pattern, a circle, the same in every direction around the axis.">
</div>

<!--
Clock 0:28 to 0:32 (4 min).
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">Demo · Radiation Pattern · Predict</div>

# Point It at the Receiver

<div class="say small" mt-4 mr-32>

Two identical dipoles on a NanoVNA, 1 m apart, side by side. I rotate the transmitting one until it points straight at the receiver. The signal will:

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Rise', 'Fall by about 3 dB', 'Fall to almost nothing']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

The far field goes as $\sin\theta$, so the power as $\sin^2\theta$: down about 3 to 4 dB at 45°, a null along the axis. Charges accelerate along the wire, so nothing radiates along it.

Then: turn the receiver 90° about the line between them: $\vec{E}$ lies along the wire, so another deep drop.

</div>
</div>

<!--
Live demo, about 8 minutes, run as predict, observe, explain: vote on Menti (1 min); if 30 to 70 percent are right, two minutes with a neighbour and re-vote; run the demo; a pair who changed their mind explains; click to reveal. Kit: NanoVNA as a two-port (CH0 to the transmitter, CH1 to the receiver), two 30 cm wire dipoles (15 cm arms on SMA, resonant near 475 MHz), ferrites on both cables; show |S21| at 475 MHz. Step 15 degrees at a time and have a student call out readings. Room reflections fill the null; move closer if needed.
To make room, set the video that follows as pre-lecture viewing and spend less time on it in class.
-->

---
layout: video
part: 3
video: /videos/part6/P6-55-RadiationPattern-Blender.mp4
vtitle: Radiation pattern in 3D and in dB
---

<div class="eyebrow">The Hertzian Dipole</div>

# The Toroidal Radiation Pattern

::right::

<div class="label">Idea</div>

Sweeping the E-plane pattern $\sin^2\theta$ around the dipole axis forms a toroidal (doughnut-shaped) 3D pattern. On a decibel polar plot the axial nulls deepen and the half-power beamwidth reads $90^\circ$.

<div class="label">Learning outcome</div>

Relate 2D pattern cuts to the 3D pattern and read the beamwidth.

<!--
Clock 0:32 to 0:36 (4 min including discussion).
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · Radiated Power</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Radiation looks like<br><span text="[#E0A82E]">a resistor.</span>
</h1>

---
part: 4
glow: left
---

<div class="eyebrow">Radiated Power</div>

# Radiated Power and Radiation Resistance

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

Integrate $\langle S\rangle = |E_\theta|^2/2\eta$ over a sphere, using $\oint\sin^2\theta\,d\Omega = 8\pi/3$:

$$P_{rad} = 40\pi^2 I_0^2\left(\frac{d\ell}{\lambda}\right)^2\ \text{W}$$

Write it as the power in a resistor, $P_{rad} = \tfrac{1}{2}I_0^2R_{rad}$:

$$R_{rad} = 80\pi^2\left(\frac{d\ell}{\lambda}\right)^2\ \Omega$$

</div>
<div>

- $R_{rad}$ is where the power **leaves** the circuit.
- A short antenna has a tiny $R_{rad}$: for $d\ell = \lambda/50$, $0.32\ \Omega$.
- Compared with its ohmic resistance, it is an inefficient radiator; efficiency $e = R_{rad}/(R_{rad} + R_{loss})$.
- In EMC that is good news, until the frequency rises and $d\ell/\lambda$ grows.

</div>
</div>

<!--
Clock 0:36 to 0:39 (3 min).
-->

---
layout: video
part: 4
video: /videos/part6/P6-56-RadiatedPower-Blender.mp4
vtitle: Radiated power and radiation resistance
---

<div class="eyebrow">Radiated Power</div>

# Summing the Sphere

::right::

<div class="label">Idea</div>

Surround the dipole with a sphere and cut it into strips of constant $\theta$. Each strip receives $S \propto \sin^2\theta$ over its area $2\pi r^2\sin\theta\,d\theta$; the strips sum to $8\pi/3$ times the peak intensity, the total radiated power.

<div class="label">Learning outcome</div>

Derive $P_{rad}$ and $R_{rad}$ for a short dipole.

<!--
Clock 0:39 to 0:42 (3 min).
-->

---
part: 4
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="300" label="click to start" /></div>

<div class="eyebrow">Radiated Power · Back to the Problem</div>

# A Short Wire at 100 MHz

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

A 15 cm wire carries a uniform 10 mA (peak) at 100 MHz. Treat it as a Hertzian dipole.

1. Find $R_{rad}$ and $P_{rad}$.
2. Find the peak field broadside at 3 m. Is 3 m in the far field?
3. Compare with a Class B limit of $43.5$ dB$\mu$V/m at 3 m.

</div>
<div v-click="1">

$\lambda = 3$ m, $d\ell/\lambda = 0.05$: $R_{rad} = 1.97\ \Omega$, $P_{rad} = \tfrac{1}{2}(0.01)^2(1.97) = 99\ \mu$W

$\lambda/2\pi = 0.48$ m $\ll 3$ m: far field.

$|E| = \dfrac{\eta kI_0\,d\ell}{4\pi r} = \dfrac{377(2.09)(0.01)(0.15)}{4\pi(3)} = 31$ mV/m $= 90$ dB$\mu$V/m

About 46 dB over the limit, from a tenth of a milliwatt. Real emissions are smaller because the return current is close by (next lecture), but the scale is the lesson.

</div>
</div>

<!--
Clock 0:42 to 0:48 (6 min). The limit quoted is the FCC Class B value for 88 to 216 MHz at 3 m (150 microvolts per metre).
-->

---
part: 4
glow: right
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# Patterns for Any Dipole

<div class="say small" mt-3>Plot far-field radiation patterns for varying dipole lengths and observe how the pattern evolves.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Write Python that plots the far-field pattern of a centre-fed dipole of length L (from 0.1λ to 2λ), in polar and 3D, and reports directivity.”

</div>
<div class="verify">

**Then verify it**

- Short dipole: $\sin\theta$ pattern and $D = 1.5$
- Half-wave dipole: $D \approx 1.64$
- Compare with the dipole rotation measurement ($|S_{21}|$ vs. angle)

</div>
</div>

<div class="ai-foot">Copilot is available with your UofG account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
2 minutes in class; the task itself is after the lecture. Beyond L = 1.25λ the main lobe splits; let students find it themselves.
-->

---
part: 4
glow: left
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

Accelerated charges, and so changing currents, radiate; the radiated field falls as $1/r$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

Fields follow the current with the delay $e^{-jkr}$; the near/far boundary is $r = \lambda/2\pi$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

A short dipole radiates $E_\theta \propto \sin\theta/r$: a toroidal pattern with a $90^\circ$ half-power beamwidth.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

$R_{rad} = 80\pi^2(d\ell/\lambda)^2$: tiny for short antennas, rising fast with frequency.

</div></div>
</div>

<p class="say small" mt-6>Next lecture: real antennas, arrays, and cables as antennas.</p>

<div class="skills"><b>Skills you used today:</b> estimating emissions against a regulatory limit; interpreting radiation patterns; experimental technique (controlling reflections).</div>

<!--
Clock 0:48 to 0:50.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 9</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: half-wave dipoles, arrays and common-mode radiation</div>

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

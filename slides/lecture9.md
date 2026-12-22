---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 9: Antennas I, Radiation'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 9: from a current to its field, near and
  far fields, radiated power, used to find how much field a circuit board radiates.
  Hasan T Abbas, University of Glasgow.
block: 6
lectureTag: 'ENG3023 · Lecture 9'
parts: ['Vector Potential', 'Near & Far Fields', 'Radiated Power & Limits']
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
exportFilename: ENG3023-Lecture-9-Antennas-I
layout: cover
figure: figures/lecture9/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Antennas I: <span>Radiation</span></h1>

<div class="cv-sub">Lecture 9: How much field does a circuit board radiate?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>Hasan.Abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The whole lecture answers one question: does the current on one trace of our board explain the field at the test antenna?

- 0:00 to 0:03  The problem: 15 cm of trace, 10 mA, 30 MHz.
- 0:03 to 0:12  Radiation from time-varying currents; the vector potential.
- 0:12 to 0:24  Fields of a Hertzian dipole; near field and far field; power through a closed surface.
- 0:24 to 0:48  Pattern, experiment with two dipoles, radiated power, the trace with and without its return, the test receiver.
- 0:48 to 0:50  Summary and link to Lecture 10.

If time runs short, show only the first and the last line of the vector potential derivation; all steps are in the handout.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue ">Vote by hand</span></div>

<div class="eyebrow">Problem · A trace on the board</div>

# Electric Field of a Trace

<div class="grid grid-cols-[1.25fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture9/trace-field.svg'" class="fig" style="height: 325px" alt="A circuit board with one trace, 15 cm long, that carries 10 mA at 30 MHz. The test antenna is 3 m away. The limit there is 100 microvolts per metre. The field E is not known.">
</div>
<div text-lg>

One trace on our board carries $10\ \text{mA}$ at $30\ \text{MHz}$. We look at this current **alone**, without its return.

**How strong is its field at $3\ \text{m}$?**

<div class="mt-4">
<Predict :mono="false" :options="['Far below the limit', 'Close to the limit', '100 times above it']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:00 to 0:03 (3 min).
Vote by hand. We calculate the number in the third part of the lecture: 9.4 mV/m, which is 94 times the limit.
Then the obvious question: every board has traces with 10 mA. How can any product pass? Leave this open; the answer is the return current of Lecture 7.
All currents and fields today are rms values, as in the emissions limits.
-->

---
part: 1
glow: left
---

<div class="eyebrow">Vector Potential · The mechanism</div>

# Radiation from Time-Varying Currents

<div class="grid grid-cols-2 gap-10 mt-5 items-start" text-base>
<div>

<div class="label">Three kinds of source</div>

- A **charge at rest** has a field $\vec{E}$ that falls as $1/r^2$.
- A short piece of a **steady current** has a field $\vec{H}$ that also falls as $1/r^2$.
- A **changing current** (accelerated charges) also makes a field that falls only as **$1/r$** and travels outward at $c$. This is the **radiated** field.

</div>
<div>

<div class="label">

How to calculate the field

</div>

It is difficult to find $\vec{E}$ and $\vec{H}$ directly from a current $\vec{J}$. Two easier steps:

1. From $\vec{J}$ to the **vector potential $\vec{A}$**: one simple wave equation for each component.
2. From $\vec{A}$ to $\vec{H}$ and $\vec{E}$: only derivatives, $\vec{H} = \frac{1}{\mu}\nabla\times\vec{A}$.

</div>
</div>

<!--
Clock 0:03 to 0:06 (3 min).
A field that falls as 1/r is the difference between coupling and radiation. At a large distance only this field remains.
The potential A is a calculation tool, in the same way as V in Lecture 7.
-->

---
part: 1
glow: right
clicks: 5
---

<div class="eyebrow">Vector Potential · Derivation</div>

# The Retarded Vector Potential

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\cdot\vec{B} = 0 \;\implies\; \vec{B} = \nabla\times\vec{A}, \qquad \vec{H} = \frac{1}{\mu}\nabla\times\vec{A}$$

</div>
<div class="dwhy">

**1. Define $\vec{A}$:** because $\nabla\cdot(\nabla\times\vec{A}) \equiv 0$, Gauss's magnetic law is always satisfied

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\nabla\times(\vec{E} + j\omega\vec{A}) = 0 \;\implies\; \vec{E} = -\nabla\phi - j\omega\vec{A}$$

</div>
<div class="dwhy">

**2. Substitute into Faraday:** any curl-free field equals the gradient of a scalar potential $-\nabla\phi$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\nabla^2\vec{A} + k^2\vec{A} = -\mu\vec{J} \qquad\text{using }\nabla\cdot\vec{A} = -j\omega\mu\varepsilon\phi$$

</div>
<div class="dwhy">

**3. Maxwell–Ampère + Lorenz gauge:** we may choose $\nabla\cdot\vec{A}$ to remove $\phi$. The choice does not change $\vec{E}$ or $\vec{H}$, the fields that we can measure

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\frac{1}{r^2}\frac{d}{dr}\!\left(r^2\frac{d\psi}{dr}\right) + k^2\psi = 0 \;\xrightarrow{\;\psi = G/r\;}\; \psi(r) = \frac{e^{-jkr}}{4\pi r}$$

</div>
<div class="dwhy">

**4. Spherical point-source Green's function:** outward travelling wave delayed by $r/c$ ($k = \omega/c$)

</div>
</div>
<div v-click="5" class="dcheck">

**Hertzian dipole ($I\Delta\ell\,\hat{z}$ at the origin):** $\vec{A}(\vec{r}) = \hat{z}\,\dfrac{\mu_0 I \Delta\ell}{4\pi r}\,e^{-jkr}$. The factor $e^{-jkr}$ is a delay: the field at distance $r$ shows what the current did at the earlier time $t - r/c$.

</div>
</div>

<!--
Clock 0:06 to 0:12 (6 min).
Lines 1 and 2 use the two equations without sources. Line 3 uses Maxwell-Ampère. Line 4 solves the equation for a point source.
The delay at 3 m is 10 ns. At 30 MHz that is about a third of a period.
Reading: Paul et al. Ch. 7, section 7.1.1.
-->

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Near &amp; Far Fields · Derivation</div>

# Fields of a Hertzian Dipole

<div class="grid grid-cols-[0.95fr_1.35fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture9/dipole-geometry.svg'" class="fig" style="height: 215px" alt="Short current element I dl along z at the origin with observation point P at spherical coordinates (r, theta), showing E_theta, H_phi, and radial Poynting vector S.">
<div v-click="4" class="dcheck mt-2">

**Far-field check ($kr \gg 1$):** drop $(kr)^{-2}$ and $(kr)^{-3}$. Then $\vec{E}$ and $\vec{H}$ are perpendicular and in phase, with **$E_\theta / H_\phi = 377\ \Omega$**: the plane wave of Lecture 4.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$A_r = A_z\cos\theta, \qquad A_\theta = -A_z\sin\theta$$

</div>
<div class="dwhy">

**1. Project $\hat{z}$ into spherical coordinates** before taking $\nabla\times\vec{A}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$H_\phi = \frac{1}{\mu_0}(\nabla\times\vec{A})_\phi = \frac{jk I\Delta\ell\sin\theta}{4\pi r}\!\left(1 + \frac{1}{jkr}\right)e^{-jkr}$$

</div>
<div class="dwhy">

**2. Curl of $\vec{A}$:** produces $1/r$ (radiation) and $1/r^2$ (Biot–Savart induction)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$E_\theta = j\eta_0\frac{k I\Delta\ell\sin\theta}{4\pi r}\!\left(1 + \frac{1}{jkr} - \frac{1}{(kr)^2}\right)e^{-jkr}$$

</div>
<div class="dwhy">

**3. $\vec{E} = \frac{1}{j\omega\varepsilon_0}\nabla\times\vec{H}$:** adds $1/r^3$ (electrostatic dipole) plus radial $E_r \propto 1/r^2, 1/r^3$

</div>
</div>
</div>
</div>

<!--
Clock 0:12 to 0:17 (5 min).
Do not differentiate every term on the board. Show where each power of 1/r comes from: every derivative of 1/r gives one more power.
The three terms are old friends: 1/r cubed is the static dipole, 1/r squared is the field of a steady current, 1/r is new.
-->

---
layout: video
part: 2
video: /videos3d/lecture9/dipole-fields.mp4
vtitle: Field lines of an oscillating dipole, in 3D
loop: true
---

<div class="eyebrow">Near &amp; Far Fields · Field lines</div>

# Time-Varying Field of a Hertzian Dipole

::right::

<div class="label">What to watch</div>

Near the dipole, <span class="efield">$\vec{E}$</span> lines start and end on the charges. As the charges reverse, the lines form closed loops, and these propagate outward at speed $c$.

The <span class="hfield">$\vec{H}$</span> lines are circles around the wire, in phase with $\vec{E}$ far away.

<div class="label" mt-4>Why it matters</div>

The closed loops carry energy that does not return to the circuit.

<!--
Clock 0:17 to 0:19 (2 min).
The clip repeats, so talk over it. It is calculated from the exact fields of the previous slide.
Follow one loop from the wire to the edge of the picture. Far away, neighbouring loops are half a wavelength apart.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Near &amp; Far Fields · Three terms</div>

# Near-Field and Far-Field Regions

<div class="grid grid-cols-[1.1fr_1fr] gap-8 mt-3 items-center">
<div>
<img :src="'figures/lecture9/field-terms.svg'" class="fig" style="height: 260px" alt="Log-log plot of 1/(kr)^3 electrostatic, 1/(kr)^2 induction, and 1/(kr) radiation terms crossing at kr = 1 (r = lambda / 2 pi).">
</div>
<div text-base>

All three terms are equal at **$kr = 1$**, i.e. $r = \dfrac{\lambda}{2\pi}$:

- **Near field ($r \ll \lambda/2\pi$):** $1/r^3$ and $1/r^2$ are largest. Energy is stored and returns to the circuit. This is the capacitive and magnetic coupling of Lecture 1.
- **Far field ($r \gg \lambda/2\pi$):** only **$1/r$** remains. Energy is radiated.

<div class="dcheck mt-3">

**Test at $3\ \text{m}$:** at $30\ \text{MHz}$, $\lambda/2\pi = 1.6\ \text{m}$. The far-field formula has an error of only $1\ \text{dB}$.

</div>
</div>
</div>

<!--
Clock 0:19 to 0:22 (3 min).
At 30 MHz and 3 m, kr is 1.9. The exact formula gives 78.5 dB microvolts per metre for our trace, the far-field formula 79.5. We use the simple one.
Below 30 MHz the standards measure the magnetic field or the conducted noise on cables, because 3 m is then in the near field.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Near &amp; Far Fields · Mathematics</div>

# Radiated Power Through a Closed Surface

<div class="grid grid-cols-[1.15fr_1fr] gap-8 mt-3 items-center">
<div>
<img :src="'figures/lecture9/power-cone.svg'" class="fig" style="width: 455px" alt="A small antenna and a cone of directions leaving it. The cone crosses curved patches at the distances r, 2r and 3r. Their areas are A, 4A and 9A, and the power density on them is S, S over 4 and S over 9.">
<div class="math" text-base mt-1>

$$P_{\text{rad}} = \oint_{\text{any closed } S} \vec{S}_{\text{av}}\cdot d\vec{S}$$

</div>
</div>
<div class="math" text-base>

<div class="label">Why the surface does not matter</div>

Air has no loss, so $\nabla\cdot\vec{S}_{\text{av}} = 0$ outside the source. Every closed surface round the source therefore gives the **same** power, as in Gauss's law.

<div class="label" mt-3>Physical meaning</div>

Energy is conserved. The area grows as $r^2$, therefore $S$ falls as $1/r^2$ and $E$ as $1/r$. The near-field terms fall faster and carry **no average power**.

<div class="label" mt-3>In emissions tests</div>

From $3\ \text{m}$ to $10\ \text{m}$ the field falls by $20\log_{10}\tfrac{10}{3} \approx 10\ \text{dB}$. The Class B limit falls with it, from $40$ to $30\ \text{dB}\mu\text{V/m}$.

</div>
</div>

<!--
Clock 0:22 to 0:24 (2 min).
The same amount of power passes through the three patches. The area is 1, 4 and 9 times A, so the density is S, S over 4 and S over 9.
Compare with Lecture 2: the flux of D through any closed surface round a charge is Q. Here the flux of S through any closed surface round an antenna is the radiated power.
We choose a large sphere for the calculation only because the formulas are simple there.
The limits are those of CISPR 32 Class B between 30 and 230 MHz, at 3 m and at 10 m.
-->

---
layout: video
part: 3
video: /videos/part6/P6-55-RadiationPattern-Blender.mp4
vtitle: 3D toroidal radiation pattern of a dipole
---

<div class="eyebrow">Radiated Power &amp; Limits · Angular dependence</div>

# Radiation Pattern of a Short Dipole

::right::

<div class="label">What to watch</div>

The power density follows **$\sin^2\theta$**. It is largest at right angles to the wire and **zero along the wire**. It is the same all around the wire.

<div class="label" mt-4>In the emissions test</div>

The direction of strongest radiation is not known in advance. The product therefore rotates on a **turntable**, and the antenna moves in height.

<!--
Clock 0:24 to 0:26 (2 min).
Play once without talking. Keep the pattern in mind for the vote on the next slide.
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span></div>

<div class="eyebrow">Radiated Power &amp; Limits · Experiment</div>

# Dipole Pattern Measurement

<div class="say small" mt-4>

Two equal dipoles stand side by side, $1\ \text{m}$ apart. A network analyser shows the received signal. We rotate the transmitter until its axis <span class="mark">points at the receiver</span>.

</div>

<div class="grid grid-cols-[1fr_1.15fr] gap-12 mt-6 items-start">
<div>
<div class="label">The received signal</div>
<div class="mt-3">
<Predict :mono="false" :options="['Rises', 'Stays the same', 'Almost disappears']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Write down the change in dB**

side by side: 0 dB

rotated by 45°: ______ dB

axis towards the receiver: ______ dB

</div>
<div v-click="1" class="mt-4" text-base>

$\sin^2 45° = 0.5$, so $-3\ \text{dB}$. Along its own axis a dipole does not radiate. Reflections from the walls fill part of the null.

</div>
</div>
</div>

<!--
Clock 0:26 to 0:31 (5 min).
Vote first (1 min), then turn the transmitter in steps of 15 degrees while a student reads the numbers.
Kit: NanoVNA as a two-port, sweep 400 to 550 MHz, marker at the resonance near 475 MHz; two 30 cm wire dipoles with ferrites on their cables, about 1 m above the bench.
Expected: -3 to -4 dB at 45 degrees, -10 to -14 dB at 75 degrees, -20 dB or more end-on.
Then turn the receiver by 90 degrees about the line between them: the signal falls again, because the polarisations are crossed (Lecture 4).
-->

---
part: 3
glow: right
clicks: 4
---

<div class="eyebrow">Radiated Power &amp; Limits · Derivation</div>

# Radiated Power and Radiation Resistance

<div class="grid grid-cols-[0.95fr_1.35fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture9/pattern.svg'" class="fig" style="height: 215px" alt="Left: E-plane figure-eight sin^2(theta) pattern with 90-degree half-power beamwidth. Right: circular H-plane pattern.">
<div v-click="4" class="dcheck mt-2">

**Our trace** ($15\ \text{cm}$ at $30\ \text{MHz}$, $\lambda = 10\ \text{m}$): $R_r = 80\pi^2(0.015)^2 = \mathbf{0.18\ \Omega}$. It is an inefficient antenna, but the limit is only $3\ \text{nW}$.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$S_{\text{av}} = \frac{|E_\theta|^2}{2\eta_0} = \frac{\eta_0}{2}\!\left(\frac{k I\Delta\ell}{4\pi r}\right)^2 \sin^2\theta$$

</div>
<div class="dwhy">

**1. Far-field Poynting density:** decays as $1/r^2$, shaped by $\sin^2\theta$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$P_{\text{rad}} = \oint S_{\text{av}}\,r^2\sin\theta\,d\theta\,d\phi = 40\pi^2 I^2\!\left(\frac{\Delta\ell}{\lambda}\right)^2$$

</div>
<div class="dwhy">

**2. Integrate over sphere** ($\int_0^{2\pi} d\phi = 2\pi$, $\int_0^\pi \sin^3\theta\,d\theta = 4/3$, $\eta_0 = 120\pi$)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$R_r \equiv \frac{2 P_{\text{rad}}}{I^2} = 80\pi^2\!\left(\frac{\Delta\ell}{\lambda}\right)^2, \qquad D = \frac{S_{\text{max}}}{P_{\text{rad}}/(4\pi r^2)} = \mathbf{1.5}\ (1.76\ \text{dBi})$$

</div>
<div class="dwhy">

**3. Radiation resistance &amp; directivity:** $R_r$ grows as $f^2$

</div>
</div>
</div>
</div>

<!--
Clock 0:31 to 0:36 (5 min).
The radiation resistance does not heat anything. It stands for the power that leaves the circuit as a wave.
With 10 mA rms, our trace radiates I squared R = 18 microwatts, about 6000 times the 3 nanowatts of Lecture 4.
In this derivation I is a peak value. For rms values the factor 2 in line 3 disappears.
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue calm">Work in pairs · 3 min</span></div>

<div class="eyebrow">Radiated Power &amp; Limits · Exercise</div>

# Emission from a Single Trace

<div class="grid grid-cols-[1fr_1.25fr] gap-10 mt-5 items-start">
<div class="try" text-lg>

At right angles to a short wire, in the far field:

$$E = \frac{60\pi\,I\,\Delta\ell}{\lambda\,r}$$

**1.** Find $E$ at $3\ \text{m}$ for $15\ \text{cm}$, $10\ \text{mA}$ and $30\ \text{MHz}$.

**2.** Convert it to $\text{dB}\mu\text{V/m}$.

**3.** Which current would be exactly at the limit of $100\ \mu\text{V/m}$?

</div>
<div v-click="1" text-lg>

**1.** $E = \dfrac{188.5 \times 0.010 \times 0.15}{10 \times 3} = 9.4\ \text{mV/m}$

**2.** $20\log_{10}(9400) = 79.5\ \text{dB}\mu\text{V/m}$, almost $40\ \text{dB}$ above the limit.

**3.** $I = 10\ \text{mA} \times \dfrac{100}{9400} = \mathbf{106\ \mu\text{A}}$

<div class="muted mt-4" text-base>

At $100\ \text{MHz}$ the same current gives $90\ \text{dB}\mu\text{V/m}$, because $E$ rises with frequency.

</div>
</div>
</div>

<div class="say small mt-6 text-center">

A trace alone would fail by a factor of 94. <span class="mark">Why, then, do circuit boards pass the test?</span>

</div>

<!--
Clock 0:36 to 0:40 (4 min): 3 in pairs, 1 together.
Go back to the vote. About 100 times above the limit.
Let the class answer the last question. The hint is the question of Lecture 7: where does the return current flow?
60 pi is 188.5. The wavelength at 30 MHz is 10 m.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Radiated Power &amp; Limits · Result</div>

# Field Reduction by the Return Current

<div class="grid grid-cols-[1.15fr_1fr] gap-9 mt-2 items-center">
<div>
<img :src="'figures/lecture9/trace-pair.svg'" class="fig" style="height: 225px" alt="A trace and its return current, 1.6 mm apart, flow in opposite directions. Their electric fields at the antenna are opposite and almost cancel. The sum is k times s times one of them.">
</div>
<div text-lg>

The return current flows $s = 1.6\ \text{mm}$ below the trace, in the opposite direction. Only the phase difference $ks$ remains:

$$E_{\text{pair}} = ks\,E, \qquad ks = \frac{2\pi s}{\lambda} = 0.001$$

</div>
</div>

<div class="compact mt-4">

| $15\ \text{cm}$, $10\ \text{mA}$, at $3\ \text{m}$ | Trace alone | With its return | Limit |
|---|---|---|---|
| **$30\ \text{MHz}$** | $79.5\ \text{dB}\mu\text{V/m}$ | $19.5\ \text{dB}\mu\text{V/m}$ | $40\ \text{dB}\mu\text{V/m}$ |
| **$100\ \text{MHz}$** | $90\ \text{dB}\mu\text{V/m}$ | $40\ \text{dB}\mu\text{V/m}$ | $43.5\ \text{dB}\mu\text{V/m}$ |

</div>

<div class="mt-4" text-lg>

At $30\ \text{MHz}$ the return reduces the field by $60\ \text{dB}$. The board is $20\ \text{dB}$ **below** the limit.

</div>

<!--
Clock 0:40 to 0:44 (4 min).
This is the answer to the question on the last slide. A pair of opposite currents is a small loop, and a small loop radiates little.
The formula holds in the plane of the pair. In other directions the field is lower.
The factor ks grows with frequency, and E grows with frequency, so the field of a loop grows as f squared. At 100 MHz the margin is only a few decibels. Tutorial 5 compares boards with the return at 10, 1.6 and 0.2 mm.
If a slot in the plane forces the return away from the trace, s grows from millimetres to centimetres, and the field grows with it.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Radiated Power &amp; Limits · The test receiver</div>

# Antenna Factor

<div class="grid grid-cols-[1.1fr_1fr] gap-10 mt-5 items-start">
<div text-lg>

The test receiver measures a voltage $V$ at $50\ \Omega$. The **antenna factor** $AF = E/V$ converts it into a field. In decibels:

$$E = V + AF + L_{\text{cable}}$$

<div class="dcheck mt-4">

**Our product at $30\ \text{MHz}$:** the receiver shows $34\ \text{dB}\mu\text{V}$ ($50\ \mu\text{V}$). With $AF = 13\ \text{dB/m}$ and $1\ \text{dB}$ of cable loss, $E = 34 + 13 + 1 = 48\ \text{dB}\mu\text{V/m}$.

</div>
</div>
<div>
<div class="label">Antennas in an emissions laboratory</div>
<div class="compact mt-2">

| Antenna | Frequency range |
|---|---|
| **Shielded loop** (measures $H$) | $9\ \text{kHz}$ to $30\ \text{MHz}$ |
| **Biconical** | $30$ to $300\ \text{MHz}$ |
| **Log-periodic** | $200\ \text{MHz}$ to $1\ \text{GHz}$ |
| **Horn** | $1$ to $18\ \text{GHz}$ |

</div>
</div>
</div>

<div class="reading mt-6">

**Reading:** Sevgi (2017) §5.3.1, §5.6; Ott (2009) §18.9; Paul et al. (3rd ed.) Ch. 7 §7.7.

</div>

<!--
Clock 0:44 to 0:48 (4 min).
This is where the 48 dB microvolts per metre of Lecture 1 comes from. The antenna factor is in the calibration certificate of the antenna; 13 dB/m is a typical value for a biconical antenna at 30 MHz.
For an ideal antenna in a 50 ohm system: AF in dB/m is 20 log f in MHz, minus gain in dBi, minus 29.8.
In 50 ohm, dB microvolts are dBm plus 107. The receiver shows -73 dBm.
An antenna for communication needs gain in one band. A test antenna needs a smooth, known factor over a wide range.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Summary</div>

# Summary: Emission from the Circuit Board

<div class="compact mt-4">

| At $30\ \text{MHz}$ and $3\ \text{m}$ | Field |
|---|---|
| **Trace alone**, $10\ \text{mA}$ | $79.5\ \text{dB}\mu\text{V/m}$ |
| **Trace with its return**, $1.6\ \text{mm}$ apart | $19.5\ \text{dB}\mu\text{V/m}$ |
| **Emissions limit** | $40\ \text{dB}\mu\text{V/m}$ |
| **Measured on our product** | $48\ \text{dB}\mu\text{V/m}$ |

</div>

<div class="say small mt-6 text-center">

The board alone gives 28 dB less than we measured.<br>Next: <span class="mark">which other conductor of our product carries current at 30 MHz?</span>

</div>

<div class="reading mt-5">

**Before Lecture 10:** the self-check on the next slide. **Reading:** Paul et al. (3rd ed.) Ch. 1 §1.3, Ch. 2 §2.1.6, Ch. 7 §7.1.1, §7.4.3, §7.7; Ott (2009) §12.1, §18.9; Sevgi (2017) §5.3.1, §5.6.

</div>

<!--
Clock 0:48 to 0:50 (2 min).
Lecture 6 found the same for the ventilation slot: the board behind the slot is too weak to explain the measurement.
Three results to remember: only the 1/r field radiates; a short wire gives 60 pi I l over lambda r; a close return reduces the field by the factor ks.
-->

---
part: 3
glow: left
clicks: 3
---

<div class="cues"><span class="cue exam">Exam Practice · Section A (8 marks)</span></div>

<div class="eyebrow">Self-Check · Field and radiation resistance</div>

# Review Question: Hertzian Dipole

<div class="try mt-3" text-base>

A straight $15\ \text{cm}$ wire carries $I = 2\ \text{mA}$ at $f = 50\ \text{MHz}$ ($\lambda = 6.0\ \text{m}$). **(a)** Verify that $r = 3\ \text{m}$ is in the far field. *(2 marks)* **(b)** Compute the broadside electric field $|E_\theta|$ at $3\ \text{m}$ in $\text{dB}\mu\text{V/m}$ and compare with the $40\ \text{dB}\mu\text{V/m}$ CISPR 32 Class B limit. *(4 marks)* **(&#99;)** Find its radiation resistance $R_r$. *(2 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$r_{\text{ff}} = \frac{\lambda}{2\pi} = \frac{6.0}{2\pi} = \mathbf{0.955\ \text{m}} < 3\ \text{m}, \qquad \frac{\Delta\ell}{\lambda} = \frac{0.15}{6.0} = 0.025 \ll 1$$

</div>
<div class="dwhy">

**(a) Check both assumptions:** a short wire, and a point in the far field *(2 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$|E_\theta| = \frac{188.5(2\times 10^{-3})(0.15)}{(6.0)(3.0)} = \mathbf{3.14\ \text{mV/m}} = \mathbf{69.9\ \text{dB}\mu\text{V/m}}$$

</div>
<div class="dwhy">

**(b)** $60\pi I\Delta\ell/(\lambda r)$ is $30\ \text{dB}$ above the limit *(4 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Radiation resistance:** $R_r = 80\pi^2(\Delta\ell/\lambda)^2 = 80\pi^2(0.025)^2 = \mathbf{0.49\ \Omega}$ *(2 marks)*. Convert V/m to $\mu\text{V/m}$ before you take the logarithm.

</div>
</div>

<!--
For students to do after the lecture.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 9</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Antennas II, dipoles, arrays and cables</div>

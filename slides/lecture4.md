---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 4: Plane waves in lossless media'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 4: the wave equation, plane waves,
  intrinsic impedance and power density, used to find the power behind the emissions limit.
  Hasan T Abbas, University of Glasgow.
block: 3
lectureTag: 'ENG3023 · Lecture 4'
parts: ['The wave equation', 'Plane waves', 'Impedance and power']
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
exportFilename: ENG3023-Lecture-4-Plane-Waves-Lossless
layout: cover
figure: figures/lecture4/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Plane waves in <span>lossless media</span></h1>

<div class="cv-sub">Lecture 4: How strong is the field at the emissions limit?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The whole lecture answers one question: how much power does a product radiate when its field is exactly at the limit?

- 0:00 to 0:03  The problem: the power behind 100 microvolts per metre.
- 0:03 to 0:12  From two curl equations to one wave equation.
- 0:12 to 0:29  Plane waves: why they are a good model, TEM, wavelength, experiment with polarisation.
- 0:29 to 0:48  Impedance, Poynting vector, a Wi-Fi router and our product, the near field.
- 0:48 to 0:50  Summary and link to Lecture 5.

If time runs short, show the near-field slide without discussion; Lecture 6 uses the result again.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue ">Vote by hand</span></div>

<div class="eyebrow">Problem · The emissions limit</div>

# Field and power at the limit

<div class="grid grid-cols-[1.25fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture4/limit-sphere.svg'" class="fig" style="height: 345px" alt="A small product at the centre of a sphere of radius 3 m radiates power P equally in every direction. On the sphere the electric field is 100 microvolts per metre, which is the emissions limit of 40 dB microvolts per metre.">
</div>
<div text-lg>

At $3\ \text{m}$ and $30\ \text{MHz}$ the limit is $40\ \text{dB}\mu\text{V/m}$, which is $100\ \mu\text{V/m}$. Our product is above it.

**How much power does a product radiate when it is exactly at the limit?**

<div class="mt-4">
<Predict :mono="false" :options="['3 milliwatts', '3 microwatts', '3 nanowatts']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:00 to 0:03 (3 min).
Vote by hand, then leave the answer open until the end of the lecture if you prefer; the reveal is one click.
Assume that the product radiates equally in every direction. A real product does not, but the answer keeps the right order of magnitude.
To find it we need three things: that fields travel as waves, how E and H are related in a wave, and how much power a wave carries. These are the three parts of the lecture.
-->

---
layout: video
part: 1
video: /videos/part3/P3-20-LeapfrogWave-Blender.mp4
vtitle: Coupling of E and H in a wave
---

<div class="eyebrow">The wave equation · Two curl equations</div>

# Coupling of E and H in a wave

::right::

<div class="label">What to watch</div>

A solution of the two curl equations in small steps. Where <span class="hfield">$\vec{H}$</span> changes along $z$, <span class="efield">$\vec{E}$</span> changes in time. Where <span class="efield">$\vec{E}$</span> changes along $z$, <span class="hfield">$\vec{H}$</span> changes in time.

<div class="label" mt-4>Why it matters</div>

Neither field can propagate alone. A fast clock edge on a board produces both, and they propagate away from the board together.

<!--
Clock 0:03 to 0:05 (2 min).
Play once without talking. These are the two curl equations at the end of Lecture 3, with sigma set to zero.
The step-by-step update is the Yee scheme (finite-difference time domain, FDTD) used in commercial field solvers such as CST Studio Suite.
-->

---
part: 1
glow: right
clicks: 5
---

<div class="eyebrow">The wave equation · Derivation</div>

# Deriving the wave equation

<div class="muted" text-sm mt-1>

Assume a homogeneous, linear, isotropic, lossless medium without sources ($\rho_v = 0$, $\vec{J} = 0$, $\sigma = 0$, constant $\mu, \varepsilon$).

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times(\nabla\times\vec{E}) = -\mu\frac{\partial}{\partial t}(\nabla\times\vec{H})$$

</div>
<div class="dwhy">

**1. Take the curl of Faraday's law** to prepare to eliminate $\vec{H}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\nabla\times(\nabla\times\vec{E}) = -\mu\varepsilon\frac{\partial^2\vec{E}}{\partial t^2}$$

</div>
<div class="dwhy">

**2. Substitute Maxwell–Ampère** ($\nabla\times\vec{H} = \varepsilon\,\partial\vec{E}/\partial t$)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\nabla(\underbrace{\nabla\cdot\vec{E}}_{=\,0}) - \nabla^2\vec{E} = -\mu\varepsilon\frac{\partial^2\vec{E}}{\partial t^2}$$

</div>
<div class="dwhy">

**3. Vector identity** $\nabla\times\nabla\times\vec{E} \equiv \nabla(\nabla\cdot\vec{E}) - \nabla^2\vec{E}$, with $\nabla\cdot\vec{E} = 0$

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\nabla^2\vec{E} - \mu\varepsilon\frac{\partial^2\vec{E}}{\partial t^2} = 0 \qquad\left(\text{phasor: }\nabla^2\tilde{\vec{E}} + \beta^2\tilde{\vec{E}} = 0\right)$$

</div>
<div class="dwhy">

**4. Uncoupled 2nd-order wave equation** (and Helmholtz equation with $\beta = \omega\sqrt{\mu\varepsilon}$); $\vec{H}$ obeys the same law

</div>
</div>
<div v-click="5" class="dcheck">

**Speed check:** comparing with $\nabla^2 F - \frac{1}{u^2}\frac{\partial^2 F}{\partial t^2} = 0$ gives $u = \dfrac{1}{\sqrt{\mu\varepsilon}}$. In free space, $c = \dfrac{1}{\sqrt{\mu_0\varepsilon_0}} = \mathbf{2.998\times 10^8\ \text{m/s}}$. Two constants measured on a laboratory bench give the speed of light.

</div>
</div>

<!--
Clock 0:05 to 0:12 (7 min).
Go slowly. Ask at line 1 why we take the curl: we want an equation with E alone.
At line 3, point out where the assumption of no charge is used: div E = 0.
The price for separating E and H is a second derivative.
Reading: Paul et al. App. B, sections B.5 and B.6.1.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Plane waves · The model</div>

# The plane-wave approximation

<div class="grid grid-cols-[1.1fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures3d/lecture4/plane-spherical-3d.webp'" class="fig" style="height: 340px" alt="A 3D view of spherical wavefronts spreading from a point source, drawn as grey caps one wavelength apart. Near the source they are strongly curved; far away they are almost flat. On the outer wavefronts a red E arrow, a blue H arrow and a dark arrow for the direction of travel are at right angles.">
</div>
<div text-lg>

A real source radiates **spherical** waves. Far away, a small patch of the sphere is almost flat.

A **uniform plane wave** is the model for this patch. Its fields depend only on $z$ and $t$:

$$\frac{\partial}{\partial x} = \frac{\partial}{\partial y} = 0$$

At $3\ \text{m}$ from a $2.4\ \text{GHz}$ router we are $24$ wavelengths away, so the model is very good.

</div>
</div>

<!--
Clock 0:12 to 0:15 (3 min).
No real source makes an infinite plane wave. The model describes what a receiver sees locally.
At 30 MHz and 3 m we are only 0.3 wavelengths away. The model is then rougher; we return to this in the near-field slide.
-->

---
part: 2
glow: right
clicks: 4
---

<div class="eyebrow">Plane waves · Derivation</div>

# Transverse nature of plane waves

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times\vec{F} \;\longrightarrow\; \hat{z}\times\frac{\partial\vec{F}}{\partial z} \qquad\left(\frac{\partial}{\partial x} = \frac{\partial}{\partial y} = 0\right)$$

</div>
<div class="dwhy">

**1. 1D simplification:** with no $x,y$ variation, $\nabla \to \hat{z}\,\partial/\partial z$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\hat{z}\cdot\!\left(\hat{z}\times\frac{\partial\vec{H}}{\partial z}\right) = 0 = \varepsilon\frac{\partial E_z}{\partial t} \;\implies\; E_z = 0,\; H_z = 0$$

</div>
<div class="dwhy">

**2. Dot with $\hat{z}$:** a changing field along $z$ is not possible, so the wave is transverse (**TEM**)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\frac{d\tilde{E}_x}{dz} = -j\omega\mu\tilde{H}_y, \qquad \frac{d\tilde{H}_y}{dz} = -j\omega\varepsilon\tilde{E}_x \;\implies\; \frac{d^2\tilde{E}_x}{dz^2} + \beta^2\tilde{E}_x = 0$$

</div>
<div class="dwhy">

**3. Choose $\vec{E} = \hat{x}E_x(z)$:** coupled 1D phasor equations reduce to the 1D Helmholtz ODE ($\beta = \omega\sqrt{\mu\varepsilon}$)

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\tilde{E}_x(z) = \underbrace{E_0^+ e^{-j\beta z}}_{\text{forward } (+z)} + \underbrace{E_0^- e^{+j\beta z}}_{\text{backward } (-z)}$$

</div>
<div class="dwhy">

**4. General solution:** two independent travelling waves (in time: $E_0^+\cos(\omega t - \beta z)$ moves in $+z$)

</div>
</div>
</div>

<!--
Clock 0:15 to 0:21 (6 min).
Line 2 is the proof: z-hat cross anything is perpendicular to z, so its dot product with z-hat is zero.
Line 3 is an ordinary differential equation that they solved in second year.
Reading: Paul et al. App. B, section B.6.1.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Plane waves · Space and time</div>

# Phase velocity and wavelength

<div class="mt-1 text-center">
<img :src="'figures3d/lecture4/plane-wave-3d.webp'" class="fig" style="height: 215px" alt="A 3D view of a uniform plane wave over two wavelengths. Red electric field arrows oscillate vertically and blue magnetic field arrows horizontally, in phase and at right angles to each other and to the direction of travel. Two grey outlines mark wavefronts one wavelength apart.">
</div>

<div class="grid grid-cols-2 gap-10 mt-3">
<div text-base>

A point of constant phase, $\omega t - \beta z = \text{const}$, moves at the phase velocity:

$$u_p = \frac{\omega}{\beta} = \frac{1}{\sqrt{\mu\varepsilon}} = \frac{c}{\sqrt{\mu_r\varepsilon_r}}, \qquad \lambda = \frac{2\pi}{\beta} = \frac{u_p}{f}$$

</div>
<div text-base>

**In FR-4** ($\varepsilon_r = 4.4$) at $2.4\ \text{GHz}$, $\lambda$ falls from $12.5\ \text{cm}$ in air to $6.0\ \text{cm}$. A $3\ \text{cm}$ trace is already $\lambda/2$ long.

**In air** at $30\ \text{MHz}$, $\lambda = 10\ \text{m}$.

</div>
</div>

<!--
Clock 0:21 to 0:25 (4 min).
Read the picture first: E is red and vertical, H is blue and horizontal, and they peak at the same places. The two grey frames are one wavelength apart.
Then the numbers. A trace on a board has air on one side, so its effective permittivity is lower, about 3.2; Lecture 3 used that value.
Lab 2: they measure a wavelength on a cable and see the same slowing.
-->

---
part: 2
glow: right
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · Vote</span></div>

<div class="eyebrow">Plane waves · Experiment</div>

# Polarisation and a wire grid

<div class="say small" mt-4>

A $10\ \text{GHz}$ transmitter and receiver are crossed at 90°, and the meter reads zero. We insert a wire grid between them, with its wires at <span class="mark">45°</span>.

</div>

<div class="grid grid-cols-[1fr_1.45fr] gap-4 mt-3 items-start">
<div>
<div class="label">What does the meter show?</div>
<div class="mt-3">
<Predict :mono="false" :options="['Still zero', 'A signal', 'More than without crossing']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div class="relative" style="height: 212px">
<img :src="'figures/lecture4/wire-grid-question.svg'" v-show="!($nav.isPrintMode || $clicks >= 1)" class="fig" style="height: 212px" alt="A transmitting horn sends a wave with vertical electric field to a grid of wires at 45 degrees. The receiving horn behind the grid is turned by 90 degrees and receives only a horizontal electric field.">
<img :src="'figures/lecture4/wire-grid-answer.svg'" v-show="$nav.isPrintMode || $clicks >= 1" class="fig" style="height: 212px" alt="The same horns and grid. Behind the grid the electric field is perpendicular to the wires, at 45 degrees, with the amplitude E cos 45 degrees. It has a component in the direction that the receiver accepts.">
</div>
</div>

<div class="try mt-1" text-base>

**Meter reading** &nbsp; horns parallel: ______ &nbsp;&nbsp; horns crossed: ______ &nbsp;&nbsp; crossed, grid at 45°: ______

</div>
<div v-click="1" class="mt-2" style="font-size: 0.95rem; line-height: 1.4">

The grid passes only the part of $\vec{E}$ perpendicular to its wires. That part, $E\cos 45°$, has a component along the receiver: $E\cos 45°\cos 45° = 0.5E$. **In an emissions test** the antenna measures both polarisations for the same reason.

</div>

<!--
Clock 0:25 to 0:29 (4 min).
Vote first, then run the demo. Then turn the wires vertical and horizontal: both give zero.
Kit: 10.5 GHz microwave set from Physics (warm it up for 10 minutes), horns 50 to 60 cm apart, wire grid half way. A square-law meter shows about one quarter of the parallel reading (half the field, 6 dB less power). Keep metal 50 cm away from the beam, and do not look into the horn at close range.
-->

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">Impedance and power · Derivation</div>

# Intrinsic impedance

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\tilde{E}_x^+(z) = E_0^+ e^{-j\beta z} \;\implies\; \frac{d\tilde{E}_x^+}{dz} = -j\beta E_0^+ e^{-j\beta z}$$

</div>
<div class="dwhy">

**1. Differentiate forward wave** and substitute into 1D Faraday's law $d\tilde{E}_x/dz = -j\omega\mu\tilde{H}_y$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\tilde{H}_y^+(z) = \frac{\beta}{\omega\mu}\tilde{E}_x^+(z) = \frac{\tilde{E}_x^+(z)}{\eta}, \qquad \eta \equiv \sqrt{\frac{\mu}{\varepsilon}}$$

</div>
<div class="dwhy">

**2. Solve for $\tilde{H}_y^+$:** $\vec{E}$ and $\vec{H}$ are **in phase**, with a fixed ratio $\eta$ in $\Omega$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\tilde{E}_x^-(z) = E_0^- e^{+j\beta z} \;\implies\; \tilde{H}_y^-(z) = -\frac{\tilde{E}_x^-(z)}{\eta}$$

</div>
<div class="dwhy">

**3. Backward wave:** the derivative gives $+j\beta$, so $\vec{H}$ changes sign

</div>
</div>
<div v-click="4" class="dcheck">

**Numbers to remember:** free space $\eta_0 = \sqrt{\mu_0/\varepsilon_0} = \mathbf{376.7 \approx 377\ \Omega}$ (or $120\pi\ \Omega$). In FR-4 ($\varepsilon_r = 4.4$), $\eta = 377/\sqrt{4.4} = \mathbf{180\ \Omega}$. Lecture 6 uses the minus sign of the backward wave to calculate reflection.

</div>
</div>

<!--
Clock 0:29 to 0:34 (5 min).
377 ohms is not a resistance: nothing heats up. It is the ratio of E to H in a wave, in the same way that voltage and current have a ratio in a circuit.
If we measure E in the far field, we also know H. This is why an emissions test measures only one of them.
Reading: Paul et al. App. B, section B.6.1; Ott (2009) section 6.1.
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue ">Vote by hand</span></div>

<div class="eyebrow">Impedance and power · Direction of travel</div>

# H field of a backward wave

<div class="say small" mt-4>

A uniform plane wave in air travels in the **$-\hat{z}$** direction. At one instant, its electric field points along **$+\hat{x}$**. Which way does its magnetic field $\vec{H}$ point?

</div>

<div class="grid grid-cols-[1fr_1.1fr] gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['+y', '-y', '+z', '-z']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

Power flows in the direction of $\vec{E}\times\vec{H}$.

$\hat{x}\times(-\hat{y}) = -\hat{z}$, so $\vec{H}$ points along $-\hat{y}$. If the direction of travel is reversed and $\vec{E}$ stays the same, $\vec{H}$ must reverse.

</div>
</div>

<!--
Clock 0:34 to 0:36 (2 min).
Give everyone time to use the right hand. E cross H always gives the direction of travel.
-->

---
layout: video
part: 3
video: /videos/part3/P3-24-PoyntingVector-Blender.mp4
vtitle: The Poynting vector
---

<div class="eyebrow">Impedance and power · The Poynting vector</div>

# The Poynting vector

::right::

$$\vec{S}(t) = \vec{E}(t)\times\vec{H}(t) \quad\left[\text{W/m}^2\right]$$

<div class="label" mt-3>What to watch</div>

$\vec{E}$ and $\vec{H}$ change sign together, so $\vec{E}\times\vec{H}$ always points in the direction of propagation.

<div class="label" mt-3>Time-average power density</div>

$$\vec{S}_{\text{av}} = \frac{1}{2}\operatorname{Re}\!\left(\tilde{\vec{E}}\times\tilde{\vec{H}}^*\right) = \hat{z}\,\frac{|E_0|^2}{2\eta}$$

<div class="label" mt-3>Fields add, powers do not</div>

Maxwell's equations are **linear**, but power depends on $E^2$. Two equal fields in phase give twice the field and **four times** the power, $+6\ \text{dB}$.

<!--
Clock 0:36 to 0:38 (2 min).
Play once without talking. The 6 dB is a real case: in the emissions chamber the wave reflected by the floor can add in phase with the direct wave.
Two readings in decibels cannot be added. Convert them to volts per metre, add the fields with their phases, and convert back.
Compare the formula for the average with the power in a resistor for a peak voltage V: V squared over 2R.
E0 is a peak value. With an rms value the factor 2 disappears: S = E squared over eta. Emissions limits are given in rms.
-->

---
part: 3
glow: right
clicks: 4
---

<div class="eyebrow">Impedance and power · Worked example</div>

# Field strength of a Wi-Fi router at 3 m

<div class="muted" text-sm mt-1>

A router radiates $P = 100\ \text{mW}$ at $2.4\ \text{GHz}$, equally in every direction. We are $3\ \text{m}$ away in air.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$S_{\text{av}} = \frac{P_t}{4\pi r^2} = \frac{0.10\ \text{W}}{4\pi(3\ \text{m})^2} = 8.84\times 10^{-4}\ \text{W/m}^2$$

</div>
<div class="dwhy">

**1. Power spread over sphere of area $4\pi r^2$** (at $3\ \text{m} = 24\lambda$, locally a plane wave)

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$|E_0| = \sqrt{2\eta_0 S_{\text{av}}} = \sqrt{2(377)(8.84\times 10^{-4})} = \mathbf{0.82\ \text{V/m}}$$

</div>
<div class="dwhy">

**2. Invert $S_{\text{av}} = |E_0|^2/(2\eta_0)$:** peak field $0.82\ \text{V/m}$ ($\approx 0.58\ \text{V/m}$ rms)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$|H_0| = \frac{|E_0|}{\eta_0} = \frac{0.82\ \text{V/m}}{377\ \Omega} = \mathbf{2.17\ \text{mA/m}}$$

</div>
<div class="dwhy">

**3. Magnetic field from $\eta_0$:** peak $B_0 = \mu_0 H_0 \approx 2.7\ \text{nT}$

</div>
</div>
<div v-click="4" class="dcheck">

**Compared with two limits:** $0.58\ \text{V/m}$ is below the $3\ \text{V/m}$ that products in the home must tolerate (IEC 61000-4-3). It is **5800 times above** the $100\ \mu\text{V/m}$ that our product may radiate at $30\ \text{MHz}$.

</div>
</div>

<!--
Clock 0:38 to 0:42 (4 min).
The router may do this because it transmits in a band that is reserved for it. The 100 microvolts per metre apply to energy that a product radiates without intention, which would disturb the services in other bands.
E falls as 1/r: at 30 cm the router gives 5.8 V/m, above the immunity test level.
Aircraft electronics are tested at much higher levels, 100 V/m and more, because an aircraft can fly near a radar.
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue calm">Work in pairs · 2 min</span></div>

<div class="eyebrow">Impedance and power · Exercise</div>

# Radiated power at the limit

<div class="grid grid-cols-[1fr_1.25fr] gap-10 mt-5 items-start">
<div class="try" text-lg>

The field at $3\ \text{m}$ is exactly $100\ \mu\text{V/m}$ (rms).

**1.** Find the power density. For rms values, $S = E^2/\eta_0$.

**2.** Find the total power through a sphere of radius $3\ \text{m}$.

**3.** Our product measured $48\ \text{dB}\mu\text{V/m}$. How much power is that?

</div>
<div v-click="1" text-lg>

**1.** $S = \dfrac{(10^{-4})^2}{377} = 2.7\times 10^{-11}\ \text{W/m}^2$

**2.** $P = S\cdot 4\pi r^2 = \mathbf{3.0\ \text{nW}}$

**3.** $8\ \text{dB}$ more is $6.3$ times the power, $19\ \text{nW}$.

<div class="muted mt-4" text-base>

The router radiates $33$ million times the power at the limit.

</div>
</div>
</div>

<div class="say small mt-6 text-center">

<span class="mark">One millionth</span> of the power in the clock circuit is enough to reach the limit.

</div>

<!--
Clock 0:42 to 0:45 (3 min): 2 in pairs, 1 together.
Go back to the vote: 3 nanowatts.
This is why emissions problems are difficult. No current that we would notice on an ordinary circuit diagram is involved.
The calculation uses 377 ohms at 30 MHz and 3 m, where the far field is only just reached. The next slide says how good that is.
The clock circuit: a 3.3 V clock driving 10 mA delivers about 30 mW, so 3 nW is one part in ten million of the total. The part at 30 MHz is a few milliwatts, about one in a million.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Impedance and power · Near and far field</div>

# Wave impedance in the near field

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture6/wave-impedance.svg'" class="fig" style="height: 320px" alt="Wave impedance against distance in wavelengths. Near an electric source it is far above 377 ohm, near a magnetic source far below. Beyond a distance of lambda over 2 pi both reach 377 ohm.">
</div>
<div text-lg>

$E/H = 377\ \Omega$ holds only for $r > \lambda/2\pi$.

At $30\ \text{MHz}$, $\lambda/2\pi = 1.6\ \text{m}$.

- **The test antenna** at $3\ \text{m}$ is just in the far field.
- **The enclosure wall**, $2\ \text{cm}$ from the board, is well inside the near field.

A current loop on the board produces mainly <span class="hfield">$\vec{H}$</span> there. A node with a high voltage produces mainly <span class="efield">$\vec{E}$</span>.

</div>
</div>

<div class="reading mt-3">

**Reading:** Ott (2009) §6.1–6.2, pp. 238–243; Sevgi (2017) §5.5.

</div>

<!--
Clock 0:45 to 0:48 (3 min).
The boundary is not sharp. The two lines are approximations that meet at lambda over 2 pi.
At 50 Hz the boundary is at about 950 km, so everything near a mains transformer is near field.
This matters in Lecture 6: metal reflects an electric near field very well, and a magnetic near field poorly.
-->

---
class: tone-panel
part: 3
glow: left
---

<div class="eyebrow">Summary</div>

# Summary: field strength and radiated power

<div class="compact mt-4">

| At $3\ \text{m}$ | $E$ (rms) | Radiated power |
|---|---|---|
| **Emissions limit** | $100\ \mu\text{V/m}$ | $3\ \text{nW}$ |
| **Our product** | $251\ \mu\text{V/m}$ | $19\ \text{nW}$ |
| **Wi-Fi router** | $0.58\ \text{V/m}$ | $100\ \text{mW}$ |

</div>

<div class="say small mt-7 text-center">

A few nanowatts are enough to fail the test. The product has a metal enclosure.<br>Next: <span class="mark">what happens when this wave enters aluminium?</span>

</div>

<div class="reading mt-6">

**Before Lecture 5:** the self-check on the next slide. **Reading:** Paul et al. (3rd ed.) App. B §B.5, §B.6.1, §B.6.3, pp. 725–738, Ch. 2 §2.2.1, §2.2.4; Ott (2009) §6.1–6.2, pp. 238–243; Sevgi (2017) §5.5.

</div>

<!--
Clock 0:48 to 0:50 (2 min).
Three results to remember: waves travel at 1 over the square root of mu epsilon; E over H is 377 ohms in air; power density is E squared over eta for rms values.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam practice · Section A (8 marks)</span></div>

<div class="eyebrow">Self-check · Backward plane wave</div>

# Review question: plane wave

<div class="try mt-3" text-base>

A $1.5\ \text{GHz}$ uniform plane wave propagates in a lossless non-magnetic dielectric ($\varepsilon_r = 9$) with $\vec{E}(z,t) = \hat{x}\,12\cos(\omega t + \beta z)\ \text{V/m}$. Find **(a)** $u_p$, $\lambda$, and $\eta$ *(3 marks)*, **(b)** the magnetic field $\vec{H}(z,t)$ *(3 marks)*, and **(&#99;)** the time-average Poynting vector $\vec{S}_{\text{av}}$ *(2 marks)*.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$u_p = \frac{c}{\sqrt{9}} = \mathbf{1.0\times 10^8\ \text{m/s}}, \quad \lambda = \frac{u_p}{f} = \mathbf{6.67\ \text{cm}}, \quad \eta = \frac{377}{\sqrt{9}} = \mathbf{125.7\ \Omega}$$

</div>
<div class="dwhy">

**(a) Medium properties:** $\sqrt{\varepsilon_r} = 3$ slows $u_p$, shrinks $\lambda$, and lowers $\eta$ *(3 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\vec{H}(z,t) = -\hat{y}\,\frac{12}{125.7}\cos(\omega t + \beta z) = -\hat{y}\,\mathbf{95.5}\cos(\omega t + \beta z)\ \text{mA/m}$$

</div>
<div class="dwhy">

**(b) Direction:** $+\beta z$ means travel in **$-\hat{z}$**; $\hat{x}\times(-\hat{y}) = -\hat{z}$ *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Time-average power:** $\vec{S}_{\text{av}} = -\hat{z}\,\dfrac{|E_0|^2}{2\eta} = -\hat{z}\,\dfrac{144}{2(125.7)} = -\hat{z}\,\mathbf{0.573\ \text{W/m}^2}$ *(2 marks)*. Check the sign in $(\omega t \pm \beta z)$ before you write any direction.

</div>
</div>

<!--
For students to do after the lecture.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 4</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Plane waves in lossy media</div>

---
part: 3
glow: bottom
---

<div class="eyebrow">Backup · Live notebook</div>

# Pulse at a dielectric boundary

<Notebook name="l4_fdtd_wave" title="1D FDTD leapfrog wave entering a dielectric" />

<!--
Not part of the 50 minutes.
For questions, for a lecture that ends early, or for students at home.
Step the clock with the Step control until the pulse reaches the slab. Ask first: will the reflected pulse be upright or inverted, and how large? Then read the reflection coefficient, -1/3, and the transmission coefficient, 2/3, from the dotted lines. Lecture 6 derives both. eta0 H is twice E inside the slab, because the wave impedance there is 188 ohm.
Then set the Courant number to 1.02 and run to n = 600. The calculation becomes unstable, because the wave would have to cross more than one cell in one time step.
Click into the notebook to use it. PageDown and PageUp still change slides, and Escape returns to the slides. Python starts one slide earlier. The first start needs the internet and takes 10 to 20 seconds. Without internet: marimo run notebooks/l4_fdtd_wave.py on the lecture PC.
-->

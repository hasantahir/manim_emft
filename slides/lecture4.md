---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 4: Plane waves in lossless media'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 4: the wave equation, plane waves,
  intrinsic impedance and power density, used to find the power behind the emissions limit.
  Hasan T Abbas, University of Glasgow.
block: 3
text: large
parts: ['The wave equation', 'Plane waves', 'Impedance and power']
topics:
  - ["coupling of E and H", "derivation of the wave equation and the wave speed"]
  - ["transverse fields", "wavelength in a dielectric", "polarisation"]
  - ["intrinsic impedance", "Poynting vector", "radiated power at the emissions limit", "beginning of the far field", "design of a coated window"]
board: "the wave equation, and the intrinsic impedance."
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

<h1 class="cv-title">Is a large power needed to exceed the emissions limit?</h1>

<div class="cv-sub">Lecture 4: Plane waves in lossless media</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering, University of Glasgow<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The example of this lecture is the power that a product radiates when its field is exactly at the limit.
- 0:00 to 0:03  Learning outcomes, outline and introduction.
- 0:03 to 0:12  Part 1, The wave equation: Coupling of E and H; derivation of the wave equation and the wave speed.
- 0:12 to 0:23  Part 2, Plane waves: Transverse fields; wavelength in a dielectric; polarisation.
- 0:23 to 0:49  Part 3, Impedance and power: Intrinsic impedance; Poynting vector; radiated power at the emissions limit; beginning of the far field; design of a coated window.
- 0:49 to 0:50  Next lecture, and questions.
On the board: the wave equation, and the intrinsic impedance. The sheet "Board notes" has the lines to write.
Two parts have no single answer: the discussion of the far field, and the design of the coated window. Let students speak first, and ask for the calculation behind each statement.
If time runs short, shorten the comparison of designs. The table and all derivations are also in the handout.
-->

---
glow: left
---

# Learning outcomes

After this lecture you will be able to:

<div class="outcomes">

- Derive the wave equation and the wave speed from Maxwell's equations
- Describe a uniform plane wave: direction, wavelength and polarisation
- Calculate the intrinsic impedance of a lossless medium
- Convert a field at a distance into a radiated power, and state the error of the far-field model
- Design a surface that passes one wavelength and reflects another

</div>

<!--
Clock 0:00 to 0:01 (1 min), for this slide and the next one.
Start with the question in the title of the lecture: ask for a show of hands, and do not give the answer yet. The summary answers it.
Read the outcomes aloud. The summary at the end returns to them.
-->

---
glow: right
---

# Outline

<Outline />

<!--
Within the first minutes. Name the three parts, and tell students which derivations are written on the board, so that they have paper ready.
-->

---
glow: right
clicks: 1
class: task
---

# Radiated power at the emissions limit

<div class="grid grid-cols-[1.25fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture4/limit-sphere.svg'" class="fig" style="height: 340px" alt="A small product at the centre of a sphere of radius 3 m radiates power P equally in every direction. On the sphere the electric field is 100 microvolts per metre, which is the emissions limit of 40 dB microvolts per metre.">
</div>
<div>

At $3\ \text{m}$ and $30\ \text{MHz}$ the limit is $100\ \mu\text{V/m}$.

**Estimate the total radiated power of a product at this limit.**

<div class="mt-4">
<Predict :mono="false" :options="['3 milliwatts', '3 microwatts', '3 nanowatts']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:01 to 0:03 (2 min).
Poll by show of hands and write the numbers on the board. Do not click yet; the class will calculate the answer.
Assume that the product radiates equally in every direction. A real product does not, but the answer keeps the right order of magnitude.
To find it we need three things: that fields travel as waves, how E and H are related in a wave, and how much power a wave carries. These are the three parts of the lecture.
-->

---
layout: section
part: 1
colour: pink
chrome: false
---

# The wave equation

<!--
Section slide, a few seconds. From the two curl equations of Lecture 3 to one equation for E.
-->

---
part: 1
glow: left
clicks: 2
---

# Coupling of E and H

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-start">
<Live4 name="coupling" :step="$clicks" :height="350" alt="A travelling wave with red arrows of E up and down and blue arrows of H at right angles. After the first click a small upright loop stands in the wave: E is larger on one of its sides than on the other, and H in the loop grows. After the second click a flat loop lies in the wave: H is different on its two sides, and E in the loop grows." />
<div class="math">

Without a current, the two curl equations have the same form:

$$\nabla\times\vec{E} = -\mu\frac{\partial\vec{H}}{\partial t}$$

$$\nabla\times\vec{H} = \varepsilon\frac{\partial\vec{E}}{\partial t}$$

<div v-click="1" class="mt-2">

**Upright loop:** <span class="efield">$\vec{E}$</span> is not equal on the two sides, so <span class="hfield">$\vec{H}$</span> in the loop changes.

</div>
<div v-click="2" class="mt-2">

**Flat loop:** <span class="hfield">$\vec{H}$</span> is not equal on the two sides, so <span class="efield">$\vec{E}$</span> in the loop changes.

</div>
</div>
</div>

<div v-click="2" class="dcheck mt-1">

The change of each field produces the other field, and the wave needs **no wire**.

</div>

<!--
Clock 0:03 to 0:05 (2 min).
These are the two curl equations at the end of Lecture 3, with sigma set to zero. The loops are the small loops of that lecture.
Click 1: go round the upright loop. The two vertical sides see different values of E, so the circulation is not zero, and H through the loop must change. Click 2: the same for H round the flat loop.
Move the loops with the slider, or pull them. At a crest both sides see almost the same field, so there the field in the loop does not change at this moment.
A fast clock edge produces both fields, and they leave the board together.
The time-domain solver of CST Studio Suite uses the same step by step on a grid of small loops (finite integration technique, closely related to the Yee scheme, FDTD). The live notebook after the closing slide shows it.
-->

---
part: 1
glow: right
clicks: 4
---

# The wave equation and the wave speed

<div class="grid grid-cols-[500px_1fr] gap-8 mt-1 items-start">
<Live4 name="bend" :step="$clicks >= 3 ? 1 : 0" :height="340" alt="A pulse of the electric field travels along z. Arrows on the pulse show the acceleration of the field: it points down where the curve is bent downwards, near the top, and up on the two sides, where the curve is bent upwards. With a larger permittivity the pulse travels more slowly." />
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times(\nabla\times\vec{E}) = -\mu\frac{\partial}{\partial t}(\nabla\times\vec{H}) = -\mu\varepsilon\frac{\partial^2\vec{E}}{\partial t^2}$$

</div>
<div class="dwhy">

**1. Curl of Faraday’s law,** then replace $\nabla\times\vec{H}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\nabla\times(\nabla\times\vec{E}) = -\nabla^2\vec{E}$$

</div>
<div class="dwhy">

**2. No charge:** $\nabla\cdot\vec{E} = 0$ in the vector identity

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\nabla^2\vec{E} = \mu\varepsilon\,\frac{\partial^2\vec{E}}{\partial t^2}$$

</div>
<div class="dwhy">

**3. The wave equation:** where the curve is bent downwards, the field accelerates downwards

</div>
</div>
</div>
</div>

<div v-click="4" class="dcheck mt-2">

**Speed:** $u = 1/\sqrt{\mu\varepsilon}$. In free space this is $3.00\times 10^8\ \text{m/s}$, the speed of light.

</div>

<!--
Clock 0:05 to 0:12 (7 min).
On the board (6 min): write the two curl equations first and leave them at the top. Then: (1) take the curl of Faraday's law. (2) Substitute curl H. (3) The vector identity, with the divergence of E equal to zero. (4) The wave equation. Every line is on a slide after the closing slide. Underline the term that becomes zero in line 3.
Ask the class for the substitution. Ask at line 1 why we take the curl: we want an equation with E alone. At line 3, point out where the assumption of no charge is used. The price for separating E and H is a second derivative.
Click 3 (1 min): read the equation in the figure. The left side is the curvature of the curve in space, and the right side is the acceleration in time. The arrows show the acceleration: down at the top of the pulse, up on both sides. So the front side rises, the top falls, and the pulse moves on without a change of its form.
Click 4: a larger epsilon gives a smaller acceleration for the same curvature, so the wave is slower. Show it with the slider.
Compare with the standard form, Laplacian of F = (1/u squared) times the second derivative of F in time.
In phasor form: the Laplacian of E plus beta squared E is zero, with beta = omega times the square root of mu epsilon.
Reading: Paul et al. App. B, sections B.5 and B.6.1.
-->

---
layout: section
part: 2
colour: cyan
chrome: false
---

# Plane waves

<!--
Section slide, a few seconds. The simplest solution of the wave equation.
-->

---
part: 2
glow: left
clicks: 1
---

# The uniform plane wave

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-center">
<Live4 name="fronts" :step="$clicks" :height="365" alt="Wavefronts with red arrows of E and blue arrows of H. One wavelength from the source the wavefronts are strongly curved and the arrows point in different directions. 24 wavelengths from the source the wavefronts are flat, all E arrows are parallel, and all H arrows are parallel." />
<div>

A real source radiates **spherical** waves. Near the source the wavefronts are curved.

<div v-click="1" class="mt-4">

Far away, a small patch of a large sphere is **almost flat**, and all its arrows are parallel.

The **uniform plane wave** is the model for this patch. It depends only on $z$ and $t$.

</div>
<div v-click="1" class="dcheck mt-5">

$3\ \text{m}$ from a $2.4\ \text{GHz}$ router is $24$ wavelengths away.

</div>
</div>
</div>

<!--
Clock 0:12 to 0:13 (1 min).
The window of the figure always has the same size, in wavelengths. The slider moves it away from the source.
No real source makes an infinite plane wave. The model describes what a receiver sees locally.
At 30 MHz and 3 m we are only 0.3 wavelengths away. The model is then rougher; we return to this in the discussion of the far field.
-->

---
part: 2
glow: right
clicks: 3
---

# Transverse fields and the travelling-wave solution

<div class="grid grid-cols-[520px_1fr] gap-8 mt-1 items-start">
<Live4 name="impedance" :step="$clicks >= 3 ? 4 : 0" :print="4" bare :height="350" alt="A plane wave travels along z. The arrows of E and of H are at right angles to z and to each other. After the last click the wave travels in the direction of minus z." />
<div class="math">

Nothing changes along $x$ and $y$.

<div v-click="1" class="mt-3">

The curl then has no $z$ component, so a field along $z$ cannot change with time. **In a wave $E_z$ and $H_z$ are zero.**

</div>
<div v-click="2" class="mt-3">

With $\vec{E}$ along $\hat{x}$, one equation is left:

$$\frac{d^2\tilde{E}_x}{dz^2} + \beta^2\tilde{E}_x = 0, \quad \beta = \omega\sqrt{\mu\varepsilon}$$

</div>
<div v-click="3" class="mt-3">

It has **two** solutions:

$$\tilde{E}_x = \underbrace{E_0^+ e^{-j\beta z}}_{\text{forward}} + \underbrace{E_0^- e^{+j\beta z}}_{\text{backward}}$$

</div>
</div>
</div>

<!--
Clock 0:13 to 0:16 (3 min).
Click 1: only derivatives along z are left, and z cross anything is at right angles to z. So epsilon times the derivative of E_z in time is zero. A field that oscillates cannot have a part that never changes, so that part is zero. This is the proof that the wave is transverse (TEM).
Click 2: an ordinary differential equation that they solved in second year.
Click 3: the figure shows the backward wave. In time, cos(omega t - beta z) moves forward and cos(omega t + beta z) moves backward. Follow one crest. Compare the direction of H before and after the click: it has changed its sign. The next part explains why.
Reading: Paul et al. App. B, section B.6.1.
-->

---
part: 2
glow: left
clicks: 1
---

# Wave speed and wavelength in a dielectric

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-center">
<Live4 name="medium" :step="$clicks" :height="350" alt="Two waves of the same frequency side by side, one in air and one in a dielectric. In air the wavelength is 12.5 centimetres. In the dielectric with a relative permittivity of 4.4 it is 6.0 centimetres, and the wave travels more slowly." />
<div>

$$u = \frac{c}{\sqrt{\varepsilon_r}}, \qquad \lambda = \frac{u}{f}$$

<div v-click="1">

At $2.4\ \text{GHz}$ in FR-4 ($\varepsilon_r = 4.4$) the wave needs twice the time.

</div>
<div v-click="1" class="dcheck mt-5">

A $3\ \text{cm}$ trace inside the board is already $\lambda/2$ long. At $30\ \text{MHz}$ in air, $\lambda = 10\ \text{m}$.

</div>
</div>
</div>

<!--
Clock 0:16 to 0:18 (2 min).
Follow the two dots: each sits on a crest. Both waves have the same frequency, so both dots make one wavelength in the same time. Before the click the block has the permittivity of air; the click sets it to 4.4. With the slider, find the permittivity that halves the wavelength: 4.
A point of constant phase, omega t minus beta z, moves at omega over beta.
A trace on a board has air on one side, so its effective permittivity is lower, about 3.2; Lecture 3 used that value.
Lab 2: they measure a wavelength on a cable and see the same slowing.
-->

---
part: 2
glow: right
clicks: 1
class: task
---

# Experiment: polarisation and a wire grid

<div class="grid grid-cols-[540px_1fr] gap-8 mt-1 items-start">
<Live4 name="grid" :step="$clicks" :height="345" alt="A transmitting horn sends a wave with a vertical electric field to a grid of wires at 45 degrees. The receiving horn behind the grid is turned by 90 degrees and receives only a horizontal field. After the click, the field behind the grid is perpendicular to the wires, and the receiver gets 50 percent of the field." />
<div>

The two horns are crossed, and the meter reads zero. We add a wire grid at $45°$ between them. **The meter shows**

<div class="mt-2">
<Predict :mono="false" :options="['still zero', 'a signal', 'the full signal']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div v-click="1" class="mt-3">

The grid passes only the part of $\vec{E}$ **perpendicular to its wires**: $E\cos 45°$. The receiver takes $\cos 45°$ of it: **half the field**.

</div>
</div>
</div>

<div class="try mt-2" text-base>

**Meter:** &nbsp; parallel ______ &nbsp;&nbsp; crossed ______ &nbsp;&nbsp; with the grid ______

</div>

<!--
Clock 0:18 to 0:23 (5 min).
Poll first, then run the demo. Then turn the wires vertical and horizontal: both give zero. The slider of the figure does the same, for every angle in between: the field at the receiver is sin(angle) times cos(angle).
The grid passes only the part of E perpendicular to its wires.
In an emissions test the antenna measures both polarisations for the same reason.
Kit: 10.5 GHz microwave set from Physics (warm it up for 10 minutes), horns 50 to 60 cm apart, wire grid half way. A square-law meter shows about one quarter of the parallel reading (half the field, 6 dB less power). Keep metal 50 cm away from the beam, and do not look into the horn at close range.
-->

---
layout: section
part: 3
colour: green
chrome: false
---

# Impedance and power

<!--
Section slide, a few seconds. The ratio of E to H, and the power that the wave carries.
-->

---
part: 3
glow: left
clicks: 4
---

# Intrinsic impedance

<div class="grid grid-cols-[520px_1fr] gap-8 mt-1 items-start">
<Live4 name="impedance" :step="$clicks" :height="345" alt="A plane wave with E and H in phase. In air the ratio of E to H is 377 ohms. In a dielectric with a relative permittivity of 4.4 the wave is shorter, H is larger for the same E, and the ratio is 180 ohms. In a backward wave H points in the opposite direction." />
<div class="math">

Forward wave $\tilde{E}_x = E_0^+ e^{-j\beta z}$. **How large is $\vec{H}$?**

<div v-click="1" class="mt-2">

Faraday’s law: $\ -j\beta\,\tilde{E}_x = -j\omega\mu\,\tilde{H}_y$

</div>
<div v-click="2" class="mt-2">

$$\frac{\tilde{E}_x}{\tilde{H}_y} = \frac{\omega\mu}{\beta} = \sqrt{\frac{\mu}{\varepsilon}} \equiv \eta$$

A fixed ratio, and both fields are in phase.

</div>
<div v-click="3" class="dcheck mt-3">

$\eta_0 = \sqrt{\mu_0/\varepsilon_0} = 377\ \Omega$ in air, and $377/\sqrt{4.4} = 180\ \Omega$ in FR-4.

</div>
<div v-click="4" class="mt-3">

**Backward wave:** $+j\beta$ changes the sign of $\vec{H}$: $\ \tilde{H}_y^- = -\tilde{E}_x^-/\eta$.

</div>
</div>
</div>

<!--
Clock 0:23 to 0:27 (4 min).
On the board (4 min): (1) the derivative of the forward wave, minus j beta E, and Faraday's law for the same component. (2) Divide, and simplify omega mu / beta to the square root of mu over epsilon. (3) Repeat line 1 with plus j beta: the sign of H changes.
Draw x, y and z and check both directions with the right hand: E cross H points along the direction of travel. The poll on this is after the closing slide.
Click 3: the figure keeps E and changes the medium. H grows, because the same E now drives a larger displacement current. Click 4: E keeps its direction, the wave turns round, and H changes its sign.
377 ohms is not a resistance: nothing heats up. It is the ratio of E to H in a wave, in the same way that voltage and current have a ratio in a circuit. 120 pi is a good approximation.
If we measure E in the far field, we also know H. This is why an emissions test measures only one of them.
Lecture 6 uses the minus sign of the backward wave to calculate reflection.
Reading: Paul et al. App. B, section B.6.1; Ott (2009) section 6.1.
-->

---
part: 3
glow: right
clicks: 1
---

# The Poynting vector

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-center">
<Live4 name="poynting" :step="$clicks" :height="365" alt="A plane wave with red arrows of E and blue arrows of H. After the click, gold arrows along the axis show the Poynting vector. They are longest where both fields are largest, zero where both fields are zero, and always point in the direction of travel." />
<div class="math">

$$\vec{S} = \vec{E}\times\vec{H} \quad\left[\text{W/m}^2\right]$$

$\vec{E}$ and $\vec{H}$ change their sign together. **Does the power flow forward and back?**

<div v-click="1" class="mt-4">

No. The product keeps its sign, so $\vec{S}$ always points in the **direction of travel**. It comes in two pulses for each wavelength.

</div>
<div v-click="1" class="dcheck mt-4">

For rms values: $\ S = \dfrac{E^2}{\eta}$

</div>
</div>
</div>

<!--
Clock 0:27 to 0:29 (2 min).
Let the class answer the question before the click. Use the right hand at a crest and at a trough: E cross H points the same way.
With a peak value E0 there is a factor 2: E0 squared over 2 eta. Compare with the power in a resistor. Emissions limits are given in rms.
Fields add, powers do not: two equal fields in phase give twice the field and four times the power density, 6 dB. In the emissions chamber the wave reflected by the floor can do this.
-->

---
part: 3
glow: left
clicks: 1
class: task
---

<div class="task-note">In pairs, 3 minutes</div>

# Exercise: power at the emissions limit

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-5 items-start">
<div class="try" text-lg>

The field at $3\ \text{m}$ is $100\ \mu\text{V/m}$ (rms).

**1.** Use $S = E^2/\eta_0$ to find the power density.

**2.** Find the total power through a sphere of radius $3\ \text{m}$.

**3.** Our product is $8\ \text{dB}$ higher. How much power is that?

</div>
<div v-click="1" text-lg>

**1.** $S = \dfrac{(10^{-4})^2}{377} = 2.7\times 10^{-11}\ \text{W/m}^2$

**2.** $P = 4\pi r^2 S =$ $3\ \text{nW}$

**3.** $10^{8/10} = 6.3$, so $19\ \text{nW}$

</div>
</div>

<!--
Clock 0:29 to 0:33 (4 min): 3 in pairs, 1 together.
Go back to the poll: the answer is nanowatts.
For comparison: a 3.3 V clock that drives 10 mA delivers about 30 mW, and its part at 30 MHz is a few milliwatts. About one millionth of that reaches the limit.
Decibels of field and of power are the same number: 8 dB is 2.5 times the field and 6.3 times the power.
The calculation uses 377 ohms at 30 MHz and 3 m, where the far field is only just reached. The next slide asks how good that is.
-->

---
part: 3
glow: left
clicks: 1
class: task
---

<div class="task-note">In pairs, 3 minutes</div>

# Discussion: the beginning of the far field

<div class="grid grid-cols-[1fr_1.12fr] gap-11 mt-3 items-start">
<div>
<img :src="'figures/lecture6/wave-impedance.svg'" class="fig" style="height: 200px" alt="Wave impedance against distance in wavelengths. Near an electric source it is far above 377 ohm, near a magnetic source far below. Beyond a distance of lambda over 2 pi both reach 377 ohm.">
<div class="mt-2" text-lg>

**1.** At $30\ \text{MHz}$, calculate $\lambda/2\pi$ and $3\ \text{m}/\lambda$.

<div v-click="1" class="ans">

$\lambda/2\pi = 1.6\ \text{m}$ and $3\ \text{m} = 0.3\,\lambda$

</div>
</div>
</div>
<div text-lg>

**2.** Two engineers judge the test at $3\ \text{m}$.

**Engineer A:** $3\ \text{m}$ is more than $\lambda/2\pi$. This is the far field, and $E/H = 377\ \Omega$.

**Engineer B:** $3\ \text{m}$ is only $0.3\,\lambda$. This is not the far field, and the formula cannot be used.

Which statement can you support? For a short wire, with $x = 2\pi r/\lambda$:

$$\frac{E}{E_{\text{far}}} = \sqrt{1 - \frac{1}{x^2} + \frac{1}{x^4}}$$

</div>
</div>

<div class="footnote mt-1">

C. Capps, “Near field or far field?”, *EDN*, 16 August 2001

</div>

<!--
Clock 0:33 to 0:37 (4 min): 3 in pairs, 1 to collect the claims.
Click after about one minute. Both engineers accept the two numbers.
Ask for a claim, the calculation with x = 1.9, and the error that the pair would accept. A useful question for both sides: "how wrong is the formula at this place?"
Collect one argument for each statement before the next slide.
The source collects definitions of the boundary from several fields of engineering. They differ by a factor of more than ten, because each field accepts a different error.
The figure shows the ratio E/H. The formula is exact for a short electric wire; Lecture 9 derives the field.
-->

---
part: 3
glow: right
clicks: 1
---

# Error of the far-field formula

<div class="grid grid-cols-[1fr_1.35fr] gap-11 mt-3 items-start">
<div>

| $30\ \text{MHz}$ | $E/E_{\text{far}}$ |
|---|---|
| $1\ \text{m}$ | $+6.9\ \text{dB}$ |
| **$3\ \text{m}$** | **$-1.0\ \text{dB}$** |
| $10\ \text{m}$ | $-0.1\ \text{dB}$ |

</div>
<div text-lg>

Both engineers calculate the distance correctly. The far field does not begin at one distance. The far-field formula has an **error** at every distance, and we decide which error we accept.

For our product, $1\ \text{dB}$ is small compared with the $8\ \text{dB}$ that we need.

</div>
</div>

<div v-click="1" class="mt-4" text-lg>

**In research:** a group at MIT sent $60\ \text{W}$ over $2\ \text{m}$ without wires, at $9.9\ \text{MHz}$ ($\lambda/2\pi = 4.8\ \text{m}$). At $20\ \text{cm}$ from the coil, $E = 1.4\ \text{kV/m}$ and $H = 8\ \text{A/m}$.

**Open point:** $E/H = 175\ \Omega$ and $EH = 11\ \text{kW/m}^2$, but the power density is only $2\ \text{kW/m}^2$, and $5\ \text{W}$ are radiated. Where is the rest of the energy?

</div>

<div class="footnote mt-2">

A. Kurs et al., *Science* 317, 83 (2007)

</div>

<!--
Clock 0:37 to 0:39 (2 min).
Return to both statements. Engineer A may use the formula at 3 m if 1 dB is acceptable. Engineer B is right that it is not exact, and at 1 m it would be wrong by 7 dB.
Click for the research example. The system uses two coils with a radius of 30 cm, both resonant at 9.9 MHz, with an efficiency of about 40 percent at 2 m.
Open point: in the near field E and H are largely out of phase. Most of the energy moves out and returns in every cycle, so S = E^2/eta does not apply there. The second coil can take energy from this field.
For EMC: 5 W of radiation is about a billion times the 3 nW of the exercise. The authors say themselves that the fields near the coil would have to be reduced for a product.
-->

---
part: 3
glow: left
class: task
---

<div class="task-note">Design, in pairs, 4 minutes</div>

# Design task: a coated window for phone signals

<div class="grid grid-cols-[1.12fr_1fr] gap-11 mt-3 items-start">
<div text-lg>

A thin silver coating on a window reflects heat ($\lambda \approx 10\ \mu\text{m}$) and saves energy. It also weakens a phone signal at $3.5\ \text{GHz}$ ($\lambda = 86\ \text{mm}$) by about $30\ \text{dB}$.

**Change the coating** so that the signal loses less than $3\ \text{dB}$, and at most $5\,\%$ of the coating is removed.

For square patches of period $p$ with gaps $g$, the fraction of the power that passes is

$$T = \frac{1}{1 + (B/2)^2}, \qquad B = \frac{4p}{\lambda}\ln\frac{1}{\sin(\pi g/2p)}$$

</div>
<div class="try" text-lg>

**Write down**

**1.** a sketch of the pattern with dimensions

**2.** the loss and the area removed

**3.** one disadvantage

**4.** the assumption that you would test first

<div class="mt-6">

**Ways to begin:** think of the wire grid in the experiment, change $p$ or $g$, or remove the need for the signal to pass the coating.

</div>
</div>
</div>

<!--
Clock 0:39 to 0:44 (5 min): 1 to explain, 4 in pairs.
There is no single answer. Accept any design that has a calculation or a clear reason.
Start from the experiment: a metal surface that is cut into pieces treats two waves differently, and the size of the pieces compared with the wavelength decides.
The formula describes a sheet of separate patches as a capacitor across the wave. The area removed is about 2g/p.
Walk round and look for designs that differ. Choose three for the board: one with patches, one with lines in one direction, and one that does not change the coating.
If a pair is stuck: how large is a patch compared with 86 mm, and compared with 10 micrometres?
-->

---
part: 3
glow: right
clicks: 2
---

# Comparison of designs

<div class="rows-ten mt-3">

| | Pattern in the coating | Loss at $3.5\ \text{GHz}$ | Removed | Remark |
|---|---|---|---|---|
| **1** | Patches of $3\ \text{mm}$, gaps of $30\ \mu\text{m}$ | $0.4\ \text{dB}$ | $2\,\%$ | Needs a laser |
| **2** | Patches of $10\ \text{mm}$, gaps of $30\ \mu\text{m}$ | $4\ \text{dB}$ | $0.6\,\%$ | Loss above $3\ \text{dB}$ |
| **3** | Patches of $3\ \text{mm}$, gaps of $0.3\ \text{mm}$ | $0.1\ \text{dB}$ | $19\,\%$ | Too much heat passes |
| **4** | Lines in one direction only | Depends on $\vec{E}$ | $1\,\%$ | One polarisation passes |
| **5** | A small antenna on each side of the glass | None | None | Needs a cable and power |

</div>

<div v-click="1" class="mt-3" text-lg>

**From the formula:** the patch must be small compared with $86\ \text{mm}$, and the gap must remove little area. These are **different wavelengths**, so both are possible.

</div>
<div v-click="2" class="mt-2" text-lg>

**In research:** a laser cuts such a pattern in large windows, with up to $29\ \text{dB}$ less loss.

</div>

<div class="mt-2" text-lg>

**Measurement:** design 4 is our wire grid. Wires across $\vec{E}$ ______, along $\vec{E}$ ______

</div>

<div class="footnote mt-2">

L. Burnier et al., *IET Microw. Antennas Propag.* (2017), doi:10.1049/iet-map.2016.0685

</div>

<!--
Clock 0:44 to 0:48 (4 min).
Last minute, on the bench: turn the receiving horn back, so that both horns are parallel, and put the wire grid between them. With the wires at right angles to E expect almost the full reading, with the wires along E almost zero. One surface passes one polarisation and reflects the other.
Optional, if the workshop has time to make it: a sheet with copper squares of 5 mm and gaps of 1 mm. At 10.5 GHz the formula gives 76 percent of the power, and a solid sheet gives nothing.
Start with the designs on the board, and use the table to compare them. These are examples, not the answers.
Design 4 is the wire grid of the experiment. The strips pass the component of E across the lines and reflect the component along them. A phone can be held at any angle.
The heat calculation is simple: where the coating is removed, the glass loses heat like ordinary glass, so the area counts.
Assumption to test first: the formula is for normal incidence and for a coating without glass. The glass and a second pane change the result, and the wave often arrives at an angle.
This is an example of electromagnetic compatibility between energy saving and communication: nobody planned the coating as a shield.
Ask for one sentence of reflection: which part of your design came from the formula, and which part did not?
-->

---
part: 3
glow: left
---

# Summary

<div class="answer">

**Is a large power needed to exceed the emissions limit?** No. A radiated power of $3\ \text{nW}$ is sufficient to reach it.

</div>

<div class="recap">

| Part | Main result |
|---|---|
| The wave equation | The two curl equations give the wave equation. The speed is $u = 1/\sqrt{\mu\varepsilon}$, or $3\times 10^8\ \text{m/s}$ in free space. |
| Plane waves | $\vec{E}$, $\vec{H}$ and the direction of travel are at right angles. The wavelength $\lambda = u/f$ is shorter in a dielectric. |
| Impedance and power | $E/H = \eta = \sqrt{\mu/\varepsilon}$, or $377\ \Omega$ in air, and $S = E^2/\eta$ (rms). Our product radiates $19\ \text{nW}$. The far-field formula has an error of $1\ \text{dB}$ at $3\ \text{m}$. |

</div>

<!--
Clock 0:48 to 0:49 (1 min).
Return to the question in the title of the lecture and ask for the answer. Go through the three rows, then ask which learning outcome needs more practice.
Ask one student to go from field to power in one sentence: density from E squared over eta, times the area of the sphere.
The product has a metal enclosure. Lecture 5 calculates how a field behaves inside metal.
-->

---
layout: end
chrome: false
---

<h1 class="cv-title">Next lecture</h1>

<div class="cv-sub">Lecture 5: Does an aluminium wall stop every field?</div>

<div class="cv-by">Lossy media and skin depth</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
-->

---
glow: right
clicks: 5
---

# Derivation of the wave equation

<div class="start">

**Given:** $\nabla\times\vec{E} = -\mu\,\partial\vec{H}/\partial t$ and $\nabla\times\vec{H} = \varepsilon\,\partial\vec{E}/\partial t$, no charge. **Find:** one equation for $\vec{E}$.

</div>
<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times\nabla\times\vec{E} = -\mu\frac{\partial}{\partial t}(\nabla\times\vec{H})$$

</div>
<div class="dwhy">

**1. Take the curl of Faraday's law**, to remove $\vec{H}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\nabla\times\nabla\times\vec{E} = -\mu\varepsilon\frac{\partial^2\vec{E}}{\partial t^2}$$

</div>
<div class="dwhy">

**2. Substitute** $\nabla\times\vec{H} = \varepsilon\,\partial\vec{E}/\partial t$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\nabla(\underbrace{\nabla\cdot\vec{E}}_{=\,0}) - \nabla^2\vec{E} = -\mu\varepsilon\frac{\partial^2\vec{E}}{\partial t^2}$$

</div>
<div class="dwhy">

**3. Vector identity:** there is no charge, so $\nabla\cdot\vec{E} = 0$

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\nabla^2\vec{E} = \mu\varepsilon\,\frac{\partial^2\vec{E}}{\partial t^2}$$

</div>
<div class="dwhy">

**4. The wave equation:** the same equation holds for $\vec{H}$

</div>
</div>
</div>

<div v-click="5" class="dcheck mt-2">

**Compare** with the standard wave equation, $\nabla^2 F = \dfrac{1}{u^2}\dfrac{\partial^2 F}{\partial t^2}$: the speed is $u = 1/\sqrt{\mu\varepsilon}$, in free space $3.00\times 10^8\ \text{m/s}$.

</div>

<!--
Backup: every line of the board, for a question or for revision.
Line 1: we want an equation with E alone, so we take the curl of Faraday's law. Line 2: Ampère's law without a current. Line 3: the identity curl curl E = grad div E minus the Laplacian of E. This is where the assumption of no charge is used. Line 4: the same steps, started from Ampère's law, give the equation for H.
-->

---
glow: left
clicks: 1
---

# Exercise: wave speed in free space

<div class="grid grid-cols-[1fr_1.15fr] gap-12 mt-7 items-start">
<div class="try">

$\mu_0 = 4\pi\times 10^{-7}\ \text{H/m}$

$\varepsilon_0 = 8.85\times 10^{-12}\ \text{F/m}$

**Calculate** $u = 1/\sqrt{\mu_0\varepsilon_0}$.

</div>
<div v-click="1">

$u = 3.00\times 10^8\ \text{m/s}$

This is the speed of light. Maxwell concluded from this result that light is an electromagnetic wave.

</div>
</div>

<!--
Not part of the 50 minutes. For students to do after the lecture.
Most students will recognise the number.
The exact value is 299 792.458 km/s. One constant comes from forces between currents, the other from forces between charges.
-->

---
glow: right
clicks: 3
---

# Worked example: field of a Wi-Fi router at 3 m

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$S = \frac{P}{4\pi r^2} = \frac{0.10\ \text{W}}{4\pi(3\ \text{m})^2} = 0.88\ \text{mW/m}^2$$

</div>
<div class="dwhy">

**1. Spread the power** over a sphere

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$E = \sqrt{\eta_0 S} = \sqrt{377 \times 8.84\times 10^{-4}} = 0.58\ \text{V/m}$$

</div>
<div class="dwhy">

**2. Solve $S = E^2/\eta_0$** for the rms field

</div>
</div>
</div>

<div v-click="3" class="mt-7">

| For comparison | Field |
|---|---|
| Immunity level for products in the home | $3\ \text{V/m}$ |
| Emissions limit from $1$ to $3\ \text{GHz}$ for unintentional radiation | $316\ \mu\text{V/m}$ |

</div>

<!--
Not part of the 50 minutes. For students to read: the same calculation in the other direction.
Equal radiation in all directions; at 3 m, 24 wavelengths away, the wave is locally plane.
The magnetic field is 0.58/377 = 1.5 mA/m rms.
The router may do this because it transmits in a licence-exempt band, within the power that is allowed there (100 mW in the UK and the EU). The limit applies to energy that a product radiates without intention, which would disturb the services in other bands. The router is 1800 times above that limit.
Limit: CISPR 32 Class B, 1 to 3 GHz, 50 dB microvolts per metre at 3 m with the average detector. The 40 dB microvolts per metre of our product hold from 30 to 230 MHz.
3 V/m is the level for homes in the generic immunity standard IEC 61000-6-1. IEC 61000-4-3 describes the test. E falls as 1/r: at 30 cm the router gives 5.8 V/m.
-->

---
part: 3
glow: right
clicks: 1
class: task
---

# Directions of E, H and propagation

<div class="mt-4">

A wave travels along $-\hat{z}$. At this moment $\vec{E}$ points along $+\hat{x}$.

</div>

<div class="grid grid-cols-[1fr_1.2fr] gap-12 mt-7 items-start">
<div>
<div class="label">The magnetic field points along</div>
<div class="mt-3">
<Predict :mono="false" :options="['+y', '−y', '+z', '−z']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div v-click="1">

$\vec{E}\times\vec{H}$ gives the direction of travel:

$$\hat{x}\times(-\hat{y}) = -\hat{z}$$

A wave in the other direction has the other $\vec{H}$.

</div>
</div>

<!--
Not part of the 50 minutes. For students to read at home, or for a lecture that ends early.
Give everyone time to use the right hand.
C and D cannot be right: Part 2 of the lecture shows that there is no field along the direction of travel.
-->

---
part: 3
glow: right
clicks: 3
class: exam
---

<div class="task-note">Exam practice, Section A, 8 marks</div>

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

**(a) Medium properties:** $\sqrt{\varepsilon_r} = 3$ so $u_p$, $\lambda$ and $\eta$ are three times smaller than in air *(3 marks)*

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

**(&#99;) Time-average power:** $\vec{S}_{\text{av}} = -\hat{z}\,\dfrac{|E_0|^2}{2\eta} = -\hat{z}\,\dfrac{144}{2(125.7)} = -\hat{z}\,\mathbf{0.573\ \text{W/m}^2}$ *(2 marks)*. Here $12\ \text{V/m}$ is a peak value.

</div>
</div>

<div class="reading mt-3">

**Before Lecture 5:** this question. **Reading:** Paul et al. (3rd ed.) App. B §B.5, §B.6.1, §B.6.3, Ch. 2 §2.2.1, §2.2.4; Ott (2009) §6.1–6.2; Sevgi (2017) §5.5.

</div>

<!--
Not part of the 50 minutes. Check the sign in (omega t plus or minus beta z) before you write any direction.
-->

---
part: 3
glow: bottom
glowOpacity: 0
---

# Pulse at a dielectric boundary

<Notebook name="l4_fdtd_wave" title="1D FDTD leapfrog wave entering a dielectric" />

<!--
Not part of the 50 minutes.
For questions, for a lecture that ends early, or for students at home.
Step the clock with the Step control until the pulse reaches the slab. Ask first: will the reflected pulse be upright or inverted, and how large? Then read the reflection coefficient, -1/3, and the transmission coefficient, 2/3, from the dotted lines. Lecture 6 derives both. eta0 H is twice E inside the slab, because the wave impedance there is 188 ohm.
Then set the Courant number to 1.02 and run to n = 600. The calculation becomes unstable, because the wave would have to cross more than one cell in one time step.
Click into the notebook to use it. PageDown and PageUp still change slides, and Escape returns to the slides. Python starts one slide earlier. The first start needs the internet and takes 10 to 20 seconds. Without internet: marimo run notebooks/l4_fdtd_wave.py on the lecture PC.
-->

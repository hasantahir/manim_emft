---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 4: Plane waves in lossless media'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 4: the wave equation, plane waves,
  intrinsic impedance and power density, used to find the power behind the emissions limit.
  Hasan T Abbas, University of Glasgow.
block: 3
text: large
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

<div class="cv-sub">Lecture 4: How much power is behind the emissions limit?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The whole lecture answers one question: how much power does a product radiate when its field is exactly at the limit?

- 0:00 to 0:03  The question: the power behind 100 microvolts per metre.
- 0:03 to 0:12  From two curl equations to one wave equation, and the speed of light.
- 0:12 to 0:26  Plane waves: why they are a good model, TEM, wavelength on a board, experiment with polarisation.
- 0:26 to 0:46  Impedance, Poynting vector, a Wi-Fi router, 3 nW at the limit, the near field.
- 0:46 to 0:50  Results and the question for Lecture 5.

If time runs short, show the near-field slide without discussion; Lecture 6 uses the result again. All derivations are in the handout.
-->

---
glow: right
clicks: 1
class: task
---

<div class="eyebrow">The question · A product exactly at the limit</div>

# How much power does it radiate?

<div class="grid grid-cols-[1.25fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture4/limit-sphere.svg'" class="fig" style="height: 340px" alt="A small product at the centre of a sphere of radius 3 m radiates power P equally in every direction. On the sphere the electric field is 100 microvolts per metre, which is the emissions limit of 40 dB microvolts per metre.">
</div>
<div>

At $3\ \text{m}$ and $30\ \text{MHz}$ the limit is $100\ \mu\text{V/m}$.

**The total radiated power is**

<div class="mt-4">
<Predict :mono="false" :options="['3 milliwatts', '3 microwatts', '3 nanowatts']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:00 to 0:03 (3 min).
Vote by hand and write the numbers on the board. Do not click; the class will calculate the answer.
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

# Each field drives the other forward

::right::

<div class="label">What to watch</div>

Where <span class="hfield">$\vec{H}$</span> changes along $z$, <span class="efield">$\vec{E}$</span> changes in time. Where <span class="efield">$\vec{E}$</span> changes along $z$, <span class="hfield">$\vec{H}$</span> changes in time.

<div class="label" mt-4>Why it matters</div>

A fast clock edge produces both fields, and they leave the board **together**.

<!--
Clock 0:03 to 0:05 (2 min).
Play once without talking. These are the two curl equations at the end of Lecture 3, with sigma set to zero, solved in small steps.
The step-by-step update is the Yee scheme (finite-difference time domain, FDTD) used in commercial field solvers such as CST Studio Suite.
-->

---
part: 1
glow: right
clicks: 5
---

<div class="eyebrow">The wave equation · Derivation without sources or losses</div>

# Two curl equations give one wave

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

**Compare** with the standard wave equation, $\nabla^2 F = \dfrac{1}{u^2}\dfrac{\partial^2 F}{\partial t^2}$: the speed is $u = 1/\sqrt{\mu\varepsilon}$.

</div>

<!--
Clock 0:05 to 0:10 (5 min).
Go slowly. Ask at line 1 why we take the curl: we want an equation with E alone.
At line 3, point out where the assumption of no charge is used.
The price for separating E and H is a second derivative.
In phasor form: the Laplacian of E plus beta squared E is zero, with beta = omega times the square root of mu epsilon.
Reading: Paul et al. App. B, sections B.5 and B.6.1.
-->

---
part: 1
glow: left
clicks: 1
class: task
transition: view-transition
---

<div class="eyebrow">The wave equation · On your own, 1 minute</div>

# How fast is this wave in free space?

<div class="grid grid-cols-[1fr_1.15fr] gap-12 mt-7 items-start">
<div class="try">

$\mu_0 = 4\pi\times 10^{-7}\ \text{H/m}$

$\varepsilon_0 = 8.85\times 10^{-12}\ \text{F/m}$

**Calculate** $u = 1/\sqrt{\mu_0\varepsilon_0}$.

</div>
<div v-click="1" class="answers">

$u = 3.00\times 10^8\ \text{m/s}$

That is <span class="carry font-bold">300 000 km/s</span>

</div>
</div>

<!--
Clock 0:10 to 0:11 (1 min).
Most students know the number. Wait until somebody says what it is.
-->

---
layout: hero
chrome: false
---

<h1 class="hero-title"><span class="hero-num carry" style="font-size: 9.4rem">300 000<small>km/s</small></span> from two constants on a laboratory bench</h1>

<div class="hero-sub">

$1/\sqrt{\mu_0\varepsilon_0}$ is the speed of light.

</div>

<!--
Clock 0:11 to 0:12 (1 min).
The exact value is 299 792 km/s. One constant comes from forces between currents, the other from forces between charges. Nobody measured light to find it.
Maxwell concluded that light is an electromagnetic wave.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Plane waves · The model</div>

# Far away, a wave looks flat

<div class="grid grid-cols-[1.1fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures3d/lecture4/plane-spherical-3d.webp'" class="fig" style="height: 340px" alt="A 3D view of spherical wavefronts spreading from a point source, drawn as grey caps one wavelength apart. Near the source they are strongly curved; far away they are almost flat. On the outer wavefronts a red E arrow, a blue H arrow and a dark arrow for the direction of travel are at right angles.">
</div>
<div>

A real source radiates **spherical** waves. A small patch of a large sphere is almost flat.

The **uniform plane wave** is the model for this patch. It depends only on $z$ and $t$.

<div class="dcheck mt-5">

$3\ \text{m}$ from a $2.4\ \text{GHz}$ router is $24$ wavelengths away.

</div>
</div>
</div>

<!--
Clock 0:12 to 0:14 (2 min).
No real source makes an infinite plane wave. The model describes what a receiver sees locally.
At 30 MHz and 3 m we are only 0.3 wavelengths away. The model is then rougher; we return to this in the near-field slide.
-->

---
part: 2
glow: right
clicks: 4
---

<div class="eyebrow">Plane waves · Derivation</div>

# No field along the direction of travel

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times\vec{H} \;\longrightarrow\; \hat{z}\times\frac{\partial\vec{H}}{\partial z}$$

</div>
<div class="dwhy">

**1. Only $z$ counts:** nothing changes along $x$ and $y$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$0 = \varepsilon\,\frac{\partial E_z}{\partial t} \;\implies\; E_z = 0, \quad H_z = 0$$

</div>
<div class="dwhy">

**2. The $z$ component:** $\hat{z}\times$ anything is at right angles to $\hat{z}$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\frac{d^2\tilde{E}_x}{dz^2} + \beta^2\tilde{E}_x = 0, \qquad \beta = \omega\sqrt{\mu\varepsilon}$$

</div>
<div class="dwhy">

**3. Choose $\vec{E}$ along $\hat{x}$:** one simple equation is left

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\tilde{E}_x = \underbrace{E_0^+ e^{-j\beta z}}_{\text{forward}} + \underbrace{E_0^- e^{+j\beta z}}_{\text{backward}}$$

</div>
<div class="dwhy">

**4. Two waves:** in time, $\cos(\omega t - \beta z)$ moves forward

</div>
</div>
</div>

<!--
Clock 0:14 to 0:18 (4 min).
Line 2 is the proof that the wave is transverse (TEM). A field that oscillates cannot have a part that never changes, so that part is zero.
Line 3 is an ordinary differential equation that they solved in second year.
Reading: Paul et al. App. B, section B.6.1.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Plane waves · Speed and wavelength</div>

# On a board the wave is half as long

<div class="grid grid-cols-[1.35fr_1fr] gap-10 mt-3 items-center">
<WaveRun />
<div>

$$u = \frac{c}{\sqrt{\varepsilon_r}}, \qquad \lambda = \frac{u}{f}$$

At $2.4\ \text{GHz}$ in FR-4 ($\varepsilon_r = 4.4$) the wave needs twice the time.

<div class="dcheck mt-5">

A $3\ \text{cm}$ trace is already $\lambda/2$ long. At $30\ \text{MHz}$ in air, $\lambda = 10\ \text{m}$.

</div>
</div>
</div>

<!--
Clock 0:18 to 0:21 (3 min).
Follow the two dots: each sits on a crest. Both waves have the same frequency, so both dots make one wavelength in the same time.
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

<div class="eyebrow">Plane waves · Experiment with polarisation</div>

# Can a wire grid bring the signal back?

<div class="mt-2">

The two horns are crossed, and the meter reads zero. We add a wire grid at <span class="mark">45°</span>.

</div>

<div class="grid grid-cols-[1fr_1.45fr] gap-6 mt-3 items-center">
<div>
<div class="label">The meter shows</div>
<div class="mt-2">
<Predict :mono="false" :options="['still zero', 'a signal', 'the full signal']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div class="relative" style="height: 212px">
<img :src="'figures/lecture4/wire-grid-question.svg'" v-show="!($nav.isPrintMode || $clicks >= 1)" class="fig" style="height: 212px" alt="A transmitting horn sends a wave with vertical electric field to a grid of wires at 45 degrees. The receiving horn behind the grid is turned by 90 degrees and receives only a horizontal electric field.">
<img :src="'figures/lecture4/wire-grid-answer.svg'" v-show="$nav.isPrintMode || $clicks >= 1" class="fig" style="height: 212px" alt="The same horns and grid. Behind the grid the electric field is perpendicular to the wires, at 45 degrees, with the amplitude E cos 45 degrees. It has a component in the direction that the receiver accepts.">
</div>
</div>

<div class="grid grid-cols-[1.12fr_1fr] gap-9 mt-3 items-start">
<div class="try" text-base>

**Meter:** parallel ____ crossed ____ grid ____

</div>
<div v-click="1" text-base>

The grid passes $E\cos 45°$, and the receiver takes $\cos 45°$ of it: **half the field**.

</div>
</div>

<!--
Clock 0:21 to 0:26 (5 min).
Vote first, then run the demo. Then turn the wires vertical and horizontal: both give zero.
The grid passes only the part of E perpendicular to its wires.
In an emissions test the antenna measures both polarisations for the same reason.
Kit: 10.5 GHz microwave set from Physics (warm it up for 10 minutes), horns 50 to 60 cm apart, wire grid half way. A square-law meter shows about one quarter of the parallel reading (half the field, 6 dB less power). Keep metal 50 cm away from the beam, and do not look into the horn at close range.
-->

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">Impedance and power · Intrinsic impedance</div>

# In a wave, E divided by H is 377 Ω

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\frac{d\tilde{E}_x}{dz} = -j\beta\,\tilde{E}_x = -j\omega\mu\,\tilde{H}_y$$

</div>
<div class="dwhy">

**1. Faraday's law** for the forward wave $e^{-j\beta z}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{\tilde{E}_x}{\tilde{H}_y} = \frac{\omega\mu}{\beta} = \sqrt{\frac{\mu}{\varepsilon}} \equiv \eta$$

</div>
<div class="dwhy">

**2. A fixed ratio**, and both fields are in phase

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\tilde{H}_y^- = -\frac{\tilde{E}_x^-}{\eta}$$

</div>
<div class="dwhy">

**3. Backward wave:** $+j\beta$ changes the sign of $\vec{H}$

</div>
</div>
</div>

<div v-click="4" class="dcheck mt-4">

**Two values:** $\eta_0 = \sqrt{\mu_0/\varepsilon_0} = 377\ \Omega$ in air, and $377/\sqrt{4.4} = 180\ \Omega$ in FR-4.

</div>

<!--
Clock 0:26 to 0:30 (4 min).
377 ohms is not a resistance: nothing heats up. It is the ratio of E to H in a wave, in the same way that voltage and current have a ratio in a circuit. 120 pi is a good approximation.
If we measure E in the far field, we also know H. This is why an emissions test measures only one of them.
Lecture 6 uses the minus sign of the backward wave to calculate reflection.
Reading: Paul et al. App. B, section B.6.1; Ott (2009) section 6.1.
-->

---
part: 3
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Impedance and power · Direction of travel</div>

# Which way does H point?

<div class="say small mt-4">

A wave travels along $-\hat{z}$. At this moment $\vec{E}$ points along $+\hat{x}$.

</div>

<div class="grid grid-cols-[1fr_1.2fr] gap-12 mt-7 items-start">
<div>
<div class="label">The magnetic field points along</div>
<div class="mt-3">
<Predict :mono="false" :options="['+y', '−y', '+z', '−z']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div v-click="1" class="dcheck">

$\vec{E}\times\vec{H}$ gives the direction of travel:

$$\hat{x}\times(-\hat{y}) = -\hat{z}$$

A wave in the other direction has the other $\vec{H}$.

</div>
</div>

<!--
Clock 0:30 to 0:32 (2 min).
Give everyone time to use the right hand.
C and D cannot be right: the previous part showed that there is no field along the direction of travel.
-->

---
layout: video
part: 3
video: /videos/part3/P3-24-PoyntingVector-Blender.mp4
vtitle: The Poynting vector
---

<div class="eyebrow">Impedance and power · The Poynting vector</div>

# Power always flows forward

::right::

$$\vec{S} = \vec{E}\times\vec{H} \quad\left[\text{W/m}^2\right]$$

<div class="label" mt-4>What to watch</div>

$\vec{E}$ and $\vec{H}$ change sign together, so $\vec{S}$ does **not** change its direction.

<div class="label" mt-4>For rms values</div>

$$S = \frac{E^2}{\eta}$$

<!--
Clock 0:32 to 0:34 (2 min).
Play once without talking.
With a peak value E0 there is a factor 2: E0 squared over 2 eta. Compare with the power in a resistor. Emissions limits are given in rms.
Fields add, powers do not: two equal fields in phase give twice the field and four times the power density, 6 dB. In the emissions chamber the wave reflected by the floor can do this.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="eyebrow">Impedance and power · Worked example, 100 mW at 2.4 GHz</div>

# A router gives 0.58 V/m at 3 m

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

<div v-click="3" class="bento mt-6">
<div class="tile half"><div class="k">Products in the home must tolerate</div><div class="n">3<small>V/m</small></div></div>
<div class="tile half night"><div class="k">Our product may radiate</div><div class="n">0.0001<small>V/m</small></div></div>
</div>

<!--
Clock 0:34 to 0:38 (4 min).
Equal radiation in all directions; at 3 m, 24 wavelengths away, the wave is locally plane.
The magnetic field is 0.58/377 = 1.5 mA/m rms.
The router may do this because it transmits in a band that is reserved for it. The 100 microvolts per metre apply to energy that a product radiates without intention, which would disturb the services in other bands. The router is 5800 times above that limit.
3 V/m is the immunity level of IEC 61000-4-3 for residential products. E falls as 1/r: at 30 cm the router gives 5.8 V/m.
-->

---
part: 3
glow: left
clicks: 1
class: task
transition: view-transition
---

<div class="eyebrow">Impedance and power · In pairs, 3 minutes</div>

# Now calculate the power at the limit

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-5 items-start">
<div class="try" text-lg>

The field at $3\ \text{m}$ is $100\ \mu\text{V/m}$ (rms).

**1.** Use $S = E^2/\eta_0$ to find the power density.

**2.** Find the total power through a sphere of radius $3\ \text{m}$.

**3.** Our product is $8\ \text{dB}$ higher. How much power is that?

</div>
<div v-click="1" class="answers" text-lg>

**1.** $S = \dfrac{(10^{-4})^2}{377} = 2.7\times 10^{-11}\ \text{W/m}^2$

**2.** $P = 4\pi r^2 S =$ <span class="carry font-bold">3 nW</span>

**3.** $10^{8/10} = 6.3$, so $19\ \text{nW}$

</div>
</div>

<!--
Clock 0:38 to 0:42 (4 min): 3 in pairs, 1 together.
Decibels of field and of power are the same number: 8 dB is 2.5 times the field and 6.3 times the power.
The calculation uses 377 ohms at 30 MHz and 3 m, where the far field is only just reached. A later slide says how good that is.
-->

---
layout: hero
chrome: false
clicks: 1
---

<h1 class="hero-title"><span class="hero-num carry">3<small>nW</small></span> is enough to reach the limit</h1>

<div v-click="1" class="hero-sub">A Wi-Fi router may radiate 33 million times more.</div>

<!--
Clock 0:42 to 0:43 (1 min).
Go back to the vote: nanowatts.
This is why emissions problems are difficult. No current that we would notice on an ordinary circuit diagram is involved.
A 3.3 V clock that drives 10 mA delivers about 30 mW, and its part at 30 MHz is a few milliwatts. One millionth of that is enough.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Impedance and power · Near field and far field</div>

# Close to the board, 377 Ω is not true

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture6/wave-impedance.svg'" class="fig" style="height: 320px" alt="Wave impedance against distance in wavelengths. Near an electric source it is far above 377 ohm, near a magnetic source far below. Beyond a distance of lambda over 2 pi both reach 377 ohm.">
</div>
<div>

$E/H = 377\ \Omega$ holds only for $r > \lambda/2\pi$. At $30\ \text{MHz}$ this is $1.6\ \text{m}$.

- **Test antenna,** $3\ \text{m}$: just in the far field
- **Enclosure wall,** $2\ \text{cm}$: near field

</div>
</div>

<!--
Clock 0:43 to 0:46 (3 min).
The boundary is not sharp. The two lines are approximations that meet at lambda over 2 pi.
A current loop on the board produces mainly H close by. A node with a high voltage produces mainly E.
At 50 Hz the boundary is at about 950 km, so everything near a mains transformer is near field.
This matters in Lecture 6: metal reflects an electric near field very well, and a magnetic near field poorly.
Reading: Ott (2009) sections 6.1 and 6.2; Sevgi (2017) section 5.5.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Summary · Results of the lecture</div>

# A few nanowatts fail the test

<div class="bento mt-2">
<div class="tile half"><div class="k">At the limit, 100 µV/m at 3 m</div><div class="n">3<small>nW</small></div><div class="d">radiated in total</div></div>
<div class="tile half night"><div class="k">Our product, 251 µV/m</div><div class="n">19<small>nW</small></div><div class="d">and the test is failed</div></div>
<div class="tile">
<div class="k">Speed</div>

$$u = \frac{1}{\sqrt{\mu\varepsilon}}$$

</div>
<div class="tile"><div class="n">377<small>Ω</small></div><div class="d">is E divided by H in air</div></div>
<div class="tile">
<div class="k">Power density, rms</div>

$$S = \frac{E^2}{\eta}$$

</div>
</div>

<div class="mt-4 text-center" text-lg>

**You can now** convert a field at a distance into a radiated power, and back.

</div>

<!--
Clock 0:46 to 0:48 (2 min).
Ask one student to go from field to power in one sentence: density from E squared over eta, times the area of the sphere.
The product has a metal enclosure. That is the next question.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 4 · The next question</div>

<h1 class="cv-title">What happens to this wave <span>in aluminium</span>?</h1>

<div class="cv-sub">Lecture 5: lossy media and skin depth</div>

<!--
Clock 0:48 to 0:50 (2 min).
Leave this slide on the screen while students leave, and take questions here.
Ask for a guess: how much of a 30 MHz field is left behind 1 mm of aluminium?
-->

---
part: 3
glow: right
clicks: 3
class: exam
---

<div class="eyebrow">After the lecture · Self-check · Exam practice, Section A, 8 marks</div>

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

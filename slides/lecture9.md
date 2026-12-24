---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 9: Antennas I, radiation'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 9: from a current to its field, near and
  far fields, radiated power, used to find how much field a circuit board radiates.
  Hasan T Abbas, University of Glasgow.
block: 6
text: large
lectureTag: 'ENG3023 · Lecture 9'
parts: ['From current to field', 'Pattern and power', 'The board under test']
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
exportFilename: ENG3023-Lecture-9-Antennas-I
layout: cover
figure: figures/lecture9/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Antennas I: <span>radiation</span></h1>

<div class="cv-sub">Lecture 9: How much field does a circuit board radiate?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The whole lecture answers one question: do the currents on our board explain the field at the test antenna?

- 0:00 to 0:01  The case so far.
- 0:01 to 0:08  The question and an estimate: one trace alone gives 94 times the limit. How does any board pass?
- 0:08 to 0:24  Where the formula comes from: delay, vector potential, the three field terms, near and far field.
- 0:24 to 0:38  Experiment with two dipoles, pattern, power through a closed surface, radiated power.
- 0:38 to 0:46  The return current removes 60 dB, so the board passes. Is the measured level of 48 correct? It is.
- 0:46 to 0:50  Results, the routes that are left and the question for Lecture 10.

All currents and fields are rms values, as in the emissions limits. The one exception is marked on its slide.
If time runs short, show only the first and the last line of the vector potential; all steps are in the handout.
-->

---
glow: left
---

<div class="eyebrow">The case so far · Routes out of the enclosure</div>

# Today we test the board at 30 MHz

<Routes class="mt-5" :states="['out', 'unlikely', 'now', 'open']" :notes="['Shielding of about 650 dB', 'Shielding of about 34 dB', 'Signal and return, 1.6 mm apart', '']" />

<!--
Clock 0:00 to 0:01 (1 min).
Lecture 8 was about the antenna that should radiate. Today we return to the 30 MHz fault, where nothing should.
Ask for the verdicts before you read them out. Lecture 7 found where the return current flows: directly below the trace.
Do not point to the last row. It stays open until Lecture 10.
Then one point that students found unclear last time, if there is one.
-->

---
glow: right
clicks: 1
class: task
---

<div class="eyebrow">The question · A trace on the board</div>

# How strong is its field at 3 m?

<div class="grid grid-cols-[1.25fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture9/trace-field.svg'" class="fig" style="height: 330px" alt="A circuit board with one trace, 15 cm long, that carries 10 mA at 30 MHz. The test antenna is 3 m away. The limit there is 100 microvolts per metre. The field E is not known.">
</div>
<div text-lg>

One trace carries $10\ \text{mA}$ (rms) at $30\ \text{MHz}$. We look at this current **alone**, without its return.

**Its field at $3\ \text{m}$ is**

<div class="mt-4">
<Predict :mono="false" :options="['far below the limit', 'close to the limit', '100 times above it']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:01 to 0:03 (2 min).
Vote by hand and write the numbers on the board. Do not click; the next slide gives the answer.
Everyone has seen a board with a current of 10 mA. Most people choose the first two.
All currents and fields today are rms values, as in the emissions limits.
-->

---
glow: left
clicks: 1
class: task
transition: view-transition
---

<div class="eyebrow">The question · A quick estimate · In pairs, 3 minutes</div>

# Does this trace pass the test?

<div class="grid grid-cols-[1fr_1.1fr] gap-10 mt-5 items-start">
<div class="try" text-lg>

At right angles to a short wire in the far field:

$$E = \frac{60\pi\,I\,\Delta\ell}{\lambda\,r}$$

**1.** Find $E$ at $3\ \text{m}$ for $15\ \text{cm}$, $10\ \text{mA}$ and $30\ \text{MHz}$.

**2.** Compare it with the limit, $100\ \mu\text{V/m}$.

**3.** Which current is exactly at the limit?

</div>
<div v-click="1" class="answers" text-lg>

**1.** $E = \dfrac{188.5 \times 0.010 \times 0.15}{10 \times 3} = 9.4\ \text{mV/m}$

**2.** <span class="carry font-bold">94×</span> the limit: $79.5\ \text{dB}\mu\text{V/m}$, not $40$

**3.** Only $106\ \mu\text{A}$

</div>
</div>

<!--
Clock 0:03 to 0:07 (4 min): 3 in pairs, 1 together.
Take the formula on trust for ten minutes. The next slides show where it comes from.
60 pi is 188.5. The wavelength at 30 MHz is 10 m.
Go back to the vote: about 100 times above the limit.
At 100 MHz the same current gives 90 dB microvolts per metre, because E rises with frequency.
-->

---
layout: hero
chrome: false
clicks: 1
---

<h1 class="hero-title"><span class="hero-num carry">94<small>×</small></span> the emissions limit, from a single trace</h1>

<div v-click="1" class="hero-sub">Every board has such traces. How does any board pass?</div>

<!--
Clock 0:07 to 0:08 (1 min).
The number from the exercise grows to fill the slide. Then click for the question of the lecture.
Collect two or three answers and leave them open. The hint is Lecture 7: where does the return current flow?
-->

---
part: 1
glow: left
---

<div class="eyebrow">From current to field · The mechanism</div>

# A changing current sends out waves

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-4 items-center">
<Rings />
<div>

| Source | Field falls as |
|---|---|
| Charge at rest | $1/r^2$ |
| Steady current | $1/r^2$ |
| **Changing current** | $\mathbf{1/r}$ |

<div class="mt-5">

At a large distance only the $1/r$ field remains. This is the **radiated** field.

</div>
</div>
</div>

<!--
Clock 0:08 to 0:10 (2 min).
The steady current means a short piece of it; a long wire falls as 1/r in H, but it carries no energy away.
A changing current means accelerated charges. The change travels outward at the speed of light.
A field that falls as 1/r is the difference between coupling and radiation.
The delay at 3 m is 10 ns. At 30 MHz that is about a third of a period.
-->

---
part: 1
glow: right
clicks: 5
---

<div class="eyebrow">From current to field · The vector potential</div>

# The potential at 3 m arrives 10 ns late

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\cdot\vec{B} = 0 \;\implies\; \vec{B} = \nabla\times\vec{A}$$

</div>
<div class="dwhy">

**1. Define $\vec{A}$:** the magnetic Gauss law is then always satisfied

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\nabla\times(\vec{E} + j\omega\vec{A}) = 0 \;\implies\; \vec{E} = -\nabla\phi - j\omega\vec{A}$$

</div>
<div class="dwhy">

**2. Faraday:** a field without curl is a gradient

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\nabla^2\vec{A} + k^2\vec{A} = -\mu\vec{J}, \qquad k = \frac{\omega}{c} = \frac{2\pi}{\lambda}$$

</div>
<div class="dwhy">

**3. Maxwell–Ampère:** a wave equation. In air $k$ is the $\beta$ of Lecture 4

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\vec{A} = \hat{z}\,\frac{\mu_0 I\Delta\ell}{4\pi r}\,e^{-jkr}$$

</div>
<div class="dwhy">

**4. Short wire at the origin:** an outward wave

</div>
</div>
</div>

<div v-click="5" class="dcheck mt-2">

**$e^{-jkr}$ is a delay:** the field at $r$ shows the current at the earlier time $t - r/c$.

</div>

<!--
Clock 0:10 to 0:15 (5 min).
Why a potential: it is difficult to find E and H directly from a current. A needs one simple wave equation for each component, and then only derivatives. It is a calculation tool, in the same way as V in Lecture 7.
Lines 1 and 2 use the two equations without sources.
Line 3 also uses the Lorenz gauge: we may choose the divergence of A so that phi disappears from the equation. The choice does not change E or H, the fields that we can measure.
Line 4 solves the equation for a point source: a function G/r that travels outward.
A short current element with a constant current is called a Hertzian dipole. Use this name from now on.
Reading: Paul et al. Ch. 7, section 7.1.1.
-->

---
part: 1
glow: left
clicks: 4
---

<div class="eyebrow">From current to field · Fields of a Hertzian dipole</div>

# Only one term survives at a distance

<div class="grid grid-cols-[0.85fr_1.35fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture9/dipole-geometry.svg'" class="fig" style="height: 235px" alt="Short current element I dl along z at the origin with observation point P at spherical coordinates (r, theta), showing E_theta, H_phi, and radial Poynting vector S.">
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$H_\phi = \frac{jk I\Delta\ell\sin\theta}{4\pi r}\!\left(1 + \frac{1}{jkr}\right)e^{-jkr}$$

</div>
<div class="dwhy">

**1. $\vec{H} = \frac{1}{\mu_0}\nabla\times\vec{A}$:** two terms

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$E_\theta = \frac{j\eta_0 k I\Delta\ell\sin\theta}{4\pi r}\!\left(1 + \frac{1}{jkr} - \frac{1}{(kr)^2}\right)e^{-jkr}$$

</div>
<div class="dwhy">

**2. $\vec{E} = \frac{1}{j\omega\varepsilon_0}\nabla\times\vec{H}$:** three terms

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$|E_\theta| = \frac{120\pi}{4\pi}\cdot\frac{2\pi}{\lambda}\cdot\frac{I\Delta\ell}{r} = \frac{60\pi\,I\Delta\ell}{\lambda r}$$

</div>
<div class="dwhy">

**3. Far away, at $\theta = 90°$:** the formula of our estimate

</div>
</div>
</div>
</div>

<div v-click="4" class="dcheck mt-2">

**Check:** $E_\theta / H_\phi = \eta_0 = 377\ \Omega$ and both are in phase. Far away this is the plane wave of Lecture 4.

</div>

<!--
Clock 0:15 to 0:19 (4 min).
Do not differentiate every term on the board. Show where each power of 1/r comes from: every derivative of 1/r gives one more power.
The three terms are old friends: 1/r cubed is the static dipole, 1/r squared is the field of a steady current, 1/r is new.
Line 3 is the important one. Let them find the numbers: eta0 is 120 pi and k is 2 pi over lambda.
The curl is taken in spherical coordinates, with A_r = A_z cos(theta) and A_theta = -A_z sin(theta). There is also a radial E, which falls as 1/r squared and faster.
-->

---
part: 1
glow: left
clicks: 1
class: task
---

<div class="eyebrow">From current to field · Near field and far field · On your own, 1 minute</div>

# Is 3 m near or far at 30 MHz?

<div class="grid grid-cols-[1.15fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture9/field-terms.svg'" class="fig" style="height: 285px" alt="Log-log plot of 1/(kr)^3 electrostatic, 1/(kr)^2 induction, and 1/(kr) radiation terms crossing at kr = 1 (r = lambda / 2 pi).">
</div>
<div>
<div class="try" text-lg>

The three terms are equal at $kr = 1$. **Find this distance** at $30\ \text{MHz}$.

</div>
<div v-click="1" class="mt-4">

$$r = \frac{\lambda}{2\pi} = 1.6\ \text{m}$$

**Just in the far field.** The simple formula is wrong by only $1\ \text{dB}$.

</div>
</div>
</div>

<div class="grid grid-cols-2 gap-10 mt-3" text-base>
<div>

**Near field:** energy is stored and returns to the circuit. This is coupling.

</div>
<div>

**Far field:** energy leaves and does not return. This is radiation.

</div>
</div>

<!--
Clock 0:19 to 0:22 (3 min): 1 alone, 2 together.
At 30 MHz and 3 m, kr is 1.9. The exact formula gives 78.5 dB microvolts per metre for our trace, the far-field formula 79.5. We use the simple one.
The coupling in the near field is that of Lectures 1 and 2.
Below 30 MHz the standards measure the magnetic field or the conducted noise on cables, because 3 m is then in the near field.
-->

---
layout: video
part: 1
video: /videos3d/lecture9/dipole-fields.mp4
vtitle: Field lines of an oscillating dipole, in 3D
loop: true
---

<div class="eyebrow">From current to field · Field lines of a dipole</div>

# Closed loops carry the energy away

::right::

<div class="label">What to watch</div>

Near the dipole, <span class="efield">$\vec{E}$</span> lines start and end on the charges. When the charges reverse, the lines close and travel outward at speed $c$.

<div class="label" mt-4>Why it matters</div>

The energy in a **closed loop** does not return to the circuit.

<!--
Clock 0:22 to 0:24 (2 min).
The clip repeats, so talk over it. It is calculated from the exact fields of the previous slides.
Follow one loop from the wire to the edge of the picture. Far away, neighbouring loops are half a wavelength apart.
The H lines are circles around the wire, in phase with E far away.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

<div class="eyebrow">Pattern and power · Experiment</div>

# What if a dipole points at you?

<div class="say small" mt-4>

Two equal dipoles stand side by side, $1\ \text{m}$ apart. We rotate the transmitter until its axis <span class="mark">points at the receiver</span>.

</div>

<div class="grid grid-cols-[1fr_1.15fr] gap-12 mt-6 items-start">
<div>
<div class="label">The received signal</div>
<div class="mt-3">
<Predict :mono="false" :options="['rises', 'stays the same', 'almost disappears']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Write down the change in dB**

side by side: 0 dB

rotated by 45°: ______ dB

axis towards the receiver: ______ dB

</div>
<div v-click="1" class="mt-4" text-lg>

$\sin^2 45° = 0.5$, so $-3\ \text{dB}$. A dipole does not radiate **along its own axis**.

</div>
</div>
</div>

<!--
Clock 0:24 to 0:30 (6 min).
Vote first (1 min), then turn the transmitter in steps of 15 degrees while a student reads the numbers.
Kit: NanoVNA as a two-port, sweep 400 to 550 MHz, marker at the resonance near 475 MHz; two 30 cm wire dipoles with ferrites on their cables, about 1 m above the bench.
Expected: -3 to -4 dB at 45 degrees, -10 to -14 dB at 75 degrees, -20 dB or more end-on. Reflections from the walls fill part of the null.
Then turn the receiver by 90 degrees about the line between them: the signal falls again, because the polarisations are crossed (Lecture 4).
-->

---
layout: video
part: 2
video: /videos/part6/P6-55-RadiationPattern-Blender.mp4
vtitle: 3D toroidal radiation pattern of a dipole
---

<div class="eyebrow">Pattern and power · Radiation pattern of a short dipole</div>

# The strongest radiation is at right angles

::right::

<div class="label">What to watch</div>

The power density follows **$\sin^2\theta$**: largest at right angles to the wire, **zero along it**, equal all around it.

<div class="label" mt-4>In the emissions test</div>

Nobody knows the strongest direction in advance. The product rotates on a **turntable**, and the antenna moves in height.

<!--
Clock 0:30 to 0:32 (2 min).
Play once without talking. Then ask where the demonstration measured on this shape: at 90, 45 and 0 degrees.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Pattern and power · Power through a closed surface</div>

# The same power crosses every closed surface

<div class="grid grid-cols-[1.2fr_1fr] gap-9 mt-4 items-center">
<div>
<img :src="'figures/lecture9/power-cone.svg'" class="fig" style="width: 480px" alt="A small antenna and a cone of directions leaving it. The cone crosses curved patches at the distances r, 2r and 3r. Their areas are A, 4A and 9A, and the power density on them is S, S over 4 and S over 9.">
<div class="math" mt-2>

$$P_{\text{rad}} = \oint_{\text{any closed } S} \vec{S}_{\text{av}}\cdot d\vec{S}$$

</div>
</div>
<div class="math">

<div class="label">Energy is conserved</div>

The area grows as $r^2$, therefore $S$ falls as $1/r^2$ and $E$ as **$1/r$**.

<div class="label" mt-5>In the emissions test</div>

From $3\ \text{m}$ to $10\ \text{m}$ the field falls by about $10\ \text{dB}$. The limit falls with it, from $40$ to $30\ \text{dB}\mu\text{V/m}$.

</div>
</div>

<!--
Clock 0:32 to 0:34 (2 min).
The same amount of power passes through the three patches. The area is 1, 4 and 9 times A, so the density is S, S over 4 and S over 9.
Compare with Lecture 2: the flux of D through any closed surface round a charge is Q. Here the flux of S through any closed surface round an antenna is the radiated power. Air has no loss, so the divergence of S is zero outside the source.
We choose a large sphere for the calculation only because the formulas are simple there. The near-field terms carry no average power.
The limits are those of CISPR 32 Class B between 30 and 230 MHz, at 3 m and at 10 m.
-->

---
part: 2
glow: right
clicks: 4
---

<div class="eyebrow">Pattern and power · Radiation resistance</div>

# Our trace radiates 18 µW, the limit is 3 nW

<div class="grid grid-cols-[0.9fr_1.35fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture9/pattern.svg'" class="fig" style="height: 225px" alt="Left: E-plane figure-eight sin^2(theta) pattern with 90-degree half-power beamwidth. Right: circular H-plane pattern.">
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$S_{\text{av}} = \frac{|E_\theta|^2}{2\eta_0} = \frac{\eta_0}{2}\!\left(\frac{k I\Delta\ell}{4\pi r}\right)^2 \sin^2\theta$$

</div>
<div class="dwhy">

**1. Far-field power density**, with **peak** values

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$P_{\text{rad}} = \oint S_{\text{av}}\,r^2\sin\theta\,d\theta\,d\phi = 40\pi^2 I^2\!\left(\frac{\Delta\ell}{\lambda}\right)^2$$

</div>
<div class="dwhy">

**2. Add it up** over a large sphere

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$R_r = \frac{2P_{\text{rad}}}{I^2} = 80\pi^2\!\left(\frac{\Delta\ell}{\lambda}\right)^2, \qquad D = \mathbf{1.5}\ (1.76\ \text{dBi})$$

</div>
<div class="dwhy">

**3. Radiation resistance and directivity**

</div>
</div>
</div>
</div>

<div v-click="4" class="dcheck mt-2">

**Our trace:** $\Delta\ell/\lambda = 0.015$, so $R_r = 0.18\ \Omega$. With $10\ \text{mA}$ rms, $P = I^2R_r = 18\ \mu\text{W}$, about $6000$ times too much.

</div>

<!--
Clock 0:34 to 0:38 (4 min).
The radiation resistance does not heat anything. It stands for the power that leaves the circuit as a wave.
In this derivation I is a peak value, as in the handout and in the textbooks. For rms values the factor 2 in line 3 disappears, and P is simply I squared R.
The integral of sin cubed from 0 to pi is 4/3, and eta0 is 120 pi.
D compares the largest power density with the same power spread over the whole sphere.
The 3 nanowatts are the result of Lecture 4: the power of a product that is exactly at the limit.
A short wire is an inefficient antenna. It is still far too good for the limit.
-->

---
part: 3
glow: right
clicks: 1
class: task
---

<div class="eyebrow">The board under test · Signal and return</div>

# What does the return current do?

<div class="grid grid-cols-[1.35fr_1fr] gap-10 mt-4 items-center">
<PairField :pair="$clicks >= 1" />
<div text-lg>

The return current is also $10\ \text{mA}$. It flows $1.6\ \text{mm}$ below the trace, in the **opposite** direction.

**The field at the antenna**

<div class="mt-4">
<Predict :mono="false" :options="['doubles', 'stays the same', 'nearly vanishes']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:38 to 0:40 (2 min).
This is the question from the start: how does any board pass? Vote, then click.
Read the figure: on the left the two currents, on the right their fields at the antenna against time. After the click the third curve is the sum, drawn to scale.
The two fields do not cancel completely, because one current is 1.6 mm further from the antenna. The next slide calculates what is left.
-->

---
part: 3
glow: left
clicks: 2
---

<div class="eyebrow">The board under test · Field of the pair</div>

# The return current removes 60 dB

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-center">
<div>
<LevelBars step :clicks="$clicks + 1" :items="[{ name: 'Trace alone', level: 79.5 }, { name: 'Trace with its return', level: 19.5 }]" />
<div class="muted mt-2" text-base>

Levels in $\text{dB}\mu\text{V/m}$ at $30\ \text{MHz}$ and $3\ \text{m}$

</div>
</div>
<div>

Only the phase difference $ks$ between the two currents is left:

$$E_{\text{pair}} = ks\,E, \qquad ks = \frac{2\pi s}{\lambda} = 0.001$$

<div v-click="1" class="mt-4">

Our board is $20\ \text{dB}$ **below** the limit.

</div>
<div v-click="2" class="dcheck mt-5">

**The pair grows as $f^2$.** The same current at $100\ \text{MHz}$ gives $40\ \text{dB}\mu\text{V/m}$, which is the limit.

</div>
</div>
</div>

<!--
Clock 0:40 to 0:43 (3 min).
Ask for the number before the first click: a factor 0.001 is how many decibels?
A pair of opposite currents is a small loop, and a small loop radiates little. The formula holds in the plane of the pair. In other directions the field is lower.
E grows with frequency and ks grows with frequency, so together f squared. In a real clock the current at 100 MHz is much smaller than at 30 MHz.
Tutorial 5 compares boards with the return at 10, 1.6 and 0.2 mm.
If a slot in the plane forces the return away from the trace, s grows from millimetres to centimetres, and the field grows with it. That is the rule of Lecture 7.
-->

---
part: 3
glow: right
clicks: 1
class: task
transition: view-transition
---

<div class="eyebrow">The board under test · Antenna factor · On your own, 1 minute</div>

# Is the measured level correct?

<div class="mt-3">

We measured $48\ \text{dB}\mu\text{V/m}$. The receiver shows only a voltage, and the **antenna factor** ${AF = E/V}$ converts it.

</div>

<div class="chain mt-6">
<div><b>34</b><span>dBµV</span><i>receiver</i></div><em>+</em>
<div><b>13</b><span>dB/m</span><i>antenna factor</i></div><em>+</em>
<div><b>1</b><span>dB</span><i>cable loss</i></div><em>=</em>
<div class="res"><b class="carry" style="margin: 0 auto"><span v-if="$nav.isPrintMode || $clicks >= 1" style="font-size: inherit; color: inherit">48</span><span v-else style="font-size: inherit; color: inherit">?</span></b><span>dBµV/m</span><i>field at 3 m</i></div>
</div>

<div v-click="1" class="mt-8 text-center">

<div class="say small">

The measurement is correct.

</div>
</div>

<!--
Clock 0:43 to 0:45 (2 min): 1 alone, 1 together.
Calculation and measurement disagree by 28 dB. Before we blame the product, we check the measurement.
Decibels add: the receiver shows 34 dB microvolts, which is 50 microvolts. This is where the 48 of Lecture 1 comes from.
The antenna factor is in the calibration certificate of the antenna; 13 dB/m is a typical value for a biconical antenna at 30 MHz.
For an ideal antenna in a 50 ohm system: AF in dB/m is 20 log f in MHz, minus gain in dBi, minus 29.8.
In 50 ohm, dB microvolts are dBm plus 107. The receiver shows -73 dBm.
A table of the antennas in an emissions laboratory is after the closing slide.
-->

---
layout: hero
chrome: false
---

<div class="hero-kicker">Field at 3 m, in dBµV/m</div>

<div class="hero-pair">
<div><div class="hero-num">19.5</div><i>calculated for the board</i></div>
<div><div class="hero-num carry">48</div><i>measured</i></div>
</div>

<h1 class="hero-title">Something else radiates</h1>

<!--
Clock 0:45 to 0:46 (1 min).
Say the two numbers and pause. The difference is 28 dB, a factor of 27 in the field.
Neither number is wrong: the calculation is for the board, and the measurement is for the whole product.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Summary · Results of the lecture</div>

# A close return keeps the field low

<div class="bento">
<div class="tile half"><div class="k">One trace alone, 10 mA at 30 MHz</div><div class="n">94<small>×</small></div><div class="d">the emissions limit</div></div>
<div class="tile half night"><div class="k">With its return, 1.6 mm away</div><div class="n">−60<small>dB</small></div><div class="d">20 dB below the limit</div></div>
<div class="tile">
<div class="k">Short wire, far away</div>

$$E = \frac{60\pi\,I\,\Delta\ell}{\lambda\,r}$$

</div>
<div class="tile"><div class="n">1/r</div><div class="d">Only this field radiates</div></div>
<div class="tile"><div class="n">106<small>µA</small></div><div class="d">without a close return reaches the limit</div></div>
</div>

<div class="mt-4 text-center" text-lg>

**You can now** calculate the field of a short wire, and the reduction by its return current.

</div>

<!--
Clock 0:46 to 0:47 (1 min).
Go back to the question from the start: how does any board pass? Ask one student for the answer in a sentence.
The last number is for a trace of 15 cm. Keep it in mind for the next slide.
-->

---
part: 3
glow: right
clicks: 5
---

<div class="eyebrow">Verdict · Routes out of the enclosure</div>

# Which route is left?

<Routes class="mt-4" step :clicks="$clicks" :states="['out', 'unlikely', 'out', 'open']" :notes="['Shielding of about 650 dB', 'Shielding of about 34 dB', '28 dB below the measurement', '']" />

<div v-click="5" class="mt-4 text-center">
<div class="say small">

One trace alone reaches the limit with $106\ \mu\text{A}$. <span class="mark">How much current is enough here?</span>

</div>
</div>

<!--
Clock 0:47 to 0:49 (2 min).
One click per route: ask for the verdict before you show it.
Go back to the vote of Lecture 6: who chose the leads and the cable?
Then the last question: one minute with a neighbour. A lead or a cable is longer than our trace, and its return is not 1.6 mm away. Do not give a number.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 9 · The next question</div>

<h1 class="cv-title">How much current on a cable <span>fails the test</span>?</h1>

<div class="cv-sub">Lecture 10: antennas II, dipoles, arrays and cables</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
Strong students can already calculate it: the formula of today with a length of 1 m.
-->

---
part: 3
glow: left
clicks: 3
class: exam
---

<div class="eyebrow">After the lecture · Self-check · Exam practice, Section A, 8 marks</div>

# Review question: Hertzian dipole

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

<div class="reading mt-3">

**Before Lecture 10:** this question. **Reading:** Paul et al. (3rd ed.) Ch. 1 §1.3, Ch. 2 §2.1.6, Ch. 7 §7.1.1, §7.4.3, §7.7; Ott (2009) §12.1, §18.9; Sevgi (2017) §5.3.1, §5.6.

</div>

<!--
Not part of the 50 minutes. For students to do after the lecture.
-->

---
part: 3
glow: left
---

<div class="eyebrow">After the lecture · Antennas in an emissions laboratory</div>

# Each antenna covers one frequency range

<div class="mt-6">

| Antenna | Frequency range | Measures |
|---|---|---|
| **Shielded loop** | $9\ \text{kHz}$ to $30\ \text{MHz}$ | $H$, because $3\ \text{m}$ is in the near field |
| **Biconical** | $30$ to $300\ \text{MHz}$ | $E$ |
| **Log-periodic** | $200\ \text{MHz}$ to $1\ \text{GHz}$ | $E$ |
| **Horn** | $1$ to $18\ \text{GHz}$ | $E$ |

</div>

<div class="dcheck mt-7">

An antenna for communication needs gain in one band. A test antenna needs a smooth, **known** antenna factor over a wide range.

</div>

<!--
Not part of the 50 minutes. For questions and for students at home.
Reading: Sevgi (2017) sections 5.3.1 and 5.6; Ott (2009) section 18.9; Paul et al. (3rd ed.) section 7.7.
-->

---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 5: Lossy media and skin depth'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 5: plane waves in lossy media, the loss
  tangent and skin depth, used to find how far a field enters the wall of an enclosure.
  Hasan T Abbas, University of Glasgow.
block: 3
text: large
lectureTag: 'ENG3023 · Lecture 5'
parts: ['Waves that lose energy', 'Which formula?', 'The enclosure wall']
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
exportFilename: ENG3023-Lecture-5-Lossy-Media-Skin-Depth
layout: cover
figure: figures/lecture5/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Lossy media and <span>skin depth</span></h1>

<div class="cv-sub">Lecture 5: How much field is left behind 1&nbsp;mm of aluminium?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The whole lecture answers one question: does the field pass through the wall of our enclosure?

- 0:00 to 0:05  The question: students sketch the field inside the wall at three frequencies.
- 0:05 to 0:15  A wave that loses energy: one complex number; attenuation in decibels.
- 0:15 to 0:23  The loss tangent decides which formula to use; 10 cm of muscle at 2.4 GHz.
- 0:23 to 0:45  Skin depth: experiment, derivation, the aluminium wall, the current in a wire.
- 0:45 to 0:50  Results and the question for Lecture 6.

If time runs short, leave the slide on the round wire for students to read.
-->

---
glow: right
class: task
---

<div class="eyebrow">The question · The enclosure wall · On your own, 3 minutes</div>

# Sketch the field inside the wall

<div class="mt-3">
<WallWave ask />
</div>

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-3 items-start">
<div>

The wall is $1\ \text{mm}$ of aluminium. The field is $1$ at the front, on the left. **How does it fall?**

</div>
<div class="try">

**What fraction is left** behind the wall?

</div>
</div>

<!--
Clock 0:00 to 0:05 (5 min): 2 to explain, 3 to sketch and compare with a neighbour.
Inside the enclosure there is a mains supply at 50 Hz, a motor driver that switches at 100 kHz, and a clock with a harmonic at 30 MHz.
The amplitude is set to 1 just inside the front surface. How much of the field enters the metal at all is a question of reflection, and that is Lecture 6.
Do not give the answer now. The same three graphs come back in the third part.
-->

---
part: 1
glow: left
clicks: 4
---

<div class="eyebrow">Waves that lose energy · Derivation</div>

# Conductivity makes the wave decay

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times\tilde{\vec{H}} = (\sigma + j\omega\varepsilon)\,\tilde{\vec{E}}$$

</div>
<div class="dwhy">

**1. One new term:** the conduction current $\sigma\vec{E}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\gamma = \sqrt{j\omega\mu\,(\sigma + j\omega\varepsilon)} = \alpha + j\beta$$

</div>
<div class="dwhy">

**2. Replace** $j\omega\varepsilon$ by $\sigma + j\omega\varepsilon$ in Lecture 4

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\tilde{E}_x = E_0\, e^{-\alpha z}\, e^{-j\beta z}$$

</div>
<div class="dwhy">

**3. The wave:** $\alpha$ makes it smaller, $\beta$ delays it

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\eta_c = \sqrt{\frac{j\omega\mu}{\sigma + j\omega\varepsilon}} = |\eta_c|\,e^{j\theta_\eta}$$

</div>
<div class="dwhy">

**4. The impedance is complex:** $\vec{H}$ lags $\vec{E}$ by up to $45°$

</div>
</div>
</div>

<!--
Clock 0:05 to 0:10 (5 min).
There is one new idea: a conducting medium adds sigma to j omega epsilon. Every result of Lecture 4 stays valid with this replacement.
Take the square root with the positive real part, because the wave must become smaller in the direction of travel.
Check with sigma = 0: alpha is zero, beta is omega times the square root of mu epsilon, and eta is real again.
Reading: Paul et al. App. B, section B.6.2, pp. 734 to 737.
-->

---
layout: video
part: 1
video: /videos/part3/P3-25-PropagationSpiral-Blender.mp4
vtitle: Complex propagation constant as a helix
---

<div class="eyebrow">Waves that lose energy · Two factors</div>

# One complex number describes both effects

::right::

<div class="label">What to watch</div>

$e^{-j\beta z}$ turns the phasor once in every wavelength. $e^{-\alpha z}$ makes it shorter.

<div class="label" mt-4>What we measure</div>

$$E_0\,e^{-\alpha z}\cos(\omega t - \beta z)$$

The lost energy becomes **heat**.

<!--
Clock 0:10 to 0:12 (2 min).
Play once without talking. The projection of the helix on the vertical axis is the field that we measure.
-->

---
part: 1
glow: left
---

<div class="eyebrow">Waves that lose energy · Nepers and decibels</div>

# Every distance 1/α costs 8.69 dB

<div class="mt-1 text-center">
<img :src="'figures3d/lecture5/lossy-wave-3d.webp'" class="fig" style="height: 225px" alt="A 3D view of a plane wave entering a lossy medium through a framed entry face, over two wavelengths. Red electric field arrows and blue magnetic field arrows become shorter with depth between grey envelope curves. The magnetic field lags the electric field slightly. A black marker shows the depth where the amplitude has fallen to 1/e.">
</div>

<div class="grid grid-cols-[1.1fr_1fr] gap-11 mt-3 items-center">
<div>

After the distance $1/\alpha$ the amplitude is $e^{-1} = 37\%$. This is a loss of $1\ \text{Np}$ (neper).

</div>
<div>

$$20\log_{10} e^{\alpha z} = 8.69\,\alpha z\ \text{ dB}$$

</div>
</div>

<!--
Clock 0:12 to 0:15 (3 min).
Read the picture: the grey lines are the envelope, the black marker is at the depth 1 over alpha, so the loss up to the marker is 1 Np.
Every distance 1/alpha costs the same, however weak the wave already is.
The neper comes from the solution of the wave equation, because the solution is an exponential. The decibel comes from measurement, because receivers show it. Calculate in nepers, then multiply by 8.69.
8.69 is 20 log10(e). It is worth deriving once, because the whole shielding calculation of Lecture 6 uses it.
Quick check: a field that falls by a factor of 10 000 has lost 80 dB, or 9.2 Np.
The picture is drawn for a loss tangent of 0.3.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Which formula? · The loss tangent</div>

# One ratio chooses the formula

<div class="mt-2 text-center" text-xl>

$$\frac{\sigma}{\omega\varepsilon} = \frac{\text{conduction current}}{\text{displacement current}}$$

</div>

<div class="bento mt-4">
<div class="tile">
<div class="k">Good dielectric</div>
<div class="n" style="font-size: 2.5rem">&lt; 0.01</div>

$$\alpha \approx \frac{\sigma\eta}{2}$$

<div class="d">Air, PTFE</div>
</div>
<div class="tile">
<div class="k">In between</div>
<div class="n" style="font-size: 2.5rem">0.01 to 100</div>

$$\alpha = \operatorname{Re}\gamma$$

<div class="d">Body tissue, seawater, wet soil</div>
</div>
<div class="tile night">
<div class="k">Good conductor</div>
<div class="n" style="font-size: 2.5rem">&gt; 100</div>

$$\alpha \approx \beta \approx \sqrt{\pi f\mu\sigma}$$

<div class="d">Copper, aluminium</div>
</div>
</div>

<!--
Clock 0:15 to 0:18 (3 min).
This is the ratio of conduction to displacement current from Lecture 3 under a new name, the loss tangent. Calculate it first; it tells you which formulas are allowed.
The limits 0.01 and 100 are conventions. The error of the simple formulas is about one percent there.
The angle of the impedance goes from 0 degrees on the left to 45 degrees on the right.
FR-4 has a loss tangent of about 0.02, just above the first limit. The simple formula is still good.
Energy is also lost when molecules align with a changing field. The effective conductivity combines both.
Reading: Paul et al. App. B, sections B.6.4 and B.6.5.
-->

---
part: 2
glow: left
clicks: 1
class: task
transition: view-transition
---

<div class="eyebrow">Which formula? · Muscle at 2.4 GHz · In pairs, 3 minutes</div>

# Can a person block a Wi-Fi signal?

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4 items-start">
<div class="try" text-lg>

Muscle has $\varepsilon_r = 53$ and ${\sigma = 1.7\ \text{S/m}}$. At $2.4\ \text{GHz}$, ${\omega\varepsilon = 7.1\ \text{S/m}}$.

**1.** Find the loss tangent.

**2.** Estimate $\alpha \approx \sigma\eta/2$ and ${1/\alpha}$.

**3.** Find the attenuation of $10\ \text{cm}$.

</div>
<div v-click="1" class="answers" text-lg>

**1.** $1.7/7.1 = 0.24$: in between

**2.** $\eta = \dfrac{377}{\sqrt{53}} = 52\ \Omega$, so ${\alpha = 44\ \text{Np/m}}$

${1/\alpha = 2.3\ \text{cm}}$

**3.** $8.69 \times 44 \times 0.10 =$ <span class="carry font-bold">38 dB</span>

</div>
</div>

<!--
Clock 0:18 to 0:22 (4 min): 3 in pairs, 1 together.
The exact formula gives the same depth to within 1 percent, so the approximation is good even at 0.24.
The same calculation is used for implants, such as the pacemaker of Lecture 1, and for the limits on heating of the body by a phone.
Tissue values: Gabriel database (IFAC, Florence): muscle at 2.45 GHz, relative permittivity 52.7, conductivity 1.74 S/m.
-->

---
layout: hero
chrome: false
---

<h1 class="hero-title"><span class="hero-num carry">38<small>dB</small></span> lost in 10 cm of muscle</h1>

<div class="hero-sub">The signal reaches your phone round your body, not through it.</div>

<!--
Clock 0:22 to 0:23 (1 min).
38 dB is a factor of 80 in the field and more than 6000 in the power.
The signal arrives by reflection from the walls and by diffraction round the body.
If muscle does this, what does a metal do?
-->

---
part: 3
glow: right
clicks: 1
class: task
---

<div class="eyebrow">The enclosure wall · Experiment</div>

# Copper is not magnetic. What happens?

<div class="say small mt-4">

We drop the same magnet through a plastic tube and through a <span class="mark">copper tube</span>.

</div>

<div class="grid grid-cols-[1.1fr_1fr] gap-12 mt-6 items-start">
<div>
<div class="label">In the copper tube the magnet falls</div>
<div class="mt-3">
<Predict :mono="false" :options="['in the same time', 'slower: it sticks', 'slower: currents flow']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Write down the time**

plastic: ______ s

copper: ______ s

</div>
<div v-click="1" class="mt-4">

The moving magnet induces **eddy currents**. Their field opposes the change.

</div>
</div>
</div>

<!--
Clock 0:23 to 0:29 (6 min).
Vote first (1 min). If 30 to 70 percent are right, a minute with a neighbour and vote again. Then drop a non-magnetic slug and the magnet through both tubes.
Then the link: a wave that enters metal induces the same kind of current. Its field opposes the incident field, so the total field decreases with depth, and only a thin layer at the surface carries current.
Kit: 1 m copper and acrylic tubes, a taped stack of six 12 x 3 mm N42 discs, a non-magnetic slug of the same size, a towel to catch them. An aluminium tube from the workshop makes a good third case: faster than copper, because its conductivity is lower.
Expect about 0.45 s in plastic and several seconds in copper; time both in rehearsal. Keep magnets away from phones and cards.
-->

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">The enclosure wall · Skin depth</div>

# 100 times the frequency, a tenth of the depth

<div class="grid grid-cols-[0.9fr_1.35fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture5/skin-depth.svg'" class="fig" style="height: 245px" alt="Field magnitude inside a conductor decaying exponentially as E_0 e to the minus z over delta, reaching 37% at delta, 14% at 2 delta, and 5% at 3 delta.">
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\gamma \approx \sqrt{j\omega\mu\sigma} = (1+j)\sqrt{\pi f\mu\sigma}$$

</div>
<div class="dwhy">

**1. Good conductor:** $\sigma \gg \omega\varepsilon$, and $\sqrt{j} = (1+j)/\sqrt{2}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\delta \equiv \frac{1}{\alpha} = \frac{1}{\sqrt{\pi f\mu\sigma}}$$

</div>
<div class="dwhy">

**2. Skin depth:** here the field is $37\%$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\eta_c = \frac{1+j}{\sigma\delta}$$

</div>
<div class="dwhy">

**3. Impedance:** very small, with a phase of $45°$

</div>
</div>
</div>
</div>

<div v-click="4" class="dcheck mt-3">

**Copper at $1\ \text{MHz}$:** $\delta = 66\ \mu\text{m}$ and $|\eta_c| = 0.37\ \text{m}\Omega$. In air it is $377\ \Omega$.

</div>

<!--
Clock 0:29 to 0:34 (5 min).
Line 2 is the result to remember. Line 3 is the result that Lecture 6 needs: the impedance of a metal is a few milliohms or less, and this mismatch reflects the wave.
For copper, delta is 66.1 mm divided by the square root of the frequency in hertz.
The wavelength inside the metal is 2 pi delta. The wave has lost 55 dB after one wavelength, so there is hardly a wave at all.
Reading: Ott (2009) section 6.4; Paul et al. Ch. 5, section 5.1.1.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="eyebrow">The enclosure wall · Your sketch and the calculation</div>

# The same wall, three different answers

<div class="mt-4">
<WallWave :clicks="$clicks" />
</div>

<!--
Clock 0:34 to 0:38 (4 min).
One click per frequency. Ask for the sketches first, then show the curve. At 50 Hz the curve is much flatter than most people expect.
For aluminium delta is 85 mm divided by the square root of the frequency in hertz: 12 mm, 0.27 mm and 15.5 micrometres.
In decibels: 0.7, 32 and 560.
At 50 Hz this simple formula ignores reflections inside the thin wall. The conclusion is correct: 1 mm of aluminium does not stop a mains magnetic field.
The dashed line is the lower envelope. The red line is the field at one moment.
-->

---
part: 3
glow: left
clicks: 1
class: task
transition: view-transition
---

<div class="eyebrow">The enclosure wall · On your own, 1 minute</div>

# How many decibels at 30 MHz?

<div class="grid grid-cols-[1fr_1.1fr] gap-12 mt-6 items-start">
<div class="try">

The wall is $1\ \text{mm}$ thick, and ${\delta = 15.5\ \mu\text{m}}$.

**1.** How many skin depths is the wall?

**2.** Each one costs $8.69\ \text{dB}$. How large is the attenuation?

</div>
<div v-click="1" class="answers">

**1.** $1000/15.5 = 64$

**2.** $64 \times 8.69 =$ <span class="carry font-bold">560 dB</span>

</div>
</div>

<!--
Clock 0:38 to 0:40 (2 min): 1 alone, 1 together.
The best receivers measure over a range of 100 to 150 dB. Ask what a result of 560 dB means in practice.
-->

---
layout: hero
chrome: false
clicks: 1
---

<h1 class="hero-title"><span class="hero-num carry">560<small>dB</small></span> No field passes through the metal</h1>

<div v-click="1" class="hero-sub">But our product fails at exactly this frequency.</div>

<!--
Clock 0:40 to 0:41 (1 min).
560 dB cannot be measured. It says only that nothing passes through the metal itself.
Click, and wait a moment. Let them find the contradiction before you go on.
-->

---
part: 3
glow: right
---

<div class="eyebrow">The enclosure wall · Current in a round wire</div>

# At 1 MHz a wire uses only its surface

<div class="mt-2 text-center">
<img :src="'figures/lecture5/skin-wires.svg'" class="fig" style="height: 300px" alt="Four copper wires of 2 mm diameter with a quarter cut away. The colour of the cut faces is the current density relative to the surface. At 1 kHz the colour is uniform. At 10 kHz the centre carries 77 percent of the surface value. At 100 kHz the current is in an outer layer, with 5 percent at the centre. At 1 MHz it is in a very thin layer at the surface. Below each wire a graph shows the current density against radius, with the skin depth and the ratio of AC to DC resistance: 1.00, 1.10, 2.66 and 7.82.">
</div>

<div class="mt-3 text-center">

The resistance of this $2\ \text{mm}$ wire is **$7.8$ times** its value for direct current.

</div>

<!--
Clock 0:41 to 0:44 (3 min).
The same effect works inside a conductor that carries a current. Read the picture: the colour on the cut faces is the current density compared with the surface value, on one scale for all four wires.
For a radius much larger than delta, the ratio is about a / (2 delta): 1000 / 132 = 7.6; with the correction for a round wire it is 7.8.
A thicker wire does not help much at high frequency, because the resistance falls only with the circumference and not with the area. Litz wire uses many insulated strands, each thinner than delta.
The curves use the Bessel function J0. Students do not need it for the examination.
Reading: Ott (2009) section 5.5.3.
-->

---
part: 3
glow: left
---

<div class="eyebrow">The enclosure wall · Choosing the metal</div>

# Foil is enough at radio frequencies

<div class="mt-4">

| | Copper on a board, $35\ \mu\text{m}$ | Kitchen foil, $16\ \mu\text{m}$ | Our wall, $1\ \text{mm}$ |
|---|---|---|---|
| **50 Hz** | $0.004\,\delta$ | $0.001\,\delta$ | $0.08\,\delta$ |
| **100 kHz** | $0.17\,\delta$ | $0.06\,\delta$ | $3.7\,\delta$ |
| **30 MHz** | $2.9\,\delta$ | $1.0\,\delta$ | $64\,\delta$ |
| **900 MHz** | $16\,\delta$ | $5.6\,\delta$ | $350\,\delta$ |

</div>

<div class="dcheck mt-6">

**At $50\ \text{Hz}$ only steel helps:** its high $\mu_r$ makes $\delta \approx 1\ \text{mm}$, and it guides the flux round the circuit.

</div>

<!--
Clock 0:44 to 0:46 (2 min).
Read the table down one column. The same piece of metal is transparent at the top and opaque at the bottom.
Foil at 100 kHz still reflects an electric field well; the table shows only what happens inside the metal. At 30 MHz the foil is one skin depth thick, and most of its shielding is reflection (Lecture 6).
Mild steel has a relative permeability of about 500. Mu-metal reaches about 30 000 at 50 Hz, but the value falls above a few kilohertz, in strong fields, and after a mechanical shock.
Reading: Ott (2009) sections 6.4 and 6.8; Sevgi (2017) section 3.3.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Summary · Results of the lecture</div>

# The wall is 64 skin depths thick

<div class="bento mt-2">
<div class="tile half night"><div class="k">Aluminium at 30 MHz</div><div class="n">15.5<small>µm</small></div><div class="d">skin depth, 560 dB through the wall</div></div>
<div class="tile half"><div class="k">Aluminium at 50 Hz</div><div class="n">12<small>mm</small></div><div class="d">skin depth, the wall is transparent</div></div>
<div class="tile">
<div class="k">Check this first</div>

$$\frac{\sigma}{\omega\varepsilon}$$

</div>
<div class="tile">
<div class="k">Skin depth</div>

$$\delta = \frac{1}{\sqrt{\pi f\mu\sigma}}$$

</div>
<div class="tile"><div class="n">8.69<small>dB</small></div><div class="d">for each skin depth</div></div>
</div>

<div class="mt-4 text-center" text-lg>

**You can now** calculate how deep a field enters any material.

</div>

<!--
Clock 0:46 to 0:48 (2 min).
Ask one student: does the 30 MHz field pass through the wall? Then ask the class: why does the product fail?
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 5 · The next question</div>

<h1 class="cv-title">The wall stops the field. <span>How does it get out?</span></h1>

<div class="cv-sub">Lecture 6: reflection and shielding</div>

<!--
Clock 0:48 to 0:50 (2 min).
Leave this slide on the screen while students leave, and take questions here.
Ask each student to choose one route on the way out: the slot, the board, or the cables.
-->

---
part: 3
glow: right
clicks: 3
class: exam
---

<div class="eyebrow">After the lecture · Self-check · Exam practice, Section A, 8 marks</div>

# Review question: shielding wall

<div class="try mt-3" text-base>

An avionics bay wall is $t = 0.5\ \text{mm}$ aluminium ($\sigma = 3.5\times 10^7\ \text{S/m}$, $\mu_r = 1$). At $f = 4\ \text{MHz}$, **(a)** justify the good-conductor approximation and find the skin depth $\delta$ *(3 marks)*, **(b)** compute the absorption loss $A$ in dB *(3 marks)*, and **(&#99;)** find the complex surface impedance $\eta_c$ *(2 marks)*.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\frac{\sigma}{\omega\varepsilon_0} = 1.6\times 10^{11} \gg 100 \;\implies\; \delta = \frac{1}{\sqrt{\pi f\mu_0\sigma}} = \mathbf{42.5\ \mu\text{m}}$$

</div>
<div class="dwhy">

**(a) Check regime first**, then evaluate $\delta$ *(3 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$A = 8.686\,\frac{t}{\delta} = 8.686\,\frac{500\ \mu\text{m}}{42.5\ \mu\text{m}} = \mathbf{102\ \text{dB}}$$

</div>
<div class="dwhy">

**(b) Absorption loss:** wall is $11.8$ skin depths thick *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Complex impedance:** $\eta_c = \dfrac{1+j}{\sigma\delta} = (1+j)\,0.67\ \text{m}\Omega \;\Rightarrow\; |\eta_c| = \mathbf{0.95\ \text{m}\Omega}\,\angle 45^\circ$ *(2 marks)*. The form $(1+j)/(\sigma\delta)$ uses the $\delta$ from part (a).

</div>
</div>

<div class="reading mt-3">

**Before Lecture 6:** this question. **Reading:** Paul et al. (3rd ed.) App. B §B.6.2, §B.6.4–B.6.5, Ch. 5 §5.1.1, §5.2, §5.7; Ott (2009) §5.5, §6.4, §6.8; Sevgi (2017) §3.3, §4.2.1.

</div>

<!--
Not part of the 50 minutes.
-->

---
part: 3
glow: bottom
---

<div class="eyebrow">Backup · Live notebook</div>

# Plane wave in a lossy medium

<Notebook name="l5_lossy_wave" title="Plane wave in a lossy medium" />

<!--
Not part of the 50 minutes.
For questions, for a lecture that ends early, or for students at home.
Start with seawater at 100 MHz. Lower the frequency to 1 kHz: the loss tangent rises above 100 and the angle of eta goes to 45 degrees. Change to copper at 1 MHz and read a skin depth of 66 um. Move omega t to show H lagging behind E.
The notebook uses 3.82e7 S/m for aluminium. The lecture uses 3.5e7 S/m, so the skin depths differ by about 4 percent.
Click into the notebook to use it. PageDown and PageUp still change slides, and Escape returns to the slides. Python starts one slide earlier. The first start needs the internet and takes 10 to 20 seconds. Without internet: marimo run notebooks/l5_lossy_wave.py on the lecture PC.
-->

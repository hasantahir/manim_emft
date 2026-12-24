---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 6: Reflection and shielding'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 6: normal-incidence reflection and
  transmission, shielding effectiveness SE = R + A + B, slot leakage and low-frequency magnetic
  fields, applied to an enclosure that is 8 dB over a radiated emissions limit.
  Hasan T Abbas, University of Glasgow.
block: 3
lectureTag: 'ENG3023 · Lecture 6'
parts: ['Reflection', 'Shielding effectiveness', 'Apertures and near fields']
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
exportFilename: ENG3023-Lecture-6-Reflection-Shielding
layout: cover
figure: figures/lecture6/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Reflection and <span>shielding</span></h1>

<div class="cv-sub">Lecture 6: How well does a metal enclosure contain an electromagnetic field?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The whole lecture answers one question: does the 30 MHz field leave through the enclosure?

- 0:00 to 0:02  The case so far.
- 0:02 to 0:04  The question. Students list the routes and choose one.
- 0:04 to 0:14  What must match at a surface; reflection and transmission; 3D video.
- 0:14 to 0:16  Glass exercise.
- 0:16 to 0:23  Shielding effectiveness of a continuous sheet: 650 dB in theory.
- 0:23 to 0:29  Experiment: slot length and leakage.
- 0:29 to 0:36  Surface current around a slot; slot resonance.
- 0:36 to 0:43  Exercise: the 10 cm ventilation slot.
- 0:43 to 0:47  Low-frequency magnetic fields.
- 0:47 to 0:50  Verdict, vote on the next test, and the question for Lecture 7.

The product is a teaching example; say so. The numbers are calculated from the models in the course.
Do not point to the cables today. If a student names them, write them on the list with the other routes and go on. Lecture 10 needs the surprise.
If time runs short, skip step 2 of the slot exercise (the ten holes). Keep the sketching task.
The review question and the live notebook come after the closing slide and are not part of the 50 minutes.
-->

---
glow: left
---

<div class="eyebrow">The case so far</div>

# Evidence on the 30 MHz emission

<div class="grid grid-cols-[1fr_1.25fr] gap-9 mt-5 items-center">
<div>
<img :src="'figures/lecture6/emission-scan.svg'" class="fig" style="height: 270px" alt="Emission scan from 30 MHz to 1 GHz at 3 metres. The limit line is 40 decibel microvolts per metre up to 230 MHz and 47 above. The peak at 30 MHz reaches 48, which is 8 decibels over. All other peaks are below the limit.">
<div class="footnote text-center">

Example scan at $3\ \text{m}$. Limit: CISPR 32 Class B (residential).

</div>
</div>
<div>

| Evidence | Lecture |
|---|---|
| The product is $8\ \text{dB}$ over the limit at $30\ \text{MHz}$, the third harmonic of its clock | 1 |
| Slower clock edges give $5.5\ \text{dB}$ at most, which is **not enough** | 1 |
| A radiated power of only $19\ \text{nW}$ explains the reading | 4 |
| The $1\ \text{mm}$ aluminium wall is **64 skin depths** thick at $30\ \text{MHz}$ | 5 |

</div>
</div>

<!--
Clock 0:00 to 0:02 (2 min).
Ask the class for the evidence before you show the table: what do we know about this product after five lectures?
8 dB over means a field 2.5 times the limit. The scan is calculated for teaching and is not a real measurement.
The sensor lead of Lecture 2 is a separate fault, at a low frequency. It returns near the end of today.
Then one point that students found unclear last time, if there is one.
-->

---
glow: right
---

<div class="cues"><span class="cue calm">On your own · 2 min</span></div>

<div class="eyebrow">The question · Which way does the field leave?</div>

# The enclosure under test

<div class="grid grid-cols-[1.35fr_1fr] gap-10 mt-5 items-center">
<div>
<img :src="'figures/lecture6/case-box.svg'" class="fig" style="height: 300px" alt="Cross-section of the product: an aluminium enclosure with 1 mm walls and a 10 cm ventilation slot. Inside, a circuit board carries a 10 MHz clock, a motor driver and a 2.4 GHz radio. A motor lead and a sensor lead leave on the left, and there is a USB port on the right.">
</div>
<div text-lg>

The board is inside a metal enclosure, yet the receiver outside measures a field.

<div class="try mt-4">

**1.** List every route by which the $30\ \text{MHz}$ field could leave this enclosure.

**2.** Which route do you think is the cause? Write it down.

</div>

<div class="mt-4">

Today we calculate two of the routes.

</div>
</div>
</div>

<!--
Clock 0:02 to 0:04 (2 min).
Give a quiet minute, then collect the routes on the board without comment: through the wall, through the slot, and by any conductor that passes through the wall. Leave the list there. The verdict slide at the end returns to it.
Everyone commits to one route now. Ask again at the end how many changed their mind.
-->

---
part: 1
glow: right
clicks: 3
---

<div class="eyebrow">Reflection · What must match at a surface?</div>

# Tangential fields at a surface

<div class="grid grid-cols-[1.02fr_1.2fr] gap-8 mt-3 items-start">
<div>
<img :src="'figures/lecture6/tangential.svg'" class="fig" style="width: 425px" alt="Two thin rectangular loops across the surface between medium 1 and medium 2, with length delta l along the surface and height delta h. The left loop, for Faraday's law, has the tangential electric fields E1t above and E2t below. The right loop, for Ampère's law, has the tangential magnetic fields H1t and H2t, and a surface current J s crosses it.">
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$(E_{1t} - E_{2t})\,\Delta\ell = -\frac{\partial \Phi}{\partial t} \to 0$$

</div>
<div class="dwhy">

**1. Faraday's law round a thin loop:** when $\Delta h \to 0$, no flux $\Phi$ is left inside the loop

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$(H_{1t} - H_{2t})\,\Delta\ell = J_s\,\Delta\ell$$

</div>
<div class="dwhy">

**2. Ampère's law round the same loop:** only a current in the surface itself, $J_s$ in $\text{A/m}$, is left

</div>
</div>
</div>
</div>

<div v-click="3" class="compact mt-4">

| | Electric field | Magnetic field |
|---|---|---|
| **Any two materials** | $E_{1t} = E_{2t}$ | $H_{1t} = H_{2t}$ |
| **Perfect conductor**, no field inside | $E_t = 0$ | $H_t = J_s$, or $\vec{J}_s = \hat{n}\times\vec{H}$ |

</div>

<!--
Clock 0:04 to 0:08 (4 min).
Start from the problem: a wave arrives at a wall. What must be the same on both sides?
Tangential means parallel to the surface. At the surface the fields can jump, so we cannot use derivatives there. This is why we return to the integral laws of Lecture 2.
Do the Faraday loop step by step. Then let the class say what changes for Ampère.
In a real metal the current flows within a few skin depths and not in a sheet of zero thickness, so H is continuous at the surface itself. The perfect conductor is the limit in which the skin depth goes to zero.
The conditions for the normal components follow in Lecture 7, where charge on the metal matters.
Reading: Paul et al. App. B, section B.3, pp. 720 to 724.
-->

---
part: 1
glow: left
clicks: 4
---

<div class="eyebrow">Reflection · Why does a wave turn back?</div>

# Reflection and transmission at a boundary

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture6/reflection.svg'" class="fig" style="height: 215px" alt="Normal-incidence plane wave at z = 0 between medium 1 (eta_1) and medium 2 (eta_2), showing incident, reflected (inverted H), and transmitted waves.">
<div v-click="4" class="dcheck mt-2.5">

**Limiting checks:**
- Matched ($\eta_2 = \eta_1$): $\Gamma = 0$, $\tau = 1$ (zero reflection)
- Perfect conductor ($\eta_2 \to 0$): $\Gamma = -1$, $\tau = 0$ (total reflection, $E_{\text{tan}} = 0$)
- Power balance: $|\Gamma|^2 + \frac{\eta_1}{\eta_2}|\tau|^2 = 1$

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$E_{i0} + E_{r0} = E_{t0}, \qquad \frac{E_{i0} - E_{r0}}{\eta_1} = \frac{E_{t0}}{\eta_2}$$

</div>
<div class="dwhy">

**1. Tangential $\vec{E}$ and $\vec{H}$ match at $z = 0$:** the minus sign is there because the reflected wave travels in $-\hat{z}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\eta_2(E_{i0} - E_{r0}) = \eta_1(E_{i0} + E_{r0}) \;\implies\; \Gamma \equiv \frac{E_{r0}}{E_{i0}} = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}$$

</div>
<div class="dwhy">

**2. Eliminate $E_{t0}$:** solve directly for the field reflection coefficient $\Gamma$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\tau \equiv \frac{E_{t0}}{E_{i0}} = 1 + \Gamma = \frac{2\eta_2}{\eta_1 + \eta_2}$$

</div>
<div class="dwhy">

**3. Substitute back for $\tau$:** reflected power fraction is $|\Gamma|^2$, transmitted fraction is $1 - |\Gamma|^2$

</div>
</div>
</div>
</div>

<!--
Clock 0:08 to 0:12 (4 min).
The question before the algebra: nothing in the metal pushes back, so why does a wave turn round? The surface allows only one value of E and one value of H, and the two media need different ratios of the two. A third wave, the reflected one, makes both possible.
Both fields of a wave at normal incidence are parallel to the surface, so both rules of the last slide apply directly.
Go through the algebra step by step. In Lecture 4 the backward wave had the opposite sign of H. Without that minus sign the formula is wrong.
-->

---
layout: video
part: 1
video: /videos/part3/P3-28-ReflectionWall-Blender.mp4
vtitle: Reflection at a metal wall
clicks: 1
---

<div class="eyebrow">Reflection · What happens at metal, Γ = −1?</div>

# Standing wave and surface current

::right::

<div class="label">What to watch</div>

What happens to $\vec{E}$ and $\vec{H}$ **at the wall**, and which way the current flows.

<div v-click="1">

<div class="label" mt-5>At the surface</div>

$$E = E_i + E_r = 0, \qquad H = 2H_i$$

The step in $\vec{H}$ is the surface current of the last slides:

$$\vec{J}_s = \hat{n}\times\vec{H}, \qquad |J_s| = 2H_i$$

This current radiates the **reflected wave**.

</div>

<!--
Clock 0:12 to 0:14 (2 min).
Before playing, ask: if E is zero at the wall, is H zero too? Then play once, and click for the results.
The fields are drawn along one line only. In a plane wave they are the same at every point across the wall, which is why the current fills the whole surface.
The current also radiates forwards, into the metal, where it cancels the incident wave. That is how a shield works, and it is why a slot that interrupts this current matters later.
The amplitudes are exact for a perfect conductor. In aluminium at 30 MHz the current flows within a few skin depths, about 0.05 mm.
-->

---
part: 1
glow: right
clicks: 1
---

<div class="cues"><span class="cue ">Vote by hand</span></div>

<div class="eyebrow">Reflection · How much does glass reflect?</div>

# Power reflected by glass

<div class="say small" mt-5>

A plane wave in air meets glass with $\varepsilon_r = 4$, $\mu_r = 1$, at normal incidence. What fraction of its <span class="mark">power</span> is reflected?

</div>

<div class="grid grid-cols-[1fr_1.9fr] gap-10 mt-5 items-start">
  <Predict :options="['1/3', '1/9', '4/9', '2/3']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-base>

$\eta_2 = 377/\sqrt{4} = 188.5\ \Omega$, so $\Gamma = \dfrac{188.5 - 377}{188.5 + 377} = -\dfrac{1}{3}$

$\Gamma$ is a ratio of **fields**. The power ratio is $|\Gamma|^2 = 1/9$, about $11\%$.

**From glass to air**, $\Gamma = +\tfrac13$ and $\tau = 1 + \Gamma = \tfrac43$. The transmitted field is **larger** than the incident field, yet energy is conserved. Power is $E^2/\eta$, and $\eta$ is twice as large in air: $\tfrac12\left(\tfrac43\right)^2 = \tfrac89$ is transmitted and $\tfrac19$ is reflected.

<div class="lab mt-5">

**Labs 2 and 3:** a transmission line obeys the same algebra, with $Z_0$ and $Z_L$ in place of $\eta_1$ and $\eta_2$.

</div>
</div>
</div>

<!--
Clock 0:14 to 0:16 (2 min).
Most wrong answers are 1/3, which is the field ratio. Then ask: glass is a mismatch of two to one and reflects 11 percent. What mismatch does metal have?
-->

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Shielding · How much passes through a metal sheet?</div>

# Shielding effectiveness of a metal sheet

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture6/shield.svg'" class="fig" style="height: 200px" alt="Metal shield of thickness t and impedance eta_s in air showing reflection at entry face (R), exponential absorption across thickness (A), and internal re-reflections (B).">
<div v-click="4" class="dcheck mt-2">

**Neglected term:** multiple reflections inside the wall add a third term $B$, so $SE = R + A + B$. Once $A$ exceeds about $10\ \text{dB}$, $B \approx 0$.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\tau_1 = \frac{2\eta_s}{\eta_0 + \eta_s} \approx \frac{2\eta_s}{\eta_0}, \qquad \tau_2 = \frac{2\eta_0}{\eta_0 + \eta_s} \approx 2$$

</div>
<div class="dwhy">

**1. Two faces ($|\eta_s| \ll \eta_0$):** a very small fraction enters at face 1; the field **doubles** at exit face 2

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{E_t}{E_i} \approx \tau_1\tau_2\,e^{-t/\delta} \approx \frac{4\eta_s}{\eta_0}\,e^{-t/\delta}$$

</div>
<div class="dwhy">

**2. Multiply both faces + internal decay** (for thickness $t \gtrsim \delta$)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$SE = 20\log_{10}\!\left|\frac{E_i}{E_t}\right| = \underbrace{20\log_{10}\frac{\eta_0}{4|\eta_s|}}_{R\ (\text{reflection})} + \underbrace{8.686\,\frac{t}{\delta}}_{A\ (\text{absorption})}$$

</div>
<div class="dwhy">

**3. Convert to decibels:** reflection and absorption separate cleanly into additive terms

</div>
</div>
</div>
</div>

<div class="reading mt-3">

**Reading:** Paul et al. (3rd ed.) Ch. 10 §10.1–10.2.

</div>

<!--
Clock 0:16 to 0:20 (4 min).
This is the calculation of the last slides, used twice: once at each face.
Students are always surprised by tau_2 = 2. Why does the electric field double as it leaves the metal? For the wave inside the metal, the air looks like an open circuit: Gamma_2 is close to +1, so 1 + Gamma_2 is close to 2. This gives the factor 4 in R = 20 log10(eta_0 / 4 |eta_s|).
The full expression for B is in the Lecture 6 handout.
-->

---
part: 2
glow: right
clicks: 3
---

<div class="eyebrow">Shielding · How much does our wall stop?</div>

# Shielding effectiveness of 1 mm aluminium

<div class="muted" text-base mt-1>

Aluminium, $t = 1\ \text{mm}$, $\sigma = 3.5\times 10^7\ \text{S/m}$, $\mu_r = 1$

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\delta = \frac{1}{\sqrt{\pi f\mu_0\sigma}} = 15.5\ \mu\text{m}, \qquad |\eta_s| = \frac{\sqrt{2}}{\sigma\delta} = 2.6\ \text{m}\Omega$$

</div>
<div class="dwhy">

**1. The metal at $30\ \text{MHz}$:** $377\ \Omega$ in the air meets a few thousandths of an ohm

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$R = 20\log_{10}\frac{377}{4(2.6\times 10^{-3})} = 91\ \text{dB}, \qquad A = 8.686\,\frac{1000}{15.5} \approx 560\ \text{dB}$$

</div>
<div class="dwhy">

**2. Reflection and absorption:** $A$ is far above $10\ \text{dB}$, so $B \approx 0$

</div>
</div>
</div>

<div v-click="3" class="say mt-7 text-center">

$SE \approx 650\ \text{dB}$: far more than any test facility could measure.<br>Which <span class="mark">assumptions</span> does a real enclosure break?

</div>

<!--
Clock 0:20 to 0:23 (3 min).
650 dB is a field ratio of about 10 to the 32. Ask which assumptions went into it, and wait. Useful answers: an infinite flat sheet, no openings, a plane wave, a source far away.
List the answers without ranking them. The experiment on the next slide tests one of them.
If asked about the near field: the noise source is close to the wall, so the plane-wave R is not strictly right. For a magnetic source 10 cm away the wave impedance is about 24 ohm and R drops by 24 dB. The metal is still over 600 dB.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · Vote</span></div>

<div class="eyebrow">Shielding · What does an opening change?</div>

# Slot length and leakage

<div class="say small" mt-5>

A $2.4\ \text{GHz}$ transmitter goes inside a metal box. A phone outside reads its signal strength. The lid has a slot $3\ \text{mm}$ wide, covered with copper tape. We peel the tape back in steps.

</div>

<div class="grid grid-cols-[1.3fr_1fr] gap-12 mt-7 items-start">
<div>
<div class="label">Which step increases the signal most?</div>

<Predict class="mt-3" :mono="false" :options="['Opening the first 1 cm', 'Going from 1 cm to 6 cm', 'Neither: the slot is only 3 mm wide']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div class="try" text-lg>

**Record three readings**

Taped shut: ______ dBm

$1\ \text{cm}$ open: ______ dBm

$6\ \text{cm}$ open: ______ dBm

</div>
</div>

<!--
Clock 0:23 to 0:29 (6 min).
Vote first (1 min). If 30 to 70 percent are right, a minute with a neighbour and vote again. Then run the demo and have students write down the three readings.
Kit: Hammond 1590DE diecast aluminium box with a 6 cm x 3 mm slot milled in the lid, under conductive copper tape, and the lid seam taped all round; battery ESP32 advertising over BLE inside; phone with a BLE scanner app on the visualiser. File the cut edges.
REHEARSE THIS FIRST. Readings wander by several dB, so average a few and keep the box and the phone still. The simple estimate gives 16 dB of shielding at 1 cm and almost none at 6 cm, but the tape, the lid seam and reflections in the room all matter. If the taped box still leaks, that is a finding, not a failure: ask where else it is open.
If your readings disagree with the vote answer, trust the readings and discuss why.
Do not explain the result yet. End with the question: the box and the metal are the same in all three readings, so what sets the leakage?
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Sketch it · 3 min</span></div>

<div class="eyebrow">Apertures · Why does a slot leak?</div>

# Surface current around a slot

<div class="say small" mt-3>

The wave induces a vertical current in the metal wall, and the field of this current cancels the wave behind the wall. A slot now interrupts the current. <span class="mark">Copy the right-hand wall and complete the arrows.</span>

</div>

<div class="mt-3" style="height: 250px">
<img v-if="!($nav.isPrintMode || $clicks >= 1)" :src="'figures/lecture6/slot-sketch.svg'" class="fig" style="height: 245px" alt="Two metal walls. On the left, straight current arrows run up an unbroken wall. On the right, the same wall has a horizontal slot; the arrows stop below it and a question mark sits above.">
<img v-else :src="'figures/lecture6/slot-current.svg'" class="fig" style="height: 245px" alt="Two metal walls. On the left, straight current arrows run up an unbroken wall. On the right, the arrows bend round both ends of the slot, and short red electric field arrows cross the gap.">
</div>

<div v-click="1" class="say small text-center" mt-2>

The current flows round the slot. This produces a time-varying voltage across the slot, which <span class="mark">radiates</span>. A longer slot gives a longer current path.

</div>

<!--
Clock 0:29 to 0:33 (4 min).
Do not click until most people have drawn something. Walk round and look; pick two different sketches to show.
Then click. Ask: what if the slot ran the other way, along the current? (Hardly any detour, so far less leakage. But the currents on a real box run in many directions, so we design for the worst case.)
Ask: does it matter how wide the slot is? Much less than its length. That is why a 3 mm cut can leak.
-->

---
layout: video
part: 3
video: /videos/part3/P3-32-SlotLeakage-Blender.mp4
vtitle: Slot radiation at resonance
---

<div class="eyebrow">Apertures · When does a slot stop all shielding?</div>

# Slot radiation and resonance

::right::

<div class="label">What to watch</div>

Compare the current with your sketch. Then watch the far side of the wall as the slot gets longer.

<div class="label" mt-6>Resonance</div>

When the slot reaches **half a wavelength** it resonates, and the wall gives no shielding.

$$SE_{\text{slot}} \approx 20\log_{10}\frac{\lambda}{2\,\ell}\ \text{dB}$$

<!--
Clock 0:33 to 0:36 (3 min).
Play once without talking. Then link the formula to the picture: at l = lambda/2 the logarithm is zero. It uses the longest dimension of the opening, not its area, and holds only for l below lambda/2.
Return to the readings: at 2.4 GHz lambda/2 is 6.25 cm, which is why 6 cm was so much worse than 1 cm.
-->

---
part: 3
glow: right
clicks: 2
---

<div class="cues"><span class="cue calm">Work in pairs · 4 min</span></div>

<div class="eyebrow">Apertures · Is our slot the cause?</div>

# Shielding of the 10 cm slot

<div class="grid grid-cols-[1fr_1.25fr] gap-10 mt-6 items-start">
<div class="try" text-lg>

The enclosure has a **$10\ \text{cm}$** ventilation slot.

**1.** Find $SE_{\text{slot}}$ at $30\ \text{MHz}$ and at $1\ \text{GHz}$.

**2.** Replace it with ten $1\ \text{cm}$ holes. What changes at $1\ \text{GHz}$?

**3.** The receiver read $48\ \text{dB}\mu\text{V/m}$ with the enclosure on. If that field came through the slot, what would the **bare board** give at $3\ \text{m}$?

<div class="muted" text-base mt-4>

For $n$ equal holes close together, subtract $10\log_{10} n$.

</div>
</div>
<div class="flex flex-col gap-4">
<div v-click="1" class="dcheck" style="margin-top: 0">

$$
\begin{aligned}
30\ \text{MHz},\ \lambda = 10\ \text{m}: &\quad 20\log_{10}\tfrac{10}{0.2} = \mathbf{34\ dB}\\[6pt]
1\ \text{GHz},\ \lambda = 30\ \text{cm}: &\quad 20\log_{10}\tfrac{30}{20} = \mathbf{3.5\ dB}\\[6pt]
\text{ten holes},\ 1\ \text{GHz}: &\quad 20\log_{10}\tfrac{30}{2} - 10 = \mathbf{13.5\ dB}
\end{aligned}
$$

</div>
<div v-click="2" text-lg>

**3.** $48 + 34 = 82\ \text{dB}\mu\text{V/m} = 12.6\ \text{mV/m}$, which is **126 times** the limit. A board this small is unlikely to radiate that much at $30\ \text{MHz}$, so the slot is **probably not the cause**.

At $1\ \text{GHz}$ the same slot would limit the shielding.

</div>
</div>
</div>

<div class="reading mt-3">

**Reading:** Paul et al. (3rd ed.) Ch. 10 §10.5; Ott (2009) §6.10.

</div>

<!--
Clock 0:36 to 0:43 (7 min): 4 in pairs, 3 together.
At 1 GHz the wall offers far more than 650 dB and the slot 3.5 dB, so the opening sets the shielding.
Part 3 uses the shielding figure backwards, from the outside field to the source. For you, not for the class yet: a 15 cm trace carrying 10 mA with no return path nearby gives about 80 dBuV/m at 30 MHz and 3 m. With its return current 1.6 mm below, it gives about 20. Lecture 9 derives the formula.
Be honest about the estimate. lambda/2l treats the slot alone in a plane wave. Close to a source inside a small box at 30 MHz it is only a rough guide, so say "unlikely", not "impossible".
The ten holes let the same air through. Common slip: using the slot's width or area.
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue calm">Think · 1 min</span></div>

<div class="eyebrow">Near fields · And the motor at low frequency?</div>

# Magnetic shielding at 100 Hz

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-4 items-center">
<div>
<img :src="'figures/lecture6/se-two.svg'" class="fig" style="height: 300px" alt="Shielding of 0.5 mm copper against frequency from 100 Hz to 1 MHz. For a plane wave it stays above 134 dB. For a magnetic source 10 cm away it is about 6 dB at 100 Hz and rises to 120 dB at 1 MHz.">
<div class="footnote text-center mt-1">

$0.5\ \text{mm}$ copper, no openings, source $10\ \text{cm}$ away

</div>
</div>
<div text-lg>

At $100\ \text{Hz}$ this sheet reduces the magnetic field of a motor by only about $6\ \text{dB}$. **Which loss is small: reflection, absorption, or both?**

<div v-click="1" class="mt-4">

**Both.** The sheet is $0.08$ skin depths thick, so $A < 1\ \text{dB}$. Near a coil, $E/H$ is very small:

$$Z_w \approx \omega\mu_0 r = 0.08\ \text{m}\Omega,\ \text{not}\ 377\ \Omega$$

The mismatch is small, so little is reflected. **Steel** helps, because its high $\mu_r$ draws the flux into the metal.

</div>
</div>
</div>

<div class="reading mt-3">

**Reading:** Paul et al. (3rd ed.) Ch. 10 §10.3–10.4; Ott (2009) §6.8.

</div>

<!--
Clock 0:43 to 0:47 (4 min).
Link back to Lecture 2: magnetic field lines always close, so they cannot be made to end on a wall as electric field lines can.
Numbers at 100 Hz, copper, r = 10 cm: delta = 6.6 mm, |eta_s| = 3.7 micro-ohm, Zw = 79 micro-ohm. R is about 15 dB, A = 0.7 dB, and re-reflection B takes back about 9 dB, leaving about 6 dB. This uses magnitudes only; keeping the phase of Zw gives nearer 4 dB. The point does not change.
This is the field that reaches the sensor lead of Lecture 2, not the 30 MHz failure.
-->

---
class: tone-panel
part: 3
glow: right
clicks: 2
---

<div class="cues"><span class="cue ">Vote by hand</span></div>

<div class="eyebrow">Summary</div>

# Summary: possible routes

<div class="compact mt-4">

| Route at $30\ \text{MHz}$ | Shielding | Verdict |
|---|---|---|
| **Through the $1\ \text{mm}$ wall** | About $650\ \text{dB}$ | Ruled out |
| **Through the $10\ \text{cm}$ slot** | About $34\ \text{dB}$ | Unlikely: the board would need $126$ times the limit |
| **Currents on the circuit board** | Not calculated yet | Open |
| **Currents on the leads and the USB cable** | Not calculated yet | Open |

</div>

<div v-click="1" class="say small mt-6 text-center">

Two routes are open. <span class="mark">Which would you test next, and what would you measure?</span>

</div>

<div v-click="2" class="mt-5 text-center" text-lg>

**You can now** calculate the shielding of a wall and of an opening, and use the result to rule a route out.

</div>

<div class="reading mt-5">

**Before Lecture 7:** Tutorial 1, and the review question after the closing slide. **Reading:** Paul et al. (3rd ed.) App. B §B.3, pp. 720–724, Ch. 10 §10.1–10.5, pp. 557–590; Ott (2009) §6.10–6.17.

</div>

<!--
Clock 0:47 to 0:49 (2 min).
Go back to the list from the start and put the verdict beside each route. How many changed their mind?
Then the vote: one minute with a neighbour, then hands up for the board or for the leads and the cable. Accept both. Ask one person on each side for the measurement they would make. Good answers: probe the board with the enclosure open; disconnect a lead and measure again.
Do not say which side is right. We take the board first, because we designed it and know its current.
The slot matters again near 1.5 GHz, where 10 cm is half a wavelength.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 6 · The next question</div>

<h1 class="cv-title">Where does the <span>return current</span> of a trace flow?</h1>

<div class="cv-sub">Lecture 7: boundary value problems, after Tutorial 1</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
A hint if they want one: the circuit diagram shows only a ground symbol.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam practice · Section B (10 marks)</span></div>

<div class="eyebrow">After the lecture · Self-check</div>

# Review question: lid seam

<div class="try mt-3" text-base>

A $t = 0.5\ \text{mm}$ copper enclosure ($\sigma = 5.8\times 10^7\ \text{S/m}$) has $\delta = 66\ \mu\text{m}$ and $|\eta_s| = 0.37\ \text{m}\Omega$ at $1\ \text{MHz}$. **(a)** Compute the solid-wall plane-wave $SE = R + A + B$ at $1\ \text{MHz}$. *(5 marks)* **(b)** A $5\ \text{cm}$ gasketless lid seam is tested at $600\ \text{MHz}$ ($\lambda = 50\ \text{cm}$): find $SE_{\text{slot}}$, and recalculate if screws divide it into five $1\ \text{cm}$ gaps. *(5 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$R = 20\log_{10}\!\left(\frac{377}{4\times 3.7\times 10^{-4}}\right) = \mathbf{108\ \text{dB}}, \quad A = 8.686\,\frac{500}{66} = \mathbf{65.8\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) Solid wall ($1\ \text{MHz}$):** $A \gg 10\ \text{dB} \Rightarrow B \approx 0$; total $SE = \mathbf{174\ \text{dB}}$ *(5 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$SE_{\text{slot}} = 20\log_{10}\!\left(\frac{50\ \text{cm}}{2\times 5\ \text{cm}}\right) = 20\log_{10}(5) = \mathbf{14.0\ \text{dB}}$$

</div>
<div class="dwhy">

**(b) Single $5\ \text{cm}$ seam at $600\ \text{MHz}$:** collapses shielding to $14\ \text{dB}$ *(2 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**Five $1\ \text{cm}$ gaps:** $SE = 20\log_{10}\!\left(\dfrac{50}{2\times 1}\right) - 10\log_{10}(5) = 28.0 - 7.0 = \mathbf{21.0\ \text{dB}}$ *(3 marks)*. **Examiner's tip:** always state explicitly *why* you set $B \approx 0$ ($A \gtrsim 10\ \text{dB}$) to earn the full method mark.

</div>
</div>

<!--
Not part of the 50 minutes. For students to do after the lecture.
-->

---
part: 3
glow: bottom
---

<div class="eyebrow">Backup · Live notebook</div>

# Shielding of a sheet with a slot

<Notebook name="l6_shielding_budget" params="t=1000&slot=100&f=3e7" poster="l6_shielding_budget-l6" title="Shielding effectiveness of 1 mm aluminium with a 10 cm slot" />

<!--
Not part of the 50 minutes.
For questions, for a lecture that ends early, or for students at home.
It opens with the enclosure of this lecture: 1 mm of aluminium, a 10 cm slot, read at 30 MHz. The slot gives 34 dB, as calculated. Move the readout to 1 GHz: 3.5 dB. Change the slot to 10 mm and read again.
Then remove the slot, change to a magnetic source at 10 cm and read at 10 kHz: the reflection loss almost disappears. Steel recovers the shielding through absorption.
Click into the notebook to use it. PageDown and PageUp still change slides, and Escape returns to the slides. Python starts one slide earlier. The first start needs the internet and takes 10 to 20 seconds. Without internet: marimo run notebooks/l6_shielding_budget.py on the lecture PC.
-->

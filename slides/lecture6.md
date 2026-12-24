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
OUTLINE (50 minutes). The whole lecture answers one design question: does this enclosure give enough shielding at 30 MHz?

- 0:00 to 0:06  The test, the result, and the enclosure.
- 0:06 to 0:15  Reflection and transmission at a boundary; 3D video; glass exercise.
- 0:15 to 0:23  Shielding effectiveness of a continuous sheet: 650 dB in theory.
- 0:23 to 0:29  Experiment: slot length and leakage.
- 0:29 to 0:36  Surface current around a slot; slot resonance.
- 0:36 to 0:43  Exercise: the 10 cm ventilation slot.
- 0:43 to 0:48  Low-frequency magnetic fields.
- 0:48 to 0:50  Summary and link to Lecture 7.

The product is a teaching example; say so. The numbers are calculated from the models in the course.
If time runs short, skip step 2 of the slot exercise (the ten holes). Keep the sketching task.
-->

---
glow: right
---

<div class="eyebrow">Problem · Test method</div>

# Radiated emissions measurement

<div class="grid grid-cols-[1.18fr_1fr] gap-6 mt-1 items-center">
<div>
<img :src="'figures/lecture1/chamber.svg'" class="fig" style="height: 352px" alt="Cutaway 3D view of a semi-anechoic chamber. Grey absorber wedges cover the walls and the ceiling, and the floor is metal. The product stands on a wooden table, 0.8 metres high, on a turntable. Three metres away a test antenna on a mast can move between 1 and 4 metres. The radiated electric field reaches it directly and by reflection from the floor. A cable goes to the receiver.">
</div>
<div class="math" text-base>

Every electronic product radiates. Before it can be sold, its field must be **below a legal limit**.

The receiver sweeps from $30\ \text{MHz}$ to $1\ \text{GHz}$ and records $E$ at each frequency:

$$E_{\text{dB}\mu\text{V/m}} = 20\log_{10}\frac{E}{1\ \mu\text{V/m}}$$

The product **rotates** and the antenna **moves in height**, because the direct wave and the wave reflected by the floor add with a phase that depends on position. The largest reading counts.

The limit protects radio receivers nearby.

</div>
</div>

<div class="reading mt-3">

**Reading:** Paul et al. (3rd ed.) Ch. 1 §1.3 and Ch. 2 §2.1.6; Ott (2009) Ch. 1.

</div>

<!--
Clock 0:00 to 0:02 (2 min).
The product is tested in normal operation with its cables connected. The table turns and the antenna moves in height to find the largest reading.
Radiated limits start at 30 MHz. Below that, regulators limit the noise conducted along the mains cable.
UK and EU: a product must meet the EMC Regulations or the EMC Directive before it goes on the market, and meeting these limits is the usual way to show it.
-->

---
glow: left
clicks: 1
---

<div class="eyebrow">Problem · Measurement</div>

# Emissions spectrum of the motor controller

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-4 items-center">
<div>
<img :src="'figures/lecture6/emission-scan.svg'" class="fig" style="height: 325px" alt="Emission scan from 30 MHz to 1 GHz at 3 metres. The limit line is 40 decibel microvolts per metre up to 230 MHz and 47 above. The peak at 30 MHz reaches 48, which is 8 decibels over. All other peaks are below the limit.">
<div class="footnote text-center">

Example scan. Limit: CISPR 32 Class B (residential) at $3\ \text{m}$.

</div>
</div>
<div>

| At $30\ \text{MHz}$ | $\text{dB}\mu\text{V/m}$ | $\mu\text{V/m}$ |
|---|---|---|
| Limit | $40$ | $100$ |
| Measured | $48$ | $251$ |

<div v-click="1" text-lg class="mt-5">

- $8\ \text{dB}$ over means a field **2.5 times** the limit, since $10^{8/20} = 2.5$.
- The board has a $10\ \text{MHz}$ clock. $30\ \text{MHz}$ is its **third harmonic**.
- The product cannot be sold until this peak falls by **at least $8\ \text{dB}$**.

</div>
</div>
</div>

<!--
Clock 0:02 to 0:04 (2 min).
Before the click, ask: how many times too strong is the field? Many will say 8.
In power terms 8 dB is a factor of 6.3. The limit is on the field, so use 20 log.
251 uV/m is a very small field: the router of Lecture 4 gives over 0.5 V/m at the same distance. The limit exists because radio receivers work with fields this small.
The scan is calculated for teaching and is not a real measurement. Designers normally ask for about 6 dB of margin as well, so 14 dB of improvement is a sensible target.
-->

---
glow: right
---

<div class="cues"><span class="cue calm">On your own · 2 min</span></div>

<div class="eyebrow">Problem · The enclosure</div>

# The enclosure under test

<div class="grid grid-cols-[1.35fr_1fr] gap-10 mt-5 items-center">
<div>
<img :src="'figures/lecture6/case-box.svg'" class="fig" style="height: 300px" alt="Cross-section of the product: an aluminium enclosure with 1 mm walls and a 10 cm ventilation slot. Inside, a circuit board carries a 10 MHz clock, a motor driver and a 2.4 GHz radio. A motor lead and a sensor lead leave on the left, and there is a USB port on the right.">
</div>
<div text-lg>

At $30\ \text{MHz}$ the $1\ \text{mm}$ wall is **64 skin depths** thick (Lecture 5), yet the product still radiates.

<div class="try mt-4">

**1.** List every route by which the $30\ \text{MHz}$ field could leave this enclosure.

**2.** Which one would you calculate first, and why?

</div>

<div class="mt-4">

Today we put a **number in dB** on each route.

</div>
</div>
</div>

<!--
Clock 0:04 to 0:06 (2 min).
Give two quiet minutes, then collect the routes on the board: through the wall, through the slot, out along the leads and the USB cable. Come back to this list in the summary.
Skin depth of aluminium at 30 MHz, sigma = 3.5e7 S/m: 15.5 um.
-->

---
part: 1
glow: left
clicks: 4
---

<div class="eyebrow">Reflection · Boundary conditions</div>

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

**1. Continuity of tangential $\vec{E}$ and $\vec{H}$ at $z = 0$:** minus sign on $H_r$ because it travels in $-\hat{z}$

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
Clock 0:06 to 0:11 (5 min).
The question before the algebra: nothing in the metal is pushing back, so why does a wave turn round? The boundary must carry one value of E and one value of H, and the two media want different ratios of the two. Walk calmly through the algebra rather than flashing boxed formulas. Point back to Lecture 4's backward-wave sign flip: without that minus sign in H_r = -E_r/eta_1, you would get the wrong formula!
-->

---
layout: video
part: 1
video: /videos/part3/P3-28-ReflectionWall-Blender.mp4
vtitle: Reflection at a metal wall
clicks: 1
---

<div class="eyebrow">Reflection · Perfect conductor, Γ = −1</div>

# Standing wave and surface current

::right::

<div class="label">What to watch</div>

What happens to $\vec{E}$ and $\vec{H}$ **at the wall**, and which way the current flows.

<div v-click="1">

<div class="label" mt-5>At the surface</div>

$$E = E_i + E_r = 0, \qquad H = 2H_i$$

The step in $\vec{H}$ needs a surface current:

$$\vec{J}_s = \hat{n}\times\vec{H}, \qquad |J_s| = 2H_i$$

This current radiates the **reflected wave**.

</div>

<!--
Clock 0:11 to 0:13 (2 min).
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

<div class="eyebrow">Reflection · Exercise</div>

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
Clock 0:13 to 0:15 (2 min).
Most wrong answers are 1/3, which is the field ratio. Then ask: glass is a mismatch of two to one and reflects 11 percent. What mismatch does metal have?
-->

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Shielding · A continuous metal sheet</div>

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
Clock 0:15 to 0:20 (5 min).
Take your time here — students are always surprised by tau_2 ~ 2 (why does the electric field DOUBLE as it leaves metal into air? Because the exit face looks like an open circuit, Gamma_2 ~ +1, so 1 + Gamma_2 ~ 2!). That explains the factor of 4 in R = 20 log10(eta_0 / 4 |eta_s|). The full expression for B is in the Lecture 6 handout.
-->

---
part: 2
glow: right
clicks: 3
---

<div class="eyebrow">Shielding · Worked example</div>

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

<div class="eyebrow">Shielding · Experiment</div>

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

<div class="eyebrow">Apertures · Surface current</div>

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

<div class="eyebrow">Apertures · Slot resonance</div>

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

<div class="eyebrow">Apertures · Exercise</div>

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
Part 3 uses the shielding figure backwards, from the outside field to the source. For scale: a 15 cm trace carrying 10 mA with no return path nearby gives about 80 dBuV/m at 30 MHz and 3 m. With its return current 1.6 mm below, it gives about 20. Lecture 9 derives the formula.
Be honest about the estimate. lambda/2l treats the slot alone in a plane wave. Close to a source inside a small box at 30 MHz it is only a rough guide, so say "unlikely", not "impossible".
The ten holes let the same air through. Common slip: using the slot's width or area.
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue calm">Think · 1 min</span></div>

<div class="eyebrow">Near fields · Magnetic sources</div>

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
Clock 0:43 to 0:48 (5 min).
Link back to Lecture 2: magnetic field lines always close, so they cannot be made to end on a wall as electric field lines can.
Numbers at 100 Hz, copper, r = 10 cm: delta = 6.6 mm, |eta_s| = 3.7 micro-ohm, Zw = 79 micro-ohm. R is about 15 dB, A = 0.7 dB, and re-reflection B takes back about 9 dB, leaving about 6 dB. This uses magnitudes only; keeping the phase of Zw gives nearer 4 dB. The point does not change.
This is the field that reaches the sensor lead of Lecture 2, not the 30 MHz failure.
-->

---
class: tone-panel
part: 3
glow: right
clicks: 1
---

<div class="eyebrow">Summary</div>

# Summary: shielding of the enclosure

<div class="compact mt-4">

| Route | Shielding at $30\ \text{MHz}$ | When this route matters |
|---|---|---|
| **Through the $1\ \text{mm}$ wall** | About $650\ \text{dB}$ | Magnetic fields at low frequency, such as $100\ \text{Hz}$ |
| **Through the $10\ \text{cm}$ slot** | About $34\ \text{dB}$ | As $\ell$ approaches $\lambda/2$, which is $1.5\ \text{GHz}$ here |
| **Current on the board** | Lectures 7 and 9 | |
| **Current on the leads and USB cable** | Lecture 10 | |

</div>

<div v-click="1" class="say mt-6 text-center">

The enclosure is probably not what limits this product at $30\ \text{MHz}$.<br>Next: <span class="mark">where does the return current of a trace flow?</span>

</div>

<div class="reading mt-6">

**Before Lecture 7:** Tutorial 1, and the self-check on the next slide. **Reading:** Paul et al. (3rd ed.) §10.1–10.5, pp. 557–590; Ott (2009) §6.10–6.17.

</div>

<!--
Clock 0:48 to 0:50 (2 min).
Go back to the routes the class listed at the start and put the number beside each one.
The board and the cables are not covered by today's calculation: a cable carries its current out through the wall, so the enclosure does not shield it. Lecture 10 calculates that case.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam practice · Section B (10 marks)</span></div>

<div class="eyebrow">Self-check · Solid shield vs lid seam</div>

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
Optional self-check / exam walkthrough slide.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 6</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Tutorial 1, then Lecture 7, boundary value problems</div>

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

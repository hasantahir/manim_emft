---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 6: Reflection and shielding'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 6: normal-incidence reflection and
  transmission, shielding effectiveness SE = R + A + B, slot leakage and low-frequency magnetic
  fields, applied to an enclosure that is 8 dB over a radiated emissions limit.
  Hasan T Abbas, University of Glasgow.
block: 3
text: large
parts: ['Reflection', 'Shielding effectiveness', 'Apertures and near fields']
topics:
  - ["boundary conditions for tangential fields", "reflection and transmission coefficients"]
  - ["reflection loss and absorption loss", "the 1 mm aluminium wall at 30 MHz", "absorption and reflection in a thin film", "leakage through a slot"]
  - ["slot resonance", "design of a ventilation opening", "low-frequency magnetic fields", "emission paths of the enclosure"]
board: "the reflection coefficient, and the shielding of the aluminium wall."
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

<h1 class="cv-title">Is a metal enclosure a complete shield?</h1>

<div class="cv-sub">Lecture 6: Reflection and shielding</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering, University of Glasgow<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The example of this lecture is the shielding of the aluminium enclosure and its ventilation slot at 30 MHz.
- 0:00 to 0:03  Learning outcomes, outline and introduction.
- 0:03 to 0:13  Part 1, Reflection: Boundary conditions for tangential fields; reflection and transmission coefficients.
- 0:13 to 0:32  Part 2, Shielding effectiveness: Reflection loss and absorption loss; the 1 mm aluminium wall at 30 MHz; absorption and reflection in a thin film; leakage through a slot.
- 0:32 to 0:49  Part 3, Apertures and near fields: Slot resonance; design of a ventilation opening; low-frequency magnetic fields; emission paths of the enclosure.
- 0:49 to 0:50  Next lecture, and questions.
On the board: the reflection coefficient, and the shielding of the aluminium wall. The sheet "Board notes" has the lines to write.
The product is a teaching example; say so. The numbers are calculated from the models in the course.
Lectures 7 and 9 calculate the board, and Lecture 10 calculates the cables.
Two parts of this lecture have no single answer: the discussion of the thin film, and the design of the ventilation opening. Let students speak first, and ask for the calculation behind each statement.
If time runs short, leave the slide on low-frequency magnetic fields for the handout. Keep the discussion and the design task.
The extra exercises, the review question and the live notebook come after the closing slide and are not part of the 50 minutes.
-->

---
glow: left
---

# Learning outcomes

After this lecture you will be able to:

<div class="outcomes">

- Derive the reflection and transmission coefficients at normal incidence
- Calculate the shielding of a metal sheet, and use it to examine a published result
- Design an opening for a required shielding, and state the assumptions
- Explain why low-frequency magnetic fields are difficult to shield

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
class: task
---

<div class="task-note">On your own, 2 minutes</div>

# Emission paths of the enclosure

<div class="grid grid-cols-[1.35fr_1fr] gap-10 mt-5 items-center">
<Routes :list="false" />
<div>
<div class="try" text-xl>

**1.** List every path by which a $30\ \text{MHz}$ field can leave the enclosure.

**2.** Write down the path that you expect to be the largest.

</div>
<div class="mt-6 muted" text-lg>

**Known so far:** the field is $8\ \text{dB}$ above the limit, and the aluminium wall is $64$ skin depths thick.

</div>
</div>
</div>

<!--
Clock 0:01 to 0:03 (2 min).
Ask first what we have calculated for this product: the third harmonic of the clock is 8 dB over the limit, slower edges give 5.5 dB, the radiated power is 19 nW, and the wall is 64 skin depths thick.
Give a quiet minute, then collect the paths on the board: through the wall, through the slot, currents on the board, and any conductor that passes through the wall. Leave the list there. The summary slide returns to it.
This lecture calculates paths 1 and 2; Lectures 7, 9 and 10 calculate paths 3 and 4.
Ask students to write one reason beside their choice. The comparison with the calculation at the end is the learning step. There is no need for a correct answer now.
-->

---
layout: section
part: 1
colour: cyan
chrome: false
---

# Reflection

<!--
Section slide, a few seconds. What happens to a wave at the surface of a metal.
-->

---
part: 1
glow: right
clicks: 3
---

# Boundary conditions for tangential fields

<div class="grid grid-cols-[1.15fr_1fr] gap-9 mt-3 items-center">
<ThinLoop :clicks="$clicks" />
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$(E_{1t} - E_{2t})\,\Delta\ell = -\frac{\partial \Phi}{\partial t} \to 0$$

</div>
<div class="dwhy">

**Faraday:** no flux is left inside the thin loop

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$(H_{1t} - H_{2t})\,\Delta\ell = J_s\,\Delta\ell$$

</div>
<div class="dwhy">

**Ampère:** only a current in the surface is left, $J_s$ in $\text{A/m}$

</div>
</div>
</div>
</div>

<div v-click="3" class="compact mt-3">

| | Electric field | Magnetic field |
|---|---|---|
| **Real materials** (no surface current) | $E_{1t} = E_{2t}$ | $H_{1t} = H_{2t}$ |
| **Perfect conductor** | $E_t = 0$ | $\vec{J}_s = \hat{n}\times\vec{H}$ |

</div>

<!--
Clock 0:03 to 0:06 (3 min).
Start from the physical situation: a wave arrives at a wall. Ask which field components are the same on both sides.
Tangential means parallel to the surface. At the surface the fields can jump, so we cannot use derivatives there. This is why we return to the integral laws of Lecture 2.
First click: the Faraday loop becomes flat and its flux disappears. Before the second click, ask: what is still inside the Ampère loop when it is flat?
In a real metal the current flows within a few skin depths and not in a sheet of zero thickness, so H is continuous at the surface itself. The perfect conductor is the limit in which the skin depth goes to zero.
The conditions for the normal components follow in Lecture 7, where charge on the metal matters.
Reading: Paul et al. App. B, section B.3, pp. 720 to 724.
-->

---
part: 1
glow: left
clicks: 5
---

# Reflection and transmission coefficients

<div class="grid grid-cols-[540px_1fr] gap-8 mt-1 items-start">
<Live6 name="reflect" :step="Math.max(0, [0, 0, 1, 1, 2, 3][$clicks] ?? 3)" :height="340" alt="An incident wave meets the surface of a second medium. With equal impedances there is no reflected wave. For a circuit board the reflected wave has about one third of the amplitude, and the transmitted wave is shorter. For a metal, the reflected wave is as large as the incident one with the opposite sign. Together they form a standing wave, with no field at the metal." />
<div class="math">

**Both fields are continuous at $z = 0$:**

$$E_{i0} + E_{r0} = E_{t0}$$

<div v-click="1">

$$\frac{E_{i0} - E_{r0}}{\eta_1} = \frac{E_{t0}}{\eta_2}$$

</div>
<div v-click="2" class="dcheck mt-2">

$$\Gamma \equiv \frac{E_{r0}}{E_{i0}} = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}$$

</div>
<div v-click="3" class="mt-2">

$$\tau \equiv \frac{E_{t0}}{E_{i0}} = 1 + \Gamma$$

The reflected fraction of the **power** is $|\Gamma|^2$.

</div>
</div>
</div>

<div class="grid grid-cols-2 gap-9 mt-1">
<div v-click="4">

**Metal,** $\eta_2 \to 0$: $\Gamma = -1$. All of the wave is reflected.

</div>
<div v-click="5">

**Both waves together** are a standing wave. At the metal, $E = 0$.

</div>
</div>

<!--
Clock 0:06 to 0:13 (7 min).
Before the algebra, give the physical reason for the reflected wave. The surface allows only one value of E and one value of H, and the two media need different ratios of the two. A third wave, the reflected one, makes both possible.
On the board (5 min): draw the boundary with the three waves, and mark E and H on each. (1) The two conditions at z = 0. The backward wave has the opposite sign of H (Lecture 4), hence the minus sign. (2) Multiply the second one by eta1 eta2, remove E_t0 and collect the terms in E_r0. (3) tau = 1 + Gamma. Every line is on a slide after the closing slide.
Both fields of a wave at normal incidence are parallel to the surface, so both rules of the last slide apply directly.
The figure (2 min). Step 0: equal impedances, no reflected wave. Click 2: a circuit board, the ratio is 0.48. Click 4: a metal. Click 5: the incident and the reflected wave in one place: a standing wave. E is zero at the metal, and H is doubled there.
With the slider: when is the reflected wave upside down? For every ratio below 1. Above 1 it has the same sign as the incident wave.
Quick check before click 4: glass has eta2 = 188.5 ohm. Which share of the power does it reflect? (Gamma = -1/3, so 1/9.) The full exercise is after the closing slide.
Check of the power: |Gamma| squared + (eta1/eta2) |tau| squared = 1.
-->

---
layout: section
part: 2
colour: yellow
chrome: false
---

# Shielding effectiveness

<!--
Section slide, a few seconds. Reflection and absorption together, for a wall without openings.
-->

---
part: 2
glow: left
clicks: 3
---

# Shielding effectiveness of a metal sheet

<div class="grid grid-cols-[540px_1fr] gap-8 mt-1 items-start">
<Live6 name="shield" :step="Math.min(2, $clicks)" :height="345" alt="The level of the electric field in decibels as a red line that runs through a block of 1 millimetre of aluminium. At the first face the level drops by the reflection loss R. Inside the metal it falls further by the absorption loss A. At 1 megahertz R is 106 decibels and A is 102 decibels." />
<div class="math">

**How much of the field passes?**

<div v-click="1" class="mt-2">

**Reflection:** $|\eta_s| \ll \eta_0$, so almost nothing enters the metal.

$$R = 20\log_{10}\frac{\eta_0}{4\,|\eta_s|}$$

</div>
<div v-click="2" class="mt-2">

**Absorption:** inside, the field falls as $e^{-t/\delta}$.

$$A = 8.686\,\frac{t}{\delta}$$

</div>
<div v-click="3" class="dcheck mt-3">

**$SE = R + A$.** Two factors of the field become two terms in decibels.

</div>
</div>
</div>

<!--
Clock 0:13 to 0:17 (4 min).
This is the calculation of the last slides, used twice: once at each face. Every line is on a slide after the closing slide.
Click 1: the drop at the face. The factor 4 comes from both faces: tau_1 is about 2 eta_s / eta_0, and tau_2 is about 2. It is not obvious that the electric field doubles as it leaves the metal. For the wave inside the metal, the air looks like an open circuit: Gamma_2 is close to +1, so 1 + Gamma_2 is close to 2. The figure shows both drops together at the first face.
Click 2: the slope inside is 8.686 dB for each skin depth.
With the slider: at which frequency are both losses equal? About 1 MHz for this sheet. Below it R is larger, and above it A is larger. R falls slowly with the frequency, and A grows with its square root.
Neglected term: multiple reflections inside the wall add a third term B, so SE = R + A + B. Once A exceeds about 10 dB, B is about 0. The full expression for B is in the Lecture 6 handout. At 100 Hz, A is below 1 dB, and the sum in the figure is therefore too large; a later slide returns to low frequencies.
-->

---
part: 2
glow: right
clicks: 3
---

# Worked example: 1 mm of aluminium at 30 MHz

<div class="grid grid-cols-[430px_1fr] gap-9 mt-1 items-start">
<Live6 name="shield" :step="$clicks >= 2 ? 3 : 0" bare small :height="335" alt="The level of the field on its way through the sheet at 30 megahertz: a drop of 91 decibels at the face, and a further 559 decibels inside the metal." />
<div>

<div class="muted" text-base>

Aluminium, $t = 1\ \text{mm}$, $\sigma = 3.5\times 10^7\ \text{S/m}$, $\mu_r = 1$

</div>
<div class="deriv stack mt-2">
<div v-click="1" class="dstep">
<div class="dmath">

$$\delta = \frac{1}{\sqrt{\pi f\mu_0\sigma}} = 15.5\ \mu\text{m}, \qquad |\eta_s| = \frac{\sqrt{2}}{\sigma\delta} = 2.6\ \text{m}\Omega$$

</div>
<div class="dwhy">

**1. At $30\ \text{MHz}$:** $377\ \Omega$ in air, a few milliohms in the metal

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\begin{aligned} R &= 20\log_{10}\frac{377}{4(2.6\times 10^{-3})} = 91\ \text{dB}\\[4pt] A &= 8.686\,\frac{1000}{15.5} \approx 560\ \text{dB} \end{aligned}$$

</div>
<div class="dwhy">

**2. Losses**

</div>
</div>
</div>
</div>
</div>

<div v-click="3" class="dcheck mt-2">

**Total:** $SE = R + A =$ $650\ \text{dB}$. This result assumes an infinite flat sheet without openings and an incident plane wave.

</div>

<!--
Clock 0:17 to 0:20 (3 min).
On the board (3 min): calculate this example with the class. A is known from Lecture 5; students calculate |eta_s|, and you write R and the sum. Click after each line to compare.
650 dB is a field ratio of about 10 to the 32, far beyond any measurement range.
Ask students to name the assumptions behind it before you read them out. The experiment after the discussion tests the assumption of no openings.
If asked about the near field: the noise source is close to the wall, so the plane-wave R is not strictly right. For a magnetic source 10 cm away the wave impedance is about 24 ohm and R drops by 24 dB. The metal is still over 600 dB.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

<div class="task-note">In pairs, 3 minutes</div>

# Discussion: absorption and reflection in a thin film

<div class="grid grid-cols-[1fr_1.12fr] gap-11 mt-4 items-start">
<div text-lg>

A film of $\text{Ti}_3\text{C}_2\text{T}_x$, a two-dimensional material, is $45\ \mu\text{m}$ thick and has $\sigma = 4.6\times 10^5\ \text{S/m}$. Its measured shielding near $10\ \text{GHz}$ is $92\ \text{dB}$.

**1.** At $10\ \text{GHz}$, $\delta = 7.4\ \mu\text{m}$ and $|\eta_s| = 0.41\ \Omega$. Calculate $R$ and $A$.

<div v-click="1" class="ans">

$$\begin{aligned} R &= 20\log_{10}\frac{377}{4(0.41)} = 47\ \text{dB}\\[6pt] A &= 8.686\,\frac{45}{7.4} = 53\ \text{dB} \end{aligned}$$

</div>
</div>
<div text-lg>

**2.** Two readers describe the result.

**Reader A:** $A$ is larger than $R$, so the film absorbs most of the wave.

**Reader B:** The film reflects most of the wave.

Which statement can you support? Write your **claim**, a **calculation** that supports it, and one **assumption**.

</div>
</div>

<div class="footnote mt-6">

Film data: F. Shahzad et al., *Science* 353, 1137 (2016)

</div>

<!--
Clock 0:20 to 0:24 (4 min): 3 in pairs, 1 to collect the claims.
Say why this matters: papers and data sheets often give R and A, and an engineer has to know what the two numbers mean.
First click after about one minute, when most pairs have R and A. Both readers accept these two numbers.
Collect one argument for each statement before the next slide. Ask for the calculation, not for a vote. A useful question for both sides: "largest of what: decibels, or power?"
Students who need a start: how much power does the film reflect? The formula for Gamma is on the board.
The frequency range of the measurement was 8.2 to 12.4 GHz. MXene is pronounced "max-een"; T stands for the surface groups that remain after the etching.
If you wish, lead in with your own work on two-dimensional materials.
-->

---
part: 2
glow: right
clicks: 2
---

# Reflected and absorbed power of the thin film

<div class="grid grid-cols-[1fr_1.12fr] gap-11 mt-3 items-center">
<div>
<img :src="'figures/lecture6/film-power.svg'" class="fig" style="height: 240px" alt="A film 45 micrometres thick. Of the incident power, 99.7 percent is reflected at the first face and 0.3 percent enters the film. About ten to the minus eight percent passes through.">
<div class="footnote mt-4">

This misunderstanding is common: A. A. Isari et al., *Adv. Mater.*, 2310683 (2024)

</div>
</div>
<div text-base>

$$1 - |\Gamma|^2 \approx \frac{4\operatorname{Re}\eta_s}{\eta_0} = \frac{4(0.29)}{377} = 0.3\,\%$$

The calculation supports **Reader B**. $R$ and $A$ are factors of the transmitted field in decibels. They are **not** fractions of the power.

<div v-click="1" class="mt-3">

**For a design:** the reflected wave stays inside the enclosure. A reflecting shield does not remove its energy.

</div>
<div v-click="2" class="mt-3">

**Open point:** the sheet formula gives $100\ \text{dB}$, and the measurement gave $92\ \text{dB}$. Suggest one reason, and a measurement that would test it.

</div>
</div>
</div>

<!--
Clock 0:24 to 0:26 (2 min).
Return to both statements. The numbers of Reader A are right; the step from "A is larger" to "absorbs most of the wave" is the part that the calculation does not support.
The approximation: Gamma = (eta_s - eta_0)/(eta_s + eta_0) with |eta_s| much smaller than eta_0. Re(eta_s) = 1/(sigma delta) = 0.29 ohm.
Isari and co-authors review the field and report that many papers make the step of Reader A.
Open point, no single answer. The formula assumes a uniform, flat, solid sheet with the direct-current conductivity. Possible reasons: flakes and gaps in the film, uneven thickness, a lower conductivity at 10 GHz, a leak at the edge of the sample holder, or the noise floor of the analyser. Possible tests: repeat with thicker films, change the holder, measure a metal foil of known thickness.
The paper names multiple reflections between the flakes as a second reason for the high value. The handout compares this explanation with the sheet formula, also for a film of 2.5 um.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

# Experiment: leakage through a slot

<div class="mt-5">

A $2.4\ \text{GHz}$ transmitter is inside a metal box, and a phone outside reads its signal. We uncover a slot, $3\ \text{mm}$ wide, in steps.

</div>

<div class="grid grid-cols-[1.3fr_1fr] gap-12 mt-7 items-start">
<div>
<div class="label">Which step increases the signal most?</div>

<Predict class="mt-3" :mono="false" :options="['Opening the first 1 cm', 'Going from 1 cm to 6 cm', 'Neither: it is too narrow']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div class="try" text-lg>

**Record three readings**

Taped shut: ______ dBm

$1\ \text{cm}$ open: ______ dBm

$6\ \text{cm}$ open: ______ dBm

</div>
</div>

<!--
Clock 0:26 to 0:32 (6 min).
Poll first (1 min). If 30 to 70 percent choose B, give a minute with a neighbour and repeat the poll. Then run the demo and have students write down the three readings.
Kit: Hammond 1590DE diecast aluminium box with a 6 cm x 3 mm slot milled in the lid, under conductive copper tape, and the lid seam taped all round; battery ESP32 advertising over BLE inside; phone with a BLE scanner app on the visualiser. File the cut edges.
REHEARSE THIS FIRST. Readings wander by several dB, so average a few and keep the box and the phone still. The simple estimate gives 16 dB of shielding at 1 cm and almost none at 6 cm, but the tape, the lid seam and reflections in the room all matter. If the taped box still leaks, use it for discussion: ask where else it is open.
If the readings differ from the poll answer, discuss the possible reasons.
The next slide explains the result. The box and the metal are the same in all three readings; only the length of the slot changes.
-->

---
layout: section
part: 3
colour: green
chrome: false
---

# Apertures and near fields

<!--
Section slide, a few seconds. What the openings change, and fields close to a source.
-->

---
part: 3
glow: right
clicks: 2
---

# Slot resonance

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-start">
<Live6 name="slot" :step="$clicks" :height="365" alt="A metal wall with a slot across the direction of the current, at 1 GHz. Round a slot of 1 centimetre the current hardly changes. Round a slot of 10 centimetres the current flows past both ends, where it is concentrated, and red arrows show an electric field across the slot. At 15 centimetres, half a wavelength, the wall gives no shielding." />
<div class="math">

The current in the wall flows **round** the slot. The voltage across the slot radiates.

$$SE_{\text{slot}} \approx 20\log_{10}\frac{\lambda}{2\,\ell}\ \text{dB}$$

<div v-click="1" class="mt-4">

**Our $10\ \text{cm}$ slot:** $34\ \text{dB}$ at $30\ \text{MHz}$, but only $3.5\ \text{dB}$ at $1\ \text{GHz}$.

</div>
<div v-click="2" class="mt-4">

**Resonance:** a slot of **half a wavelength** gives no shielding at all.

</div>
</div>
</div>

<!--
Clock 0:32 to 0:34 (2 min).
Ask students to follow the current at the two ends of the slot. The width of the slot hardly matters: the current has to go round its length.
The figure shows a frequency of 1 GHz, with a wavelength of 30 cm. The slider sets the length of the slot. The current is calculated for a slot that is short compared with the wavelength; its size near resonance is only a sketch.
Then link the formula to the picture: at l = lambda/2 the logarithm is zero. It uses the longest dimension of the opening, not its area, and holds only for l below lambda/2.
Return to the readings: at 2.4 GHz lambda/2 is 6.25 cm, which is why the 6 cm slot leaked much more than the 1 cm slot.
-->

---
part: 3
glow: right
class: task
---

<div class="task-note">Design, in pairs, 4 minutes</div>

# Design task: a ventilation opening

<div class="grid grid-cols-[1.08fr_1fr] gap-11 mt-4 items-start">
<div text-lg>

The slot is $10\ \text{cm}$ long and $3\ \text{mm}$ wide. It lets air through $3\ \text{cm}^2$.

**Design an opening** with the same area for the air and a shielding of at least $30\ \text{dB}$ at $1\ \text{GHz}$ ($\lambda = 30\ \text{cm}$).

For $n$ round holes of diameter $d$ in a wall of thickness $t$:

$$SE \approx 20\log_{10}\frac{\lambda}{2d} \;-\; 10\log_{10} n \;+\; 32\,\frac{t}{d}$$

</div>
<div class="try" text-lg>

**Write down**

**1.** a sketch with dimensions

**2.** the shielding that you calculate

**3.** one disadvantage

**4.** the assumption that you would test first

<div class="mt-6">

**Ways to begin:** change one quantity in the formula, change the direction of the opening, or remove the need for it.

</div>
</div>
</div>

<!--
Clock 0:34 to 0:39 (5 min): 1 to explain, 4 in pairs.
There is no single answer, and that is the point of the task. Accept any design that has a calculation or a clear reason.
The first two terms: one hole, and n holes whose leaked power adds. The last term: a hole that is deeper than it is wide is a waveguide below cut-off, and the field decays along it, 32 dB for each diameter of depth.
Walk round and look for designs that differ. Choose three for the board: one with many small holes, one that uses the depth, and one that needs no formula.
If a pair is stuck: the wall is 1 mm thick. Does it have to be?
Hints on the other two ways. Direction: a slot along the current hardly interrupts it, but on a real box the current flows in many directions. No opening: the wall itself can carry the heat.
-->

---
part: 3
glow: left
clicks: 2
---

# Comparison of designs

<img :src="'figures/lecture6/openings.svg'" class="fig" style="height: 92px" alt="Four walls with the same open area, seen from the front and in section: one long slot, ten round holes, ninety-six small holes, and ten round holes with tubes behind them.">

<div class="rows-ten mt-2">

| | Design with $3\ \text{cm}^2$ of air | $SE$ at $1\ \text{GHz}$ | Disadvantage |
|---|---|---|---|
| **1** | Slot of $10\ \text{cm}$ | $3.5\ \text{dB}$ | Below $30\ \text{dB}$ |
| **2** | Ten holes of $6.2\ \text{mm}$ | $23\ \text{dB}$ | Below $30\ \text{dB}$ |
| **3** | $96$ holes of $2\ \text{mm}$ | $34\ \text{dB}$ | More resistance to the air, and dust |
| **4** | Ten holes of $6.2\ \text{mm}$, $5\ \text{mm}$ deep | $44\ \text{dB}$ | A thicker part |
| **5** | No opening, heat through the wall | Not limited by an opening | A larger wall or a heat sink |

</div>

<div v-click="1" class="mt-3" text-base>

**From the formula:** with this area, a thin wall gives $18\ \text{dB}$ for any hole size. **Depth** adds the rest.

</div>
<div v-click="2" class="mt-2" text-base>

**Measurement:** slot of $6\ \text{cm}$ ______ dBm, divided into six openings ______ dBm. Do the powers add?

</div>

<!--
Clock 0:39 to 0:43 (4 min).
Last minute, on the bench: put five strips of copper tape, 2 mm wide, across the open 6 cm slot of the box. Six openings of about 8 mm remain, with almost the same open area. The formula gives 9 dB less at 2.4 GHz: 20 log(125/17) - 10 log 6 = 9.5 dB, against 0.4 dB for the slot. Press the tape down well, and average a few readings.
Start with the designs on the board, and use the table to compare them. These five are examples, not the answers.
Design 4 has the same holes as design 2. Only the depth changes, by 4 mm, and it adds 21 dB. The honeycomb vents of shielded rooms use the same idea with deeper cells.
First click: with n d^2 fixed, 20 log(lambda/2d) and 10 log n change by the same amount and cancel, which leaves 17.7 dB. Let students check it with two of their own designs.
Second click: the rule is a cautious estimate for small holes. The theory of small apertures (H. A. Bethe, Phys. Rev. 66, 163, 1944) gives a leaked field that falls with the cube of the diameter. A measurement would show which is closer for this wall.
Design 5 is the best shield and the worst answer if the product needs the air inside to move. Requirements decide, not the highest number.
Ask for one sentence of reflection: which part of your design came from the formula, and which part did not?
-->

---
part: 3
glow: left
clicks: 1
class: task
---

<div class="task-note">On your own, 1 minute</div>

# Shielding against low-frequency magnetic fields

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-4 items-center">
<div>
<img :src="'figures/lecture6/se-two.svg'" class="fig" style="height: 300px" alt="Shielding of 0.5 mm copper against frequency from 100 Hz to 1 MHz. For a plane wave it stays above 134 dB. For a magnetic source 10 cm away it is about 4 dB at 100 Hz and rises to 120 dB at 1 MHz.">
<div class="footnote mt-1">

$0.5\ \text{mm}$ copper, no openings, source $10\ \text{cm}$ away

</div>
</div>
<div text-lg>

At $100\ \text{Hz}$ this sheet reduces the magnetic field of a motor by only about $4\ \text{dB}$. **Which loss is small: reflection, absorption, or both?**

<div v-click="1" class="mt-4">

**Both.** The sheet is $0.08$ skin depths thick, so $A < 1\ \text{dB}$. Near a coil, $E/H$ is very small:

$$|Z_w| \approx \omega\mu_0 r = 0.08\ \text{m}\Omega,\ \text{not}\ 377\ \Omega$$

The mismatch is small, so little is reflected. **Steel** helps, because its high $\mu_r$ draws the flux into the metal.

</div>
</div>
</div>

<!--
Clock 0:43 to 0:46 (3 min): 1 on their own, 2 together.
Reading: Paul et al. Ch. 10, sections 10.3 and 10.4; Ott (2009) section 6.8.
Link back to Lecture 2: magnetic field lines always close, so they cannot be made to end on a wall as electric field lines can.
Numbers at 100 Hz, copper, r = 10 cm: delta = 6.6 mm, |eta_s| = 3.7 micro-ohm, Zw = 79 micro-ohm. R is about 15 dB, A = 0.7 dB, and re-reflection B takes back about 12 dB, leaving 3.7 dB. B needs the complex impedance Zw = j omega mu0 r; with magnitudes only, the result would be 6 to 7 dB.
This is the field that reaches the sensor lead of Lecture 2, not the 30 MHz field of the clock.
-->

---
part: 3
glow: right
clicks: 4
class: task
---

# Emission paths after this lecture

<Routes class="mt-4" step :clicks="$clicks" :states="['out', 'unlikely', 'open', 'open']" :notes="['Shielding of about 650 dB', 'Shielding of about 34 dB', 'Lectures 7 and 9', 'Lecture 10']" />

<div class="mt-4" text-lg>

**Path 2:** if the measured $48\ \text{dB}\mu\text{V/m}$ came through the slot, the board alone would give $48 + 34 = 82\ \text{dB}\mu\text{V/m}$, or $126$ times the limit. This is unlikely for a small board.

</div>

<!--
Clock 0:46 to 0:48 (2 min).
One click per path. Ask for the result of the calculation before you show it, and compare it with the list on the board from the start.
Then a minute of reflection: compare the result with the path and the reason that you wrote down at the start. Which result supports your reason, and which one changes it?
The argument for path 2 uses the shielding backwards, from the outside field to the source. It says "unlikely", not "impossible": lambda/2l treats the slot alone in a plane wave, and close to a source inside a small box it is only a rough guide. For you, not for the class yet: the trace with its return gives about 20 dBuV/m (Lecture 9).
Then ask how paths 3 and 4 could be measured. Good answers: probe the board with the enclosure open; disconnect a lead and measure again.
Lecture 7 continues with the board, because we designed it and know its current.
The slot becomes important again near 1.5 GHz, where 10 cm is half a wavelength.
-->

---
part: 3
glow: left
---

# Summary

<div class="answer">

**Is a metal enclosure a complete shield?** No. The wall gives $650\ \text{dB}$, but the slot gives only $34\ \text{dB}$.

</div>

<div class="recap">

| Part | Main result |
|---|---|
| Reflection | $\Gamma = (\eta_2 - \eta_1)/(\eta_2 + \eta_1)$. The reflected fraction of the power is $\lvert\Gamma\rvert^2$. |
| Shielding effectiveness | $SE = R + A$. Both are losses in decibels. A metal reflects almost the whole wave. |
| Apertures and near fields | A slot of length $\ell$ gives $20\log_{10}(\lambda/2\ell)$. Small, deep holes shield better. Thin copper hardly reduces a low-frequency magnetic field. |

</div>

<!--
Clock 0:48 to 0:49 (1 min).
Return to the question in the title of the lecture and ask for the answer. Go through the three rows, then ask which learning outcome needs more practice.
-->

---
layout: end
chrome: false
---

<h1 class="cv-title">Next lecture</h1>

<div class="cv-sub">Lecture 7: Does the return current always take the shortest path?</div>

<div class="cv-by">Boundary value problems, after Tutorial 1</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
-->

---
layout: video
part: 1
video: /videos/part3/P3-28-ReflectionWall-Blender.mp4
vtitle: Reflection at a metal wall
clicks: 1
---

# Reflection from a perfect conductor, Γ = −1

::right::

<div class="label">In the video</div>

What happens to $\vec{E}$ and $\vec{H}$ **at the wall**, and which way the current flows.

<div v-click="1">

<div class="label" mt-5>At the surface</div>

$$E = E_i + E_r = 0, \qquad H = 2H_i$$

The step in $\vec{H}$ is the surface current:

$$\vec{J}_s = \hat{n}\times\vec{H}, \qquad |J_s| = 2H_i$$

This current radiates the **reflected wave**.

</div>

<!--
Not part of the 50 minutes. For students to read at home, or for a lecture that ends early.
Before playing, ask: if E is zero at the wall, is H zero too? Then play once, and click for the results.
The fields are drawn along one line only. In a plane wave they are the same at every point across the wall, which is why the current fills the whole surface.
The current also radiates forwards, into the metal, where it cancels the incident wave. That is how a shield works, and it is why a slot that interrupts this current matters later.
The amplitudes are exact for a perfect conductor. In aluminium at 30 MHz the current flows within a few skin depths, about 0.05 mm.
-->

---
glow: left
clicks: 4
---

# Derivation: reflection and transmission coefficients

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture6/reflection.svg'" class="fig" style="height: 215px" alt="Normal-incidence plane wave at z = 0 between medium 1 (eta_1) and medium 2 (eta_2), showing incident, reflected (inverted H), and transmitted waves.">
<div v-click="4" class="dcheck mt-2.5">

**Check three cases:**
- Matched, $\eta_2 = \eta_1$: $\Gamma = 0$
- Perfect conductor, $\eta_2 \to 0$: $\Gamma = -1$
- Power: $|\Gamma|^2 + \frac{\eta_1}{\eta_2}|\tau|^2 = 1$

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$E_{i0} + E_{r0} = E_{t0}, \qquad \frac{E_{i0} - E_{r0}}{\eta_1} = \frac{E_{t0}}{\eta_2}$$

</div>
<div class="dwhy">

**1. Both fields are continuous at $z = 0$:** the reflected wave travels in $-\hat{z}$, hence the minus sign

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\eta_2(E_{i0} - E_{r0}) = \eta_1(E_{i0} + E_{r0}) \;\implies\; \Gamma \equiv \frac{E_{r0}}{E_{i0}} = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}$$

</div>
<div class="dwhy">

**2. Eliminate $E_{t0}$:** the reflection coefficient $\Gamma$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\tau \equiv \frac{E_{t0}}{E_{i0}} = 1 + \Gamma = \frac{2\eta_2}{\eta_1 + \eta_2}$$

</div>
<div class="dwhy">

**3. Substitute back:** the reflected fraction of the power is $|\Gamma|^2$

</div>
</div>
</div>
</div>

<!--
Backup: every line of the board, for a question or for revision.
Line 1: E and H are parallel to the surface, so both are continuous. Line 2: multiply the second condition by eta1 eta2, and use the first one to remove E_t0. Line 3: put Gamma into the first condition.
-->

---
part: 1
glow: right
clicks: 1
class: task
---

# Exercise: reflection from glass

<div mt-5>

A plane wave in air arrives at glass with $\varepsilon_r = 4$, $\mu_r = 1$, at normal incidence. What fraction of its power is reflected?

</div>

<div class="grid grid-cols-[1fr_1.9fr] gap-10 mt-5 items-start">
  <Predict :options="['1/3', '1/9', '4/9', '2/3']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-base>

$\eta_2 = 377/\sqrt{4} = 188.5\ \Omega$, so $\Gamma = \dfrac{188.5 - 377}{188.5 + 377} = -\dfrac{1}{3}$

$\Gamma$ is a ratio of **fields**. The power ratio is $|\Gamma|^2 = 1/9$, about $11\%$.

**From glass to air**, $\tau = 1 + \Gamma = \tfrac43$: the field gets **larger**. Power is $E^2/\eta$, and $\eta$ doubles, so $\tfrac12\left(\tfrac43\right)^2 = \tfrac89$ is transmitted.

<div class="lab mt-5">

**Labs 2 and 3:** the same equations describe a transmission line, with $Z_0$ and $Z_L$ in place of $\eta_1$ and $\eta_2$.

</div>
</div>
</div>

<!--
Not part of the 50 minutes. For students to do after the lecture, or as a poll if there is time.
The answer 1/3 is the ratio of the fields; the question asks for power. Then ask: glass is a mismatch of two to one and reflects 11 percent. What mismatch does metal have?
-->

---
glow: left
clicks: 4
---

# Derivation: shielding effectiveness of a metal sheet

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

**1. Two faces ($|\eta_s| \ll \eta_0$):** a very small fraction enters at the first face, and the field **doubles** at the second face

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{E_t}{E_i} \approx \tau_1\tau_2\,e^{-t/\delta} \approx \frac{4\eta_s}{\eta_0}\,e^{-t/\delta}$$

</div>
<div class="dwhy">

**2. Multiply** by the attenuation inside the metal (for thickness $t \gtrsim \delta$)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$SE = 20\log_{10}\!\left|\frac{E_i}{E_t}\right| = \underbrace{20\log_{10}\frac{\eta_0}{4|\eta_s|}}_{R\ (\text{reflection})} + \underbrace{8.686\,\frac{t}{\delta}}_{A\ (\text{absorption})}$$

</div>
<div class="dwhy">

**3. Convert to decibels:** reflection and absorption become two terms that add

</div>
</div>
</div>
</div>

<!--
Backup: the two losses from the transmission coefficients of the two faces.
Line 1 uses the result for tau twice. Line 2 multiplies the two factors and the decay inside the metal. Line 3 takes the logarithm.
-->

---
part: 3
glow: right
clicks: 1
class: task
---

# Exercise: surface current around a slot

<div class="mt-3">

The wave drives a current up the wall. A slot now interrupts it.<br>**Copy the right-hand wall and complete the arrows.**

</div>

<div class="mt-3" style="height: 250px">
<img v-if="!($nav.isPrintMode || $clicks >= 1)" :src="'figures/lecture6/slot-sketch.svg'" class="fig" style="height: 245px" alt="Two metal walls. On the left, straight current arrows run up an unbroken wall. On the right, the same wall has a horizontal slot; the arrows stop below it and a question mark sits above.">
<img v-else :src="'figures/lecture6/slot-current.svg'" class="fig" style="height: 245px" alt="Two metal walls. On the left, straight current arrows run up an unbroken wall. On the right, the arrows bend round both ends of the slot, and short red electric field arrows cross the gap.">
</div>

<div v-click="1" class="mt-2">

The current flows round the slot, and the voltage across the slot radiates.

</div>

<!--
Not part of the 50 minutes. For students to do after the lecture, or before the video if there is time.
Do not click until most people have drawn something. Walk round and look; pick two different sketches to show.
Then click. Ask: what if the slot ran the other way, along the current? (Hardly any detour, so far less leakage. But the currents on a real box run in many directions, so we design for the worst case.)
Ask: does it matter how wide the slot is? Much less than its length. That is why a 3 mm cut can leak.
-->

---
part: 3
glow: right
clicks: 3
class: exam
---

<div class="task-note">Exam practice, Section B, 10 marks</div>

# Review question: seam of a lid

<div class="try mt-3" text-base>

A $t = 0.5\ \text{mm}$ copper enclosure ($\sigma = 5.8\times 10^7\ \text{S/m}$) has $\delta = 66\ \mu\text{m}$ and $|\eta_s| = 0.37\ \text{m}\Omega$ at $1\ \text{MHz}$. **(a)** Calculate $SE = R + A + B$ of the solid wall for a plane wave at $1\ \text{MHz}$. *(5 marks)* **(b)** The lid has a seam of $5\ \text{cm}$ without a gasket. Find $SE_{\text{slot}}$ at $600\ \text{MHz}$ ($\lambda = 50\ \text{cm}$), first for the open seam, then with screws that divide it into five gaps of $1\ \text{cm}$. *(5 marks)*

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

**(b) Single $5\ \text{cm}$ seam at $600\ \text{MHz}$:** the shielding is only $14\ \text{dB}$ *(2 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**Five $1\ \text{cm}$ gaps:** $SE = 20\log_{10}\!\left(\dfrac{50}{2\times 1}\right) - 10\log_{10}(5) = 28.0 - 7.0 = \mathbf{21.0\ \text{dB}}$ *(3 marks)*. State the reason for $B \approx 0$ ($A \gtrsim 10\ \text{dB}$) in your answer.

</div>
</div>

<div class="reading mt-4">

**Before Lecture 7:** Tutorial 1 and this question. **Reading:** Paul et al. (3rd ed.) App. B §B.3, pp. 720–724, Ch. 10 §10.1–10.5, pp. 557–590; Ott (2009) §6.8, §6.10–6.17.

</div>

<!--
Not part of the 50 minutes. For students to do after the lecture.
-->

---
part: 3
glow: bottom
glowOpacity: 0
---

# Shielding of a sheet with a slot

<Notebook name="l6_shielding_budget" params="t=1000&slot=100&f=3e7" poster="l6_shielding_budget-l6" title="Shielding effectiveness of 1 mm aluminium with a 10 cm slot" />

<!--
Not part of the 50 minutes.
For questions, for a lecture that ends early, or for students at home.
It opens with the enclosure of this lecture: 1 mm of aluminium, a 10 cm slot, read at 30 MHz. The slot gives 34 dB, as calculated. Move the readout to 1 GHz: 3.5 dB. Change the slot to 10 mm and read again.
Then remove the slot, change to a magnetic source at 10 cm and read at 10 kHz: the reflection loss almost disappears. Steel recovers the shielding through absorption.
Click into the notebook to use it. PageDown and PageUp still change slides, and Escape returns to the slides. Python starts one slide earlier. The first start needs the internet and takes 10 to 20 seconds. Without internet: marimo run notebooks/l6_shielding_budget.py on the lecture PC.
-->

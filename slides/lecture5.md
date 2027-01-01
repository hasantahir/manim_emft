---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 5: Lossy media and skin depth'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 5: plane waves in lossy media, the loss
  tangent and skin depth, used to find how far a field enters the wall of an enclosure.
  Hasan T Abbas, University of Glasgow.
block: 3
text: large
parts: ['Propagation in lossy media', 'Classification of media', 'Skin depth']
topics:
  - ["propagation constant", "attenuation in nepers and decibels"]
  - ["loss tangent", "attenuation in muscle at 2.4 GHz", "power for an implant", "design of a link to a sensor in the body"]
  - ["skin depth of a good conductor", "field inside the aluminium wall"]
board: "the propagation constant, and the skin depth."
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

<h1 class="cv-title">Does an aluminium wall stop every field?</h1>

<div class="cv-sub">Lecture 5: Lossy media and skin depth</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering, University of Glasgow<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The example of this lecture is the field inside the 1 mm aluminium wall of the enclosure.
- 0:00 to 0:04  Learning outcomes, outline and introduction.
- 0:04 to 0:12  Part 1, Propagation in lossy media: Propagation constant; attenuation in nepers and decibels.
- 0:12 to 0:33  Part 2, Classification of media: Loss tangent; attenuation in muscle at 2.4 GHz; power for an implant; design of a link to a sensor in the body.
- 0:33 to 0:49  Part 3, Skin depth: Skin depth of a good conductor; field inside the aluminium wall.
- 0:49 to 0:50  Next lecture, and questions.
On the board: the propagation constant, and the skin depth. The sheet "Board notes" has the lines to write.
Two parts have no single answer: the discussion of the frequency for an implant, and the design of the radio link. Let students speak first, and ask for the calculation behind each statement.
If time runs short, shorten the comparison of designs. The table is also in the handout.
-->

---
glow: left
---

# Learning outcomes

After this lecture you will be able to:

<div class="outcomes">

- Derive the propagation constant of a lossy medium
- Convert an attenuation between nepers and decibels
- Use the loss tangent to choose the correct approximation
- Design a link through the body, and calculate its loss in the tissue
- Calculate the skin depth and the attenuation of a metal wall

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

# Exercise: field inside an aluminium wall

<div class="mt-3">
<WallWave ask />
</div>

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-3 items-start">
<div>

The wall is $1\ \text{mm}$ of aluminium. The field is $1$ at the front surface, on the left. **Sketch the field** as a function of depth.

</div>
<div class="try">

**Estimate the fraction** of the field at the back surface.

</div>
</div>

<!--
Clock 0:01 to 0:04 (3 min): 1 to explain, 2 to sketch and compare with a neighbour.
Inside the enclosure there is a mains supply at 50 Hz, a motor driver that switches at 100 kHz, and a clock with a harmonic at 30 MHz.
The amplitude is set to 1 just inside the front surface. How much of the field enters the metal at all is a question of reflection, and that is Lecture 6.
Tell students to keep their sketch. The same three graphs come back in the third part with the calculated curves.
-->

---
layout: section
part: 1
colour: yellow
chrome: false
---

# Propagation in lossy media

<!--
Section slide, a few seconds. The plane wave of Lecture 4 in a medium that conducts.
-->

---
part: 1
glow: left
clicks: 4
---

# Propagation constant of a lossy medium

<div class="grid grid-cols-[520px_1fr] gap-8 mt-1 items-start">
<Live5 name="lossy" :step="$clicks" :height="325" alt="A plane wave at 2.4 GHz enters a medium. Without conductivity its amplitude stays the same. With the conductivity of muscle, 1.7 siemens per metre, the arrows of E and H become shorter with depth. After the third click the envelope is drawn, with a marker at the depth where 37 percent of the amplitude is left. H reaches its maximum a little later than E." />
<div class="math">

**Lossless medium:** $\gamma = j\omega\sqrt{\mu\varepsilon}$

<div v-click="1" class="mt-2">

**One new term,** the conduction current:

$$\nabla\times\tilde{\vec{H}} = (\sigma + j\omega\varepsilon)\,\tilde{\vec{E}}$$

</div>
<div v-click="2" class="mt-2">

Replace $j\omega\varepsilon$ by $\sigma + j\omega\varepsilon$:

$$\gamma = \sqrt{j\omega\mu\,(\sigma + j\omega\varepsilon)} = \alpha + j\beta$$

</div>
<div v-click="3" class="mt-2">

$$\tilde{E}_x = E_0\, e^{-\alpha z}\, e^{-j\beta z}$$

$\alpha$ gives the attenuation, and $\beta$ the phase.

</div>
</div>
</div>

<div v-click="4" class="dcheck mt-0">

**The impedance is complex:** $\ \eta_c = \sqrt{\dfrac{j\omega\mu}{\sigma + j\omega\varepsilon}} = |\eta_c|\,e^{j\theta_\eta}$, so $\vec{H}$ lags $\vec{E}$ by up to $45°$.

</div>

<!--
Clock 0:04 to 0:10 (6 min).
On the board (6 min): write the lossless result of Lecture 4 beside the new one. (1) The curl of H with sigma. (2) gamma, with j omega epsilon replaced by sigma + j omega epsilon. (3) The wave, with alpha in one exponential and beta in the other. (4) The complex impedance, with the same replacement.
The figure stays on the screen. Click 1: the conductivity goes from zero to that of muscle, and the wave loses its amplitude on the way. Click 3: the envelope, and the depth 1/alpha. Click 4: compare the zeros of E and H, the blue curve is a little behind the red one.
The slider sets the conductivity. Ask first: does the wavelength change as well? It becomes a little shorter, because sigma is also in beta.
Ask the class to do the replacement in line 4.
There is one new idea: a conducting medium adds sigma to j omega epsilon. Every result of Lecture 4 stays valid with this replacement.
Take the square root with the positive real part, because the wave must become smaller in the direction of travel.
Check with sigma = 0: alpha is zero, beta is omega times the square root of mu epsilon, and eta is real again.
Reading: Paul et al. App. B, section B.6.2, pp. 734 to 737.
-->

---
part: 1
glow: left
clicks: 1
---

# Attenuation in nepers and decibels

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-center">
<Live5 name="neper" :step="$clicks" :height="360" alt="A wave at 2.4 GHz in muscle, with its envelope. A gold frame at a depth that the slider sets shows the amplitude that is left. At 2.3 centimetres it is 37 percent: 1 neper, or 9 decibels. At 10 centimetres it is about 1 percent: 4.4 nepers, or 38 decibels." />
<div>

After the distance $1/\alpha$ the amplitude is $e^{-1} = 37\%$. This is a loss of **$1\ \text{Np}$** (neper).

$$20\log_{10} e^{\alpha z} = 8.69\,\alpha z\ \text{ dB}$$

<div v-click="1" class="dcheck mt-5">

**Every further $1/\alpha$** multiplies the amplitude by $37\%$ again, and adds the same number of decibels.

</div>
</div>
</div>

<!--
Clock 0:10 to 0:12 (2 min).
The wave is the 2.4 GHz signal in muscle; the class calculates its attenuation constant in the next exercise. The frame stands first at the depth 1 over alpha, so the loss up to there is 1 Np. The click moves it to 10 cm. With the slider, let them find the depth at which half of the amplitude is left: 1.6 cm, a loss of 6 dB. Then ask for a quarter: twice this depth.
Every distance 1/alpha gives the same loss in decibels, however weak the wave already is.
The neper comes from the solution of the wave equation, because the solution is an exponential. The decibel comes from measurement, because receivers show it. Calculate in nepers, then multiply by 8.69.
8.69 is 20 log10(e). It is worth deriving once, because the whole shielding calculation of Lecture 6 uses it.
Quick check: a field that falls by a factor of 10 000 has lost 80 dB, or 9.2 Np.
-->

---
layout: section
part: 2
colour: green
chrome: false
---

# Classification of media

<!--
Section slide, a few seconds. Which formula to use for which material.
-->

---
part: 2
glow: right
clicks: 2
---

# Loss tangent

<div class="grid grid-cols-[470px_1fr] gap-9 mt-1 items-start">
<Live5 name="tangent" :step="$clicks" :height="360" alt="Two gold arrows at right angles: the conduction current along the electric field, and the displacement current 90 degrees ahead. The angle delta lies between the displacement current and the sum of the two. It is almost zero in a good dielectric, 13 degrees in muscle at 2.4 GHz, and almost 90 degrees in a good conductor." />
<div>

$$\tan\delta = \frac{\sigma}{\omega\varepsilon} = \frac{\text{conduction current}}{\text{displacement current}}$$

<div class="mt-4">

**Good dielectric,** below $0.01$: $\ \alpha \approx \sigma\eta/2$<br>Air, PTFE

</div>
<div v-click="1" class="mt-4">

**General lossy medium,** $0.01$ to $100$: $\ \alpha = \operatorname{Re}\gamma$<br>Body tissue, seawater, wet soil

</div>
<div v-click="2" class="mt-4">

**Good conductor,** above $100$: copper, aluminium<br>$\alpha \approx \beta \approx \sqrt{\pi f\mu\sigma}$

</div>
<div v-click="2" class="dcheck mt-4">

Calculate the loss tangent first. It shows which formula applies.

</div>
</div>
</div>

<!--
Clock 0:12 to 0:14 (2 min).
This is the ratio of conduction to displacement current from Lecture 3 under a new name, the loss tangent. The limits 0.01 and 100 are conventions. The error of the simple formulas is 0.5 percent at 100, and far smaller at 0.01.
The two arrows are phasors. The conduction current is in phase with E, and the displacement current is 90 degrees ahead (Lecture 3). The angle between the displacement current and the total current is the loss angle delta. This is the reason for the name loss tangent.
With the slider, stop at 1: both currents are equal, and delta is 45 degrees.
The angle of the impedance goes from 0 degrees for a good dielectric to 45 degrees for a good conductor.
FR-4 has a loss tangent of about 0.02, just above the first limit. The simple formula is still good.
Energy is also lost when molecules align with a changing field. The effective conductivity combines both.
Reading: Paul et al. App. B, sections B.6.4 and B.6.5.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

<div class="task-note">In pairs, 3 minutes</div>

# Exercise: attenuation in muscle at 2.4 GHz

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4 items-start">
<div class="try" text-lg>

Muscle has $\varepsilon_r = 53$ and ${\sigma = 1.7\ \text{S/m}}$. At $2.4\ \text{GHz}$, ${\omega\varepsilon = 7.1\ \text{S/m}}$.

**1.** Find the loss tangent.

**2.** Estimate $\alpha \approx \sigma\eta/2$ and ${1/\alpha}$.

**3.** Find the attenuation of $10\ \text{cm}$.

<div class="footnote mt-4">

Tissue data: S. Gabriel, R. W. Lau and C. Gabriel, *Phys. Med. Biol.* 41, 2271 (1996)

</div>

</div>
<div v-click="1" text-lg>

**1.** $1.7/7.1 = 0.24$, a general lossy medium

**2.** $\eta = \dfrac{377}{\sqrt{53}} = 52\ \Omega$, so ${\alpha = 44\ \text{Np/m}}$

${1/\alpha = 2.3\ \text{cm}}$

**3.** $8.69 \times 44 \times 0.10 =$ $38\ \text{dB}$. Most of the signal reaches a phone round the body and not through it.

</div>
</div>

<!--
Clock 0:14 to 0:18 (4 min): 3 in pairs, 1 together.
38 dB is a factor of 80 in the field and more than 6000 in the power. The signal arrives by reflection from the walls and by diffraction round the body.
The exact formula gives the same depth to within 1 percent, so the approximation is good even at 0.24.
The same calculation is used for implants, such as the pacemaker of Lecture 1, and for the limits on heating of the body by a phone.
Tissue values: Gabriel database (IFAC, Florence): muscle at 2.45 GHz, relative permittivity 52.7, conductivity 1.74 S/m.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

<div class="task-note">In pairs, 3 minutes</div>

# Discussion: the frequency for an implant

<div class="grid grid-cols-[1fr_1.12fr] gap-11 mt-3 items-start">
<div text-lg>

An implant $5\ \text{cm}$ deep receives its power from outside, with a coil of only $2\ \text{mm}$.

| | $10\ \text{MHz}$ | $1.6\ \text{GHz}$ |
|---|---|---|
| Loss in $5\ \text{cm}$ of muscle | $2\ \text{dB}$ | $14\ \text{dB}$ |

**1.** The coil gives $V = 2\pi f B A$. By how many decibels does $V$ rise from $10\ \text{MHz}$ to $1.6\ \text{GHz}$, for the same $B$?

<div v-click="1" class="ans">

$20\log_{10}(160) =$ $44\ \text{dB}$

</div>
</div>
<div text-lg>

**2.** Two engineers choose the frequency.

**Engineer A:** tissue absorbs less at a low frequency. Stay below $10\ \text{MHz}$.

**Engineer B:** a small coil gives almost no voltage at a low frequency. Go above $1\ \text{GHz}$.

Which statement can you support? Write your **claim**, a **calculation**, and one **quantity that both engineers leave out**.

</div>
</div>

<div class="footnote mt-4">

A. S. Y. Poon, S. O’Driscoll and T. H. Meng, *IEEE Trans. Antennas Propag.* 58, 1739 (2010)

</div>

<!--
Clock 0:18 to 0:22 (4 min): 3 in pairs, 1 to collect the claims.
Click after about one minute.
The losses come from the same tissue data as the last exercise: 4.6 Np/m at 10 MHz and 31 Np/m at 1.6 GHz.
Quantities that both leave out: the limit on heating of the body, the size of the source, the spreading of the wave, and the resistance of the small coil.
For many years the first statement was the usual one. The paper calculated the complete fields for a small receiving coil, and found the best frequency in the gigahertz range.
Collect one argument for each statement before the next slide.
-->

---
part: 2
glow: right
clicks: 1
---

# Power for a small implant at 1.6 GHz

<div class="mt-4" text-lg>

Each engineer used only a part of the calculation. For the same $B$, the coil gains $44\ \text{dB}$ and the tissue takes $12\ \text{dB}$ more. The complete answer also contains the **heating of the tissue**, which limits how strong $B$ may be.

**In research:** Ho and co-workers sent $0.5\ \text{W}$ at $1.6\ \text{GHz}$ from a flat source of $6 \times 6\ \text{cm}$. A coil of $2\ \text{mm}$ at the heart, $5\ \text{cm}$ away, received $195\ \mu\text{W}$. The heating stayed below the limit for exposure.

</div>
<div v-click="1" class="mt-5" text-lg>

**Open point:** from $500\ \text{mW}$ to $195\ \mu\text{W}$ is a loss of $34\ \text{dB}$. The $4\ \text{cm}$ of tissue on this path account for about $11\ \text{dB}$. What causes the remainder, and which change would reduce it?

</div>

<div class="footnote mt-6">

J. S. Ho et al., *PNAS* 111, 7974 (2014)

</div>

<!--
Clock 0:22 to 0:24 (2 min).
Return to both statements. The question was not which effect exists, but which one is larger for this size of coil. With a large coil near the skin, a low frequency is still the usual choice, for example for charging.
The path has 1 cm of air and 4 cm of tissue.
Click for the open point. The wave spreads, and the coil of 2 mm is much smaller than half a wavelength in tissue (about 1.2 cm). It takes only a small part of the energy that passes. Possible changes: a larger coil, several coils, or a source that concentrates the field better.
A correction to this paper appeared in 2023 (PNAS 120, e2308664120). Its text could not be opened when these notes were written; read it before you use further numbers from the paper.
-->

---
part: 2
glow: left
class: task
---

<div class="task-note">Design, in pairs, 4 minutes</div>

# Design task: a radio link to a sensor in the body

<div class="grid grid-cols-[1.12fr_1fr] gap-11 mt-3 items-start">
<div text-lg>

A sensor lies $10\ \text{cm}$ deep in muscle and sends its data at $2.4\ \text{GHz}$. The tissue takes $38\ \text{dB}$.

**Change the link** so that the tissue takes less than $20\ \text{dB}$.

$$\text{loss} = 8.69\,\alpha\, d$$

| $\alpha$ in Np/m | $13.6\ \text{MHz}$ | $403\ \text{MHz}$ | $2.4\ \text{GHz}$ |
|---|---|---|---|
| Muscle | $5$ | $19$ | $44$ |
| Fat | $1$ | $3$ | $8$ |

</div>
<div class="try" text-lg>

**Write down**

**1.** a sketch of the path

**2.** the new loss in decibels

**3.** one disadvantage

**4.** the assumption that you would test first

<div class="mt-6">

**Ways to begin:** change the frequency, change the path, or use something that is not a radio wave.

</div>
</div>
</div>

<!--
Clock 0:24 to 0:29 (5 min): 1 to explain, 4 in pairs.
There is no single answer. Accept any design that has a calculation or a clear reason.
The values come from the Gabriel tissue data. 13.56 MHz is used by contactless cards, and 402 to 405 MHz is the band for medical implants.
The loss contains only the attenuation in the tissue. Reflection at the skin and spreading come in addition, for every design.
Walk round and look for designs that differ. Choose three for the board: one that changes alpha, one that changes d, and one without a radio wave.
If a pair is stuck: does the signal have to take the shortest path to the skin, and does the receiver have to be in front of the body?
-->

---
part: 2
glow: right
clicks: 2
---

# Comparison of designs

<div class="rows-ten mt-3">

| | Change | Loss in tissue | Disadvantage |
|---|---|---|---|
| **1** | $403\ \text{MHz}$, the band for implants | $17\ \text{dB}$ | A longer antenna, and less data per second |
| **2** | $13.6\ \text{MHz}$, coupled coils | $5\ \text{dB}$ | The near field falls quickly with distance |
| **3** | Sensor at a depth of $5\ \text{cm}$ | $19\ \text{dB}$ | Perhaps not the place that matters |
| **4** | A path with $3\ \text{cm}$ of muscle and $7\ \text{cm}$ of fat | $17\ \text{dB}$ | Different for every person |
| **5** | A thin wire to $1\ \text{cm}$ below the skin | $4\ \text{dB}$ | The wire is also an antenna for other fields |
| **6** | Ultrasound at $1\ \text{MHz}$ | About $10\ \text{dB}$ | Needs contact with the skin |

</div>

<div v-click="1" class="mt-3" text-lg>

**From the formula:** $\alpha \approx \sigma\eta/2$. From $2.4\ \text{GHz}$ to $403\ \text{MHz}$ the conductivity of muscle falls from $1.7$ to $0.8\ \text{S/m}$, and $\alpha$ follows.

</div>
<div v-click="2" class="mt-2" text-lg>

**To discuss:** when would a large loss in the body be an **advantage**?

</div>
<div class="mt-3" text-lg>

**Measurement:** phone and beacon, free path ______ dBm, person in the path ______ dBm.

</div>

<!--
Clock 0:29 to 0:33 (4 min).
Last minute, on the bench: use the battery ESP32 beacon and the phone of Lecture 6, about 2 m apart. Ask a volunteer to stand close in front of the beacon. The level falls clearly, but much less than the 38 dB for each 10 cm of muscle: the signal goes round the body and arrives by reflection from the walls. This is design 4 in another form: a path that avoids the muscle. Average a few readings.
Start with the designs on the board, and use the table to compare them. These are examples, not the answers.
Design 1: the wavelength in muscle is 9 cm instead of 1.7 cm. The band is only 3 MHz wide.
Design 2: Lecture 4 showed why distance matters in the near field.
Design 5 is the pacemaker lead of Lecture 1. It solves the loss and creates a new receptor.
Design 6: a usual value for soft tissue is about 1 dB for each centimetre and megahertz.
To discuss: a signal that does not leave the body disturbs no other implant and is difficult to read for a stranger.
Ask for one sentence of reflection: which part of your design came from the formula, and which part did not?
-->

---
layout: section
part: 3
colour: pink
chrome: false
---

# Skin depth

<!--
Section slide, a few seconds. The good conductor, and the wall of our enclosure.
-->

---
part: 3
glow: right
clicks: 1
class: task
---

# Experiment: magnet falling through a copper tube

<div class="grid grid-cols-[430px_1fr] gap-10 mt-1 items-start">
<Live5 name="tube" :step="$clicks" :height="400" alt="A plastic tube and a copper tube, with a magnet at the top of each. After the click, the magnet in the plastic tube has already left it. The magnet in the copper tube is still falling slowly, with rings of current in the copper above and below it, which flow in opposite directions." />
<div text-lg>

We drop the same magnet through a plastic tube and through a copper tube. Copper is not magnetic. **In the copper tube the magnet falls**

<div class="mt-3">
<Predict :mono="false" :options="['in the same time', 'slower: it sticks', 'slower: currents flow']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div class="try mt-5">

**Write down the time:** &nbsp; plastic ______ s &nbsp;&nbsp; copper ______ s

</div>
<div v-click="1" class="mt-5">

The moving magnet induces **eddy currents**. Their field opposes the change.

</div>
</div>
</div>

<!--
Clock 0:33 to 0:38 (5 min).
Poll first (1 min). If 30 to 70 percent choose C, give a minute with a neighbour and repeat the poll. Then drop a non-magnetic slug and the magnet through both tubes.
Then click: the figure shows the currents that nobody can see in the experiment. The ring above the magnet and the ring below it flow in opposite directions: the flux decreases above and increases below. One pulls the magnet back, the other pushes against it.
Then the link: a wave that enters metal induces the same kind of current. Its field opposes the incident field, so the total field decreases with depth, and only a thin layer at the surface carries current.
Kit: 1 m copper and acrylic tubes, a taped stack of six 12 x 3 mm N42 discs, a non-magnetic slug of the same size, a towel to catch them. An aluminium tube from the workshop makes a good third case: faster than copper, because its conductivity is lower.
Expect about 0.45 s in plastic and several seconds in copper; time both in rehearsal. Keep magnets away from phones and cards.
-->

---
part: 3
glow: left
clicks: 4
---

# Skin depth of a good conductor

<div class="grid grid-cols-[500px_1fr] gap-8 mt-1 items-start">
<Live5 name="skin" :step="Math.min(3, $clicks)" :print="3" bare :height="345" alt="A block of 1 millimetre of aluminium with gold arrows of the current inside it. At a low frequency the current fills the whole thickness. At a higher frequency it is large only near the surface where the wave enters. A marker shows the skin depth, where 37 percent is left." />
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

<div v-click="4" class="dcheck mt-2">

**Copper at $1\ \text{MHz}$:** $\delta = 66\ \mu\text{m}$ and $|\eta_c| = 0.37\ \text{m}\Omega$. In air it is $377\ \Omega$.

</div>

<!--
Clock 0:38 to 0:44 (6 min).
On the board (6 min): (1) neglect omega epsilon in gamma. Do the square root of j in full: j is e^(j pi/2), so its root is e^(j pi/4) = (1 + j) / sqrt(2). (2) alpha is the real part, and delta is 1/alpha. (3) eta from j omega mu / gamma.
Then the numbers for copper at 1 MHz, sigma = 5.8e7 S/m: 66 micrometres. Leave the formula for delta on the board; the next slide uses it.
The figure stays on the screen while you write. Click 2: the frequency rises from 50 Hz to 100 kHz, and the current moves to the surface. The arrows also change their direction with depth: the wave inside the metal is delayed by 1 radian for each skin depth.
Line 2 is the main result. Line 3 is the result that Lecture 6 needs: the impedance of a metal is a few milliohms or less, and this mismatch reflects the wave.
For copper, delta is 66.1 mm divided by the square root of the frequency in hertz.
The wavelength inside the metal is 2 pi delta. The wave has lost 55 dB after one wavelength.
The skin depth is proportional to one over the square root of the frequency: 100 times the frequency gives a tenth of the depth.
Reading: Ott (2009) section 6.4; Paul et al. Ch. 5, section 5.1.1.
-->

---
part: 3
glow: right
clicks: 4
---

# Calculated field inside the aluminium wall

<UntilClick :at="4">
<div class="mt-4">
<WallWave :clicks="$clicks" />
</div>
<template #live>
<div class="grid grid-cols-[600px_1fr] gap-8 mt-1 items-center">
<Live5 name="skin" :step="3" :print="3" :height="375" alt="The current in 1 millimetre of aluminium at a frequency that the slider sets, from 50 Hz to 30 MHz, with the skin depth and the part of the field that is left at the back." />
<div text-lg>

**From which frequency** does the wall attenuate a field by $40\ \text{dB}$?

Move the slider until $1\%$ is left at the back.

</div>
</div>
</template>
</UntilClick>

<!--
Clock 0:44 to 0:48 (4 min).
One click per frequency, then one more for the slider. Ask for the sketches first, then show the curve. At 50 Hz the curve is much flatter than most people expect.
For aluminium delta is 85 mm divided by the square root of the frequency in hertz: 12 mm, 0.27 mm and 15.5 micrometres.
In decibels: 0.7, 32 and 560. Do the last one on the board: 1000 / 15.5 = 64 skin depths, times 8.69 dB. The best receivers measure over 100 to 150 dB, so 560 dB means that nothing measurable passes.
At 50 Hz this simple formula ignores reflections inside the thin wall. The conclusion is correct: 1 mm of aluminium does not stop a mains magnetic field.
Last click: 40 dB is 4.6 skin depths, so delta must be 0.22 mm, and the frequency is about 150 kHz.
The dashed line is the lower envelope. The red line is the field at one moment.
-->

---
part: 3
glow: right
---

# Summary

<div class="answer">

**Does an aluminium wall stop every field?** No. The attenuation depends on the frequency of the field.

</div>

<div class="recap">

| Part | Main result |
|---|---|
| Propagation in lossy media | $\gamma = \alpha + j\beta$. The field falls as $e^{-\alpha z}$, which is $8.69\ \text{dB}$ for each distance $1/\alpha$. |
| Classification of media | The loss tangent $\sigma/(\omega\varepsilon)$ shows which approximation for $\alpha$ is valid. Muscle of $10\ \text{cm}$ takes $38\ \text{dB}$ at $2.4\ \text{GHz}$. |
| Skin depth | $\delta = 1/\sqrt{\pi f\mu\sigma}$ in a good conductor. The $1\ \text{mm}$ aluminium wall attenuates a wave by $560\ \text{dB}$ at $30\ \text{MHz}$, but only by $0.7\ \text{dB}$ at $50\ \text{Hz}$. |

</div>

<!--
Clock 0:48 to 0:49 (1 min).
Return to the question in the title of the lecture and ask for the answer. Go through the three rows, then ask which learning outcome needs more practice.
Ask one student to explain why the same wall attenuates 30 MHz strongly and 50 Hz hardly at all.
The wall is 64 skin depths thick at 30 MHz.
-->

---
layout: end
chrome: false
---

<h1 class="cv-title">Next lecture</h1>

<div class="cv-sub">Lecture 6: Is a metal enclosure a complete shield?</div>

<div class="cv-by">Reflection and shielding</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
-->

---
layout: video
video: /videos/part3/P3-25-PropagationSpiral-Blender.mp4
vtitle: Complex propagation constant as a helix
---

# Attenuation and phase factors

::right::

<div class="label">In the video</div>

$e^{-j\beta z}$ turns the phasor once in every wavelength. $e^{-\alpha z}$ makes it shorter.

<div class="label" mt-4>Measured field</div>

$$E_0\,e^{-\alpha z}\cos(\omega t - \beta z)$$

The lost energy becomes **heat**.

<!--
Not part of the 50 minutes. For students to watch at home, or for a lecture that ends early.
Play once without talking. The projection of the helix on the vertical axis is the field that we measure.
-->

---
glow: left
clicks: 1
---

# Exercise: attenuation of the wall at 30 MHz

<div class="grid grid-cols-[1fr_1.1fr] gap-12 mt-6 items-start">
<div class="try">

The wall is $1\ \text{mm}$ thick, and ${\delta = 15.5\ \mu\text{m}}$.

**1.** How many skin depths is the wall?

**2.** Each skin depth gives $8.69\ \text{dB}$. Find the attenuation.

</div>
<div v-click="1">

**1.** $1000/15.5 = 64$

**2.** $64 \times 8.69 =$ $560\ \text{dB}$

The field that passes through the metal itself is negligible at $30\ \text{MHz}$.

</div>
</div>

<!--
Not part of the 50 minutes. For students to do after the lecture: the calculation behind the third graph.
The best receivers measure over a range of 100 to 150 dB, so 560 dB cannot be measured. It means that the transmission through the metal is negligible.
The field outside the product must therefore take another path. Lecture 6 continues with the openings of the enclosure.
-->

---
glow: left
---

# Metal thickness in skin depths

<div class="mt-4">

| | Copper on a board, $35\ \mu\text{m}$ | Kitchen foil, $16\ \mu\text{m}$ | Our wall, $1\ \text{mm}$ |
|---|---|---|---|
| **50 Hz** | $0.004\,\delta$ | $0.001\,\delta$ | $0.08\,\delta$ |
| **100 kHz** | $0.17\,\delta$ | $0.06\,\delta$ | $3.7\,\delta$ |
| **30 MHz** | $2.9\,\delta$ | $1.0\,\delta$ | $64\,\delta$ |
| **900 MHz** | $16\,\delta$ | $5.6\,\delta$ | $350\,\delta$ |

</div>

<div class="dcheck mt-6">

**At $50\ \text{Hz}$, steel is more effective:** its high $\mu_r$ makes $\delta \approx 1\ \text{mm}$, and it guides the flux round the circuit.

</div>

<!--
Not part of the 50 minutes. For students to read at home, or for a lecture that ends early.
Read the table down one column. The same piece of metal is transparent at the top and opaque at the bottom.
Foil at 100 kHz still reflects an electric field well; the table shows only what happens inside the metal. At 30 MHz the foil is one skin depth thick, and most of its shielding is reflection (Lecture 6).
Mild steel has a relative permeability of about 500. Mu-metal reaches about 30 000 at 50 Hz, but the value falls above a few kilohertz, in strong fields, and after a mechanical shock.
Reading: Ott (2009) sections 6.4 and 6.8; Sevgi (2017) section 3.3.
-->

---
part: 3
glow: right
---

# Current distribution in a round wire

<div class="mt-2">
<img :src="'figures/lecture5/skin-wires.svg'" class="fig" style="height: 300px" alt="Four copper wires of 2 mm diameter with a quarter cut away. The colour of the cut faces is the current density relative to the surface. At 1 kHz the colour is uniform. At 10 kHz the centre carries 77 percent of the surface value. At 100 kHz the current is in an outer layer, with 5 percent at the centre. At 1 MHz it is in a very thin layer at the surface. Below each wire a graph shows the current density against radius, with the skin depth and the ratio of AC to DC resistance: 1.00, 1.10, 2.66 and 7.82.">
</div>

<div class="mt-3">

At $1\ \text{MHz}$, the resistance of this $2\ \text{mm}$ wire is **$7.8$ times** its value for direct current.

</div>

<!--
Not part of the 50 minutes. For students to read at home, or for a lecture that ends early.
The same effect works inside a conductor that carries a current. Read the picture: the colour on the cut faces is the current density compared with the surface value, on one scale for all four wires.
For a radius much larger than delta, the ratio is about a / (2 delta): 1000 / 132 = 7.6; with the correction for a round wire it is 7.8.
A thicker wire does not help much at high frequency, because the resistance falls only with the circumference and not with the area. Litz wire uses many insulated strands, each thinner than delta.
The curves use the Bessel function J0. Students do not need it for the examination.
Reading: Ott (2009) section 5.5.3.
-->

---
part: 3
glow: right
clicks: 3
class: exam
---

<div class="task-note">Exam practice, Section A, 8 marks</div>

# Review question: shielding wall

<div class="try mt-3" text-base>

The wall of an enclosure in an aircraft is $t = 0.5\ \text{mm}$ of aluminium ($\sigma = 3.5\times 10^7\ \text{S/m}$, $\mu_r = 1$). At $f = 4\ \text{MHz}$, **(a)** show that it is a good conductor at this frequency and find the skin depth $\delta$ *(3 marks)*, **(b)** calculate the absorption loss $A$ in dB *(3 marks)*, and **(&#99;)** find the complex surface impedance $\eta_c$ *(2 marks)*.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\frac{\sigma}{\omega\varepsilon_0} = 1.6\times 10^{11} \gg 100 \;\implies\; \delta = \frac{1}{\sqrt{\pi f\mu_0\sigma}} = \mathbf{42.5\ \mu\text{m}}$$

</div>
<div class="dwhy">

**(a)** Calculate the loss tangent, then $\delta$ *(3 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$A = 8.686\,\frac{t}{\delta} = 8.686\,\frac{500\ \mu\text{m}}{42.5\ \mu\text{m}} = \mathbf{102\ \text{dB}}$$

</div>
<div class="dwhy">

**(b)** The wall is $11.8$ skin depths thick *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;)** $\eta_c = \dfrac{1+j}{\sigma\delta} = (1+j)\,0.67\ \text{m}\Omega \;\Rightarrow\; |\eta_c| = \mathbf{0.95\ \text{m}\Omega}\,\angle 45^\circ$ *(2 marks)*. The form $(1+j)/(\sigma\delta)$ uses the $\delta$ from part (a).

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
glowOpacity: 0
---

# Plane wave in a lossy medium

<Notebook name="l5_lossy_wave" title="Plane wave in a lossy medium" />

<!--
Not part of the 50 minutes.
For questions, for a lecture that ends early, or for students at home.
Start with seawater at 100 MHz. Lower the frequency to 1 kHz: the loss tangent rises above 100 and the angle of eta goes to 45 degrees. Change to copper at 1 MHz and read a skin depth of 66 um. Move omega t to show H lagging behind E.
The notebook uses 3.82e7 S/m for aluminium. The lecture uses 3.5e7 S/m, so the skin depths differ by about 4 percent.
Click into the notebook to use it. PageDown and PageUp still change slides, and Escape returns to the slides. Python starts one slide earlier. The first start needs the internet and takes 10 to 20 seconds. Without internet: marimo run notebooks/l5_lossy_wave.py on the lecture PC.
-->

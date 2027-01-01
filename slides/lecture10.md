---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 10: Antennas II, arrays and cables'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 10: half-wave dipole, two-element array, the field of a
  cable, common-mode current and how to reduce it, and the Friis equation.
  Hasan T Abbas, University of Glasgow.
block: 6
text: large
parts: ['Dipoles, arrays and the radio link', 'Common-mode current on a cable', 'Reducing the radiation']
topics:
  - ["half-wave dipole", "directivity, gain and effective area", "Friis equation", "array of two elements"]
  - ["differential-mode and common-mode current", "common-mode current of the USB cable", "source of the current"]
  - ["connection of the cable shield", "ferrite on the cable", "evidence for a source", "design at the lowest cost"]
board: "the array factor of two elements, and the common-mode current of the cable."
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
exportFilename: ENG3023-Lecture-10-Antennas-II
layout: cover
figure: figures/lecture10/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Is the signal current the main source of cable radiation?</h1>

<div class="cv-sub">Lecture 10: Antennas II, arrays and cables</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering, University of Glasgow<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The example of this lecture is the current on the USB cable: the field that it produces, and two methods that reduce it to 6 dB below the limit.
- 0:00 to 0:02  Learning outcomes, outline and introduction.
- 0:02 to 0:11  Part 1, Dipoles, arrays and the radio link: Half-wave dipole; directivity, gain and effective area; Friis equation; array of two elements.
- 0:11 to 0:21  Part 2, Common-mode current on a cable: Differential-mode and common-mode current; common-mode current of the USB cable; source of the current.
- 0:21 to 0:46  Part 3, Reducing the radiation: Connection of the cable shield; ferrite on the cable; evidence for a source; design at the lowest cost.
- 0:46 to 0:49  Summary of the lecture and of the course.
- 0:49 to 0:50  Next lecture, and questions.
On the board: the array factor of two elements, and the common-mode current of the cable. The sheet "Board notes" has the lines to write.
All currents and fields are rms values. If time runs short, show the slide on directivity, gain and effective area together with the Friis equation.
Two parts have no single answer: the discussion of the cable and the board, and the design at the lowest cost. Let students speak first, and ask for the calculation behind each statement.
-->

---
glow: left
---

# Learning outcomes

After this lecture you will be able to:

<div class="outcomes">

- Define directivity, gain and effective area, and use them in the Friis equation
- Explain the array factor of two elements
- Distinguish differential-mode from common-mode current, and calculate the field of each
- Calculate the effect of a ferrite on the common-mode current
- Find which part of a product radiates, and choose the change that gives the required reduction at the lowest cost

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

# Current on the USB cable

<div class="grid grid-cols-[1.25fr_1fr] gap-9 mt-2 items-center">
<div>
<img :src="'figures/lecture10/cable-field.svg'" class="fig" style="height: 340px" alt="A metal enclosure with a circuit board that gives 19.5 dB microvolts per metre. A USB cable, 1 m long, hangs down from it with an unknown current. The test antenna, 3 m away, measures 48 dB microvolts per metre.">
</div>
<div>

A USB cable, $1\ \text{m}$ long, leaves the enclosure.

**Estimate the current that produces $48\ \text{dB}\mu\text{V/m}$ at $3\ \text{m}$.**

<div class="mt-4">
<Predict :mono="false" :options="['40 mA', '1 mA', '40 µA']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:01 to 0:02 (1 min).
Poll by show of hands and write the numbers on the board. Do not click yet; the class calculates the current in the second part.
Lecture 9 gives the method: 60 pi I l over lambda r.
48 dB microvolts per metre is 251 microvolts per metre, 2.5 times the limit. The target is 6 dB below the limit, at 34.
-->

---
layout: section
part: 1
colour: green
chrome: false
---

# Dipoles, arrays and the radio link

<!--
Section slide, a few seconds. Antennas longer than the short wire of Lecture 9, the power that they receive, and two antennas together.
-->

---
part: 1
glow: left
clicks: 2
---

# The half-wave dipole

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-start">
<Live10 name="cable" :step="$clicks" :height="375" alt="A straight cable of 1 metre with its current, and beside it the power that it radiates in each direction. At 30 megahertz the cable is a tenth of a wavelength, and the pattern is a ring. At 150 megahertz it is half a wavelength: the current is largest in the middle and zero at the ends, and the ring is a little narrower. At 450 megahertz, 1.5 wavelengths, the pattern has several lobes in different directions." />
<div>

A cable of $1\ \text{m}$ in three cases.

**$30\ \text{MHz}$:** short compared with the wavelength. $R_r = 2\ \Omega$. For the $15\ \text{cm}$ trace of Lecture 9 it was $0.18\ \Omega$.

<div v-click="1" class="mt-4">

**$150\ \text{MHz}$:** a **half-wave dipole**. The current is zero at the ends and largest in the middle.

$$R_r = 73\ \Omega, \qquad D = 1.64$$

The cable radiates efficiently.

</div>
<div v-click="2" class="mt-4">

**$450\ \text{MHz}$:** the parts of the cable add in some directions and cancel in others.

</div>
</div>
</div>

<!--
Clock 0:02 to 0:04 (2 min).
The slider sets the frequency. Compare the current on the left with the pattern on the right.
The current is zero at the open ends, I0 cos kz. The fields of all short elements add up to cos(pi/2 cos theta) / sin theta. The integral is in the handout.
Input impedance 73 + j42.5 ohm; a slightly shorter dipole, about 0.48 wavelengths, has no reactance. Directivity 1.64, or 2.15 dBi; a short dipole has 1.5.
In the emissions test the antenna is moved up and down and the product is turned, because nobody knows the direction of the largest lobe.
The current is a sinusoid (thin wire, fed in the middle); the radiation resistance is that at the feed.
A cable is not designed as an antenna, but at some frequency it has the right length to be one.
If time allows, show it on the network analyser: 1 cm less on each arm moves the minimum of S11 from about 475 to 510 MHz.
-->

---
part: 1
glow: right
clicks: 3
---

# Directivity, gain and effective area

<div class="deriv mt-3">
<div v-click="1" class="dstep">
<div class="dmath">

$$D = \frac{S_{\text{max}}}{P_{\text{rad}}/(4\pi r^2)}$$

</div>
<div class="dwhy">

**Directivity:** compared with equal radiation in all directions

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$G = \frac{R_r}{R_r + R_{\text{loss}}}\,D$$

</div>
<div class="dwhy">

**Gain:** includes the loss, given in $\text{dBi}$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$A_e = \frac{\lambda^2}{4\pi}\,G$$

</div>
<div class="dwhy">

**Effective area:** received power divided by power density

</div>
</div>
</div>

<!--
Clock 0:04 to 0:05 (1 min).
An antenna is passive. A high gain sends more of the same power in one direction, and less in the others.
The effective area is used in the Friis equation on the next slide. The relation between gain and effective area holds for every antenna, large or small.
-->

---
part: 1
glow: left
clicks: 3
---

# The Friis equation

<div class="grid grid-cols-[520px_1fr] gap-8 mt-1 items-center">
<Live10 name="link" :step="Math.min(2, $clicks)" :height="345" alt="A transmitter on the left sends its power through a growing square. At 5 metres the square has the size of the effective area of the receiving antenna. At 10 metres it is 4 times as large, and at 20 metres 16 times, but the antenna still takes only one small square of it. The received power falls from minus 44 to minus 56 dBm." />
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$P_r = \underbrace{\frac{P_t\,G_t}{4\pi r^2}}_{\text{power density}} \times \underbrace{\frac{\lambda^2}{4\pi}\,G_r}_{A_e}$$

</div>
<div class="dwhy">

**1. Density times effective area**

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$P_r = P_t + G_t + G_r - 20\log_{10}\frac{4\pi r}{\lambda}$$

</div>
<div class="dwhy">

**2. In decibels:** the last term is the path loss

</div>
</div>
</div>
</div>

<div v-click="3" class="dcheck mt-3">

**Our radio:** $10\ \text{dBm}$, antennas of $0\ \text{dBi}$, $20\ \text{m}$. The path loss is $66\ \text{dB}$, so $P_r = -56\ \text{dBm}$.

</div>

<!--
Clock 0:05 to 0:08 (3 min).
The same equation gives the wanted signal of a radio and the interference from a transmitter.
Without the matching network of Lecture 8, 38% of the power is reflected, which costs 2.1 dB more. The full equation has a factor 1 minus |Gamma| squared for each antenna.
The figure: the same power passes through a larger and larger area, and the antenna always takes one square of the size A_e. The squares are not to scale. Move the slider from 10 to 20 m: a quarter of the power is left.
Twice the distance costs 6 dB. Walls and people cost 3 to 20 dB more, so the free-space value is the best case.
Try it: read the signal strength on a phone at 1, 2, 4 and 8 m from an access point.
-->

---
part: 1
glow: left
clicks: 3
---

# Array of two elements

<div class="grid grid-cols-[540px_1fr] gap-8 mt-1 items-start">
<Live10 name="array" :step="Math.min(2, $clicks)" :height="380" alt="Waves on a surface from one source: circles, and a gold circle for the power in each direction. With a second source half a wavelength away and equal phase, the waves add at right angles to the line of the sources and cancel along it. With a phase difference of 180 degrees it is the other way round." />
<div class="math">

**One source:** the same power in all directions round it.

<div v-click="1" class="mt-3">

**Two sources, $\lambda/2$ apart:** across the pair both waves arrive together. Twice the field, **four times** the power. Along the pair they cancel.

</div>
<div v-click="2" class="mt-3">

**Opposite phase:** now they add along the pair.

</div>
<div v-click="3" class="dcheck mt-3">

$$E = E_{\text{single}} \times 2\cos\!\left(\frac{kd\cos\theta + \alpha}{2}\right)$$

The **array factor:** from $0$ to $2$

</div>
</div>
</div>

<!--
Clock 0:08 to 0:11 (3 min).
The figure (1 min): the surface shows the field at one moment. The gold line shows the power in each direction, far away. Click 1: the second source appears. Ask where a receiver gets nothing: along the line of the pair, because one wave has half a wavelength further to go. Click 2: one current is reversed, and the pattern turns. The slider sets any phase in between: the beam moves without a movement of the antenna.
On the board (2 min): draw the two elements a distance d apart and two parallel rays at the angle theta. Mark the path difference d cos(theta). Half of it, with half of alpha, is the phase of each element, and the sum of the two exponentials is 2 cos. Every line is on a slide after the closing slide.
Then two checks at theta = 90 degrees: alpha = 0 gives 2, alpha = pi gives 0. The video on beam steering is after the closing slide.
A pattern is the pattern of one element times the array factor.
Ask: which alpha makes the two fields cancel when the elements are very close? Alpha equal to pi. That is the pair of currents from Lecture 9.
-->

---
layout: section
part: 2
colour: cyan
chrome: false
---

# Common-mode current on a cable

<!--
Section slide, a few seconds. The path that explains our measurement.
-->

---
part: 2
glow: right
---

# Signal current, or differential mode

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-center">
<Live10 name="signal" :step="1" :height="370" alt="Two wires of a cable with currents in opposite directions, and the waves that they send to the antenna. The two waves have opposite signs, and their sum is about 1600 times smaller than one of them." />
<div>

The signal goes out on one wire and returns on the other, $1\ \text{mm}$ away.

$$E_D = \frac{60\pi\,I_D\,\ell}{\lambda r} \times \frac{2\pi s}{\lambda}$$

The second factor is $0.0006$ at $30\ \text{MHz}$.

</div>
</div>

<!--
Clock 0:11 to 0:13 (2 min).
This is Lecture 9 again, with a cable instead of a trace: alpha is pi, and only the phase difference ks is left.
The two currents run in opposite directions, so their waves have opposite signs. The slider pulls the wires apart: even at 10 cm the sum is still 16 times smaller than one wave.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

# Common-mode current

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-center">
<Live10 name="common" :step="$clicks" :height="370" alt="Two wires of a cable with currents in the same direction. After the click the waves of the two wires are shown: they are equal, and their sum is twice as large as one of them." />
<div>

Now both wires carry current in the same direction. **Compared with one wire, the field at the antenna is**

<div class="mt-3">
<Predict :mono="false" :options="['zero', 'the same', 'twice as large']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>

<div v-click="1" class="mt-4">

$$E_C = \frac{60\pi\,I_C\,\ell}{\lambda r}$$

$I_C$ is the **total** current. There is no small factor.

</div>
</div>
</div>

<!--
Clock 0:13 to 0:15 (2 min).
Poll, then click. The waves of the two wires now have the same sign, and the distance between the wires does not matter. Now alpha is zero and the array factor is 2.
Ask where this current returns. Not in the cable: it returns through the capacitance to the surroundings (displacement current, Lecture 2).
A ferrite ring clamped round the cable measures the total current (Ampère, Lecture 2). It does not see the signal.
Paul et al. write the formula with the current of one wire. Then the constant is twice as large.
-->

---
part: 2
glow: right
clicks: 1
class: task
---

<div class="task-note">In pairs, 3 minutes</div>

# Exercise: common-mode current on the cable

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4 items-start">
<div class="try" text-lg>

${\ell = 1\ \text{m}}$, ${s = 1\ \text{mm}}$, ${r = 3\ \text{m}}$, ${\lambda = 10\ \text{m}}$

**1.** The signal current is $1\ \text{mA}$. Find its field $E_D$.

**2.** We measured $251\ \mu\text{V/m}$. Which $I_C$ gives this field?

</div>
<div v-click="1" text-lg>

**1.** One wire: $\dfrac{188.5 \times 10^{-3} \times 1}{10 \times 3} = 6.3\ \text{mV/m}$

times $6.3\times 10^{-4}$: $3.9\ \mu\text{V/m}$, or $12\ \text{dB}\mu\text{V/m}$

**2.** $I_C = \dfrac{251\times 10^{-6} \times 30}{188.5} =$ $40\ \mu\text{A}$

This is $25$ times smaller than the signal current.

</div>
</div>

<!--
Clock 0:15 to 0:19 (4 min): 3 in pairs, 1 together.
On the board (the last 2 min): solve question 2 with the class. Write E = 60 pi I l / (lambda r), solve for I, and put in 251 microvolts per metre: 40 microamperes.
The signal in the cable is 28 dB below the limit. The common-mode current alone explains the measurement.
Go back to the poll: 40 microamperes, 20 on each wire. The radiated field depends on the current and on the distance to its return, not on the current alone.
Two simplifications: the current is taken as constant along the cable, and the product as small. The result is good enough to choose a method, and the test then confirms it.
-->

---
part: 2
glow: right
---

# Source of the common-mode current

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture10/cable-drive.svg'" class="fig" style="height: 265px" alt="A circuit board inside a metal enclosure. A noise voltage of 6 mV in the board ground drives a current along the USB cable. The current returns through the capacitance between the cable and the floor, walls and other equipment.">
</div>
<div>

A noise voltage on the board ground drives the whole cable. The impedance of this circuit is about $150\ \Omega$:

$$40\ \mu\text{A} \times 150\ \Omega = 6\ \text{mV}$$

</div>
</div>

<div class="dcheck mt-5">

**For comparison:** Ott measured $15\ \text{mV}$ across a solid ground plane, and $75\ \text{mV}$ with a slot in it.

</div>

<!--
Clock 0:19 to 0:21 (2 min).
This slide uses results of five earlier lectures: the clock (1), the displacement current (2), the inductance of the ground (3), the return current (7) and the radiation of a wire (9).
The values of Ott are from his own test board with a fast pulse, not from our product (Ott, section 16.3). They show that a few millivolts are a typical value.
150 ohm is a typical value for a cable above a floor. The immunity standard IEC 61000-4-6 uses the same number.
Reading: Ott section 12.3; Paul et al. Ch. 8, section 8.1.
-->

---
layout: section
part: 3
colour: pink
chrome: false
---

# Reducing the radiation

<!--
Section slide, a few seconds. Changes to the cable and the board, and their cost.
-->

---
part: 3
glow: left
---

# Connection of the cable shield

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-1 items-center">
<div>
<img :src="'figures/lecture10/shield-bond.svg'" class="fig" style="height: 365px" alt="Top: the cable shield passes through the wall and is joined to the board by a wire. The current flows on the outside of the shield. Bottom: the shield is clamped to the wall all round. The current returns to the board inside the enclosure.">
</div>
<div>

**A wire to the board** (a pigtail): the noise voltage drives a current on the outside of the shield.

**A clamp all round** makes the shield a part of the enclosure. The current returns **inside**.

</div>
</div>

<!--
Clock 0:21 to 0:23 (2 min).
At 30 MHz a wire of 20 nH has a reactance of 3.8 ohm, so it is not a good ground connection.
This reduces the common-mode current at its source, and it costs little if it is planned early: a USB connector with a metal shell that touches the enclosure on all sides.
It works because of the skin effect (Lecture 5): at 30 MHz the current on the inner side of the metal and the current on the outer side are separate.
In our product the connector sits on the board and does not touch the enclosure, so this needs a new mechanical part.
-->

---
part: 3
glow: right
clicks: 2
class: task
---

<div class="task-note">On your own, 2 minutes</div>

# Exercise: ferrite on the cable

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-3 items-center">
<div>
<img :src="'figures/lecture10/ferrite-impedance.svg'" class="fig" style="height: 300px" alt="Impedance of a clip-on ferrite from 1 MHz to 1 GHz. It rises to 150 ohms at 30 MHz and about 210 ohms at 100 MHz. Above about 20 MHz the resistance is larger than the reactance.">
</div>
<div>
<div class="try" text-lg>

The ferrite adds $150\ \Omega$. With $N$ turns it adds $N^2$ times as much. **Find the current from $6\ \text{mV}$, and the level.**

</div>
<div class="mt-4">

| | Impedance | $I_C$ | Level |
|---|---|---|---|
| None | $150\ \Omega$ | $40\ \mu\text{A}$ | $48$ |
| One turn | $300\ \Omega$ | <span v-click="1">$20\ \mu\text{A}$</span> | <span v-click="1">$42$</span> |
| **Two turns** | $750\ \Omega$ | <span v-click="2">$8\ \mu\text{A}$</span> | <span v-click="2">$34$</span> |

</div>

</div>
</div>

<!--
Clock 0:23 to 0:26 (3 min): 2 alone, 1 together.
Levels are in dB microvolts per metre at 3 m. Half the current is 6 dB less; a fifth is 14 dB less.
The signal is not changed: its two currents are opposite and their magnetic fields cancel in the core.
Above 20 MHz the core is mainly a resistance. It converts the noise into heat.
We add the magnitudes, which is slightly optimistic. With the phase, one pass gives 5.7 dB and two turns 13.8 dB. N squared is the ideal value; the capacitance between the turns reduces it at high frequencies.
A ferrite helps only if its impedance is large compared with the 150 ohm of the circuit.
Reading: Paul et al. Ch. 5, sections 5.8 and 5.9; Ott section 5.7.
-->

---
part: 3
glow: left
clicks: 1
class: task
---

# Experiment: ferrite on a USB cable

<div class="mt-3">

A small power converter runs from a $1\ \text{m}$ USB cable. A spectrum analyser with a whip antenna stands $30\ \text{cm}$ away.

</div>

<div class="grid grid-cols-[1fr_1.15fr] gap-12 mt-5 items-start">
<div>
<div class="label">The highest peak</div>
<div class="mt-3">
<Predict :mono="false" :options="['stays the same', 'falls by 5 to 15 dB', 'disappears']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Write down the highest peak**

no ferrite: ______ dBm

ferrite at the converter: ______ dBm

ferrite in the middle: ______ dBm

two ferrites at the converter: ______ dBm

</div>
<div v-click="1" class="mt-3">

A ferrite reduces the current, but does not remove it. The second one adds less than the first.

</div>
</div>
</div>

<!--
Clock 0:26 to 0:32 (6 min).
Poll first (1 min), then measure without and with the ferrite.
Kit: Adafruit 4683 converter board (3.3 V output) on a 1 m USB cable from a sealed commercial charger, load of three 200 ohm resistors in parallel; tinySA with its whip parallel to the cable; Würth 74271111 clip-on ferrite.
Settings: 30 to 300 MHz, RBW 100 kHz, maximum hold for 10 s. Store the first trace, clip the ferrite about 5 cm from the converter, clear and measure again.
Expected: the broad peaks fall by 5 to 15 dB. In the middle of the cable the ferrite usually helps less, because the current is not the same everywhere on the cable.
Two ferrites: in the model of the last exercise the first one gives 6 dB, and the second one only 3.5 dB more, because the impedances add in one circuit: 150, 300, 450 ohm. The design task uses this result. If the core has room, a second turn through one ferrite is better, because its impedance grows with the square of the turns.
This is also the fastest test in a laboratory: if a ferrite on one cable changes the result, that cable radiates.
-->

---
part: 3
glow: left
clicks: 1
class: task
---

<div class="task-note">In pairs, 3 minutes</div>

# Discussion: the cable or the board

<div class="grid grid-cols-[1fr_1.12fr] gap-11 mt-3 items-start">
<div text-lg>

**1.** On another product, a ferrite with one turn halves the current on the cable. The reading falls only from $48$ to $47\ \text{dB}\mu\text{V/m}$. Assume that two fields add in phase:

$$\begin{aligned}E_{\text{cable}} + E_{\text{other}} &= 251\ \mu\text{V/m}\\ \tfrac12 E_{\text{cable}} + E_{\text{other}} &= 224\ \mu\text{V/m}\end{aligned}$$

Which part is larger?

<div v-click="1" class="ans">

$E_{\text{cable}} = 54$ and $E_{\text{other}} = 197\ \mu\text{V/m}$

</div>
</div>
<div text-lg>

**2.** On **our** product the ferrite helps as expected.

**Engineer A:** keep the ferrite. The product passes this week, and the cost is known.

**Engineer B:** the source is the noise voltage on the board. Repair the board, or the next cable will radiate again.

Which statement can you support? Write your **claim**, the **evidence** that you have, and the evidence that is still missing.

</div>
</div>

<!--
Clock 0:32 to 0:36 (4 min): 3 in pairs, 1 to collect the claims.
Click after about one minute. Here the cable is not the main source, although the ferrite works. A repair without this test would have been the wrong repair.
Both statements are common in industry. A is often right for a product that is already in production, B for the next version.
Students who need a start: who chooses the cable after the product is sold?
Evidence that is still missing on our product: a measurement with another cable, with the cable removed, and with a different clock frequency.
Collect one argument for each statement before the next slide.
-->

---
part: 3
glow: right
clicks: 1
---

# Evidence for the source of a signal

<div class="mt-3" text-lg>

**In research:** the Parkes radio telescope in Australia recorded short signals that looked like pulses from space, but came from the ground. Petroff and co-workers found the source.

</div>
<div class="rows-ten mt-3">

| Step | Result |
|---|---|
| **Observe:** a second receiver near the telescope | Emission near $2.4\ \text{GHz}$ at the same times |
| **Test 1:** cook with a microwave oven, and wait until the oven has finished | No signal |
| **Test 2:** open the door while the oven runs | Signals in about half of the attempts |

</div>
<div v-click="1" class="mt-4" text-lg>

The oven was the source, because the authors could **switch the signal on**. In the same way, a ferrite on a cable shows if this cable is the source.

**Open point:** the test shows **one** source. What would show that it is the **only** one?

</div>

<div class="footnote mt-3">

E. Petroff et al., *Mon. Not. R. Astron. Soc.* 451, 3933 (2015)

</div>

<!--
Clock 0:36 to 0:38 (2 min).
These signals were called perytons. The telescope observed at 1.4 GHz, and the emission at this frequency appeared when the magnetron was shut down by the open door.
The test on 17 March 2015 gave three signals, and six more with a second oven.
Click for the conclusion. Then return to both statements of the discussion: which test on our product switches the emission on and off?
Open point: in general a test cannot show this. It can only show that no signal remains when the known source is absent, for a time that is long enough. The authors also calculated that the ovens on the site could not have caused one well-known burst from 2001. That signal therefore needed another explanation.
-->

---
part: 3
glow: left
class: task
---

<div class="task-note">Design, in pairs, 4 minutes</div>

# Design task: 14 dB at the lowest cost

<div class="grid grid-cols-[1.25fr_1fr] gap-9 mt-3 items-start">
<div>
<div class="rows-ten">

| Change | Effect | Per unit | Once |
|---|---|---|---|
| Ferrite, one turn | $+150\ \Omega$ | £0.60 | – |
| Ferrite, two turns | $+600\ \Omega$ | £0.80 | – |
| Choke at the connector | $+90\ \Omega$ | £0.10 | £4000 |
| Slower clock edges | $-5.5\ \text{dB}$ | £0.01 | £4000 |
| Shield clamped to the wall | $-15\ \text{dB}$ | £0.20 | £15 000 |

</div>
<div class="mt-3" text-lg>

The cable circuit has $150\ \Omega$. The choke is a small ferrite core on the board, with both wires of the cable through it. Choke and slower edges need **one** new board, £4000 together.

**Lower the field by $14\ \text{dB}$ at the lowest cost per unit,** for $1000$ and for $100\,000$ units.

</div>
</div>
<div class="try" text-lg>

**Write down**

**1.** your change or combination

**2.** the reduction in decibels

**3.** the cost per unit for both numbers

**4.** the value in the table that you would check first

<div class="mt-6">

**Ways to begin:** one large change, several small changes, or a product without this cable.

</div>
</div>
</div>

<div class="footnote mt-3">

All prices, and the effect of the clamped shield, are assumed for this exercise.

</div>

<!--
Clock 0:38 to 0:43 (5 min): 1 to explain, 4 in pairs.
There is no single answer. Accept any design that has a calculation or a clear reason.
Say clearly that the prices are assumed. Real prices depend on the supplier and on the quantity.
Impedances add first, and then we take decibels: 20 log((150 + added)/150).
Walk round and look for designs that differ. Choose three for the board: one for a small series, one for a large series, and one combination.
If a pair is stuck: calculate the cost of the clamped shield for 1000 units, and then for 100 000.
-->

---
part: 3
glow: right
clicks: 2
---

# Comparison of designs

<div class="rows-ten mt-3">

| | Change | Reduction | $1000$ units | $100\,000$ units |
|---|---|---|---|---|
| **1** | Ferrite, two turns | $14\ \text{dB}$ | **£0.80** | £0.80 |
| **2** | Shield clamped to the wall | $15\ \text{dB}$ | £15.20 | **£0.35** |
| **3** | Slower edges, choke, ferrite with one turn | $14\ \text{dB}$ | £4.71 | £0.75 |
| **4** | Slower edges and choke | $10\ \text{dB}$ | £4.11 | £0.15 |
| **5** | A radio link and a battery, no cable | Complete | Higher | Higher |

</div>

<div v-click="1" class="mt-3" text-lg>

**From the calculation:** above $25\,000$ units the clamped shield costs less than the ferrite. For $100\,000$ units design 4 costs least, but it misses the requirement by $4\ \text{dB}$. Would you accept a smaller margin?

</div>
<div v-click="2" class="mt-2" text-lg>

**To discuss:** which costs are **not** in the table?

</div>

<!--
Clock 0:43 to 0:46 (3 min).
Start with the designs on the board, and use the table to compare them. These are examples, not the answers.
Break-even of designs 1 and 2: 15 000 / (0.80 - 0.20) = 25 000 units.
Design 3: the choke and one turn give 150 + 90 + 150 = 390 ohm, 8.3 dB, and the slower edges 5.5 dB, together 13.8 dB. The separate values, 4.1 and 6 dB, do not add, because both are in the same circuit.
Design 4: 5.5 + 4.1 = 9.6 dB. The level is 38.4, which is below the limit with a margin of 1.6 dB. Lecture 1 explains why we want 6 dB.
Costs that are not in the table: a customer who removes the ferrite or uses another cable, a second test, the time until the sale, the material and its recycling, and a product that disturbs a neighbour.
Ask for one sentence of reflection: which part of your design came from the calculation, and which part did not?
-->

---
part: 3
glow: left
---

# Summary

<div class="answer">

**Is the signal current the main source of cable radiation?** No. The common-mode current is, although it is $25$ times smaller than the signal current.

</div>

<div class="recap">

| Part | Main result |
|---|---|
| Dipoles, arrays and the radio link | A half-wave dipole has a radiation resistance of $73\ \Omega$. In decibels, $P_r = P_t + G_t + G_r - 20\log_{10}(4\pi r/\lambda)$. The array factor of two elements is $2\cos\!\left(\frac{kd\cos\theta + \alpha}{2}\right)$. |
| Common-mode current on a cable | A common-mode current of $40\ \mu\text{A}$ gives $48\ \text{dB}\mu\text{V/m}$. |
| Reducing the radiation | A ferrite with two turns reduces the level to $34$, which is $6\ \text{dB}$ below the limit. |

</div>

<!--
Clock 0:46 to 0:47 (1 min).
Return to the question in the title of the lecture and ask for the answer. Go through the three rows, then ask which learning outcome needs more practice.
The next slide is the summary of all ten lectures.
-->

---
part: 3
glow: right
---

# Summary of the course

<div class="rows-ten">

| Lecture | Topic | Result for the example product |
|---|---|---|
| **1** | Introduction to EMC | Third harmonic of the clock, $2.5$ times the limit |
| **2** | Maxwell's equations, integral form | $2.2\ \text{V}$ in the sensor lead, $0.2\ \text{V}$ if twisted |
| **3** | Maxwell's equations, point form | $23\ \Omega$ for a $15\ \text{cm}$ trace at $30\ \text{MHz}$ |
| **4** | Plane waves | $3\ \text{nW}$ radiated power at the limit |
| **5** | Lossy media | $15.5\ \mu\text{m}$ skin depth in aluminium |
| **6** | Reflection and shielding | $650\ \text{dB}$ for the wall, $34\ \text{dB}$ for the slot |
| **7** | Boundary value problems | $80\%$ of the return current within $4.8\ \text{mm}$ |
| **8** | Smith chart and matching | Two components remove a reflection of $38\%$ |
| **9** | Antennas I | $19.5\ \text{dB}\mu\text{V/m}$ from the board |
| **10** | Antennas II | $48\ \text{dB}\mu\text{V/m}$ from the cable, $34$ with a ferrite |

</div>

<!--
Clock 0:47 to 0:49 (2 min).
Do not read the table aloud. Ask which two rows together explain the measured field (1 and 10), and which rows show that the other paths are small (5, 6 and 9).
Then one minute with a neighbour: choose one topic to review before the revision sessions.
The method is the same in every project: estimate each path in decibels, work on the largest one, and confirm by measurement.
-->

---
layout: end
chrome: false
---

<h1 class="cv-title">End of the lectures</h1>

<div class="cv-sub">Tutorials, handouts and past papers are on the course page</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen and take questions. Tell the students where the tutorials, the handouts and the past papers are, and when the two revision sessions take place.
-->

---
glow: right
clicks: 2
---

# Field level with a ferrite

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-3 items-center">
<div>
<LevelBars step :clicks="$clicks + 1" :items="[{ name: 'Cable without a ferrite', level: 48 }, { name: 'One turn', level: 42 }, { name: 'Two turns', level: 34 }]" />
<div class="muted mt-1" text-base>

Levels in $\text{dB}\mu\text{V/m}$ at $30\ \text{MHz}$ and $3\ \text{m}$

</div>
</div>
<div>

With two turns the calculated level is $34\ \text{dB}\mu\text{V/m}$. This is $6\ \text{dB}$ below the limit.

A new measurement must confirm the calculation. A USB connector that is clamped to the enclosure would be the next step in the design.

</div>
</div>

<!--
Not part of the 50 minutes. For students to read at home: the numbers of the ferrite exercise as levels.
The limit is 40, so the margin is 6 dB, as in Lecture 1.
More shielding on the board would not change the result: the board gives 19.5 and the signal in the cable 12.
Slower clock edges (Lecture 1) give up to 5.5 dB more at almost no cost, if the circuit allows them.
-->

---
glow: left
---

# Emission paths of the enclosure

<Routes class="mt-5" :states="['out', 'unlikely', 'out', 'now']" :notes="['Shielding of about 650 dB', 'Shielding of about 34 dB', '19.5 dBµV/m of the measured 48', 'One USB cable, 1 m long']" />

<!--
Not part of the 50 minutes. The state of the investigation before this lecture. Show it at the start if the class needs a reminder.
Review the three results.
Since Lecture 9 the slot can also be neglected: the board gives only 19.5 dB microvolts per metre even without an enclosure, so 48 cannot come through a slot.
-->

---
glow: left
clicks: 3
---

# Derivation: array factor of two elements

<div class="mt-1">

Two equal elements, a distance $d$ apart. Their currents differ in phase by $\alpha$. **Find:** the total field far away.

</div>

<div class="deriv mt-1">
<div v-click="1" class="dstep">
<div class="dmath">

$$E = E_0\!\left(\frac{e^{-jkR_1}}{R_1}\,e^{+j\alpha/2} + \frac{e^{-jkR_2}}{R_2}\,e^{-j\alpha/2}\right)$$

</div>
<div class="dwhy">

**1. Superposition** of the two far fields

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$R_{1,2} \approx r \mp \frac{d}{2}\cos\theta$$

</div>
<div class="dwhy">

**2. Far away** the path difference matters only in the phase

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$E = E_{\text{single}} \times 2\cos\!\left(\frac{kd\cos\theta + \alpha}{2}\right)$$

</div>
<div class="dwhy">

**3. Array factor:** between $0$ and $2$

</div>
</div>
</div>

<!--
Backup: every line, for a question or for revision.
Line 2: the difference between R1 and R2 is far too small to change the amplitude, but half a wavelength changes the sign of the field. That is why it stays in the phase. Line 3: the sum of the two exponentials is 2 cos.
-->

---
layout: video
wide: 1.3
part: 1
video: /videos/part6/P6-59-TwoElementArray-Blender.mp4
vtitle: Two-element antenna array
---

# Beam steering

::right::

<div class="label">In the video</div>

The antennas do not move. Only the phase $\alpha$ of one current changes.

Where the fields are in phase, the field is **twice** as large. Where they are opposite, it is **zero**.

<div class="label" mt-4>In use</div>

Base stations for mobile phones and radar in cars steer their beams in this way.

<!--
Not part of the 50 minutes. For students to read at home, or for a lecture that ends early.
Play once without talking. Point at the phasor picture: the green arrow is the sum of the two red ones.
The spacing is half a wavelength. The total power is not increased, only redistributed.
-->

---
part: 1
glow: left
clicks: 3
class: exam
---

<div class="task-note">Exam practice, Section B, 10 marks</div>

# Review question: radio link to a drone

<div class="try mt-3" text-base>

A drone transmits $P_t = 250\ \text{mW}$ ($24\ \text{dBm}$) at $2.4\ \text{GHz}$ ($\lambda = 0.125\ \text{m}$) with a half-wave dipole ($G_t = 2.15\ \text{dBi}$). The receiving array on the ground has $G_r = 10\ \text{dBi}$ and is $r = 2\ \text{km}$ away. The weakest signal that the receiver can use is $-90\ \text{dBm}$. **(a)** Find the path loss in dB. *(4 marks)* **(b)** Find $P_r$ in dBm. By how many decibels is it above the weakest usable signal? *(4 marks)* **(&#99;)** How does $P_r$ change at a distance of $4\ \text{km}$? *(2 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\text{path loss} = 20\log_{10}\!\left(\frac{4\pi r}{\lambda}\right) = 20\log_{10}\!\left(\frac{4\pi\cdot 2000}{0.125}\right) = \mathbf{106.1\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) Path loss:** $4\pi r/\lambda = 2.01\times 10^5$ *(4 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$P_r = P_t + G_t + G_r - 106.1 = 24 + 2.15 + 10 - 106.1 = \mathbf{-70\ \text{dBm}}$$

</div>
<div class="dwhy">

**(b) Received power:** $20\ \text{dB}$ above the weakest usable signal *(4 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Twice the distance:** since $P_r \propto 1/r^2$, the received power falls by $20\log_{10}(2) = \mathbf{6.0\ \text{dB}}$ to $-76\ \text{dBm}$, which is $14\ \text{dB}$ above the weakest usable signal *(2 marks)*. Keep $r$ and $\lambda$ in the same unit.

</div>
</div>

<div class="reading mt-2">

**Reading:** Paul et al. (3rd ed.) Ch. 5 §5.8–5.9, Ch. 7 §7.2–7.5, §7.8, Ch. 8 §8.1, Ch. 11 §11.5; Ott (2009) §5.7, §12.3–12.4, §18.8; Sevgi (2017) §4.6, §5.2, §10.2.3.

</div>

<!--
Not part of the 50 minutes.
-->

---
layout: video
part: 2
video: /videos/part6/P6-60-CommonModeRadiation-Blender.mp4
vtitle: Differential- and common-mode radiation
---

# Radiation patterns of the two modes

::right::

<div class="label">In the video</div>

With **opposite** currents the pattern is small. With currents in the **same direction** it is large.

<div class="label" mt-4>In numbers</div>

At $30\ \text{MHz}$ the limit is reached with $20\ \text{mA}$ of signal, or with only $8\ \mu\text{A}$ of common-mode current on each wire.

<!--
Not part of the 50 minutes. For questions and for students at home.
The wire spacing in the video is 1.27 mm. It counts the common-mode current of one wire: 8 microamperes on each of two wires is 16 in total.
-->

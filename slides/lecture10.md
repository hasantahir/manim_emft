---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 10: Antennas II, arrays and cables'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 10: half-wave dipole, two-element array, the field of a
  cable, common-mode current and how to reduce it, and the Friis equation.
  Hasan T Abbas, University of Glasgow.
block: 6
lectureTag: 'ENG3023 · Lecture 10'
parts: ['Dipoles and gain', 'Arrays and cable currents', 'Radio link and summary']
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

<h1 class="cv-title">Antennas II: <span>arrays and cables</span></h1>

<div class="cv-sub">Lecture 10: How much field does a cable radiate, and how do we reduce it?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The whole lecture answers one question: does the current on the USB cable explain the measurement, and how do we bring the product 6 dB below the limit?

- 0:00 to 0:03  The problem: 1 m of cable leaves the enclosure.
- 0:03 to 0:10  Half-wave dipole; gain and effective area.
- 0:10 to 0:23  Two-element array, used for beams and for the two currents of a cable.
- 0:23 to 0:32  Exercise with our cable; where the current comes from; bonding the shield.
- 0:32 to 0:43  Ferrite, live experiment, result for the product.
- 0:43 to 0:50  Friis equation and the results of all ten lectures.

If time runs short, leave out the video about beam steering and the table of antenna terms; both are in the handout.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue ">Vote by hand</span></div>

<div class="eyebrow">Problem · The USB cable</div>

# Electric field of a USB cable

<div class="grid grid-cols-[1.25fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture10/cable-field.svg'" class="fig" style="height: 335px" alt="A metal enclosure with a circuit board that gives 19.5 dB microvolts per metre. A USB cable, 1 m long, hangs down from it with an unknown current. The test antenna, 3 m away, measures 48 dB microvolts per metre.">
</div>
<div text-lg>

Our board alone gives $19.5\ \text{dB}\mu\text{V/m}$ at $30\ \text{MHz}$. We measured $48$, and the limit is&nbsp;$40$.

A USB cable, $1\ \text{m}$ long, leaves the enclosure.

**Which current on it gives $48\ \text{dB}\mu\text{V/m}$ at $3\ \text{m}$?**

<div class="mt-4">
<Predict :mono="false" :options="['40 mA', '1 mA', '40 µA']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:00 to 0:03 (3 min).
Vote by hand. We calculate the current in the second part of the lecture: 40 microamperes.
Lecture 9 gives the method: 60 pi I l over lambda r. Strong students can already find the answer.
48 dB microvolts per metre is 251 microvolts per metre, 2.5 times the limit. We want to end 6 dB below the limit, at 34.
All currents and fields are rms values.
-->

---
part: 1
glow: left
---

<div class="eyebrow">Dipoles and gain · Resonant wire antenna</div>

# The half-wave dipole

<img :src="'figures/lecture10/halfwave.svg'" class="fig" style="height: 215px" alt="Left: a half-wave dipole, fed at the centre. The current is largest at the feed and zero at the ends. Right: its power pattern has a half-power beamwidth of 78 degrees, compared with 90 degrees for a short dipole.">

<div class="grid grid-cols-2 gap-10 mt-2" text-base>
<div>

The current is zero at the open ends, $I(z) = I_0\cos kz$. The sum of the fields of all short elements is

$$F(\theta) = \frac{\cos\!\left(\frac{\pi}{2}\cos\theta\right)}{\sin\theta}$$

</div>
<div>

- **Input impedance:** $73 + j42.5\ \Omega$. A slightly shorter dipole, about $0.48\,\lambda$, has no reactance.
- **Directivity:** $1.64$ ($2.15\ \text{dBi}$). A short dipole has $1.5$.
- **A cable:** $1\ \text{m}$ is half a wavelength at $150\ \text{MHz}$. There it radiates efficiently.

</div>
</div>

<!--
Clock 0:03 to 0:07 (4 min).
Compare with Lecture 9: our 15 cm trace had a radiation resistance of 0.18 ohm. The half-wave dipole has 73 ohm, close to a 50 ohm system.
The last point matters for the test: a cable is not designed as an antenna, but at some frequency it has the right length to be one.
A dipole can be trimmed by cutting its arms. If time allows, show it on the network analyser: 1 cm less on each arm moves the minimum of S11 from about 475 to 510 MHz.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Dipoles and gain · Definitions</div>

# Gain and effective area

<div class="compact mt-4">

| Quantity | Definition | Meaning |
|---|---|---|
| **Directivity $D$** | $D = \dfrac{S_{\text{max}}}{P_{\text{rad}}/(4\pi r^2)}$ | Largest power density, compared with equal radiation in all directions |
| **Radiation efficiency $e_r$** | $e_r = \dfrac{R_r}{R_r + R_{\text{loss}}}$ | Part of the input power that is radiated and not lost as heat |
| **Gain $G$** | $G = e_r\,D$, in $\text{dBi}$ | The number in a data sheet |
| **Effective area $A_e$** | $A_e = \dfrac{\lambda^2}{4\pi}\,G$ | Received power divided by the power density at the antenna |

</div>

<div class="dcheck mt-5">

An antenna is passive. A high gain does not add power. It sends more of the same power in one direction, and less in the others.

</div>

<!--
Clock 0:07 to 0:10 (3 min).
Go through the rows quickly. The effective area is used in the Friis equation at the end of the lecture.
The relation between gain and effective area holds for every antenna, large or small.
-->

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Arrays and cable currents · Derivation</div>

# Two-element array

<div class="muted" text-base mt-1>

Two equal elements, a distance $d$ apart, carry currents $I_0 e^{+j\alpha/2}$ and $I_0 e^{-j\alpha/2}$.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\vec{E}_{\text{tot}} = \vec{E}_0(\theta)\!\left(\frac{e^{-jk R_1}}{R_1}e^{+j\alpha/2} + \frac{e^{-jk R_2}}{R_2}e^{-j\alpha/2}\right)$$

</div>
<div class="dwhy">

**1. Superposition:** add the far fields of the two elements

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$R_{1,2} \approx r \mp \frac{d}{2}\cos\theta\ \text{(phase)}, \qquad R_{1,2} \approx r\ \text{(amplitude)}$$

</div>
<div class="dwhy">

**2. Far away, the rays are parallel:** the path difference matters only in the phase

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\vec{E}_{\text{tot}} = \underbrace{\vec{E}_{\text{single}}(r,\theta)}_{\text{one element}} \times \underbrace{2\cos\!\left(\frac{kd\cos\theta + \alpha}{2}\right)}_{\text{array factor}}$$

</div>
<div class="dwhy">

**3. Pattern multiplication:** $e^{+j\psi/2} + e^{-j\psi/2} = 2\cos(\psi/2)$, with $\psi = kd\cos\theta + \alpha$

</div>
</div>
<div v-click="4" class="dcheck">

**Two wires of a cable** ($d = s \ll \lambda$): equal currents ($\alpha = 0$) give a factor of $2$, so the fields **add**. Opposite currents ($\alpha = \pi$) give $ks\cos\theta \ll 1$, so the fields almost **cancel**.

</div>
</div>

<!--
Clock 0:10 to 0:16 (6 min).
Stop at line 2. The difference between R1 and R2 is far too small to change the amplitude, but half a wavelength changes the sign of the field. That is why it stays in the phase.
Line 3 is general: a pattern is the pattern of one element times the array factor.
The last line is the result we need today. With alpha equal to pi it is the pair of currents from Lecture 9, with the same factor ks.
-->

---
layout: video
wide: 1.3
part: 2
video: /videos/part6/P6-59-TwoElementArray-Blender.mp4
vtitle: Two-element antenna array
---

<div class="eyebrow">Arrays and cable currents · Phase</div>

# Beam steering by phase shift

::right::

<div class="label">What to watch</div>

The spacing stays $d = \lambda/2$. Only the phase $\alpha$ of one current changes.

The main beam is steered from **broadside** ($\alpha = 0$) to **end-fire** ($\alpha = \pm\pi$) without mechanical movement.

<div class="label" mt-1>Physical meaning</div>

The two fields add as **phasors**: twice the field where they are in phase, zero where they are opposite. The total power is not increased, only redistributed.

<div class="label" mt-1>Applications</div>

5G base stations, automotive radar, satellites.

<!--
Clock 0:16 to 0:18 (2 min).
Play once without talking. Point at the phasor picture: the green arrow is the sum of the two red ones.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Arrays and cable currents · Cable</div>

# Differential-mode and common-mode current

<img :src="'figures/lecture10/cm-dm.svg'" class="fig mt-3" style="height: 235px" alt="Left: opposite currents on the two wires. Magnetic field lines stay close to each wire and the fields almost cancel at a distance. Right: equal currents in the same direction. The field lines enclose both wires and the fields add. This current returns through the capacitance to the surroundings.">

<div class="grid grid-cols-2 gap-10 mt-3" text-base>
<div>
<div class="label">Differential mode, the signal</div>

$$E_D = \frac{60\pi\,I_D\,\ell}{\lambda r} \times \frac{2\pi s}{\lambda}$$

The field of one wire, reduced by the factor $ks$.

</div>
<div>
<div class="label">Common mode, not wanted</div>

$$E_C = \frac{60\pi\,I_C\,\ell}{\lambda r}$$

$I_C$ is the **total** current on the cable. A clamp-on current probe measures it.

</div>
</div>

<!--
Clock 0:18 to 0:21 (3 min).
Both formulas come from the array factor. Opposite currents give ks; equal currents give the field of one wire with the total current.
A ferrite ring clamped round the cable measures the total current (Ampère, Lecture 2). It does not see the differential mode.
Paul et al. write the formula with the current of one wire. Then the constant is twice as large. The next video does the same.
-->

---
layout: video
part: 2
video: /videos/part6/P6-60-CommonModeRadiation-Blender.mp4
vtitle: Differential- and common-mode radiation
---

<div class="eyebrow">Arrays and cable currents · Patterns</div>

# Radiation of differential and common modes

::right::

<div class="label">What to watch</div>

With **opposite** currents the pattern is small. With currents in the **same direction** it is large.

<div class="label" mt-4>Numerical comparison</div>

At $30\ \text{MHz}$ and $3\ \text{m}$, the limit is reached with $20\ \text{mA}$ of signal current, or with only $8\ \mu\text{A}$ of common-mode current on each wire.

<!--
Clock 0:21 to 0:23 (2 min).
Play once without talking. The wire spacing in the video is 1.27 mm. It counts the common-mode current of one wire: 8 microamperes on each of two wires is 16 in total.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue calm">Work in pairs · 3 min</span></div>

<div class="eyebrow">Arrays and cable currents · Exercise</div>

# Common-mode cable current

<div class="grid grid-cols-[1fr_1.25fr] gap-10 mt-4 items-start">
<div class="try" text-lg>

$\ell = 1\ \text{m}$, $s = 1\ \text{mm}$, $r = 3\ \text{m}$, $f = 30\ \text{MHz}$, $\lambda = 10\ \text{m}$

**1.** The signal current is $1\ \text{mA}$. Find its field $E_D$.

**2.** We measured $251\ \mu\text{V/m}$. Which common-mode current $I_C$ gives this field?

</div>
<div v-click="1" text-lg>

**1.** One wire alone: $\dfrac{188.5 \times 10^{-3} \times 1}{10 \times 3} = 6.3\ \text{mV/m}$

With $ks = 6.3 \times 10^{-4}$: $E_D = 3.9\ \mu\text{V/m}$, or $12\ \text{dB}\mu\text{V/m}$

**2.** $I_C = \dfrac{251 \times 10^{-6} \times 10 \times 3}{188.5 \times 1} = \mathbf{40\ \mu\text{A}}$

</div>
</div>

<div class="say small mt-8 text-center">

A common-mode current <span class="mark">25 times smaller</span> than the signal gives a field 64 times larger.

</div>

<!--
Clock 0:23 to 0:27 (4 min): 3 in pairs, 1 together.
Go back to the vote. The answer is 40 microamperes, 20 on each wire.
The signal in the cable is 28 dB below the limit. The common-mode current alone explains the measurement.
Two simplifications: the current is taken as constant along the cable, and the product as small. The result is good enough to choose a remedy, and the test then confirms it.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Arrays and cable currents · The source</div>

# Source of the common-mode current

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-4 items-center">
<div>
<img :src="'figures/lecture10/cable-drive.svg'" class="fig" style="height: 250px" alt="A circuit board inside a metal enclosure. A noise voltage of 6 mV in the board ground drives a current along the USB cable. The current returns through the capacitance between the cable and the floor, walls and other equipment.">
</div>
<div text-lg>

A small noise voltage on the board ground drives the whole cable. The circuit closes through the capacitance to the surroundings.

At $30\ \text{MHz}$ this circuit has an impedance of about $150\ \Omega$:

$$V = 40\ \mu\text{A} \times 150\ \Omega = 6\ \text{mV}$$

</div>
</div>

<div class="dcheck mt-6">

**Compare with Lecture 7:** our trace causes $15\ \text{mV}$ across one inch of a solid ground plane, and up to $75\ \text{mV}$ across a slot. A few millivolts are always there.

</div>

<!--
Clock 0:27 to 0:30 (3 min).
This is the point where the lectures meet: the clock (1), the inductance of the ground (3), the return current (7) and the radiation of a wire (9).
The cable ends in the air, or at a charger. The displacement current closes the circuit (Lecture 2).
150 ohm is a typical value for a cable above a floor. The immunity standard IEC 61000-4-6 uses the same number.
Reading: Ott section 12.3; Paul et al. Ch. 8, section 8.1.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Arrays and cable currents · Shield connection</div>

# Mitigation 1: Bonding the cable shield

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-1 items-center">
<div>
<img :src="'figures/lecture10/shield-bond.svg'" class="fig" style="height: 375px" alt="Top: the cable shield passes through the wall and is joined to the board by a wire. The current flows on the outside of the shield. Bottom: the shield is clamped to the wall all round. The current returns to the board inside the enclosure.">
</div>
<div text-lg>

**Connected to the board by a wire (a pigtail):** the noise voltage of the board drives the shield, and the current flows outside.

At $30\ \text{MHz}$ a wire of $20\ \text{nH}$ has a reactance of $3.8\ \Omega$, so it is not a good ground connection.

**Clamped to the wall all round:** the shield becomes a part of the enclosure. The current returns inside.

</div>
</div>

<!--
Clock 0:30 to 0:32 (2 min).
This removes the cause, and it is free if it is planned early: a USB connector with a metal shell that touches the enclosure on all sides.
It works because of the skin effect (Lecture 5): at 30 MHz the current on the inner side of the metal and the current on the outer side are separate.
In our product the connector sits on the board and does not touch the enclosure, so this needs a new mechanical part.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Arrays and cable currents · Impedance</div>

# Mitigation 2: Ferrite on the cable

<div class="grid grid-cols-[1.05fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture10/ferrite-impedance.svg'" class="fig" style="height: 305px" alt="Impedance of a clip-on ferrite from 1 MHz to 1 GHz. It rises to 150 ohms at 30 MHz and about 210 ohms at 100 MHz. Above about 20 MHz the resistance is larger than the reactance.">
</div>
<div>
<div class="compact">

| Our cable | Impedance | $I_C$ | Field |
|---|---|---|---|
| **No ferrite** | $150\ \Omega$ | $40\ \mu\text{A}$ | $48$ |
| **One pass** | $150 + 150\ \Omega$ | $20\ \mu\text{A}$ | $42$ |
| **Two turns** | $150 + 600\ \Omega$ | $8\ \mu\text{A}$ | $\mathbf{34}$ |

</div>
<div class="muted mt-1" text-sm>

Field in $\text{dB}\mu\text{V/m}$ at $3\ \text{m}$. The limit is $40$.

</div>
<div class="mt-4" text-base>

- $N$ turns give $N^2$ times the impedance.
- The two signal currents are opposite. Their magnetic fields cancel in the core, so the signal is not changed.
- Above $20\ \text{MHz}$ the core is mainly a resistance. It converts the noise into heat.

</div>
</div>
</div>

<!--
Clock 0:32 to 0:36 (4 min).
Let the class calculate the second and third row before you show them: current is 6 mV divided by the sum.
The curve is typical for a clip-on NiZn ferrite. We add the magnitudes, which is slightly optimistic. With the phase, one pass gives 5.7 dB and two turns 13.8 dB.
N squared is the ideal value. In practice the capacitance between the turns reduces it at high frequencies.
A ferrite helps only if its impedance is large compared with the 150 ohm of the circuit.
Reading: Paul et al. Ch. 5, sections 5.8 and 5.9; Ott section 5.7.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · Vote</span></div>

<div class="eyebrow">Arrays and cable currents · Experiment</div>

# Measured effect of a ferrite

<div class="say small" mt-4>

A small power converter is fed through a $1\ \text{m}$ USB cable. A spectrum analyser with a whip antenna, $30\ \text{cm}$ away, shows $30$ to $300\ \text{MHz}$. We clip <span class="mark">one ferrite</span> onto the cable.

</div>

<div class="grid grid-cols-[1fr_1.15fr] gap-12 mt-6 items-start">
<div>
<div class="label">The highest peak</div>
<div class="mt-3">
<Predict :mono="false" :options="['Stays the same', 'Falls by 5 to 15 dB', 'Is no longer visible']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Write down the highest peak**

no ferrite: ______ dBm

ferrite at the converter: ______ dBm

ferrite in the middle: ______ dBm

</div>
<div v-click="1" class="mt-4" text-base>

One ferrite adds an impedance of the same size as that of the cable circuit. It reduces the current, but does not remove it.

</div>
</div>
</div>

<!--
Clock 0:36 to 0:41 (5 min).
Vote first (1 min), then measure without and with the ferrite.
Kit: Adafruit 4683 converter board (3.3 V output) on a 1 m USB cable from a sealed commercial charger, load of three 200 ohm resistors in parallel; tinySA with its whip parallel to the cable; Würth 74271111 clip-on ferrite.
Settings: 30 to 300 MHz, RBW 100 kHz, maximum hold for 10 s. Store the first trace, clip the ferrite about 5 cm from the converter, clear and measure again.
Expected: the broad peaks fall by 5 to 15 dB. In the middle of the cable the ferrite usually helps less, because the current is not the same everywhere on the cable.
This is also the fastest test in a laboratory: if a ferrite on one cable changes the result, that cable radiates.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Arrays and cable currents · Result</div>

# Emission level after mitigation

<div class="grid grid-cols-[1.25fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture10/levels.svg'" class="fig" style="height: 290px" alt="Field at 3 m and 30 MHz, in dB microvolts per metre, compared with the limit of 40. USB signal 11.9; board with its return current 19.5; cable with 40 microamperes 48; with one pass through a ferrite 42; with two turns 34.">
</div>
<div text-lg>

With two turns through one ferrite we calculate $34\ \text{dB}\mu\text{V/m}$. This is $14\ \text{dB}$ less than before, and $6\ \text{dB}$ below the limit.

The product **passes the test**, with the margin we asked for in Lecture&nbsp;1.

In the next prototype we bond the USB connector to the enclosure, and test again without the ferrite.

</div>
</div>

<div class="reading mt-4">

**Reading:** Paul et al. (3rd ed.) Ch. 5 §5.8 to 5.9, Ch. 7 §7.2 to 7.5, §7.8, Ch. 8 §8.1, Ch. 11 §11.5; Ott (2009) §5.7, §12.3 to 12.4, §18.8; Sevgi (2017) §4.6, §5.2, §10.2.3.

</div>

<!--
Clock 0:41 to 0:43 (2 min).
Ask the class which bar they would have worked on without the calculation. Many companies add shielding to the board first; it would not change the result.
A calculation chooses the remedy. The emissions test decides.
Slower clock edges (Lecture 1) give up to 5.5 dB more at no cost, if the circuit allows them.
-->

---
part: 3
glow: left
clicks: 3
---

<div class="eyebrow">Radio link and summary · Derivation</div>

# The Friis equation

<div class="grid grid-cols-[0.95fr_1.35fr] gap-9 mt-4 items-start">
<div>
<img :src="'figures/lecture10/friis.svg'" class="fig" style="height: 185px" alt="A transmitting antenna with power P t and gain G t, and a receiving antenna at the distance r with gain G r and effective area A e.">

<div v-click="3" class="dcheck mt-5">

**Our $2.4\ \text{GHz}$ radio**, $10\ \text{dBm}$, antennas of $0\ \text{dBi}$, gateway at $20\ \text{m}$: the path loss is $66\ \text{dB}$, so $P_r = 10 - 66 = \mathbf{-56\ \text{dBm}}$.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$S = \frac{P_t\,G_t}{4\pi r^2}, \qquad P_r = S\,A_e = S\,\frac{\lambda^2}{4\pi}\,G_r$$

</div>
<div class="dwhy">

**1.** Power density at the receiver, times its effective area

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{P_r}{P_t} = G_t\,G_r\left(\frac{\lambda}{4\pi r}\right)^2$$

</div>
<div class="dwhy">

**2.** The Friis equation. In decibels, $P_r = P_t + G_t + G_r - \text{FSPL}$, where the free-space path loss is $\text{FSPL} = 20\log_{10}(4\pi r/\lambda)$

</div>
</div>
</div>
</div>

<!--
Clock 0:43 to 0:47 (4 min).
The same equation gives the wanted signal of a radio and the interference from a transmitter.
Without the matching network of Lecture 8, 38% of the power is reflected, which costs 2.1 dB more. The full equation has a factor 1 minus gamma squared for each antenna.
Twice the distance costs 6 dB. Walls and people cost 3 to 20 dB more, so the free-space value is the best case.
Try it: read the signal strength on a phone at 1, 2, 4 and 8 m from an access point.
-->

---
class: tone-panel
part: 3
glow: right
---

<div class="eyebrow">Summary of the course</div>

# Summary of the course

<div class="compact mt-1" style="font-size: 0.8rem; line-height: 1.22">

| | Question | Result for our motor controller |
|---|---|---|
| **1** | Where does the interference come from? | Third harmonic of the clock, $48\ \text{dB}\mu\text{V/m}$ at $30\ \text{MHz}$ |
| **2** | How much voltage does the motor current induce? | $2.2\ \text{V}$; below $0.2\ \text{V}$ with a twisted lead |
| **3** | When does a circuit diagram stop being valid? | At $30\ \text{MHz}$ a $15\ \text{cm}$ trace is already $23\ \Omega$ |
| **4** | How strong is the field at the limit? | $100\ \mu\text{V/m}$, from only $3\ \text{nW}$ |
| **5** | How far does a field enter aluminium? | $15.5\ \mu\text{m}$ at $30\ \text{MHz}$ |
| **6** | How well does the enclosure shield? | $650\ \text{dB}$ through the wall, $34\ \text{dB}$ through the slot |
| **7** | Where does the return current flow? | $80\%$ within $4.8\ \text{mm}$ of the trace |
| **8** | How does the radio power reach the antenna? | Two components remove a reflection of $38\%$ |
| **9** | How much field does the board radiate? | $19.5\ \text{dB}\mu\text{V/m}$, far below the limit |
| **10** | How much field does the cable radiate? | $48\ \text{dB}\mu\text{V/m}$ from $40\ \mu\text{A}$; $34$ with a ferrite |

</div>

<div class="say small mt-4 text-center">

Source, path and receptor: you can now <span class="mark">calculate all three</span>.

</div>

<!--
Clock 0:47 to 0:50 (3 min).
Do not read the table. Ask which two lines together explain the failed test (1 and 10), and which lines excluded the other routes (5, 6 and 9).
The method is the same in every project: estimate each route in decibels, work on the largest one, and confirm by measurement.
Tell the students where the tutorials and past papers are.
-->

---
part: 3
glow: left
clicks: 3
---

<div class="cues"><span class="cue exam">Exam practice · Section B (10 marks)</span></div>

<div class="eyebrow">Self-check · Friis equation</div>

# Review question: UAV radio link

<div class="try mt-3" text-base>

A UAV transmits $P_t = 250\ \text{mW}$ ($+24\ \text{dBm}$) at $2.4\ \text{GHz}$ ($\lambda = 0.125\ \text{m}$) via a half-wave dipole ($G_t = 2.15\ \text{dBi}$) to a ground-station array ($G_r = 10\ \text{dBi}$) at range $r = 2\ \text{km}$. **(a)** Find the free-space path loss in dB. *(4 marks)* **(b)** Compute $P_r$ in dBm and the fade margin above a $-90\ \text{dBm}$ receiver sensitivity. *(4 marks)* **(&#99;)** How does $P_r$ change if range doubles to $4\ \text{km}$? *(2 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\text{FSPL} = 20\log_{10}\!\left(\frac{4\pi r}{\lambda}\right) = 20\log_{10}\!\left(\frac{4\pi\cdot 2000}{0.125}\right) = \mathbf{106.1\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) Free-space path loss:** check $4\pi r/\lambda = 2.01\times 10^5$ *(4 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$P_r = P_t + G_t + G_r - \text{FSPL} = 24 + 2.15 + 10 - 106.1 = \mathbf{-70.0\ \text{dBm}}$$

</div>
<div class="dwhy">

**(b) Received power:** $20.0\ \text{dB}$ margin above $-90\ \text{dBm}$ sensitivity *(4 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Doubling range ($2 \to 4\ \text{km}$):** since $P_r \propto 1/r^2$, received power drops by $20\log_{10}(2) = \mathbf{6.0\ \text{dB}}$ to $-76.0\ \text{dBm}$, which still leaves a margin of $14\ \text{dB}$ *(2 marks)*. Keep $r$ and $\lambda$ in the same unit.

</div>
</div>

<!--
For students to do after the lecture.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · End of lectures</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Tutorials, handouts, past papers and animations are on the course page</div>

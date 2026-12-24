---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 1: Introduction to EMC'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 1: what EMC is, how emissions are
  measured, the four coupling paths and the spectrum of a clock, introduced with an example
  product that is 8 dB over a radiated emissions limit.
  Hasan T Abbas, University of Glasgow.
block: 1
lectureTag: 'ENG3023 · Lecture 1'
parts: ['The course', 'Emission and immunity', 'Coupling paths', 'Clock spectra']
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
exportFilename: ENG3023-Lecture-1-Introduction-to-EMC
layout: cover
figure: figures/lecture1/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Introduction to <span>EMC</span></h1>

<div class="cv-sub">Lecture 1: Where does interference come from, and how do we measure it?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). One example product is introduced today and used in every lecture.

- 0:00 to 0:04  Welcome and three everyday examples.
- 0:04 to 0:13  The radiated emissions test, the example product and its result.
- 0:13 to 0:20  The course: ten lectures, assessment, labs and reading.
- 0:20 to 0:27  Emission and immunity: source, path, receptor; the regulations.
- 0:27 to 0:36  Four coupling paths; exercise on a shared ground.
- 0:36 to 0:46  Why a 10 MHz clock appears at 30 MHz; experiment on rise time.
- 0:46 to 0:50  Summary, link to Lecture 2, self-check.

The product is a teaching example; say so. Its numbers are calculated from the models in the course.
If time runs short, leave the emission and immunity table for students to read.
-->

---
glow: right
clicks: 1
---

<div class="eyebrow">Introduction · Three examples</div>

# Examples of electromagnetic interference

<div class="grid grid-cols-3 gap-8 mt-9">
<div>
<div class="label">Aircraft</div>
<div text-lg mt-2>

Phones go to flight mode. Radios on board receive signals of a few microvolts, and a phone transmits at close range.

</div>
</div>
<div>
<div class="label">Petrol stations</div>
<div text-lg mt-2>

No fire has been traced to a phone's radio signal. The known danger is a **static spark** from a person's hand.

</div>
</div>
<div>
<div class="label">Hospitals</div>
<div text-lg mt-2>

A phone should stay at least $15\ \text{cm}$ from a **pacemaker**. The magnets inside a phone matter as well as its radio.

</div>
</div>
</div>

<div v-click="1" class="say small mt-9 text-center">

<span class="mark">Electromagnetic compatibility</span>: equipment works as intended in its electromagnetic environment, without disturbing other equipment.

</div>

<!--
Clock 0:00 to 0:04 (4 min), including the welcome.
Ask for a show of hands before each column: why flight mode, why no phones at the pump, why the pacemaker warning?
Petrol stations: the restriction is real, but no fire has been confirmed as caused by a phone's radio (IEEE Spectrum, "Cellphones pose no gas station hazard"). Sparks from static charge on people have started fires. It is still an electromagnetic problem, just a different one.
Pacemakers: the British Heart Foundation advises 15 cm (6 inches).
-->

---
glow: left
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

$40\ \text{dB}\mu\text{V/m}$ is $100\ \mu\text{V/m}$.

The product **rotates** and the antenna **moves in height**, because the direct wave and the wave reflected by the floor add with a phase that depends on position. The largest reading counts.

</div>
</div>

<div class="reading mt-3">

**Reading:** Paul et al. (3rd ed.) Ch. 1 §1.3 and Ch. 2 §2.1.2–2.1.4, pp. 40–54; Ott (2009) Ch. 1.

</div>

<!--
Clock 0:04 to 0:07 (3 min).
The product is tested in normal operation with its cables connected. The room is lined with absorber so that the antenna receives the direct field and the floor reflection only. The table turns and the antenna moves in height to find the largest reading.
The limit protects radio receivers nearby. UK and EU products must meet the EMC Regulations or the EMC Directive before sale, and meeting these limits is the usual way to show it.
Do the conversion on the board: 10 to the power 40/20 is 100.
-->

---
glow: right
---

<div class="eyebrow">Problem · Equipment under test</div>

# Case study: a motor controller

<div class="grid grid-cols-[1.35fr_1fr] gap-10 mt-5 items-center">
<div>
<img :src="'figures/lecture6/case-box.svg'" class="fig" style="height: 300px" alt="Cross-section of the product: an aluminium enclosure with 1 mm walls and a 10 cm ventilation slot. Inside, a circuit board carries a 10 MHz clock, a motor driver and a 2.4 GHz radio. A motor lead and a sensor lead leave on the left, and there is a USB port on the right.">
</div>
<div text-lg>

We use **one product** in every lecture.

- Aluminium enclosure, $1\ \text{mm}$ wall, with a $10\ \text{cm}$ ventilation slot
- $10\ \text{MHz}$ clock and a motor driver
- $2.4\ \text{GHz}$ radio
- Motor lead, sensor lead and USB cable

<div class="muted mt-4" text-base>

It is an example made for teaching. All its numbers come from the calculations in this course.

</div>
</div>
</div>

<!--
Clock 0:07 to 0:09 (2 min).
Point to each part and name what it does: the clock and the driver switch, the radio transmits on purpose, and three cables pass through the wall.
Ask, without answering: which of these parts could radiate?
-->

---
glow: left
clicks: 1
---

<div class="cues"><span class="cue ">Vote by hand</span></div>

<div class="eyebrow">Problem · Measurement</div>

# Emissions spectrum and limit

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-4 items-center">
<div>
<img :src="'figures/lecture6/emission-scan.svg'" class="fig" style="height: 310px" alt="Emission scan from 30 MHz to 1 GHz at 3 metres. The limit line is 40 decibel microvolts per metre up to 230 MHz and 47 above. The peak at 30 MHz reaches 48, which is 8 decibels over. All other peaks are below the limit.">
<div class="footnote text-center">

Example scan. Limit: CISPR 32 Class B (residential) at $3\ \text{m}$.

</div>
</div>
<div>
<div text-lg>

At $30\ \text{MHz}$ the limit is $40\ \text{dB}\mu\text{V/m}$ and the reading is $48\ \text{dB}\mu\text{V/m}$. **By what factor does the field exceed the limit?**

</div>
<div class="mt-4">
<Predict :mono="false" :options="['8 times', '2.5 times', '6.3 times']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div v-click="1" class="mt-4" text-lg>

$10^{8/20} = 2.5$, so the field is $251\ \mu\text{V/m}$ where $100$ is allowed. The product **cannot be sold** until this peak falls by at least $8\ \text{dB}$.

</div>
</div>
</div>

<!--
Clock 0:09 to 0:13 (4 min).
Vote by hand first. 6.3 is the ratio of powers, 10 to the 8/10. The limit is on the field, so use 20 log.
All other peaks are below the limit, so the design is close. The question for the whole course is where the 30 MHz field comes from and how to reduce it.
Designers normally ask for about 6 dB of margin, so 14 dB of improvement is a sensible target. Lecture 10 returns to this number.
-->

---
part: 1
glow: right
---

<div class="eyebrow">The course · Overview</div>

# Course structure

<div class="compact mt-2" style="font-size: 0.86rem; line-height: 1.22">

| | Lecture | The question we answer |
|---|---|---|
| **1** | Introduction to EMC | What was measured, and what does 8 dB mean? |
| **2** | Maxwell's equations, integral form | How much voltage does the motor current induce in the sensor lead? |
| **3** | Maxwell's equations, point form | Is the circuit diagram still valid at $30\ \text{MHz}$? |
| **4** | Plane waves | How strong is the field at the limit? |
| **5** | Lossy media and skin depth | How far does the field enter $1\ \text{mm}$ of aluminium? |
| **6** | Reflection and shielding | How well does the enclosure contain the field? |
| **7** | Boundary value problems | Where does the return current of a trace flow? |
| **8** | Smith chart and matching | How does the radio deliver its power to the antenna? |
| **9** | Antennas I | How much field does a circuit board radiate? |
| **10** | Antennas II | How much field does a cable radiate, and how do we reduce it? |

</div>

<p class="footnote" mt-2>Tutorial 1 follows Lecture 6 and Tutorial 2 follows Lecture 8. Two revision sessions close the course.</p>

<!--
Clock 0:13 to 0:15 (2 min).
Read two or three of the questions aloud, not all ten. The course builds on second-year electromagnetics: each lecture takes one part of the theory and uses it to calculate one thing about this product.
-->

---
part: 1
glow: left
---

<div class="eyebrow">The course · Assessment</div>

# Assessment

<div class="grid grid-cols-[1fr_1.2fr] gap-12 mt-6 items-start">
<div>
  <div class="label">Assessment</div>
  <div class="flex gap-10 items-end mt-3">
    <div><div class="big-number text-gradient" text-6xl>85%</div><div text-lg mt-2>examination</div></div>
    <div><div class="big-number text-gradient" text-6xl>15%</div><div text-lg mt-2>lab reports and attendance</div></div>
  </div>
  <p class="mt-6" text-base>Every lecture ends with an exam-style question. Two tutorials and two revision sessions work through longer problems.</p>
</div>
<div>
  <div class="label">The Examination (100 marks)</div>
  <ul class="mt-3 space-y-2" text-lg>
    <li><b>Section A (50 marks):</b> attempt all short analytical and conceptual questions.</li>
    <li><b>Section B (50 marks):</b> choose two of three structured design and calculation questions (25 marks each).</li>
  </ul>
  <p class="footnote" mt-6>Full specification: Course Catalogue, <a href="https://www.gla.ac.uk/coursecatalogue/course/?code=ENG3023">gla.ac.uk/coursecatalogue/course/?code=ENG3023</a>.</p>
</div>
</div>

<!--
Clock 0:15 to 0:17 (2 min).
Section A asks for all short questions; Section B asks for two of three longer ones. Point out that the last slide of each lecture is written in the style of one of these sections, with its marks.
-->

---
part: 1
glow: right
---

<div class="eyebrow">The course · Labs and books</div>

# Laboratories and reading

<div class="grid grid-cols-[1fr_1.1fr] gap-12 mt-6 items-start">
<div>
  <div class="label">Three laboratories (15%)</div>
  <div class="flex flex-col gap-3.5 mt-3">
    <div class="numrow"><span class="big-number text-gradient" text-3xl>1</span><div text-lg><b>Crosstalk:</b> coupling between neighbouring traces</div></div>
    <div class="numrow"><span class="big-number text-gradient" text-3xl>2</span><div text-lg><b>Transmission line:</b> waves and reflections</div></div>
    <div class="numrow"><span class="big-number text-gradient" text-3xl>3</span><div text-lg><b>Step response:</b> fast edges and ringing</div></div>
  </div>
  <p class="footnote mt-4">All three labs run at the same time. Your report answers the questions printed in <b><i>bold italic</i></b>.</p>
</div>
<div>
  <div class="label">Books</div>
  <ul class="mt-3 space-y-2.5" text-base>
    <li><b>Paul, Scully and Steffka</b>, <i>Introduction to Electromagnetic Compatibility</i>, 3rd ed., Wiley, 2023. <b>The course textbook.</b></li>
    <li><b>Ott</b>, <i>Electromagnetic Compatibility Engineering</i>, Wiley, 2009. Grounding, shielding and board layout.</li>
    <li><b>Sevgi</b>, <i>A Practical Guide to EMC Engineering</i>, Artech House, 2017. Testing and antennas.</li>
    <li><b>Ulaby</b> for fields, <b>Pozar</b> for the Smith chart, and <a href="https://learnemc.com/">learnemc.com</a>.</li>
  </ul>
</div>
</div>

<!--
Clock 0:17 to 0:19 (2 min).
The grey line at the foot of a slide gives the reading for that slide, with section numbers. The Reading and Lab Guide on the course page lists all of them by lecture.
Paul (3rd ed.) App. D.2 has LTspice checks that match the labs.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Emission and immunity · Model</div>

# Source, coupling path and receptor

<img :src="'figures/lecture1/three-elements.svg'" class="fig mt-3" style="height: 325px" alt="Block diagram showing Source (emitter) connected by a broad Coupling path arrow (conduction or radiation) to Receptor (affected device), with real-world examples listed cleanly under each column.">

<p class="say small text-center" mt-3>Interference needs <span class="mark">all three</span> at the same time. Reducing any one of them reduces the interference.</p>

<!--
Clock 0:19 to 0:21 (2 min).
Some devices belong in more than one column: a mobile phone is a source and a receptor. Ask where our motor controller sits. (All three: its clock is a source, its sensor input is a receptor, and its cables are paths.)
-->

---
part: 2
glow: right
---

<div class="eyebrow">Emission and immunity · Case study</div>

# 5G base stations and radio altimeters

<img :src="'figures/lecture1/emi-scenario.svg'" class="fig mt-3" style="height: 305px" alt="A 5G cellular tower (3.7 to 3.98 GHz) radiates red electric-field wavefronts across an airport approach corridor toward a landing commercial aircraft using its 4.2 to 4.4 GHz radio altimeter. Underneath: Source (emission), Path (air, radiation), Receptor (immunity).">

<p class="say small text-center" mt-3>The two systems use <span class="mark">neighbouring bands</span>. Since 2022 the USA has limited 5G power near airports, and in July 2026 it set new immunity rules for the altimeters.</p>

<!--
Clock 0:21 to 0:23 (2 min).
A radio altimeter measures height above ground during landing. The mast stays inside its own band, but the altimeter's receiver was not designed to reject a strong signal just below 4.2 GHz.
Both ends changed: the operators accepted limits on power and emissions near airports, and the aircraft must have altimeters that tolerate the neighbouring band. The FAA rule signed on 24 July 2026 gives airlines until 30 December 2030.
So EMC covers emission at the source and immunity at the receptor.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Emission and immunity · Regulation</div>

# Emission, immunity and EMC regulations

<table class="compact mt-6">
  <thead><tr><th></th><th>Conducted, along cables</th><th>Radiated, through the air</th></tr></thead>
  <tbody>
    <tr><td><b>Emission</b><br>what the product gives out</td><td>Noise voltage on the mains lead, 150 kHz to 30 MHz</td><td>Field at a distance, from 30 MHz upwards</td></tr>
    <tr><td><b>Immunity</b><br>what the product tolerates</td><td>Surges, fast transients and radio signals on its cables</td><td>Strong fields from transmitters nearby</td></tr>
  </tbody>
</table>

<div class="grid grid-cols-2 gap-10 mt-7" text-lg>
<div>

**General products:** the EMC Directive 2014/30/EU, the UK EMC Regulations and the US FCC rules. Multimedia equipment uses the limits of **CISPR 32**.

</div>
<div>

**Special sectors:** aircraft (**RTCA DO-160**), defence (**MIL-STD-461**) and vehicles (**CISPR 25**).

</div>
</div>

<div class="reading mt-3">

**Reading:** Paul et al. (3rd ed.) Ch. 2 §2.1.2–2.1.4, pp. 40–54; Sevgi (2017) Ch. 1.

</div>

<!--
Clock 0:23 to 0:25 (2 min).
Our result belongs in the top right box. The sensor lead that misreads when the motor starts (Lecture 2) belongs in the bottom row.
Why 30 MHz? Below it the wavelength is over 10 m and most products are too small to radiate well, so the standards limit the noise on the cable instead.
A change at the layout stage costs very little. The same change after a failed test means a new board and another booking of the chamber.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Coupling paths · Overview</div>

# Coupling mechanisms

<img :src="'figures/lecture1/coupling-mechanisms.svg'" class="fig mt-2" style="height: 335px" alt="Four labelled mechanisms: 1 Common impedance via shared return Z_c; 2 Electric field (capacitive) i = C12 dv/dt; 3 Magnetic field (inductive) v = M di/dt; 4 Radiated far field where E is perpendicular to H at distances much larger than lambda over 2 pi.">

<p class="say small text-center" mt-2>Conducted: <span class="mark">1</span>. &nbsp; Near field: <span class="mark">2</span> and <span class="mark">3</span>. &nbsp; Far field: <span class="mark">4</span>.</p>

<!--
Clock 0:25 to 0:27 (2 min).
Path 1 needs a shared conductor. In paths 2 and 3 the circuits are close together and one field dominates: E when a voltage changes quickly, H when a current changes quickly. In path 4 the two fields travel together as a wave.
The test at 3 m measures path 4. The other three decide which currents end up on which conductor.
-->

---
layout: video
part: 3
video: /videos3d/lecture1/capacitive-coupling.mp4
vtitle: Electric field lines from a trace with a changing voltage v1. Some end on a second trace beside it. Two graphs show v1 and the current i2, which flows only while v1 changes and is three times larger during the fast rise than during the slow fall.
loop: true
---

<div class="eyebrow">Coupling paths · Electric field</div>

# Capacitive coupling

::right::

<div class="label">What to watch</div>

A changing voltage $v_1(t)$ on a source conductor puts <span class="efield">electric field lines</span> on a conductor nearby. The two conductors form a capacitor $C_{12}$ that is not on the circuit diagram.

$$i_2 = C_{12}\,\frac{dv_1}{dt}$$

A faster edge or a closer conductor gives more current.

<div class="lab mt-4">

**Lab 1** measures this current between two parallel traces.

</div>

<!--
Clock 0:27 to 0:29 (2 min).
Play once without talking. Then ask which two changes would reduce the current: slow the edge, or move the conductors apart. A grounded screen between them also works, because it collects the field lines.
-->

---
layout: video
part: 3
video: /videos3d/lecture1/magnetic-coupling.mp4
vtitle: Magnetic-field (inductive) coupling, in 3D
loop: true
---

<div class="eyebrow">Coupling paths · Magnetic field</div>

# Inductive coupling

::right::

<div class="label">What to watch</div>

A changing current $i_1(t)$ makes a <span class="hfield">magnetic field</span>. Some of its flux passes through the loop of a circuit nearby, and that changing flux induces a voltage.

$$v_2 = M\,\frac{di_1}{dt}$$

A smaller loop or a slower current gives less voltage.

<div class="lab mt-4">

**Lecture 2** calculates $M$ for the motor lead and the sensor lead.

</div>

<!--
Clock 0:29 to 0:31 (2 min).
The clip loops, so talk over it. Blue lines are the magnetic field; the thicker ones pass through the second loop. The dark arrows show the source current and, a quarter of a period later, the induced current.
A grounded screen does not stop this path at low frequency, because magnetic field lines close on themselves. Twisting the wires reduces the loop area.
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue calm">Work in pairs · 2 min</span></div>

<div class="eyebrow">Coupling paths · Exercise</div>

# Common-impedance coupling

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-6 items-start">
<div class="try" text-lg>

In the motor controller, the motor driver and the sensor share one ground track, $10\ \text{cm}$ long and $1\ \text{mm}$ wide. Its resistance is about $50\ \text{m}\Omega$.

The motor takes $4\ \text{A}$ at steady speed.

**1.** How much voltage appears along the track?

**2.** The sensor signal is $10\ \text{mV}$ per degree. How large is the error?

**3.** Which path is this, and what would you change?

</div>
<div v-click="1" text-lg>

**1.** $V = I Z_c = 4 \times 0.05 = 200\ \text{mV}$

**2.** $200/10 = 20$ degrees

**3.** Common impedance. Give the motor and the sensor **separate returns**, or use a solid ground plane.

<div class="muted mt-4" text-base>

At high frequency the track's inductance matters more than its resistance. Lecture 3 calculates it.

</div>
</div>
</div>

<!--
Clock 0:31 to 0:34 (3 min).
Two minutes in pairs, then one minute together.
Resistance check: 35 um copper has a sheet resistance of 0.49 milliohm per square; 100 squares give 49 milliohm.
A good follow-up: the 200 mV is there even with a perfect sensor. The error comes from the layout.
If students also mention magnetic coupling from the switching current, they are right; that is Lecture 2.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Clock spectra · Harmonics</div>

# Harmonic spectrum of a clock signal

<img :src="'figures/lecture1/square-spectrum.svg'" class="fig mt-2" style="height: 250px" alt="Left: two periods of a 10 MHz square wave with its fundamental and the sum of harmonics 1 to 15. Right: the amplitudes of the odd harmonics at 10, 30, 50 MHz and so on, falling as 1/f, with the third harmonic at 30 MHz marked.">

<div class="say small text-center mt-3">

The $10\ \text{MHz}$ clock has a component at <span class="mark">$30\ \text{MHz}$</span>, one third as large as its fundamental. This is the frequency at which the scan exceeds the limit.

</div>

<div class="dcheck mt-3">

**Physical meaning of the Fourier series:** the average product of two sinusoids of different frequency is **zero**, so a receiver tuned to one harmonic does not respond to the others. Each harmonic can be measured, calculated and reduced separately.

</div>

<!--
Clock 0:34 to 0:36 (2 min).
From Fourier series: a square wave of amplitude 1 V has odd harmonics of amplitude 4/(n pi), so 1.27 V, 0.42 V, 0.25 V and so on.
The harmonics continue far beyond the clock frequency, and higher harmonics radiate better from small objects. That is why a slow clock can fail at a high frequency.
Test limits start at 30 MHz, so the fundamental at 10 MHz is not in the radiated test at all.
-->

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · Vote</span></div>

<div class="eyebrow">Clock spectra · Experiment</div>

# Rise time and harmonics

<div class="say small" mt-5>

A microcontroller sends out a $10\ \text{MHz}$ clock. The oscilloscope shows its spectrum. We switch in a filter that <span class="mark">doubles the rise time</span> $\tau_r$.

</div>

<div class="grid grid-cols-[1fr_1.2fr] gap-12 mt-7 items-start">
<div>
<div class="label">What happens to the highest harmonics?</div>
<div class="mt-3">
<Predict :mono="false" :options="['Nothing', 'They fall by 3 dB', 'They fall by 6 dB', 'They fall by 20 dB']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div>
<div class="try" text-lg>

**Record two levels before and after**

$30\ \text{MHz}$: ______ dB, then ______ dB

$210\ \text{MHz}$: ______ dB, then ______ dB

</div>
<div v-click="1" class="mt-4" text-lg>

Well above $f_2 = 1/(\pi\tau_r)$ the amplitude is proportional to $1/\tau_r$, so doubling $\tau_r$ gives $20\log_{10}\tfrac12 = -6\ \text{dB}$.

</div>
</div>
</div>

<!--
Clock 0:36 to 0:42 (6 min).
Vote first (1 min). If 30 to 70 percent are right, a minute with a neighbour and vote again. Then run the demo and have students write down the levels.
Kit: microcontroller or signal generator, oscilloscope with FFT or a tinySA, switchable RC low-pass (1 kOhm with 100 pF or 1 nF).
REHEARSE THIS FIRST, and choose the filter so that the rise time really doubles.
The 30 MHz line hardly changes, because 30 MHz is below f2 for a fast edge. Ask why, and let the next slide answer it.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Clock spectra · Rise time</div>

# Spectral envelope of a trapezoidal waveform

<img :src="'figures/lecture1/trapezoid-bound.svg'" class="fig mt-2" style="height: 290px" alt="Left: one period of a trapezoidal clock with a fast edge of 5 ns (solid) and a slow edge of 20 ns (dashed). Right: the envelope of its spectrum, flat up to f1 = 1/(pi tau), then falling at 20 dB per decade up to f2 = 1/(pi tau_r) and at 40 dB per decade above it. A dotted line marks 30 MHz, where the slow edge is about 5.5 dB lower.">

<div class="say small text-center mt-3">

Slowing the edge from $5$ to $20\ \text{ns}$ lowers the $30\ \text{MHz}$ harmonic by only $5.5\ \text{dB}$. We need at least $8\ \text{dB}$, so this change <span class="mark">helps but is not enough</span>.

</div>

<!--
Clock 0:42 to 0:44 (2 min).
The pulse width sets the first corner, 1/(pi x 50 ns) = 6.4 MHz. The rise time sets the second: 64 MHz for 5 ns, 16 MHz for 20 ns.
At 30 MHz the two envelopes differ by 20 log(30/15.9) = 5.5 dB. At 300 MHz they differ by 12 dB.
Design rule: do not use a faster edge than the circuit needs. A series resistor or a lower drive strength on the output pin is often enough.
A 20 ns edge on a 50 ns half-period may already break the timing of the logic, so there is a limit to this method.
Reading: Paul et al. Ch. 3, section 3.2, pp. 93 to 111.
-->

---
class: tone-panel
part: 4
glow: left
---

<div class="eyebrow">Clock spectra · Limits on the rise time</div>

# Signal integrity

<div class="text-center">
<img :src="'figures/lecture1/signal-integrity.svg'" class="fig mt-1" style="height: 196px" alt="Left: a 5 ns edge and a 20 ns edge of a 3.3 V logic signal, drawn to scale. The 20 ns edge needs 7.3 ns to pass from the low logic level to the high logic level. Right: a fast edge on a mismatched trace overshoots its final value and rings before it settles.">
</div>

<div class="grid grid-cols-3 gap-7 mt-2" text-base>
<div>

<div class="label">Slow edge: timing</div>

Between $V_{IL}$ and $V_{IH}$ the receiver may read $0$ or $1$. A $20\ \text{ns}$ edge stays there for $7.3\ \text{ns}$, a $5\ \text{ns}$ edge for $1.8\ \text{ns}$.

</div>
<div>

<div class="label">Fast edge: reflections</div>

On a trace with a mismatched end the edge is reflected. The signal overshoots and rings. **Lab 3** measures this step response.

</div>
<div>

<div class="label">Fast edge: crosstalk</div>

Coupling to the next trace grows with $dv/dt$ and $di/dt$. The product then disturbs **itself**.

</div>
</div>

<div class="say small text-center mt-3">

Choose the <span class="mark">slowest edge that still meets the timing</span>.

</div>

<!--
Clock 0:44 to 0:46 (2 min).
The slowest edge emits less, rings less and couples less.
Signal integrity asks if the signal arrives with the correct shape and at the correct time. EMC asks what the same signal does to everything else. Both depend on the rise time.
Numbers: 3.3 V logic with V_IL = 0.8 V and V_IH = 2.0 V. The share of the edge between them is 1.2/3.3 = 36 percent, so 7.3 ns of 20 ns. The clock has 50 ns in each half-period, so 20 ns is still possible here, but not at 50 MHz.
A product must also be compatible with itself. This is the third part of the definition of EMC in the textbook: it does not disturb others, it is not disturbed by others, and it does not disturb itself.
Lectures 6 and 8 calculate reflections. Lectures 1 and 2 calculate the coupling.
-->

---
class: tone-panel
part: 4
glow: left
---

<div class="eyebrow">Summary</div>

# Summary: source of the 30 MHz emission

<div class="compact mt-4">

| | Result |
|---|---|
| **The problem** | $48\ \text{dB}\mu\text{V/m}$ at $30\ \text{MHz}$, which is $2.5$ times the limit at $3\ \text{m}$ |
| **The source** | Third harmonic of the $10\ \text{MHz}$ clock |
| **The path** | One or more of four: shared impedance, electric field, magnetic field, radiation |
| **Slower edges** | Up to $5.5\ \text{dB}$ at $30\ \text{MHz}$, not enough alone |

</div>

<div class="say small mt-6 text-center">

Reduce interference first at the <span class="mark">source</span>, then on the path, and at the receptor last.<br>Next: <span class="mark">how much voltage does the motor current induce in the sensor lead?</span>

</div>

<div class="reading mt-6">

**Reading:** Paul et al. (3rd ed.) Ch. 1 §1.1–1.3, pp. 1–30; Ch. 2 §2.1.2–2.1.4, pp. 40–54; Ch. 3 §3.2, pp. 93–111; App. E, pp. 823–826. **Also:** Ott (2009) Ch. 1; Sevgi (2017) Ch. 1.

</div>

<!--
Clock 0:46 to 0:49 (3 min).
Changes at the source are the cheapest and they help every path at once. Shields and filters added at the end cost money and weight.
We do not yet know which path carries the 30 MHz field. Finding out needs field theory, which starts next week.
-->

---
part: 4
glow: right
clicks: 3
---

<div class="eyebrow">Self-check · Source, path and receptor</div>

# Review question: drone compass

<div class="try mt-3" text-base>

A drone's flight controller sits $3\ \text{cm}$ from a brushless motor ESC (electronic speed controller) switching $30\ \text{A}$ pulses, causing occasional errors in its compass. **(a)** Identify the **source**, **coupling path**, and **receptor**. **(b)** Is this primarily a conducted, near-field, or far-field problem? **(&#99;)** Name one design change at the source and one on the path.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

**Source:** ESC switching stage &nbsp;·&nbsp; **Receptor:** magnetometer / compass

</div>
<div class="dwhy">

**(a)** Fast-changing current in the power loop makes a field at the magnetic sensor

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

**Near-field magnetic (inductive)** &nbsp;($3\ \text{cm} \ll \lambda/2\pi$)

</div>
<div class="dwhy">

**(b)** At switching frequencies the wavelength is hundreds of metres, so $3\ \text{cm}$ is close. A shared ground may add conduction

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Design changes:** at the source, twist the power wires together to reduce the loop area and add capacitors close to the ESC; on the path, move the compass away from the power wires and give it its own return.

</div>
</div>

<!--
Clock 0:49 to 0:50 (1 min).
For students to do before Lecture 2. Introduce it and let them go.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 1</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Maxwell's equations in integral form</div>

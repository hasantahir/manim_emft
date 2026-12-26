---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 1: Introduction to EMC'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 1: what EMC is, how emissions are
  measured, the four coupling paths and the spectrum of a clock, introduced with an example
  product that is 8 dB over a radiated emissions limit.
  Hasan T Abbas, University of Glasgow.
block: 1
text: large
lectureTag: 'ENG3023 · Lecture 1'
parts: ['The product and the course', 'Coupling paths', 'The spectrum of a clock']
topics:
  - ["radiated emissions test", "example product: a motor controller", "comparison with the emissions limit", "assessment"]
  - ["source, path and receptor", "unintended emission from satellites", "electric-field and magnetic-field coupling"]
  - ["harmonics of a square wave", "rise time and spectral envelope", "a clock with a varying frequency", "design of a clock with a lower third harmonic"]
board: "field levels in decibels, and the spectral envelope of a clock."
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

<h1 class="cv-title">Does a 10 MHz clock radiate only at 10 MHz?</h1>

<div class="cv-sub">Lecture 1: Introduction to EMC</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering, University of Glasgow<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). One example product is introduced today and used in every lecture. Today we calculate how a 10 MHz clock produces a field at 30 MHz.
- 0:00 to 0:03  Learning outcomes, outline and introduction.
- 0:03 to 0:11  Part 1, The product and the course: Radiated emissions test; example product: a motor controller; comparison with the emissions limit; assessment.
- 0:11 to 0:21  Part 2, Coupling paths: Source, path and receptor; unintended emission from satellites; electric-field and magnetic-field coupling.
- 0:21 to 0:49  Part 3, The spectrum of a clock: Harmonics of a square wave; rise time and spectral envelope; a clock with a varying frequency; design of a clock with a lower third harmonic.
- 0:49 to 0:50  Next lecture, and questions.
On the board: field levels in decibels, and the spectral envelope of a clock. The sheet "Board notes" has the lines to write.
The product is a teaching example; say so. Its numbers are calculated from the models in the course.
Two parts have no single answer: the discussion of the varying clock, and the design of the clock. Let students speak first, and ask for the calculation behind each statement.
If time runs short, shorten the comparison of designs. The table is also in the handout.
-->

---
glow: left
---

<div class="eyebrow">Introduction</div>

# Learning outcomes

After this lecture you will be able to:

<div class="outcomes">

- Define electromagnetic compatibility, emission and immunity
- Convert a field level between $\text{dB}\mu\text{V/m}$ and $\mu\text{V/m}$, and compare it with a limit
- Identify the source, the receptor and the coupling path of a disturbance
- Design a clock with a lower harmonic, and discuss whom the change protects

</div>

<!--
Clock 0:00 to 0:01 (1 min), for this slide and the next one.
Start with the question in the title of the lecture: ask for a show of hands, and do not give the answer yet. The summary answers it.
Read the outcomes aloud. The summary at the end returns to them.
-->

---
glow: right
---

<div class="eyebrow">Introduction</div>

# Outline

<Outline />

<!--
Within the first minutes. Name the three parts, and tell students which derivations are written on the board, so that they have paper ready.
-->

---
glow: right
---

<div class="eyebrow">Introduction</div>

# Electromagnetic compatibility

<div class="mt-4">

**Electromagnetic compatibility (EMC)** means that equipment works as intended in its electromagnetic environment, does not disturb other equipment, and is not disturbed by it.

</div>

<div class="mt-8">

| Example | Electromagnetic aspect |
|---|---|
| **Aircraft** | Radio receivers on board work with signals of a few microvolts |
| **Hospitals** | A phone should stay at least $15\ \text{cm}$ away from a pacemaker |
| **Petrol stations** | A spark from static charge can ignite fuel vapour |

</div>

<!--
Clock 0:01 to 0:03 (2 min).
Start with the definition, then ask students for the reason behind each example: flight mode, the pacemaker advice, and the notice about phones at the pump.
Petrol stations: the restriction is real, but no fire has been confirmed as caused by a phone's radio (IEEE Spectrum, "Cellphones pose no gas station hazard"). Sparks from static charge on people have started fires. Static discharge is also part of EMC.
Pacemakers: the British Heart Foundation advises 15 cm (6 inches). The magnets inside a phone matter as well as its radio.
-->

---
layout: section
part: 1
colour: yellow
chrome: false
---

# The product and the course

<!--
Section slide, a few seconds. What EMC is about, with one product as the example.
-->

---
part: 1
glow: left
---

<div class="eyebrow">The product and the course</div>

# Radiated emissions test

<div class="grid grid-cols-[1.2fr_1fr] gap-9 mt-2 items-center">
<div>
<img :src="'figures/lecture1/chamber.svg'" class="fig" style="height: 335px" alt="Cutaway 3D view of a semi-anechoic chamber. Grey absorber wedges cover the walls and the ceiling, and the floor is metal. The product stands on a wooden table, 0.8 metres high, on a turntable. Three metres away a test antenna on a mast can move between 1 and 4 metres. The radiated electric field reaches it directly and by reflection from the floor. A cable goes to the receiver.">
</div>
<div class="math">

An antenna $3\ \text{m}$ away measures the electric field from $30\ \text{MHz}$ to $1\ \text{GHz}$.

The field is given in decibels above $1\ \mu\text{V/m}$:

$$20\log_{10}\frac{E}{1\ \mu\text{V/m}}$$

**$40\ \text{dB}\mu\text{V/m}$** is $100\ \mu\text{V/m}$.

</div>
</div>

<!--
Clock 0:03 to 0:05 (2 min).
The product is tested in normal operation with its cables connected. The room is lined with absorber so that the antenna receives the direct field and the floor reflection only.
The table turns and the antenna moves in height, because the two waves add with a phase that depends on position. The largest reading counts.
The limit protects radio receivers nearby. UK and EU products must meet the EMC Regulations or the EMC Directive before sale, and meeting these limits is the usual way to show it.
Do the conversion on the board: 10 to the power 40/20 is 100.
Reading: Paul et al. (3rd ed.) Ch. 1, section 1.3.
-->

---
part: 1
glow: right
---

<div class="eyebrow">The product and the course</div>

# Example product: a motor controller

<div class="grid grid-cols-[1.35fr_1fr] gap-10 mt-4 items-center">
<div>
<img :src="'figures/lecture6/case-box.svg'" class="fig" style="height: 305px" alt="Cross-section of the product: an aluminium enclosure with 1 mm walls and a 10 cm ventilation slot. Inside, a circuit board carries a 10 MHz clock, a motor driver and a 2.4 GHz radio. A motor lead and a sensor lead leave on the left, and there is a USB port on the right.">
</div>
<div>

- **Enclosure:** $1\ \text{mm}$ aluminium with a $10\ \text{cm}$ slot
- **Board:** $10\ \text{MHz}$ clock and motor driver
- **Radio:** $2.4\ \text{GHz}$
- **Cables:** motor, sensor and USB

<div class="muted mt-4" text-base>

This is an example made for teaching. Its numbers are calculated in this course.

</div>
</div>
</div>

<!--
Clock 0:05 to 0:07 (2 min).
Point to each part and name what it does: the clock and the driver switch, the radio transmits on purpose, and three cables pass through the wall.
Ask, without answering: which of these parts could radiate? Write the suggestions on the board and keep them. Lecture 6 comes back to this list.
-->

---
part: 1
glow: left
clicks: 1
class: task
---

<div class="eyebrow">The product and the course · Poll</div>

# Comparison with the emissions limit

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture6/emission-scan.svg'" class="fig" style="height: 310px" alt="Emission scan from 30 MHz to 1 GHz at 3 metres. The limit line is 40 decibel microvolts per metre up to 230 MHz and 47 above. The peak at 30 MHz reaches 48, which is 8 decibels over. All other peaks are below the limit.">
</div>
<div>

At $30\ \text{MHz}$ the limit is $40\ \text{dB}\mu\text{V/m}$ and the reading is $48$. **By which factor is the field larger than the limit?**

<div class="mt-4">
<Predict :mono="false" :options="['8', '2.5', '6.3']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div v-click="1" class="mt-4" text-lg>

$10^{8/20} = 2.5$. The clock runs at $10\ \text{MHz}$, and this peak is at $30\ \text{MHz}$.

</div>
</div>
</div>

<!--
Clock 0:07 to 0:10 (3 min).
On the board (1 min of these 3), after the poll: write E = 10^(48/20) = 251 microvolts per metre and 10^(40/20) = 100, then the ratio 10^(8/20) = 2.5.
Poll by show of hands. 6.3 is the ratio of powers, 10 to the 8/10. The limit is on the field, so use 20 log.
The field is 251 microvolts per metre where 100 is allowed. Limit: CISPR 32 Class B (residential) at 3 m, quasi-peak detector. The generic standard for homes, IEC 61000-6-3, has the same values.
All other peaks are below the limit.
Designers normally ask for about 6 dB of margin, so a reduction of 14 dB is a sensible target. Lecture 10 returns to this number.
The third part of this lecture explains why a 10 MHz clock has a component at 30 MHz.
-->

---
part: 1
glow: left
---

<div class="eyebrow">The product and the course</div>

# Assessment

<div class="mt-5">

| Component | Weight | Content |
|---|---|---|
| **Examination**, two hours | $85\%$ | Section A, $50$ marks: answer all of the short questions <br> Section B, $50$ marks: answer two of three longer questions |
| **Laboratories** and attendance | $15\%$ | Crosstalk, transmission line, step response |

</div>

<div class="mt-7">

Each lecture ends with a practice question in the style of the examination. An overview of the ten lectures is after the closing slide.

</div>

<!--
Clock 0:10 to 0:11 (1 min).
All three labs run at the same time. The report answers the questions printed in bold italic in the lab sheet.
The full specification is in the Course Catalogue: gla.ac.uk/coursecatalogue/course/?code=ENG3023.
The books are on a slide after the end of this lecture. The course textbook is Paul, Scully and Steffka, 3rd edition.
-->

---
layout: section
part: 2
colour: pink
chrome: false
---

# Coupling paths

<!--
Section slide, a few seconds. How a disturbance travels from its source to a receptor.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Coupling paths</div>

# Source, path and receptor

<img :src="'figures/lecture1/three-elements.svg'" class="fig mt-3" style="height: 325px" alt="Block diagram showing Source (emitter) connected by a broad Coupling path arrow (conduction or radiation) to Receptor (affected device), with real-world examples listed cleanly under each column.">

<div class="mt-3">

Interference needs all three. It is reduced when any one of them is reduced.

</div>

<!--
Clock 0:11 to 0:13 (2 min).
Some devices belong in more than one column: a mobile phone is a source and a receptor. Ask where our motor controller sits. (All three: its clock is a source, its sensor input is a receptor, and its cables are paths.)
-->

---
part: 2
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Coupling paths · On your own, 1 minute</div>

# Research example: unintended emission from satellites

<div class="grid grid-cols-[1fr_1.12fr] gap-11 mt-3 items-center">
<img :src="'figures/lecture1/satellite.svg'" class="fig" style="height: 280px" alt="A satellite at a height of 550 kilometres radiates between 110 and 188 megahertz, which is not intended. The waves reach a field of low antennas on the ground, a radio telescope.">
<div text-lg>

Starlink satellites are designed to transmit above $10.7\ \text{GHz}$. In 2023 the radio telescope LOFAR also detected emission from them between $110$ and $188\ \text{MHz}$.

The strongest lines correspond to $49\ \text{dB}\mu\text{V/m}$ at $10\ \text{m}$. The limit for equipment in the home is $30$ at this distance.

**Name the source, the path and the receptor. Which limit applies?**

<div v-click="1" class="ans">

Source: electronics on board. Path: radiation. Receptor: the telescope. **No emission limit** covers this case.

</div>
</div>
</div>

<div class="footnote mt-3">

F. Di Vruno et al., *Astronomy & Astrophysics* 676, A75 (2023)

</div>

<!--
Clock 0:13 to 0:15 (2 min).
This is EMC at the front of research: the same physics as our motor controller, with a satellite as the product and an observatory as the neighbour.
Facts from the paper: 68 satellites passed through the beams, and emission was detected from 47 of them. Narrow lines at 125, 135, 150 and 175 MHz correspond to 24 to 49 dBuV/m at 10 m, and the broad emission to 21 to 39 dBuV/m, both in a bandwidth of 120 kHz. CISPR 32 Class B allows 30 dBuV/m at 10 m.
The authors compare with CISPR 32 themselves. They also write that international radio regulations do not cover unintended emission from spacecraft.
A line at 143.05 MHz in the data was not emission at all: it was the reflection of a French radar. Good evidence needs a search for other explanations.
Follow-up: C. G. Bassa et al., Astron. Astrophys. 689, L10 (2024), reports emission from the second generation too.
Keep the tone neutral: the paper reports a measurement, and the operator and the astronomers have worked on it together.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Coupling paths</div>

# Four coupling paths

<img :src="'figures/lecture1/coupling-mechanisms.svg'" class="fig mt-2" style="height: 340px" alt="Four labelled mechanisms: 1 Common impedance via shared return Z_c; 2 Electric field (capacitive) i = C12 dv/dt; 3 Magnetic field (inductive) v = M di/dt; 4 Radiated far field where E is perpendicular to H at distances much larger than lambda over 2 pi.">

<div class="mt-2">

The test antenna at $3\ \text{m}$ measures the radiated field, path 4.

</div>

<!--
Clock 0:15 to 0:17 (2 min).
Path 1 is conducted and needs a shared conductor. In paths 2 and 3 the circuits are close together and one field dominates: E when a voltage changes quickly, H when a current changes quickly. In path 4 the two fields travel together as a wave.
The first three decide which currents end up on which conductor.
-->

---
layout: video
part: 2
video: /videos3d/lecture1/capacitive-coupling.mp4
vtitle: Electric field lines from a trace with a changing voltage v1. Some end on a second trace beside it. Two graphs show v1 and the current i2, which flows only while v1 changes and is three times larger during the fast rise than during the slow fall.
loop: true
---

<div class="eyebrow">Coupling paths · Path 2</div>

# Electric-field coupling

::right::

<div class="label">In the video</div>

<span class="efield">Electric field lines</span> end on the second trace. The two traces form a capacitor that the circuit diagram does not show.

$$i_2 = C_{12}\,\frac{dv_1}{dt}$$

<div class="lab mt-4">

**Lab 1** measures this current.

</div>

<!--
Clock 0:17 to 0:19 (2 min).
Play once without talking. Then ask which two changes would reduce the current: slow the edge, or move the conductors apart. A grounded screen between them also works, because it collects the field lines.
-->

---
layout: video
part: 2
video: /videos3d/lecture1/magnetic-coupling.mp4
vtitle: Magnetic-field (inductive) coupling, in 3D
loop: true
---

<div class="eyebrow">Coupling paths · Path 3</div>

# Magnetic-field coupling

::right::

<div class="label">In the video</div>

A part of the <span class="hfield">magnetic flux</span> passes through the second loop. When it changes, it induces a voltage.

$$v_2 = M\,\frac{di_1}{dt}$$

<div class="lab mt-4">

**Lecture 2** calculates $M$ for two leads of our product.

</div>

<!--
Clock 0:19 to 0:21 (2 min).
The clip loops, so talk over it. Blue lines are the magnetic field; the thicker ones pass through the second loop. The dark arrows show the source current and, a quarter of a period later, the induced current.
A grounded screen does not stop this path at low frequency, because magnetic field lines close on themselves. Twisting the two wires helps, because the voltages of neighbouring half-turns cancel. A small loop area helps too.
-->

---
layout: section
part: 3
colour: cyan
chrome: false
---

# The spectrum of a clock

<!--
Section slide, a few seconds. Why a 10 MHz clock produces a field at 30 MHz.
-->

---
part: 3
glow: right
---

<div class="eyebrow">The spectrum of a clock</div>

# Harmonics of a square wave

<img :src="'figures/lecture1/square-spectrum.svg'" class="fig mt-3" style="height: 275px" alt="Left: two periods of a 10 MHz square wave with its fundamental and the sum of harmonics 1 to 15. Right: the amplitudes of the odd harmonics at 10, 30, 50 MHz and so on, falling as 1/f, with the third harmonic at 30 MHz marked.">

<div class="mt-5">

The third harmonic of a $10\ \text{MHz}$ clock is at $30\ \text{MHz}$. Its amplitude is one third of the fundamental.

</div>

<!--
Clock 0:21 to 0:24 (3 min).
From Fourier series: a square wave of amplitude 1 V has odd harmonics of amplitude 4/(n pi), so 1.27 V, 0.42 V, 0.25 V and so on.
Physical meaning: the average product of two sinusoids of different frequency is zero, so a receiver tuned to one harmonic does not respond to the others. Each harmonic can be measured, calculated and reduced separately.
The harmonics continue far beyond the clock frequency, and higher harmonics radiate better from small objects. A slow clock can therefore produce measurable fields at high frequencies.
Test limits start at 30 MHz, so the fundamental at 10 MHz is not in the radiated test at all.
-->

---
part: 3
glow: left
clicks: 1
class: task
---

<div class="eyebrow">The spectrum of a clock · Poll</div>

# Experiment: rise time and spectrum

<div class="mt-4">

The oscilloscope shows the spectrum of a $10\ \text{MHz}$ clock. The generator then <b>doubles the rise time</b> from $5$ to $10\ \text{ns}$.

</div>

<div class="grid grid-cols-[1fr_1.15fr] gap-12 mt-6 items-start">
<div>
<div class="label">The envelope of the highest harmonics</div>
<div class="mt-3">
<Predict :mono="false" :options="['does not change', 'falls by 3 dB', 'falls by 6 dB', 'falls by 20 dB']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Write down two levels**

line at 30 MHz: ______ dB, then ______ dB

envelope at 300 MHz: ______ dB, then ______ dB

</div>
<div v-click="1" class="mt-4" text-lg>

At high frequencies the envelope is proportional to $1/\tau_r$. Twice the rise time gives $-6\ \text{dB}$.

</div>
</div>
</div>

<!--
Clock 0:24 to 0:29 (5 min).
Poll first (1 min). If 30 to 70 percent choose C, give a minute with a neighbour and repeat the poll. Then run the demo and have students write down the levels.
Kit: pulse generator with an adjustable edge time, oscilloscope with FFT, or a tinySA behind an attenuator. A microcontroller pin with two slew-rate settings also works.
REHEARSE THIS FIRST. Check the shortest edge of your generator. If it cannot make 5 ns, use another pair with a ratio of two and change the numbers on the slide.
Envelope means the line over the tops of the harmonics. Read it, and not one single harmonic: for straight edges the spectrum has zeros at multiples of 1/tau_r (200 MHz for 5 ns, 100 MHz for 10 ns), so one line near a zero can change by much more or much less than 6 dB.
An RC low-pass is not a good replacement. It takes away a further 20 dB per decade, so the highest harmonics fall by much more than 6 dB.
Expected: the 30 MHz line falls by only 1 dB. Ask why, and let the next slide answer it.
-->

---
part: 3
glow: right
clicks: 1
---

<div class="eyebrow">The spectrum of a clock · On the board</div>

# Rise time and spectral envelope

<div class="grid grid-cols-[1.4fr_1fr] gap-9 mt-3 items-center">
<EdgeSpectrum :slow="$clicks >= 1" />
<div>

The envelope has two corners:

$$f_1 = \frac{1}{\pi\tau}, \qquad f_2 = \frac{1}{\pi\tau_r}$$

Above $f_2$ it falls twice as fast.

<div v-click="1" class="dcheck mt-5">

From $5$ to $20\ \text{ns}$ the envelope falls by $12\ \text{dB}$ at $300\ \text{MHz}$, but by $5.5\ \text{dB}$ at $30\ \text{MHz}$. We need $8\ \text{dB}$.

</div>
</div>
</div>

<!--
Clock 0:29 to 0:33 (4 min).
On the board (3 min of these 4): draw level in dB against log f. A flat line up to f1 = 1/(pi tau) = 6.4 MHz, then 20 dB per decade, then 40 dB per decade above f2 = 1/(pi tau_r).
Mark f2 for 5 ns (64 MHz) and for 20 ns (16 MHz), and read the difference at 30 MHz: 20 log(30/15.9) = 5.5 dB. Then click to compare with the figure.
The click slows the edge from 5 to 20 ns. Watch the second corner move down past 30 MHz.
The pulse width sets the first corner, 1/(pi x 50 ns) = 6.4 MHz. The rise time sets the second: 64 MHz for 5 ns, 16 MHz for 20 ns.
At 30 MHz the two envelopes differ by 20 log(30/15.9) = 5.5 dB. In the experiment the second corner moved only from 64 to 32 MHz. It stayed above 30 MHz, so the 30 MHz line hardly moved.
The rise time here is the full time of a straight edge, from 0 to 100 percent. An oscilloscope shows 10 to 90 percent, which is 0.8 of it.
A real clock is never exactly symmetrical, so small even harmonics (20 MHz, 40 MHz) also appear.
Design rule: do not use a faster edge than the circuit needs. A series resistor or a lower drive strength on the output pin is often enough.
Reading: Paul et al. Ch. 3, section 3.2, pp. 93 to 111. The full derivation is in the handout.
-->

---
part: 3
glow: left
clicks: 1
class: task
---

<div class="eyebrow">The spectrum of a clock · In pairs, 3 minutes</div>

# Discussion: a clock with a varying frequency

<div class="grid grid-cols-[1fr_1.12fr] gap-11 mt-4 items-start">
<div text-lg>

Many products vary the frequency of their clock on purpose. With a variation of $1\,\%$, the line at $30\ \text{MHz}$ is spread over $300\ \text{kHz}$.

**1.** The test receiver has a bandwidth of $120\ \text{kHz}$. The power is spread evenly. By how many decibels does the reading fall?

<div v-click="1" class="ans">

$$10\log_{10}\frac{300}{120} = 4\ \text{dB}$$

</div>
</div>
<div text-lg>

**2.** Two engineers describe the result.

**Engineer A:** The reading is lower, so the product disturbs other equipment less.

**Engineer B:** The radiated power is the same, so the product disturbs as much as before.

Which statement can you support? Write your **claim**, a **calculation** that supports it, and the **receptor** that you have in mind.

</div>
</div>

<div class="footnote mt-5">

Method: K. B. Hardin, J. T. Fessler and D. R. Bush, *IEEE Int. Symp. on EMC*, 227 (1994)

</div>

<!--
Clock 0:33 to 0:37 (4 min): 3 in pairs, 1 to collect the claims.
Click after about one minute, when most pairs have the 4 dB. Both engineers accept this number.
Collect one argument for each statement before the next slide. Ask for the calculation, not for a vote. A useful question for both sides: "disturbs whom?"
Students who need a start: which part of the 300 kHz does a narrow receiver see, and which part does a wide one see?
The even spread is an estimate for the average power. The real reading also depends on how fast the frequency varies and on the detector.
-->

---
part: 3
glow: right
clicks: 2
---

<div class="eyebrow">The spectrum of a clock · Discussion</div>

# Receptors with different bandwidths

<div class="grid grid-cols-[1.05fr_1fr] gap-10 mt-2 items-center">
<img :src="'figures/lecture1/spread.svg'" class="fig" style="height: 236px" alt="Left: a fixed clock gives one tall line at 30 megahertz inside a receiver band of 120 kilohertz. Right: a clock that varies by one percent gives a low block 300 kilohertz wide, and the same receiver band takes only a part of it.">
<div class="compact">

| Receptor | Bandwidth | Received power |
|---|---|---|
| **Voice radio** | $10\ \text{kHz}$ | $-15\ \text{dB}$, on $30$ channels |
| **Test receiver** | $120\ \text{kHz}$ | $-4\ \text{dB}$ |
| **Wide receiver** | $1\ \text{MHz}$ | no change |

</div>
</div>

<div v-click="1" class="mt-4" text-lg>

Each statement can be supported for one receptor. It is possible to say if a product disturbs less only when the **receptor** is named.

</div>
<div v-click="2" class="mt-3" text-lg>

**Open point:** the test uses one bandwidth for every product. Which receptor does it represent well, and which one does it not?

</div>

<!--
Clock 0:37 to 0:39 (2 min).
Return to both statements. Engineer A is right for a narrow receiver on one channel, and Engineer B is right for a wide one. A voice radio hears less on its own channel, but thirty neighbouring channels now receive something.
This disagreement is a real one. The method has been in use since the 1990s, and engineers have argued about it since then.
Open point, no single answer. The bandwidth of 120 kHz comes from the time when most receptors were broadcast radios. A radio telescope, a digital receiver and a sensor input are different receptors.
-->

---
part: 3
glow: left
class: task
---

<div class="eyebrow">The spectrum of a clock · Design, in pairs, 4 minutes</div>

# Design task: 8 dB less at 30 MHz

<div class="grid grid-cols-[1.12fr_1fr] gap-11 mt-4 items-start">
<div text-lg>

The clock has $V = 3.3\ \text{V}$, $f_0 = 10\ \text{MHz}$ and edges of $\tau_r = 5\ \text{ns}$. It is high for half of each period, $D = \tfrac12$.

**Change the clock** so that the line at $30\ \text{MHz}$ falls by at least $8\ \text{dB}$. The level of line $n$ is

$$c_n = 2VD\,\left|\frac{\sin(n\pi D)}{n\pi D}\right|\,\left|\frac{\sin(n\pi\tau_r f_0)}{n\pi\tau_r f_0}\right|$$

At present $c_3 = 0.67\ \text{V}$.

</div>
<div class="try" text-lg>

**Write down**

**1.** the quantity that you change

**2.** the new level in decibels

**3.** one disadvantage

**4.** what you would measure first

<div class="mt-6">

**Three ways to begin:** change one quantity in the formula, move the line to another frequency, or ask when the clock has to run.

</div>
</div>
</div>

<!--
Clock 0:39 to 0:44 (5 min): 1 to explain, 4 in pairs.
There is no single answer. Accept any design that has a calculation or a clear reason.
The formula is the exact line of a trapezoid; the envelope on the board is its upper bound. n = 3 for the line at 30 MHz.
Walk round and look for designs that differ. Choose three for the board: one with slower edges or a lower voltage, one that uses D, and one that changes the frequency.
If a pair is stuck: for which value of D is sin(3 pi D) zero?
Hint on the third way: a clock that is switched off between tasks does not radiate in that time, and it also saves energy.
-->

---
part: 3
glow: right
clicks: 2
---

<div class="eyebrow">The spectrum of a clock</div>

# Comparison of designs

<div class="rows-ten mt-4">

| | Change to the clock | Line at $30\ \text{MHz}$ | Disadvantage |
|---|---|---|---|
| **1** | Edges of $20\ \text{ns}$ instead of $5\ \text{ns}$ | $-5.6\ \text{dB}$ | Less time for the logic |
| **2** | $1.8\ \text{V}$ instead of $3.3\ \text{V}$ | $-5.3\ \text{dB}$ | Less margin against noise |
| **3** | Both changes | $-11\ \text{dB}$ | Both disadvantages |
| **4** | High for one third of the period | zero | New lines at $20$ and $40\ \text{MHz}$ |
| **5** | $9.9\ \text{MHz}$ instead of $10\ \text{MHz}$ | now at $29.7\ \text{MHz}$ | The field is as large as before |

</div>

<div v-click="1" class="mt-4" text-lg>

**From the formula:** a factor can be made small, or it can be made **zero**. Design 4 depends on $D$: with $0.34$ instead of $\tfrac13$, the reduction is $24\ \text{dB}$.

</div>
<div v-click="2" class="mt-3" text-lg>

**To discuss:** the radiated test starts at $30\ \text{MHz}$, so design 5 passes. Is the product repaired?

</div>
<div class="mt-3" text-lg>

**Measurement:** design 4 on the generator. Line at $30\ \text{MHz}$: ______ dB before, ______ dB after.

</div>

<!--
Clock 0:44 to 0:48 (4 min).
Last minute, on the bench: the generator and the analyser are still connected. Set the width of the pulse to 33 ns, a third of the period. Expect the line at 30 MHz to fall by 24 dB or more (24 dB for a width of 34 ns), and new lines at 20 and 40 MHz.
Start with the designs on the board, and use the table to compare them. These five are examples, not the answers.
Design 4: sin(3 pi/3) = 0. The even harmonics appear, because the wave is no longer symmetrical. The line at 40 MHz is only 4 dB below the old line at 30 MHz, so with the same path it would exceed the limit by 4 dB.
Design 5: the third harmonic leaves the radiated test. Below 30 MHz the standard limits the noise on the mains lead instead. Nothing changes for a receptor at 29.7 MHz. Let students argue: the rule is met, and the purpose of the rule is not.
Lower voltage and a clock that stops when it is not needed also save energy.
Ask for one sentence of reflection: which part of your design came from the formula, and which part did not?
-->

---
part: 3
glow: right
---

<div class="eyebrow">Lecture 1</div>

# Summary

<div class="answer">

**Does a 10 MHz clock radiate only at 10 MHz?** No. A square wave also contains odd harmonics, and the third one is at $30\ \text{MHz}$.

</div>

<div class="recap">

| Part | Main result |
|---|---|
| The product and the course | The field at $30\ \text{MHz}$ is $48\ \text{dB}\mu\text{V/m}$. This is $8\ \text{dB}$ above the limit, a factor of $2.5$. |
| Coupling paths | A disturbance needs a source, a path and a receptor. The effect depends on the receptor and its bandwidth. |
| The spectrum of a clock | Slower edges reduce the third harmonic by $5.6\ \text{dB}$, and with a lower voltage by $11\ \text{dB}$. |

</div>

<!--
Clock 0:48 to 0:49 (1 min).
Return to the question in the title of the lecture and ask for the answer. Go through the three rows, then ask which learning outcome needs more practice.
Ask one student to explain in a sentence how a 10 MHz clock produces a field at 30 MHz.
Changes at the source are usually the cheapest, and they help every path at once.
The path of the 30 MHz field is not known yet. The field theory of the next lectures is needed to calculate it.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 1</div>

<h1 class="cv-title">Next lecture</h1>

<div class="cv-sub">Lecture 2: Are two unconnected cables independent?</div>

<div class="cv-by">Maxwell's equations in integral form</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
-->

---
glow: right
---

<div class="eyebrow">After the lecture</div>

# Course overview

<div class="rows-ten">

| Lecture | Topic | Calculation for the example product |
|---|---|---|
| **1** | Introduction to EMC | Field level and clock spectrum |
| **2** | Maxwell's equations, integral form | Voltage induced in the sensor lead |
| **3** | Maxwell's equations, point form | Impedance of a trace at $30\ \text{MHz}$ |
| **4** | Plane waves | Radiated power at the limit |
| **5** | Lossy media | Skin depth in the aluminium wall |
| **6** | Reflection and shielding | Shielding of the wall and the slot |
| **7** | Boundary value problems | Return current in the ground plane |
| **8** | Smith chart and matching | Matching network for the radio |
| **9** | Antennas I | Field of the circuit board |
| **10** | Antennas II | Field of the cable, and its reduction |

</div>

<!--
Not part of the 50 minutes. For students to read.
The course builds on second-year electromagnetics: each lecture takes one part of the theory and applies it to this product. Go through two or three rows, not all ten.
Tutorial 1 follows Lecture 6 and Tutorial 2 follows Lecture 8. Two revision sessions close the course.
-->

---
glow: right
clicks: 1
---

<div class="eyebrow">After the lecture</div>

# Emission and immunity requirements

<div class="mt-5">

| | Emission | Immunity |
|---|---|---|
| **Conducted** | **A.** Noise on the mains lead, up to $30\ \text{MHz}$ | **C.** Surges and fast transients on the cables |
| **Radiated** | **B.** Field at a distance, from $30\ \text{MHz}$ upwards | **D.** Strong fields from nearby transmitters |

</div>

<div class="mt-8">

**Which requirement applies to the $30\ \text{MHz}$ peak of our product?**

</div>

<div v-click="1" class="mt-4">

**B, radiated emission.** The UK, the EU and the USA set limits that a product must meet before it is sold.

</div>

<!--
Not part of the 50 minutes. For students to do after the lecture, or as a poll if there is time.
Poll by show of hands, then click. The voltage that the motor induces in the sensor lead (Lecture 2) is an immunity topic.
The rules: the EMC Directive 2014/30/EU, the UK EMC Regulations 2016 and the US FCC rules (Part 15).
Our product contains a 2.4 GHz radio. For products with a radio, the EU applies the Radio Equipment Directive 2014/53/EU and the UK the Radio Equipment Regulations 2017. EMC is one of their essential requirements.
Why 30 MHz? Below it the wavelength is over 10 m and most products are too small to radiate well, so the standards limit the noise on the cable instead.
Standards: CISPR 32 for multimedia equipment, RTCA DO-160 for aircraft, MIL-STD-461 for defence, CISPR 25 for vehicles.
A change at the layout stage costs very little. The same change after the test means a new board and a second measurement.
-->

---
glow: left
---

<div class="eyebrow">After the lecture</div>

# Example: 5G and radio altimeters

<img :src="'figures/lecture1/emi-scenario.svg'" class="fig mt-3" style="height: 305px" alt="A 5G cellular tower (3.7 to 3.98 GHz) radiates red electric-field wavefronts across an airport approach corridor toward a landing commercial aircraft using its 4.2 to 4.4 GHz radio altimeter. Underneath: Source (emission), Path (air, radiation), Receptor (immunity).">

<div class="mt-3">

**At the source:** less 5G power near US airports. **At the receptor:** new immunity rules for altimeters.

</div>

<!--
Not part of the 50 minutes. A second example of source, path and receptor, for students to read.
A radio altimeter measures height above ground during landing. The mast stays inside its own band, but the altimeter's receiver was not designed to reject a strong signal just below 4.2 GHz.
Since 2022 the operators in the USA have accepted limits on power and emissions near airports. The FAA rule signed on 24 July 2026 sets immunity requirements for the altimeters and gives airlines until 30 December 2030. Other aircraft have until 31 October 2034.
EMC therefore covers emission at the source and immunity at the receptor.
-->

---
glow: left
clicks: 1
---

<div class="eyebrow">After the lecture</div>

# Exercise: common-impedance coupling

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-start">
<div class="try" text-lg>

The motor driver and the sensor share one ground track of $50\ \text{m}\Omega$. The motor takes $4\ \text{A}$.

**1.** Which voltage appears along the track?

**2.** The sensor gives $10\ \text{mV}$ per degree. Convert this voltage to an error in degrees.

**3.** Suggest a change to the layout.

</div>
<div v-click="1" text-lg>

**1.** $4\ \text{A} \times 50\ \text{m}\Omega = 200\ \text{mV}$

**2.** $200/10 = 20°$

**3.** Give the motor and the sensor **separate returns**, or use a solid ground plane. All components work correctly; the error comes from the layout.

</div>
</div>

<!--
Not part of the 50 minutes. For students to do after the lecture. Path 1 is the only path that the slides do not calculate.
The track is 10 cm long and 1 mm wide: 35 um copper has a sheet resistance of 0.49 milliohm per square, and 100 squares give 49 milliohm.
Students may also mention magnetic coupling from the switching current. This is correct, and Lecture 2 calculates it.
At high frequency the inductance of the track matters more than its resistance. Lecture 3 calculates it.
A product must also be compatible with itself. This is the third part of the definition of EMC in the textbook: it does not disturb others, it is not disturbed by others, and it does not disturb itself.
-->

---
part: 3
glow: left
---

<div class="eyebrow">After the lecture</div>

# Limits on the rise time

<div class="text-center">
<img :src="'figures/lecture1/signal-integrity.svg'" class="fig mt-3" style="height: 225px" alt="Left: a 5 ns edge and a 20 ns edge of a 3.3 V logic signal, drawn to scale. The 20 ns edge needs 7.3 ns to pass from the low logic level to the high logic level. Right: a fast edge on a mismatched trace overshoots its final value and rings before it settles.">
</div>

<div class="grid grid-cols-2 gap-12 mt-4">
<div>

**Too slow:** the input stays between the logic levels for longer, which reduces the timing margin.

</div>
<div>

**Too fast:** the signal rings, couples into its neighbours and radiates.

</div>
</div>

<!--
Not part of the 50 minutes. For students to read at home, or for a lecture that ends early.
Signal integrity asks if the signal arrives with the correct shape and at the correct time. EMC asks what the same signal does to everything else. Both depend on the rise time.
Numbers: 3.3 V logic with V_IL = 0.8 V and V_IH = 2.0 V. The share of the edge between them is 1.2/3.3 = 36 percent, so 7.3 ns of 20 ns. The clock has 50 ns in each half-period, so 20 ns is still possible here, but not at 50 MHz.
Lab 3 measures the ringing. Lectures 6 and 8 calculate reflections.
Design guideline: use the slowest edge that still meets the timing requirement.
-->

---
part: 3
glow: right
clicks: 3
class: exam
---

<div class="eyebrow">After the lecture · Self-check</div>

# Review question: drone compass

<div class="try mt-3" text-base>

A drone's flight controller sits $3\ \text{cm}$ from a brushless motor ESC (electronic speed controller) switching $30\ \text{A}$ pulses, which occasionally shifts the compass reading. **(a)** Identify the **source**, **coupling path**, and **receptor**. **(b)** Is this primarily a conducted, near-field, or far-field problem? **(&#99;)** Name one design change at the source and one on the path.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

**Source:** ESC switching stage &nbsp;·&nbsp; **Receptor:** magnetometer / compass

</div>
<div class="dwhy">

**(a)** The current in the power loop makes a magnetic field at the sensor, which measures magnetic fields

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

**Near-field magnetic** &nbsp;($3\ \text{cm} \ll \lambda/2\pi$)

</div>
<div class="dwhy">

**(b)** At switching frequencies of some $10\ \text{kHz}$ the wavelength is kilometres, so $3\ \text{cm}$ is close. A shared ground may add conduction

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Design changes:** at the source, twist the power wires, so that the fields of the two currents cancel, and add capacitors close to the ESC; on the path, move the compass away from the power wires.

</div>
</div>

<!--
Not part of the 50 minutes. For students to do before Lecture 2.
Size: one wire with 30 A makes B = mu0 I / (2 pi r) = 200 microtesla at 3 cm. The field of the Earth is about 50 microtesla. The compass reads the field directly, so even a constant current disturbs it.
-->

---
part: 1
glow: left
---

<div class="eyebrow">After the lecture</div>

# Laboratories and books

<div class="grid grid-cols-[1fr_1.25fr] gap-12 mt-5 items-start">
<div>

<div class="label">Three laboratories (15%)</div>

**1. Crosstalk:** coupling between neighbouring traces

**2. Transmission line:** waves and reflections

**3. Step response:** fast edges and ringing

</div>
<div text-base>

<div class="label">Books</div>

- **Paul, Scully and Steffka**, *Introduction to Electromagnetic Compatibility*, 3rd ed., Wiley, 2023. **The course textbook.**
- **Ott**, *Electromagnetic Compatibility Engineering*, Wiley, 2009.
- **Sevgi**, *A Practical Guide to EMC Engineering*, Artech House, 2017. Testing and antennas.
- **Ulaby** for fields, **Pozar** for the Smith chart, and [learnemc.com](https://learnemc.com/).

</div>
</div>

<div class="reading mt-5">

**Reading:** Paul et al. Ch. 1 §1.1–1.3, Ch. 2 §2.1.2–2.1.4, Ch. 3 §3.2, App. E; Ott Ch. 1; Sevgi Ch. 1.

</div>

<!--
Not part of the 50 minutes.
The Reading and Lab Guide on the course page lists the sections by lecture. Paul (3rd ed.) App. D.2 shows how to create an LTspice simulation, which is useful for the labs.
-->

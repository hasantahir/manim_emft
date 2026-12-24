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
parts: ['The product and the course', 'Source, path, receptor', 'The spectrum of a clock']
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

<div class="cv-sub">Lecture 1: Why does a 10&nbsp;MHz clock fail a test at 30&nbsp;MHz?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). One example product is introduced today and used in every lecture. Today's question: why does it fail at 30 MHz, when its clock runs at 10 MHz?

- 0:00 to 0:11  What EMC is, the radiated emissions test, the product and its result: 2.5 times the limit.
- 0:11 to 0:15  The course: ten questions about this product, the assessment.
- 0:15 to 0:32  Source, path and receptor; four coupling paths; exercise on a shared ground.
- 0:32 to 0:46  Why a 10 MHz clock contains 30 MHz; experiment on rise time; what slower edges can do.
- 0:46 to 0:50  Results and the question for Lecture 2.

The product is a teaching example; say so. Its numbers are calculated from the models in the course.
If time runs short, leave the slide on emission and immunity for students to read.
-->

---
glow: right
clicks: 1
---

<div class="eyebrow">Why EMC matters</div>

# Electronics disturbs other electronics

<div class="bento mt-5">
<div class="tile"><div class="k">Aircraft</div><div class="n">µV</div><div class="d">is the size of the signals that its radios receive</div></div>
<div class="tile"><div class="k">Hospitals</div><div class="n">15<small>cm</small></div><div class="d">between a phone and a pacemaker</div></div>
<div class="tile"><div class="k">Petrol stations</div><div class="n">1<small>spark</small></div><div class="d">of static charge is the known danger</div></div>
</div>

<div v-click="1" class="say small mt-10 text-center">

**Electromagnetic compatibility:** equipment works, <span class="mark">disturbs no other equipment</span> and is not disturbed by it.

</div>

<!--
Clock 0:00 to 0:03 (3 min), including the welcome.
Ask for a show of hands before each column: why flight mode, why the pacemaker warning, why no phones at the pump?
Petrol stations: the restriction is real, but no fire has been confirmed as caused by a phone's radio (IEEE Spectrum, "Cellphones pose no gas station hazard"). Sparks from static charge on people have started fires. It is still an electromagnetic problem, just a different one.
Pacemakers: the British Heart Foundation advises 15 cm (6 inches). The magnets inside a phone matter as well as its radio.
-->

---
part: 1
glow: left
---

<div class="eyebrow">The product and the course · The radiated emissions test</div>

# Every product is tested before it is sold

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

<div class="eyebrow">The product and the course · A motor controller</div>

# One product carries the whole course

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

An example made for teaching. We calculate all its numbers in this course.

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
transition: view-transition
---

<div class="eyebrow">The product and the course · The result of the test</div>

# How far is it above the limit?

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture6/emission-scan.svg'" class="fig" style="height: 310px" alt="Emission scan from 30 MHz to 1 GHz at 3 metres. The limit line is 40 decibel microvolts per metre up to 230 MHz and 47 above. The peak at 30 MHz reaches 48, which is 8 decibels over. All other peaks are below the limit.">
</div>
<div>

At $30\ \text{MHz}$ the limit is $40\ \text{dB}\mu\text{V/m}$ and the reading is $48$. **The field is above the limit by a factor of**

<div class="mt-4">
<Predict :mono="false" :options="['8', '2.5', '6.3']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div v-click="1" class="mt-4 answers" text-lg>

$10^{8/20} =$ <span class="carry font-bold">2.5×</span>

</div>
</div>
</div>

<!--
Clock 0:07 to 0:10 (3 min).
Vote by hand first. 6.3 is the ratio of powers, 10 to the 8/10. The limit is on the field, so use 20 log.
The field is 251 microvolts per metre where 100 is allowed. Limit: CISPR 32 Class B (residential) at 3 m.
All other peaks are below the limit, so the design is close.
-->

---
layout: hero
chrome: false
clicks: 1
---

<h1 class="hero-title"><span class="hero-num carry">2.5<small>×</small></span> the legal limit, at one single frequency</h1>

<div v-click="1" class="hero-sub">The clock runs at 10 MHz. Why does the product fail at 30?</div>

<!--
Clock 0:10 to 0:11 (1 min).
The number from the vote grows to fill the slide. The product cannot be sold until this peak falls by at least 8 dB.
Designers normally ask for about 6 dB of margin, so 14 dB of improvement is a sensible target. Lecture 10 returns to this number.
Click for the question of today. Do not answer it yet.
-->

---
part: 1
glow: right
---

<div class="eyebrow">The product and the course · Overview</div>

# Ten lectures, ten questions about it

<div class="ten mt-6">
<div><b>1</b><span>What was measured, and what does 8 dB mean?</span></div>
<div><b>2</b><span>How much voltage does the motor current induce?</span></div>
<div><b>3</b><span>When does a circuit diagram stop being valid?</span></div>
<div><b>4</b><span>How strong is the field at the limit?</span></div>
<div><b>5</b><span>How far does the field enter the aluminium?</span></div>
<div><b>6</b><span>How well does the enclosure contain the field?</span></div>
<div><b>7</b><span>Where does the return current flow?</span></div>
<div><b>8</b><span>How does the radio deliver its power?</span></div>
<div><b>9</b><span>How much field does the board radiate?</span></div>
<div><b>10</b><span>How much field does a cable radiate, and how do we reduce it?</span></div>
</div>

<!--
Clock 0:11 to 0:13 (2 min).
Read two or three of the questions aloud, not all ten. The course builds on second-year electromagnetics: each lecture takes one part of the theory and uses it to calculate one thing about this product.
The topics by name: 2 Maxwell's equations in integral form, 3 in point form, 4 plane waves, 5 lossy media and skin depth, 6 reflection and shielding, 7 boundary value problems, 8 the Smith chart and matching, 9 and 10 antennas.
Tutorial 1 follows Lecture 6 and Tutorial 2 follows Lecture 8. Two revision sessions close the course.
-->

---
part: 1
glow: left
---

<div class="eyebrow">The product and the course · Assessment</div>

# The examination counts most

<div class="bento mt-3">
<div class="tile half night"><div class="k">Examination, two hours</div><div class="n">85<small>%</small></div><div class="d">Each lecture ends with a question in its style</div></div>
<div class="tile half"><div class="k">Laboratories and attendance</div><div class="n">15<small>%</small></div><div class="d">Crosstalk, transmission line, step response</div></div>
<div class="tile half"><div class="k">Section A, 50 marks</div><div class="d">Answer all of the short questions</div></div>
<div class="tile half"><div class="k">Section B, 50 marks</div><div class="d">Answer two of three longer questions</div></div>
</div>

<!--
Clock 0:13 to 0:15 (2 min).
All three labs run at the same time. The report answers the questions printed in bold italic in the lab sheet.
The full specification is in the Course Catalogue: gla.ac.uk/coursecatalogue/course/?code=ENG3023.
The books are on a slide after the end of this lecture. The course textbook is Paul, Scully and Steffka, 3rd edition.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Source, path, receptor · The model</div>

# Interference needs all three

<img :src="'figures/lecture1/three-elements.svg'" class="fig mt-3" style="height: 325px" alt="Block diagram showing Source (emitter) connected by a broad Coupling path arrow (conduction or radiation) to Receptor (affected device), with real-world examples listed cleanly under each column.">

<div class="say small text-center mt-3">

Reduce <span class="mark">any one of them</span>, and the interference is reduced.

</div>

<!--
Clock 0:15 to 0:17 (2 min).
Some devices belong in more than one column: a mobile phone is a source and a receptor. Ask where our motor controller sits. (All three: its clock is a source, its sensor input is a receptor, and its cables are paths.)
-->

---
part: 2
glow: left
---

<div class="eyebrow">Source, path, receptor · 5G and aircraft</div>

# Here both ends had to change

<img :src="'figures/lecture1/emi-scenario.svg'" class="fig mt-3" style="height: 305px" alt="A 5G cellular tower (3.7 to 3.98 GHz) radiates red electric-field wavefronts across an airport approach corridor toward a landing commercial aircraft using its 4.2 to 4.4 GHz radio altimeter. Underneath: Source (emission), Path (air, radiation), Receptor (immunity).">

<div class="say small text-center mt-3">

**At the source:** less 5G power near US airports. **At the receptor:** new immunity rules for altimeters.

</div>

<!--
Clock 0:17 to 0:19 (2 min).
A radio altimeter measures height above ground during landing. The mast stays inside its own band, but the altimeter's receiver was not designed to reject a strong signal just below 4.2 GHz.
Since 2022 the operators in the USA have accepted limits on power and emissions near airports. The FAA rule signed on 24 July 2026 sets immunity requirements for the altimeters and gives airlines until 30 December 2030.
So EMC covers emission at the source and immunity at the receptor.
-->

---
part: 2
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Source, path, receptor · What the rules cover · A vote</div>

# Where does our failure belong?

<div class="bento mt-3">
<div class="tile half"><div class="k">A. Conducted emission</div><div class="d">Noise on the mains lead, up to 30&nbsp;MHz</div></div>
<div class="tile half" :class="{ night: $nav.isPrintMode || $clicks >= 1 }"><div class="k">B. Radiated emission</div><div class="d">Field at a distance, from 30&nbsp;MHz upwards</div></div>
<div class="tile half"><div class="k">C. Conducted immunity</div><div class="d">Surges and fast transients on the cables</div></div>
<div class="tile half"><div class="k">D. Radiated immunity</div><div class="d">Strong fields from transmitters nearby</div></div>
</div>

<div v-click="1" class="mt-6 text-center">

**B.** By law the field must be lower **before the product is sold**, in the UK, the EU and the USA.

</div>

<!--
Clock 0:19 to 0:21 (2 min).
Vote by hand, then click. The sensor lead that misreads when the motor starts (Lecture 2) belongs in the bottom row.
The rules: the EMC Directive 2014/30/EU, the UK EMC Regulations and the US FCC rules.
Why 30 MHz? Below it the wavelength is over 10 m and most products are too small to radiate well, so the standards limit the noise on the cable instead.
Standards: CISPR 32 for multimedia equipment, RTCA DO-160 for aircraft, MIL-STD-461 for defence, CISPR 25 for vehicles.
A change at the layout stage costs very little. The same change after a failed test means a new board and another booking of the chamber.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Source, path, receptor · Coupling paths</div>

# Noise can take four paths

<img :src="'figures/lecture1/coupling-mechanisms.svg'" class="fig mt-2" style="height: 340px" alt="Four labelled mechanisms: 1 Common impedance via shared return Z_c; 2 Electric field (capacitive) i = C12 dv/dt; 3 Magnetic field (inductive) v = M di/dt; 4 Radiated far field where E is perpendicular to H at distances much larger than lambda over 2 pi.">

<div class="say small text-center mt-2">

The test antenna at $3\ \text{m}$ measures <span class="mark">path 4</span>.

</div>

<!--
Clock 0:21 to 0:23 (2 min).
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

<div class="eyebrow">Source, path, receptor · Path 2, the electric field</div>

# A fast voltage edge drives a current next door

::right::

<div class="label">What to watch</div>

<span class="efield">Electric field lines</span> end on the second trace. The two traces form a capacitor that is on no circuit diagram.

$$i_2 = C_{12}\,\frac{dv_1}{dt}$$

<div class="lab mt-4">

**Lab 1** measures this current.

</div>

<!--
Clock 0:23 to 0:25 (2 min).
Play once without talking. Then ask which two changes would reduce the current: slow the edge, or move the conductors apart. A grounded screen between them also works, because it collects the field lines.
-->

---
layout: video
part: 2
video: /videos3d/lecture1/magnetic-coupling.mp4
vtitle: Magnetic-field (inductive) coupling, in 3D
loop: true
---

<div class="eyebrow">Source, path, receptor · Path 3, the magnetic field</div>

# A changing current induces a voltage next door

::right::

<div class="label">What to watch</div>

A part of the <span class="hfield">magnetic flux</span> passes through the second loop. When it changes, it induces a voltage.

$$v_2 = M\,\frac{di_1}{dt}$$

<div class="lab mt-4">

**Lecture 2** calculates $M$ for two leads of our product.

</div>

<!--
Clock 0:25 to 0:27 (2 min).
The clip loops, so talk over it. Blue lines are the magnetic field; the thicker ones pass through the second loop. The dark arrows show the source current and, a quarter of a period later, the induced current.
A grounded screen does not stop this path at low frequency, because magnetic field lines close on themselves. Twisting the wires reduces the loop area.
-->

---
part: 2
glow: left
clicks: 1
class: task
transition: view-transition
---

<div class="eyebrow">Source, path, receptor · Path 1, a shared ground · In pairs, 3 minutes</div>

# Is the sensor broken?

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-start">
<div class="try" text-lg>

The motor driver and the sensor share one ground track of $50\ \text{m}\Omega$. The motor takes $4\ \text{A}$.

**1.** Which voltage appears along the track?

**2.** The sensor gives $10\ \text{mV}$ per degree. How large is the error?

**3.** What would you change?

</div>
<div v-click="1" class="answers" text-lg>

**1.** $4\ \text{A} \times 50\ \text{m}\Omega = 200\ \text{mV}$

**2.** $200/10 =$ <span class="carry font-bold">20°</span>

**3.** Give the motor and the sensor **separate returns**, or use a solid ground plane.

</div>
</div>

<!--
Clock 0:27 to 0:31 (4 min): 3 in pairs, 1 together.
The track is 10 cm long and 1 mm wide: 35 um copper has a sheet resistance of 0.49 milliohm per square, and 100 squares give 49 milliohm.
If students also mention magnetic coupling from the switching current, they are right; that is Lecture 2.
At high frequency the inductance of the track matters more than its resistance. Lecture 3 calculates it.
-->

---
layout: hero
chrome: false
---

<h1 class="hero-title"><span class="hero-num carry">20°</span> of error, and no part is broken</h1>

<div class="hero-sub">The fault is in the layout.</div>

<!--
Clock 0:31 to 0:32 (1 min).
The 200 mV are there even with a perfect sensor and a perfect motor. Both circuits work, and the product does not.
A product must also be compatible with itself. This is the third part of the definition of EMC in the textbook: it does not disturb others, it is not disturbed by others, and it does not disturb itself.
Now back to the failed test.
-->

---
part: 3
glow: right
---

<div class="eyebrow">The spectrum of a clock · Harmonics</div>

# A 10 MHz clock also contains 30 MHz

<img :src="'figures/lecture1/square-spectrum.svg'" class="fig mt-3" style="height: 275px" alt="Left: two periods of a 10 MHz square wave with its fundamental and the sum of harmonics 1 to 15. Right: the amplitudes of the odd harmonics at 10, 30, 50 MHz and so on, falling as 1/f, with the third harmonic at 30 MHz marked.">

<div class="say small text-center mt-5">

The <span class="mark">third harmonic</span> is one third as large as the fundamental.

</div>

<!--
Clock 0:32 to 0:35 (3 min).
This answers the first half of today's question. From Fourier series: a square wave of amplitude 1 V has odd harmonics of amplitude 4/(n pi), so 1.27 V, 0.42 V, 0.25 V and so on.
Physical meaning: the average product of two sinusoids of different frequency is zero, so a receiver tuned to one harmonic does not respond to the others. Each harmonic can be measured, calculated and reduced separately.
The harmonics continue far beyond the clock frequency, and higher harmonics radiate better from small objects. That is why a slow clock can fail at a high frequency.
Test limits start at 30 MHz, so the fundamental at 10 MHz is not in the radiated test at all.
-->

---
part: 3
glow: left
clicks: 1
class: task
---

<div class="eyebrow">The spectrum of a clock · Experiment</div>

# What does a slower edge change?

<div class="say small mt-4">

The oscilloscope shows the spectrum of a $10\ \text{MHz}$ clock. A filter <span class="mark">doubles its rise time</span>.

</div>

<div class="grid grid-cols-[1fr_1.15fr] gap-12 mt-6 items-start">
<div>
<div class="label">The highest harmonics</div>
<div class="mt-3">
<Predict :mono="false" :options="['do not change', 'fall by 3 dB', 'fall by 6 dB', 'fall by 20 dB']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Write down two levels**

at 30 MHz: ______ dB, then ______ dB

at 210 MHz: ______ dB, then ______ dB

</div>
<div v-click="1" class="mt-4" text-lg>

At high frequencies the amplitude is proportional to $1/\tau_r$. Twice the rise time gives $-6\ \text{dB}$.

</div>
</div>
</div>

<!--
Clock 0:35 to 0:41 (6 min).
Vote first (1 min). If 30 to 70 percent are right, a minute with a neighbour and vote again. Then run the demo and have students write down the levels.
Kit: microcontroller or signal generator, oscilloscope with FFT or a tinySA, switchable RC low-pass (1 kOhm with 100 pF or 1 nF).
REHEARSE THIS FIRST, and choose the filter so that the rise time really doubles.
The 30 MHz line hardly changes. Ask why, and let the next slide answer it.
-->

---
part: 3
glow: right
clicks: 1
---

<div class="eyebrow">The spectrum of a clock · Rise time</div>

# Slower edges give 5.5 dB, and we need 8

<div class="grid grid-cols-[1.4fr_1fr] gap-9 mt-3 items-center">
<EdgeSpectrum :slow="$clicks >= 1" />
<div>

The envelope has two corners:

$$f_1 = \frac{1}{\pi\tau}, \qquad f_2 = \frac{1}{\pi\tau_r}$$

Above $f_2$ it falls twice as fast.

<div v-click="1" class="dcheck mt-5">

At $300\ \text{MHz}$ the same change gives $12\ \text{dB}$. At $30\ \text{MHz}$ it <span class="mark">helps, but is not enough</span>.

</div>
</div>
</div>

<!--
Clock 0:41 to 0:44 (3 min).
Click to slow the edge from 5 to 20 ns. Watch the second corner move down past 30 MHz.
The pulse width sets the first corner, 1/(pi x 50 ns) = 6.4 MHz. The rise time sets the second: 64 MHz for 5 ns, 16 MHz for 20 ns.
At 30 MHz the two envelopes differ by 20 log(30/15.9) = 5.5 dB. This is why the 30 MHz line hardly moved in the experiment.
Design rule: do not use a faster edge than the circuit needs. A series resistor or a lower drive strength on the output pin is often enough.
Reading: Paul et al. Ch. 3, section 3.2, pp. 93 to 111. The full derivation is in the handout.
-->

---
part: 3
glow: left
---

<div class="eyebrow">The spectrum of a clock · Limits on the rise time</div>

# Use the slowest edge that still works

<div class="text-center">
<img :src="'figures/lecture1/signal-integrity.svg'" class="fig mt-3" style="height: 225px" alt="Left: a 5 ns edge and a 20 ns edge of a 3.3 V logic signal, drawn to scale. The 20 ns edge needs 7.3 ns to pass from the low logic level to the high logic level. Right: a fast edge on a mismatched trace overshoots its final value and rings before it settles.">
</div>

<div class="grid grid-cols-2 gap-12 mt-4">
<div>

**Too slow:** the receiver may read $0$ or $1$ for too long, and the timing fails.

</div>
<div>

**Too fast:** the signal rings, couples into its neighbours and radiates.

</div>
</div>

<!--
Clock 0:44 to 0:46 (2 min).
Signal integrity asks if the signal arrives with the correct shape and at the correct time. EMC asks what the same signal does to everything else. Both depend on the rise time.
Numbers: 3.3 V logic with V_IL = 0.8 V and V_IH = 2.0 V. The share of the edge between them is 1.2/3.3 = 36 percent, so 7.3 ns of 20 ns. The clock has 50 ns in each half-period, so 20 ns is still possible here, but not at 50 MHz.
Lab 3 measures the ringing. Lectures 6 and 8 calculate reflections.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Summary · Results of the lecture</div>

# The source is the clock, the path is open

<div class="bento mt-2">
<div class="tile half night"><div class="k">Field at 3 m and 30 MHz</div><div class="n">2.5<small>×</small></div><div class="d">the emissions limit, 8 dB too much</div></div>
<div class="tile half"><div class="k">The source</div><div class="n">3<small>rd harmonic</small></div><div class="d">of the 10 MHz clock</div></div>
<div class="tile"><div class="n">5.5<small>dB</small></div><div class="d">from slower edges, at the source</div></div>
<div class="tile"><div class="n">4</div><div class="d">possible paths, and we do not know which one</div></div>
<div class="tile"><div class="n">1<small>st</small></div><div class="d">work on the source, then the path</div></div>
</div>

<div class="mt-4 text-center" text-lg>

**You can now** convert field levels and estimate the effect of a rise time.

</div>

<!--
Clock 0:46 to 0:48 (2 min).
Go back to the question from the start and ask one student for the answer in a sentence: why does a 10 MHz clock fail at 30?
Changes at the source are the cheapest and they help every path at once. Shields and filters added at the end cost money and weight.
We do not yet know which path carries the 30 MHz field. Finding out needs field theory, which starts next week.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 1 · The next question</div>

<h1 class="cv-title">How much voltage does the motor induce <span>in the sensor lead</span>?</h1>

<div class="cv-sub">Lecture 2: Maxwell's equations in integral form</div>

<!--
Clock 0:48 to 0:50 (2 min).
Leave this slide on the screen while students leave, and take questions here.
Ask for a guess on the way out: microvolts, millivolts or volts?
-->

---
part: 3
glow: right
clicks: 3
class: exam
---

<div class="eyebrow">After the lecture · Self-check · Source, path and receptor</div>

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
Not part of the 50 minutes. For students to do before Lecture 2.
-->

---
part: 1
glow: left
---

<div class="eyebrow">After the lecture · Laboratories and books</div>

# Where to read and what to prepare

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
The Reading and Lab Guide on the course page lists the sections by lecture. Paul (3rd ed.) App. D.2 has LTspice checks that match the labs.
-->

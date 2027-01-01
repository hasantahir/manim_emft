---
theme: default
title: "ENG3023 Electromagnetic Compatibility, Lecture 3: Maxwell's equations in point form"
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 3: Maxwell's equations at a point,
  used to find when a circuit diagram stops describing a real circuit board.
  Hasan T Abbas, University of Glasgow.
block: 2
text: large
parts: ['Limits of circuit theory', 'Divergence and curl', 'Phasors and materials']
topics:
  - ["two voltmeters on the same two points", "Kirchhoff's voltage law from Faraday's law", "impedance of a ground trace", "design of a ground connection"]
  - ["divergence: a small box in an electric field", "curl: a small wheel in a magnetic field", "from a loop to a point", "Maxwell's equations in point form"]
  - ["phasors for time-harmonic fields", "conduction and displacement current"]
board: "Kirchhoff's voltage law from Faraday's law, and the ratio of conduction to displacement current."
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
exportFilename: ENG3023-Lecture-3-Maxwell-Differential-Form
layout: cover
figure: figures/lecture3/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Is a circuit diagram always sufficient?</h1>

<div class="cv-sub">Lecture 3: Maxwell's equations in point form</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering, University of Glasgow<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The lecture starts with an experiment that a circuit diagram does not explain. It then introduces the point form of the laws.
- 0:00 to 0:06  Learning outcomes, outline, and the experiment with two voltmeters.
- 0:06 to 0:31  Part 1, Limits of circuit theory: discussion of the experiment; Kirchhoff's voltage law from Faraday's law; voltage along a trace; impedance of a ground trace; design of a ground connection.
- 0:31 to 0:43  Part 2, Divergence and curl: A box finds charge, a wheel finds current; components; Faraday's law from a loop to a point; the four laws in point form.
- 0:43 to 0:49  Part 3, Phasors and materials: Phasors for time-harmonic fields; conduction and displacement current.
- 0:49 to 0:50  Next lecture, and questions.
On the board: Kirchhoff's voltage law from Faraday's law, and the ratio of conduction to displacement current. The sheet "Board notes" has the lines to write.
Kirchhoff's law needs only the integral form of Lecture 2, so it comes first. Divergence and curl follow when they are needed.
Two parts have no single answer: the design of the ground connection, and the discussion of the two voltmeters. Let students speak first, and ask for the calculation behind each statement.
If time runs short, leave out the slide on components; it is also in the handout.
-->

---
glow: left
---

# Learning outcomes

After this lecture you will be able to:

<div class="outcomes">

- State when Kirchhoff's voltage law holds, and discuss what a voltmeter measures
- Calculate the impedance of a ground trace, and design a connection with a lower voltage
- Write Maxwell's equations in point form, and explain divergence and curl
- Decide if a material is a conductor or a dielectric at a given frequency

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
glow: left
clicks: 2
class: task
---

# Experiment: two voltmeters on the same two points

<div class="grid grid-cols-[560px_1fr] gap-7 mt-1 items-start">
<Live3 name="meters" :step="$clicks" :height="350" alt="A rectangular loop of a 100 ohm and a 900 ohm resistor lies on a plate, round a region with magnetic flux that grows. Two voltmeters are connected to the same two points P and Q. The leads of the first one pass on the left of the flux, and those of the second one on the right. They read minus 0.1 and plus 0.9 volts. When the leads of the second meter move across the flux, its reading falls to minus 0.1 volts." />
<div text-lg>

A changing flux induces $1\ \text{V}$ in this loop. Both meters are connected to $P$ and $Q$.

**The two readings are**

<Predict class="mt-3" :mono="false" :options="['equal', 'different', 'both zero']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />

<div v-click="1" class="ans mt-4">

The current is $1\ \text{mA}$. Both meters work correctly.

</div>
<div v-click="2" class="mt-3">

**Move the leads** across the flux: the same two points, another reading.

</div>
</div>
</div>

<!--
Clock 0:01 to 0:06 (5 min).
Say first what we have: the motor lead induces 2.2 V in the sensor lead (Lecture 2), and the circuit diagram shows two separate wires. So a changing flux does something that is not on the diagram. This experiment shows it in its simplest form.
Poll by show of hands (1 min). Then show the measurement, or use the figure, and click. I = 1 V / 1000 ohm = 1 mA.
Click 1: the left meter reads -0.1 V and the right one +0.9 V. The current passes the two resistors in opposite directions between P and Q.
Click 2: the right meter moves to the left by itself. Ask when its reading changes: only while its leads cross the flux. You can also pull it with the mouse, or move the slider. Between the two sides the reading is 0.9 V less the part of the 1 V that is now on the right of the leads.
Leave the question open: what is "the voltage between P and Q"? The discussion returns to it.
Kit: a ferrite ring with ten turns, driven by a function generator at about 100 kHz; one turn made of the two resistors in series through the ring; an oscilloscope with two channels. Connect both ground clips to Q and both tips to P. Lead one pair of wires past the ring on the inner side and the other on the outer side. Do not use mains voltage.
REHEARSE THIS FIRST. With 10 V peak to peak at the generator, expect a little less than 1 V round the loop. The two traces have opposite signs and a ratio of nine.
Then move the wires of one channel to the other side of the ring, with P and Q unchanged. The reading changes to the other value, as in the figure.
-->

---
layout: section
part: 1
colour: cyan
chrome: false
---

# Limits of circuit theory

<!--
Section slide, a few seconds. When a circuit diagram is sufficient, and what to add when it is not. The first slide returns to the two voltmeters.
-->

---
part: 1
glow: right
class: task
---

<div class="task-note">In pairs, 3 minutes</div>

# Discussion: Kirchhoff's voltage law and the two meters

<div class="grid grid-cols-[400px_1fr] gap-9 mt-3 items-start">
<Live3 name="meters" :step="1" bare small :height="256" alt="The loop with the two meters again. The left meter reads minus 0.1 volts and the right one plus 0.9 volts." />
<div text-lg>

**Engineer A:** Kirchhoff's voltage law does not hold here. Each meter measures the integral of $\vec{E}$ along its own leads.

**Engineer B:** It holds, but the diagram is incomplete. Draw the flux as a source of $1\ \text{V}$, and the circuit predicts both readings.

**Which statement can you support?** Write your claim, a calculation that supports it, and the condition under which it holds.

</div>
</div>

<div class="footnote mt-6">

R. H. Romer, *Am. J. Phys.* 50, 1089 (1982); K. T. McDonald, *Lewin's Circuit Paradox*, Princeton University

</div>

<!--
Clock 0:06 to 0:10 (4 min): 3 in pairs, 1 to collect the claims.
Both statements are in the literature. Romer analyses the experiment with the integral of E. McDonald shows that circuit analysis still works when the flux is included correctly.
Collect one argument for each statement before the next slide. Ask for the calculation, not for a vote. A useful question for both sides: "what do you have to know before you can draw the source?"
Students who need a start: write the loop equation for the left meter with the 100 ohm resistor. Does this loop enclose flux?
-->

---
part: 1
glow: left
clicks: 1
---

# Two descriptions with the same prediction

<div class="grid grid-cols-2 gap-11 mt-4 items-start">
<div text-lg>

**With the field**

$$\oint_C \vec{E}\cdot d\vec{l} = -\frac{d\Phi}{dt}$$

This is always valid. The voltage depends on the path of the leads.

</div>
<div text-lg>

**With the circuit**

$$0.1\ \text{V} + 0.9\ \text{V} - 1\ \text{V} = 0$$

This is valid when we know where the flux is, and can draw it as a component.

</div>
</div>

<div class="mt-4" text-lg>

Both give the same two readings. **At the bench,** an oscilloscope also reads the flux through its own ground lead.

<div v-click="1" class="mt-4">

**Open point:** in 2020 a paper in *Nature* reported a new kind of inductance in a magnet. It measured a voltage that is $90^\circ$ out of phase with the current. In 2024 other measurements explained it by heating. What would you measure to decide?

</div>
</div>

<div class="footnote mt-3">

T. Yokouchi et al., *Nature* 586, 232 (2020); S. Furuta et al., arXiv:2407.00309 (2024)

</div>

<!--
Clock 0:10 to 0:12 (2 min).
Return to both statements. This is the usual result of a good discussion of models: they agree on every measurement and differ in what they need to know. Use the circuit when every flux can be drawn, and the field when it cannot.
In our product we do not know all the fluxes. This is why the rest of the lecture is about the field equations.
At the bench: move the ground lead of the probe. If the ringing on the screen changes, a part of the reading is magnetic pickup and not the signal.
Open point, no single answer. The material is a magnet in which the spins form spirals. The reported inductance grows when the device gets thinner, the opposite of a coil. The second paper shows that a current also warms the sample, that the resistance follows the temperature with a delay, and that this delay looks like an inductance. One author, F. Kagawa, worked on both papers. The first group has replied (arXiv:2407.15682).
Possible tests: change the frequency, the cooling, or the sign of the change of resistance with temperature.
-->

---
part: 1
glow: right
clicks: 3
---

# Kirchhoff's voltage law from Faraday's law

<div class="grid grid-cols-[480px_1fr] gap-8 mt-1 items-start">
<Live3 name="circuit" :step="$clicks" :height="300" alt="A circuit loop on a plate: a source, a resistor and a capacitor on the wire at the back, and a return wire at the front. The alternating current of the loop makes magnetic flux through the loop. When the return wire moves close to the other wire, almost no flux is left." />
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\oint_C \vec{E}\cdot d\vec{l} = -\frac{d\Phi_m}{dt}$$

</div>
<div class="dwhy">

**1. Faraday's law** round the loop of the circuit

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$-V + V_R + V_C = -L_s\,\frac{di}{dt}$$

</div>
<div class="dwhy">

**2. The loop encloses flux $\Phi_m = L_s i$** from its own current

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\ell \ll \lambda \ \text{ and }\ L_s\frac{di}{dt} \approx 0 \;\implies\; \sum v = 0$$

</div>
<div class="dwhy">

**3. Kirchhoff's law** holds for a small **and** slow circuit

</div>
</div>
</div>
</div>

<div v-click="3" class="dcheck mt-3">

**If $L_s\,di/dt$ is not small,** move the return wire closer, or add $L_s$ to the diagram. **If $\ell$ is close to $\lambda$,** use the field equations.

</div>

<!--
Clock 0:12 to 0:18 (6 min).
On the board (6 min): draw the loop with source, resistor and capacitor, and shade the area inside it. The figure on the screen shows the same loop.
(1) Faraday's law round the loop. (2) Replace each side: minus V, plus V_R, plus V_C on the left, minus Ls di/dt on the right. (3) Ask when the right-hand side can be neglected, and write the two conditions: small and slow.
The experiment had flux from outside. Here the flux comes from the current of the circuit itself.
Click 1: walk round the loop with the current. Click 2: the current makes flux through the loop, and the flux changes with the current. Click 3: the return wire moves close to the other wire. The loop has less area, so there is less flux and a smaller Ls. You can also move the wire with the slider.
Circuit theory is the result of Maxwell's equations for a small, slow circuit.
Ls stands for the stray inductance of the loop. It is on no diagram, exactly like the mutual inductance of the two leads.
A common working rule for the length is one tenth of a wavelength. The arrows are calculated with the law of Biot and Savart for four straight wires.
-->

---
part: 1
glow: left
clicks: 3
class: task
---

# Voltage along a board trace

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-start">
<Live3 name="trace" :step="$clicks" :height="300" alt="A trace of 15 centimetres above a ground plane, and the electric field between them. At 10 kilohertz and at 30 megahertz all arrows grow and shrink together. At 1 gigahertz the field is a travelling wave, with almost one wavelength on the trace, and points up and down at the same time." />
<div text-lg>

The arrows are $\vec{E}$. Their length shows the voltage at each place.

A circuit diagram draws a line with **one voltage**. At which frequencies is that a good model?

<Predict class="mt-3" :mono="false" :options="['10 kHz', '10 kHz, 30 MHz', 'all three']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 3" />

<div v-click="3" class="mt-3">

At $30\ \text{MHz}$ the current in the trace also needs a voltage along it: see the exercise.

</div>
</div>
</div>

<!--
Clock 0:18 to 0:20 (2 min).
The second condition: is the circuit small enough? The figure starts at 10 kHz. Click 1: 30 MHz. Click 2: 1 GHz. You can also turn the frequency with the slider, and ask the class to say stop when the voltage is no longer the same along the trace.
Then poll by show of hands. Click 3 shows the answer. The reason for 30 MHz comes in the next exercise.
Many people choose the first two, because the figure shows almost no change along the trace at 30 MHz.
The wavelengths are to scale. The time is slowed by a different factor at each frequency, so that the field always changes at the same speed on the screen.
At 1 GHz the trace is about 0.9 wavelengths long on the board, so one voltage cannot describe it.
At 30 MHz the voltage is nearly the same along the trace, but the trace has inductance, and that matters.
The wavelengths use an effective permittivity of 3.2 for a trace on FR-4.
-->

---
part: 1
glow: right
clicks: 1
class: task
---

<div class="task-note">In pairs, 2 minutes</div>

# Exercise: impedance of a ground trace

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-5 items-start">
<div class="try" text-lg>

Our $15\ \text{cm}$ trace is the **ground return** of a chip. It has $8\ \text{nH}$ per centimetre and carries $10\ \text{mA}$ at $30\ \text{MHz}$.

**1.** Find its reactance at $10\ \text{kHz}$ and at $30\ \text{MHz}$.

**2.** Find the voltage between its two ends.

**3.** At $1\ \text{GHz}$, $\lambda = 17\ \text{cm}$ on this board. Does an inductor describe the trace?

</div>
<div v-click="1" text-lg>

**1.** $L = 120\ \text{nH}$, so $7.5\ \text{m}\Omega$ at $10\ \text{kHz}$ and $23\ \Omega$ at $30\ \text{MHz}$

**2.** $23\ \Omega \times 10\ \text{mA} =$ $0.23\ \text{V}$. The two ends of this ground are not at the same potential.

**3.** The trace is $0.9\,\lambda$ long, so an inductor does not describe it.

</div>
</div>

<!--
Clock 0:20 to 0:23 (3 min): 2 in pairs, 1 together.
Now go back to the poll. At 10 kHz a line is a good model: the reactance is 7.5 milliohm, and the resistance of the copper (about 70 milliohm for a trace 1 mm wide) is also small. At 30 MHz the trace must be drawn as an inductor. At 1 GHz no single component describes it.
In EMC, "ground" means a low-impedance path for current back to the source.
The inductance per centimetre is a working value for a trace far from its return. With a ground plane close below it is several times smaller; Lecture 7 explains why.
Three common assumptions about ground that do not hold (Ott, section 3.1.7): that the earth has zero impedance, that it is at one voltage, and that a circuit must be connected to it. Aircraft and satellites work without it.
Reading: Ott (2009) section 3.1.7 and sections 5.1 to 5.5; Paul et al. (3rd ed.) Ch. 5, sections 5.3 to 5.6.
-->

---
part: 1
glow: left
class: task
---

<div class="task-note">Design, in pairs, 4 minutes</div>

# Design task: a lower voltage along the ground

<div class="grid grid-cols-[1.12fr_1fr] gap-11 mt-4 items-start">
<div text-lg>

The ground trace of the chip carries $10\ \text{mA}$ at $30\ \text{MHz}$, and $0.23\ \text{V}$ appears along it.

**Change the board** so that this voltage is below $10\ \text{mV}$. This is a factor of $23$.

$$v = 2\pi f\,L'\ell\,I$$

$f = 30\ \text{MHz}$, $L' = 8\ \text{nH/cm}$, $\ell = 15\ \text{cm}$ and $I = 10\ \text{mA}$.

</div>
<div class="try" text-lg>

**Write down**

**1.** a sketch of the connection

**2.** the voltage that you calculate

**3.** one disadvantage

**4.** the assumption that you would test first

<div class="mt-6">

**Ways to begin:** change one quantity in the formula, give the current another path, or choose a receiver for which this voltage does not matter.

</div>
</div>
</div>

<!--
Clock 0:23 to 0:28 (5 min): 1 to explain, 4 in pairs.
There is no single answer. Accept any design that has a calculation or a clear reason.
Walk round and look for designs that differ. Choose three for the board: one with a shorter trace, one that changes the path of the current, and one that accepts the voltage.
If a pair is stuck: does the fast current have to travel the whole 15 cm? Where could the chip get this current from?
For a pair that wants to use a capacitor: a small ceramic part with its connections has about 2 nH.
-->

---
part: 1
glow: right
clicks: 2
---

# Comparison of designs

<div class="rows-ten mt-3">

| | Change | Voltage | Disadvantage |
|---|---|---|---|
| **1** | Trace ten times wider | $140\ \text{mV}$ | Falls slowly with the width |
| **2** | Trace of $3\ \text{cm}$ instead of $15\ \text{cm}$ | $45\ \text{mV}$ | The chip has to move |
| **3** | $100\ \text{nF}$ at the chip, $2\ \text{nH}$ of connection | $3\ \text{mV}$ | One more part |
| **4** | The same, with $10\ \text{nH}$ of connection | $17\ \text{mV}$ | Above $10\ \text{mV}$ |
| **5** | Two signal wires, receiver takes the difference | Not important | A different receiver |

</div>

<div v-click="1" class="mt-3" text-lg>

**From the formula:** the largest change is in $I$. The fast current takes the path with the lower impedance, so the capacitor needs **short connections**.

</div>
<div v-click="2" class="mt-2" text-lg>

**In research:** power converters with gallium nitride place the return on the next layer of the board. The loop then has only about $0.4\ \text{nH}$.

</div>

<div class="footnote mt-2">

D. Reusch and J. Strydom, *IEEE Trans. Power Electron.* 29, 2008 (2014)

</div>

<!--
Clock 0:28 to 0:31 (3 min).
Start with the designs on the board, and use the table to compare them. These are examples, not the answers.
Design 3: at 30 MHz the capacitor with 2 nH has 0.32 ohm, and the trace has 23 ohm. The current divides, and 10 mA through 0.32 ohm gives 3 mV. The slide on the parasitic inductance of a capacitor is after the closing slide.
Design 4: the same capacitor with 10 nH has 1.8 ohm. The inductance decides, not the capacitance.
Design 5 does not remove the voltage. Both wires carry it, and the receiver takes the difference. USB and Ethernet work in this way.
Second click: these transistors switch in about a nanosecond. With 10 A in 1 ns, 1 nH already gives 10 V. Lecture 7 shows why a return on the next layer reduces the inductance.
Ask for one sentence of reflection: which part of your design came from the formula, and which part did not?
-->

---
layout: section
part: 2
colour: green
chrome: false
---

# Divergence and curl

<!--
Section slide, a few seconds. The four laws again, now at one point.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

# Small boxes in an electric field

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-start">
<FieldProbe scene="boxes" :reveal="$clicks >= 1" :names="['1', '2', '3']" :height="368" alt="Arrows and moving dots show an electric field on a flat plate, seen from above at an angle. Three boxes stand in it. Box 1 is where the arrows are long and parallel: as much enters as leaves, and its number is 0. Around box 2 the arrows point outwards on all sides, and its number is plus 1. Around box 3 they point inwards, and its number is minus 1. Boxes 2 and 3 stand on regions with charge." />
<div text-lg>

Read $\vec{D}$ as a **flow of water**. The dots move with it.

**Which boxes contain charge?**

<Predict class="mt-3" :mono="false" :options="['Only 1', '2 and 3', 'All three']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />

<div v-click="1" class="ans mt-4">

Box 1 gains as much as it loses. Box 2 only loses, and box 3 only gains.

</div>
</div>
</div>

<!--
Clock 0:31 to 0:33 (2 min).
This opens the second half. Until now the laws were about whole loops and surfaces of any size. Now we ask what happens at one point.
Say how to read the picture: every arrow is a velocity, and the dots are carried along. This is only a way to see the field. Nothing flows in a static electric field.
Poll by show of hands. The charge is not drawn. Many students choose box 1, because the arrows are longest there.
Click: the number on each box is the outflow minus the inflow, divided by the size of the box. The arrow through each wall shows its part. The coloured regions are the charge: positive in yellow, negative in purple.
Ask where the dots appear and where they disappear: this is the whole idea of divergence.
The picture is a section through two long charged bodies, so nothing passes through the top or the bottom of a box. All arrows and numbers are calculated.
-->

---
part: 2
glow: right
clicks: 1
---

# Divergence

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-start">
<FieldProbe scene="divergence" drag :reveal="$clicks >= 1" :height="368" alt="The same electric field with one box that can be moved. The plate is divided into many small squares, each coloured by the net outflow of a small box at that place. The coloured squares form two discs: yellow where the charge is positive and purple where it is negative. Everywhere else the net outflow is zero." />
<div text-lg>

The number is the **net outflow per unit volume**. At a point, this is the **divergence**.

<div v-click="1">

Many small boxes give a map of the charge:

$$\nabla\cdot\vec{D} = \rho_v$$

For $\vec{B}$ every box gives zero:

$$\nabla\cdot\vec{B} = 0$$

</div>

</div>
</div>

<div class="reading" style="margin-top: -0.2rem">

**The field as a flow:** after [3Blue1Brown, *Divergence and curl*](https://www.3blue1brown.com/lessons/divergence-and-curl), video, 2018

</div>

<!--
Clock 0:33 to 0:34 (1 min).
Move the box with the mouse, or click on the plate. Let students call a place and predict the number first. Good places: half on the edge of the charge, and far away at the side.
Click: small boxes cover the whole plate, and each one is coloured by its own number. The charge appears, although nobody told the figure where it is.
The formula with the limit is on a slide after the lecture and in the handout.
Students can move the box themselves on the course site.
To watch before or after the lecture: 3Blue1Brown, "Divergence and curl". At 4:55 the voice says that clockwise rotation gives a positive curl. The drawing there is right, and the author has corrected it: anticlockwise is positive.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

# Small wheels in a magnetic field

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-start">
<FieldProbe scene="wheels" :reveal="$clicks >= 1" :names="['1', '2', '3']" :height="350" alt="Two plates with arrows and moving dots of a magnetic field. On the left the arrows form circles round a wire. Wheel 1 stands inside the wire and turns. Wheel 2 stands outside the wire and does not turn. On the right the arrows are straight, and they are longer further from the middle of a flat conductor. Wheel 3 stands inside this conductor and turns." />
<div text-lg>

The dots now move with $\vec{H}$. Each wheel is fixed at its centre.

**Which wheels turn?**

<Predict class="mt-3" :mono="false" :options="['1 and 2', '1 and 3', 'All three']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />

<div v-click="1" class="ans mt-4">

A wheel turns only where there is **current**.

</div>
</div>
</div>

<!--
Clock 0:34 to 0:36 (2 min).
Poll by show of hands. The current is not drawn. As a hint: compare the arrows on both sides of each wheel. Most students choose 1 and 2, because the lines are curved there.
Click: the conductors appear, and wheels 1 and 3 turn. The lines may be curved or straight: only the current matters.
Wheel 2: the field on its inner side is stronger, but it acts over a shorter part of the rim. The two effects cancel exactly when the field falls as 1/r.
Wheel 3: all arrows point to the left, but the ones further from the middle are longer, so they push harder.
Wheels 1 and 3 turn at the same speed, because the current density is the same.
The wheel is a picture of the calculation. A real magnetic field does not push a paddle wheel.
Left: a round wire with uniform current density. Right: a wide flat conductor, for example a busbar. The field in its middle is zero.
-->

---
part: 2
glow: right
clicks: 1
---

# Curl

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-start">
<CurlScan :scan="$clicks >= 1" alt="The magnetic field of a wire with current, and a small paddle wheel that crosses the wire from left to right. It turns only while it is inside the wire." />
<div text-lg>

The speed of the wheel shows the **circulation per unit area**. At a point, this is the **curl**.

<div v-click="1">

It is constant in the wire, and zero outside:

$$\nabla\times\vec{H} = \vec{J}$$

</div>

<div class="lab mt-4">

**In practice:** a current clamp measures this circulation.

</div>
</div>
</div>

<!--
Clock 0:36 to 0:38 (2 min).
Before the click, ask for a sketch of the golden curve: where does the wheel turn, and how fast?
Click: the wheel crosses the wire, and the graph below is drawn at the same time. Then move the wheel with the mouse. Outside the wire it never turns, at any place.
Compare the two curves. H is largest at the edge of the wire. The curl is not: it has the same value in the whole wire, and it equals the current density.
The slope at the edge of the wire comes from the size of the wheel. A smaller wheel gives a sharper edge.
The curl is a vector along the axis of the wheel, by the right-hand rule. Anticlockwise, seen from the side of the arrow, is positive.
In general the right side is J plus the rate of change of D, as in the Ampere-Maxwell law of Lecture 2. It returns on the slide with the four laws.
A current clamp measures the circulation of H, so it reads zero if the wire passes outside it. If a clamp meter is available: put it round one wire of a circuit, move it so that the wire is not in its centre, and then take the wire out. The reading stays the same, and then falls to zero.
-->

---
part: 2
glow: left
clicks: 1
---

# Divergence and curl in components

<FieldProbe scene="partials" reveal :height="196" alt="Four small plates with simple fields. First: the arrows to the right grow with x, and flow leaves a box on the left and right. Second: the arrows up grow with y, and flow leaves the box at the front and back. Third: the arrows up grow with x, and a wheel turns anticlockwise. Fourth: the arrows to the right grow with y, and the wheel turns clockwise." />

<div class="four steps mt-1">
<div>

$\partial F_x/\partial x > 0$

One step right: more flow to the right.

**Outflow**

</div>
<div>

$\partial F_y/\partial y > 0$

One step up: more flow up.

**Outflow**

</div>
<div>

$\partial F_y/\partial x > 0$

One step right: more flow up.

**Anticlockwise, +**

</div>
<div>

$\partial F_x/\partial y > 0$

One step up: more flow to the right.

**Clockwise, −**

</div>
</div>

<div v-click="1" class="grid grid-cols-2 gap-6 mt-2">

$$\nabla\cdot\vec{F} = \frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z}$$

$$(\nabla\times\vec{F})_z = \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}$$

</div>

<!--
Clock 0:38 to 0:40 (2 min).
The method is from 3Blue1Brown: take a small step, and look at how the field changes on the way. If the change points along the step, it is outflow. If it is perpendicular to the step, it is rotation.
Cover the text and ask for each plate: what do you see when you take one step to the right, or one step up?
Divergence adds the two changes along the step. Curl takes the two changes across the step. The minus sign is not a rule to learn: the fourth wheel turns the other way.
F is any field. The three components of the curl follow by exchanging x, y and z in a cycle. The step with a small box and a small rectangle is in the handout.
-->

---
part: 2
glow: right
clicks: 4
---

# Faraday's law from a loop to a point

<div class="grid grid-cols-[540px_1fr] gap-8 mt-1 items-start">
<LoopToPoint :step="$clicks" :height="330" alt="A rectangular loop of 4 by 2 centimetres lies 2 centimetres from the motor lead. The current in the lead rises, and the magnetic field through the loop is stronger near the lead. The loop is divided into eight small loops with 32, 23, 18 and 15 millivolts in each row. On shared edges the arrows cancel. One small loop then shrinks to a point." />
<div class="loop-text">

The motor current rises by $20\ \text{A}$ in $0.5\ \mu\text{s}$. A loop of $4 \times 2\ \text{cm}$, $2\ \text{cm}$ from the lead, receives $176\ \text{mV}$.

<div v-click="1">

**Eight small loops:** $2 \times (32 + 23 + 18 + 15)$, again $176\ \text{mV}$.

</div>
<div v-click="2">

**Shared edges** cancel. Only the outer edge remains (**Stokes' theorem**).

</div>
<div v-click="3">

| Side | Voltage | Per area |
|---|---|---|
| $1\ \text{cm}$ | $32\ \text{mV}$ | $32\ \text{mV/cm}^2$ |
| $0.5\ \text{cm}$ | $8.0\ \text{mV}$ | $32\ \text{mV/cm}^2$ |
| $0.2\ \text{cm}$ | $1.3\ \text{mV}$ | $32\ \text{mV/cm}^2$ |

</div>
<div v-click="4">

$$\nabla\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$

</div>
</div>
</div>

<!--
Clock 0:40 to 0:42 (2 min).
The same leads as in Lecture 2. The blue arrows show how fast B changes: more near the lead.
Click 1: divide the loop. Add the numbers with the class. The large loop gives only the total. The small loops show where it comes from.
Click 2: point to one shared edge and ask what the two arrows do there. This is Stokes' theorem: the sum of all small loops is the loop round the edge.
Click 3: one small loop shrinks. Its voltage goes to zero, but the voltage per area does not. It approaches one value that belongs to the point: 32 mV per square centimetre.
Click 4: this value has a name, the curl of E. Faraday's law says that it equals the rate of change of B at this point, here 320 tesla per second. The minus sign is Lenz's law: B increases into the plate, and E circulates anticlockwise.
The same steps with small boxes give the divergence theorem and Gauss's law at a point. The derivation in symbols is after the closing slide and in the handout.
Calculated from B = mu0 I / (2 pi r) for a long straight lead: 80 mV times the length in cm times ln(r2/r1).
-->

---
part: 2
glow: left
clicks: 1
---

# Maxwell's equations in point form

<FieldProbe scene="laws" reveal :height="206" alt="Four small plates. First: the electric field leaves a box round a charge on all sides. Second: the magnetic field passes through a box, and as much leaves as enters. Third: the magnetic field through the plate grows, and the electric field circulates round it and turns a wheel. Fourth: a current passes through the plate, and the magnetic field circulates round it and turns a wheel." />

<div class="four laws mt-2">
<div>

Electric field lines **start and end** on charge.

</div>
<div>

Magnetic field lines **never** start or end.

</div>
<div>

A changing $\vec{B}$ makes $\vec{E}$ **circulate**.

</div>
<div>

A current or a changing $\vec{D}$ makes $\vec{H}$ **circulate**.

</div>
</div>

<div v-click="1" class="four laws eqs mt-3">

$\nabla\cdot\vec{D} = \rho_v$

$\nabla\cdot\vec{B} = 0$

$\nabla\times\vec{E} = -\dfrac{\partial\vec{B}}{\partial t}$

$\nabla\times\vec{H} = \vec{J} + \dfrac{\partial\vec{D}}{\partial t}$

</div>

<div v-click="1" class="dcheck mt-3">

**Integral form** for problems with symmetry. **Point form** for waves and field solvers.

</div>

<!--
Clock 0:42 to 0:43 (1 min).
Before the click, students write one equation for each picture. A box stands for divergence, and a wheel for curl.
These are the same four laws as in Lecture 2, now for a box or a loop that shrinks to a point.
In the third picture the wheel turns clockwise, because B grows towards us: this is the minus sign.
-->

---
layout: section
part: 3
colour: yellow
chrome: false
---

# Phasors and materials

<!--
Section slide, a few seconds. Fields that vary as a sinusoid, and what a material does to them.
-->

---
part: 3
glow: right
clicks: 1
---

# Phasors for time-harmonic fields

<div class="grid grid-cols-[560px_1fr] gap-8 mt-1 items-start">
<Live3 name="helix" :step="$clicks" :height="370" alt="An arrow turns on a circle and draws a helix along the time axis. The projection of the helix on the plate below is a cosine. A second arrow, 90 degrees ahead, is the derivative, and its projection is also a sinusoid." />
<div text-lg>

A clock is a sum of sinusoids, so we solve for **one frequency at a time**.

The **phasor** turns with $\omega$. Its projection on the real axis is the field:

$$F(t) = \operatorname{Re}\!\left\{\tilde{F}\,e^{j\omega t}\right\}$$

<div v-click="1">

The **derivative** is $90^\circ$ ahead, and $\omega$ times as large:

$$\frac{\partial}{\partial t} \;\longrightarrow\; j\omega$$

</div>
</div>
</div>

<!--
Clock 0:43 to 0:44 (1 min).
This should be revision from circuit theory. The new point is that a field phasor also depends on position.
Read the figure: the arrow turns at a constant speed. The helix is the path of its tip in time. The curve on the plate is the projection on the real axis: this is what an instrument measures.
Click: the second arrow is the derivative, 90 degrees ahead. In the figure both have the same length, so the derivative is divided by omega.
The sum of sinusoids is the Fourier series of Lecture 1.
A second derivative in time becomes minus omega squared; Lecture 4 uses this.
-->

---
part: 3
glow: left
clicks: 2
class: task
---

# Conduction and displacement current

<div class="grid grid-cols-[560px_1fr] gap-8 mt-0 items-start">
<SeaDial :step="$clicks" alt="Two plates of seawater in the same alternating electric field. On the left the arrows are the conduction current, in phase with the field. On the right they are the displacement current, 90 degrees ahead. At 20 kilohertz only the conduction current is visible. At 890 megahertz both are equal. At 10 gigahertz the displacement current is 11 times larger." />
<div text-lg>

**Is seawater a conductor** at $20\ \text{kHz}$ and at $10\ \text{GHz}$?

<Predict class="mt-3" :mono="false" :options="['at both', 'at 20 kHz', 'at neither']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />

<div v-click="2" class="mt-3">

$$\nabla\times\tilde{\vec{H}} = (\sigma + j\omega\varepsilon)\,\tilde{\vec{E}}$$

$$\frac{\sigma}{\omega\varepsilon} = \frac{f_x}{f}, \quad f_x = \frac{\sigma}{2\pi\varepsilon}$$

**Conductor** below $f_x$, **dielectric** above it.

</div>
</div>
</div>

<!--
Clock 0:44 to 0:48 (4 min).
Poll by show of hands. Submarines receive at about 20 kHz, and a radar works at 10 GHz.
Click 1: the frequency rises from 20 kHz to 10 GHz. The field E is the same all the time. The conduction current does not change, because sigma is constant. The displacement current grows with the frequency, because it is the rate of change of D. Both arrows are to scale; the larger current always fills the picture. Move the slider back to 890 MHz: there both are equal, and one is largest when the other is zero.
Click 2 shows the equations. On the board (3 min): (1) the curl of H in phasor form, with J = sigma E and the derivative as j omega. (2) Mark the two terms as conduction and displacement. (3) Take the ratio of the magnitudes, sigma/(omega epsilon), and write it as fx/f.
Let students calculate fx for seawater, with sigma = 4 S/m and a relative permittivity of 81: 4 / (2 pi x 81 x 8.854e-12) = 890 MHz.
Lectures 4 and 5 both start from the first equation. Lecture 4 sets sigma to zero, Lecture 5 keeps it.
Shortcut for the exam: sigma/(w eps) equals fx/f, so one calculation of fx is enough for every frequency.
The words "conductor" and "dielectric" depend on the frequency.
At 10 GHz seawater still absorbs strongly, because the polar water molecules cannot follow the field without loss. A model with constant sigma and epsilon leaves this out.
The three lines of the derivation are after the closing slide and in the handout.
-->

---
part: 3
glow: left
---

# Summary

<div class="answer">

**Is a circuit diagram always sufficient?** No. It does not show the magnetic flux through the circuit, or the change of the fields along a trace.

</div>

<div class="recap">

| Part | Main result |
|---|---|
| Limits of circuit theory | A circuit describes a small and slow system if every flux is drawn. A $15\ \text{cm}$ trace has $23\ \Omega$ at $30\ \text{MHz}$. |
| Divergence and curl | $\nabla\cdot\vec{D} = \rho_v$, $\ \nabla\cdot\vec{B} = 0$, <br>$\nabla\times\vec{E} = -\partial\vec{B}/\partial t$, $\ \nabla\times\vec{H} = \vec{J} + \partial\vec{D}/\partial t$ |
| Phasors and materials | $\nabla\times\tilde{\vec{H}} = (\sigma + j\omega\varepsilon)\,\tilde{\vec{E}}$. A material is a conductor if $\sigma \gg \omega\varepsilon$ and a dielectric if $\sigma \ll \omega\varepsilon$. |

</div>

<!--
Clock 0:48 to 0:49 (1 min).
Return to the question in the title of the lecture and ask for the answer. Go through the three rows, then ask which learning outcome needs more practice.
Return to the two voltmeters and to the trace: the diagram did not show the flux, and only at 10 kHz is a plain line a sufficient model for the trace.
Lecture 4 starts from the two curl equations. In them each field produces the other.
-->

---
layout: end
chrome: false
---

<h1 class="cv-title">Next lecture</h1>

<div class="cv-sub">Lecture 4: Is a large power needed to exceed the emissions limit?</div>

<div class="cv-by">Plane waves in lossless media</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
-->

---
glow: left
clicks: 1
---

# Parasitic inductance of a capacitor

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-4 items-center">
<div>
<img :src="'figures/lecture3/capacitor.svg'" class="fig" style="height: 335px" alt="Impedance of a 100 nF capacitor against frequency. An ideal capacitor falls steadily. The real one, with 2 nH of inductance, reaches a minimum at 11 MHz and then rises. At 30 MHz it is 0.32 ohm instead of 0.05 ohm.">
</div>
<div text-lg>

A $100\ \text{nF}$ capacitor supplies a chip with fast current. Its connections add about $2\ \text{nH}$.

$$f_0 = \frac{1}{2\pi\sqrt{LC}} = 11\ \text{MHz}$$

Compare this with a $1\ \mu\text{F}$ capacitor at $30\ \text{MHz}$.

<div v-click="1" class="dcheck mt-3">

Above $f_0$ the impedance depends on $L$ and hardly on $C$. **Shorter connections** reduce it; a larger capacitance does not.

</div>
</div>
</div>

<!--
Not part of the 50 minutes. For students to read. The design task of this lecture uses the result.
Ask for the comparison and give students time before the click.
At 30 MHz the real impedance is 0.32 ohm. The diagram suggests 0.05 ohm, six times less.
2 nH is a good 0402 or 0603 ceramic part with its vias. A leaded capacitor has 8 to 15 nH, so it resonates below 6 MHz.
Resistors and inductors have hidden parts as well; the reading for the previous slide covers them.
At 30 MHz our circuit diagram is valid only if we add the inductances that it leaves out. The rest of the lecture is about higher frequencies, where we need the field equations.
-->

---
glow: left
clicks: 4
---

# Derivation: conduction and displacement current

<div class="start">

**Given:** a material with $\sigma$ and $\varepsilon$, and fields of angular frequency $\omega$. **Find:** the ratio of the two currents.

</div>
<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times\tilde{\vec{E}} = -j\omega\mu\tilde{\vec{H}}, \qquad \nabla\times\tilde{\vec{H}} = \tilde{\vec{J}} + j\omega\varepsilon\tilde{\vec{E}}$$

</div>
<div class="dwhy">

**1. Phasors** in the two curl equations

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\nabla\times\tilde{\vec{H}} = \underbrace{\sigma\tilde{\vec{E}}}_{\text{conduction}} + \underbrace{j\omega\varepsilon\tilde{\vec{E}}}_{\text{displacement}}$$

</div>
<div class="dwhy">

**2. Ohm's law $\tilde{\vec{J}} = \sigma\tilde{\vec{E}}$:** two currents, $90^\circ$ apart in phase

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\frac{|\tilde{\vec{J}}_c|}{|\tilde{\vec{J}}_d|} = \frac{\sigma}{\omega\varepsilon} = \frac{f_x}{f}, \qquad f_x = \frac{\sigma}{2\pi\varepsilon}$$

</div>
<div class="dwhy">

**3. Their ratio:** below $f_x$ the material is a conductor, above it a dielectric

</div>
</div>
</div>

<div v-click="4" class="dcheck mt-3">

**Seawater ($\sigma = 4\ \text{S/m}$, $\varepsilon_r = 81$):** $f_x = 890\ \text{MHz}$. It is a good conductor at $20\ \text{kHz}$. At $10\ \text{GHz}$ the displacement current is $11$ times larger.

</div>

<!--
Not part of the 50 minutes. The three lines that belong on the board, for students to read.
-->

---
glow: left
---

# Definitions of divergence and curl

<div class="mb-1">

The box and the wheel of the lecture measure these two limits.

</div>

<img :src="'figures/lecture3/div-curl.svg'" class="fig" style="height: 172px" alt="Left: field lines leave a charge in all directions and cross a closed box around it, so the divergence is positive. Right: magnetic field arrows circulate inside a conductor and turn a paddle wheel on its axis, so the curl is not zero. It equals the current density.">

<div class="grid grid-cols-2 gap-10 mt-2">
<div>

<div class="label efield">

Divergence $\nabla\cdot\vec{F}$

</div>

Net outward **flux** per unit volume at a point

$$\nabla\cdot\vec{F} = \lim_{\Delta V\to 0}\frac{1}{\Delta V}\oint_S \vec{F}\cdot d\vec{S}$$

</div>
<div>

<div class="label hfield">

Curl $\nabla\times\vec{F}$

</div>

Largest **circulation** per unit area at a point

$$(\nabla\times\vec{F})\cdot\hat{n} = \lim_{\Delta S\to 0}\frac{1}{\Delta S}\oint_C \vec{F}\cdot d\vec{l}$$

</div>
</div>

<!--
Not part of the 50 minutes. The definitions behind the box and the wheel.
The lecture shows these two limits with a box and a wheel.
Give the physical definition before the partial derivatives. Divergence asks whether flux starts or ends at this point. Curl asks whether a tiny paddle wheel placed at this point would turn.
The Cartesian forms with partial derivatives are in the handout and on the formula sheet.
-->

---
glow: right
clicks: 2
---

# Stokes' theorem and the divergence theorem

<div class="grid grid-cols-[1fr_1.1fr] gap-10 mt-3 items-center">
<CellsCancel :clicks="$clicks" />
<div class="math">

<div class="label">Stokes' theorem</div>

$$\oint_C \vec{F}\cdot d\vec{l} = \int_S (\nabla\times\vec{F})\cdot d\vec{S}$$

The circulation round the edge is the sum of all the small loops inside it.

<div v-click="2">

<div class="label" mt-5>Divergence theorem</div>

$$\oint_S \vec{F}\cdot d\vec{S} = \int_V (\nabla\cdot\vec{F})\,dV$$

The same argument with small boxes: flux through **shared walls** cancels.

</div>
</div>
</div>

<!--
Not part of the 50 minutes. The two theorems in symbols.
Click 1: divide the surface into small loops, all with the same direction. Point to one shared edge and ask what happens there. Click 2: the two arrows cancel, and only the outer edge remains.
This is also why the capacitor of Lecture 2 allowed two surfaces with the same edge.
Reading: Paul et al. App. A, pp. 683 to 692.
-->

---
glow: left
clicks: 3
---

# From the integral form to the point form

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\oint_C \vec{E}\cdot d\vec{l} = \int_S (\nabla\times\vec{E})\cdot d\vec{S} = -\int_S \frac{\partial\vec{B}}{\partial t}\cdot d\vec{S}$$

</div>
<div class="dwhy">

**1. Faraday and Stokes:** both sides are integrals over $S$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\nabla\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$

</div>
<div class="dwhy">

**2. Any $S$:** this is true for **every** surface, so the integrands are equal at every point

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\oint_S \vec{D}\cdot d\vec{S} = \int_V \rho_v\,dV \;\;\Longrightarrow\;\; \nabla\cdot\vec{D} = \rho_v$$

</div>
<div class="dwhy">

**3. Gauss** in the same way, with the divergence theorem and any volume $V$

</div>
</div>
</div>

<div v-click="3" class="dcheck mt-3">

**When to use which:** the integral form for problems with symmetry, the point form for waves and field solvers.

</div>

<!--
Not part of the 50 minutes. For students to read. The step with the shrinking loop in the lecture is the picture of line 2.
These are the same four laws, not new ones. The key step is that S and V are arbitrary, so the integrands must be equal at every point.
Ask the class to do the step for Ampère: the curl of H equals J plus the change of D with time.
-->

---
layout: video
video: /videos/part2/P2-15-Curl.mp4
vtitle: Curl as local circulation
---

# Curl of the field of a wire

::right::

<div class="label">In the video</div>

A small paddle wheel moves through the field of a wire. **Outside** the wire it does not rotate: the field on its inner side is stronger, but acts over a shorter path.

<div class="label" mt-4>Result</div>

$\nabla\times\vec{H} = \vec{J}$ holds at **each point**. The curl is not zero only where there is current.

<!--
Not part of the 50 minutes. The same experiment as a short video, for revision.
Play once without talking. Curved field lines do not automatically mean a curl that is not zero.
-->

---
glow: right
clicks: 1
---

# Exercise: Maxwell's equations in point form

<div class="grid grid-cols-[1fr_1.3fr] gap-10 mt-4 items-center">
<div class="try" text-lg>

Match each effect to one law.

**A** &nbsp;The motor current puts $2.2\ \text{V}$ into the sensor lead.

**B** &nbsp;A clock signal passes through the gap of a capacitor.

**C** &nbsp;The field lines of a charged pin end on the enclosure.

**D** &nbsp;Every line of $\vec{B}$ that enters a box leaves it again.

</div>
<div>

| Law | Point form | Effect |
|---|---|---|
| **Gauss (electric)** | $\nabla\cdot\vec{D} = \rho_v$ | <span v-click="1">**C**</span> |
| **Gauss (magnetic)** | $\nabla\cdot\vec{B} = 0$ | <span v-click="1">**D**</span> |
| **Faraday** | $\nabla\times\vec{E} = -\dfrac{\partial\vec{B}}{\partial t}$ | <span v-click="1">**A**</span> |
| **Maxwell–Ampère** | $\nabla\times\vec{H} = \vec{J} + \dfrac{\partial\vec{D}}{\partial t}$ | <span v-click="1">**B**</span> |

</div>
</div>

<!--
Not part of the 50 minutes. For students to do after the lecture.
Read each law in words: D starts and ends on charge. B never starts or ends. A changing B produces a curl of E. Both kinds of current produce a curl of H.
Faraday and Maxwell-Ampère each contain both fields. If nothing changes with time, the link between them disappears and we are back to electrostatics and magnetostatics.
Reading: Paul et al. App. B, sections B.1 to B.4, pp. 694 to 725.
-->

---
glow: right
clicks: 1
---

# Exercise: classification of materials at 30 MHz

<div class="mt-5">

| Material | $\sigma\ (\text{S/m})$ | $\varepsilon_r$ | $\sigma/(\omega\varepsilon)$ | Behaviour |
|---|---|---|---|---|
| **Aluminium** (enclosure) | $3.5\times 10^7$ | $1$ | <span v-click="1">$2\times 10^{10}$</span> | <span v-click="1">Good conductor</span> |
| **Seawater** | $4$ | $81$ | <span v-click="1">$30$</span> | <span v-click="1">Moderate conductor</span> |
| **FR-4** (circuit board) | $1.5\times 10^{-4}$ | $4.4$ | <span v-click="1">$0.02$</span> | <span v-click="1">Dielectric with a small loss</span> |

</div>

<div class="try mt-7" text-lg>

Fill in the last two columns. At $30\ \text{MHz}$, $\omega\varepsilon_0 = 1.67\ \text{mS/m}$.

</div>

<div v-click="1" class="mt-5" text-lg>

Our enclosure is a good conductor at **every** test frequency: $f_x \approx 6\times 10^{17}\ \text{Hz}$

</div>

<!--
Not part of the 50 minutes. For students to do after the lecture. Lecture 5 continues from this table.
The FR-4 conductivity is an effective value at 30 MHz: it represents the loss tangent of 0.02, which comes from the molecules and not from free charge.
The model of a constant sigma does not really hold at 6e17 Hz. The point is only that metals are good conductors through the whole radio range.
-->

---
glow: right
clicks: 1
---

# Experiment: curl of H outside a wire

<div mt-5>

A ring of compasses surrounds a wire that carries a few amperes. The needles form a circle.

</div>

<div class="grid grid-cols-[1fr_1.15fr] gap-12 mt-7 items-start">
<div>
<div class="label">

What is the curl of $\vec{H}$ outside the wire?

</div>
<div class="mt-3">
<Predict :mono="false" :options="['Not zero: the lines are circles', 'Zero', 'It depends on the distance']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Sketch the needles**

with the current flowing up: ______

with the current reversed: ______

</div>
<div v-click="1" class="mt-5">

Curl is **local** rotation. Outside the wire $\vec{J} = 0$, so $\nabla\times\vec{H} = 0$, although the lines are curved.

</div>
</div>
</div>

<!--
Not part of the 50 minutes. For students to answer after the video on the curl, or as a demonstration if there is time.
Poll first (1 min), then run the demo, then repeat the poll if opinions are divided.
Kit: thick vertical wire through a card, current-limited bench supply (pulse it, the wire heats), 6 to 8 small compasses. Fallback: a phone magnetometer app.
The field of the Earth (about 50 microtesla) also acts on the needles. At 2 cm from the wire, 5 A gives the same value and 20 A gives 200 microtesla, so keep the compasses close and use a short pulse of the largest current that your supply allows.
The video on the curl of the field of a wire shows with a test wheel why it is zero.
-->

---
part: 3
glow: right
clicks: 3
class: exam
---

<div class="task-note">Exam practice, Section A, 8 marks</div>

# Review question: loss tangent

<div class="try mt-3" text-base>

Wet ground has conductivity $\sigma = 0.02\ \text{S/m}$ and relative permittivity $\varepsilon_r = 15$. **(a)** Find the crossover frequency $f_x$ where $|\vec{J}_c| = |\vec{J}_d|$. *(3 marks)* **(b)** Classify the medium at $100\ \text{kHz}$ and $2.4\ \text{GHz}$. *(3 marks)* **(&#99;)** A wire in air is $12\ \text{cm}$ long. Can one component of a circuit diagram describe it at $1\ \text{GHz}$? *(2 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$f_x = \frac{\sigma}{2\pi\varepsilon_r\varepsilon_0} = \frac{0.02}{2\pi(15)(8.854\times 10^{-12})} = \mathbf{24.0\ \text{MHz}}$$

</div>
<div class="dwhy">

**(a) Crossover frequency:** $|\sigma\vec{E}| = |\omega\varepsilon\vec{E}|$ *(3 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$100\ \text{kHz}:\ \frac{\sigma}{\omega\varepsilon} = \frac{f_x}{f} = \mathbf{240}; \qquad 2.4\ \text{GHz}:\ \frac{f_x}{f} = \mathbf{0.01}$$

</div>
<div class="dwhy">

**(b)** Conductor, then dielectric. The ratio is $\sigma/(\omega\varepsilon) = f_x/f$ *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;)** At $1\ \text{GHz}$ in air, $\lambda = 30\ \text{cm}$, so $\ell/\lambda = 12/30 = 0.4$ (far above $\lambda/10$). **No:** the phase changes along the wire, so one voltage and one current do not describe it *(2 marks)*.

</div>
</div>

<div class="reading mt-3">

**Before Lecture 4:** this question. **Reading:** Paul et al. (3rd ed.) App. A, pp. 683–692, App. B §B.1–B.4, pp. 694–725, Ch. 5 §5.3–5.6; Ott (2009) §3.1.7, §5.1–5.5; Sevgi (2017) §4.2, §4.5; Romer, *Am. J. Physics* 50 (12), 1089–1093, 1982.

</div>

<!--
Not part of the 50 minutes. For students to do after the lecture.
-->

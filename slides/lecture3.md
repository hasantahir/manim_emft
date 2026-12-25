---
theme: default
title: "ENG3023 Electromagnetic Compatibility, Lecture 3: Maxwell's equations in differential form"
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 3: Maxwell's equations at a point,
  used to find when a circuit diagram stops describing a real circuit board.
  Hasan T Abbas, University of Glasgow.
block: 2
text: large
lectureTag: 'ENG3023 · Lecture 3'
parts: ['Limits of circuit theory', 'Divergence and curl', 'Phasors and materials']
topics:
  - ["Kirchhoff's voltage law from Faraday's law", "impedance of a ground trace", "parasitic inductance of a capacitor"]
  - ["physical meaning of divergence and curl", "Stokes' theorem and the divergence theorem", "Maxwell's equations in point form"]
  - ["phasors for time-harmonic fields", "conduction and displacement current", "classification of materials"]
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

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The lecture starts from the limits of circuit theory and then introduces the point form of the laws.
- 0:00 to 0:05  Learning outcomes, outline and introduction.
- 0:05 to 0:19  Part 1, Limits of circuit theory: Kirchhoff's voltage law from Faraday's law; impedance of a ground trace; parasitic inductance of a capacitor.
- 0:19 to 0:37  Part 2, Divergence and curl: Physical meaning of divergence and curl; Stokes' theorem and the divergence theorem; Maxwell's equations in point form.
- 0:37 to 0:49  Part 3, Phasors and materials: Phasors for time-harmonic fields; conduction and displacement current; classification of materials.
- 0:49 to 0:50  Next lecture, and questions.
On the board: Kirchhoff's voltage law from Faraday's law, and the ratio of conduction to displacement current. The sheet "Board notes" has the lines to write.
Kirchhoff's law needs only the integral form of Lecture 2, so it comes first. Divergence and curl follow when they are needed.
If time runs short, show the two integral theorems without the derivation that follows; the steps are in the handout.
-->

---
glow: left
---

<div class="eyebrow">Introduction</div>

# Learning outcomes

After this lecture you will be able to:

<div class="outcomes">

- State the two conditions under which Kirchhoff's voltage law holds
- Calculate the impedance of a ground trace and of a real capacitor
- Write Maxwell's equations in point form, and explain divergence and curl
- Classify a material as a conductor or a dielectric at a given frequency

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
glow: left
---

<div class="eyebrow">Introduction</div>

# Review: induced voltage in the sensor lead

<div class="grid grid-cols-[1.4fr_1fr] gap-10 mt-5 items-center">
<div>
<img :src="'figures/lecture2/motor-sensor-loop.svg'" class="fig" style="height: 285px" alt="The motor lead, carrying a current that changes by 20 A in 0.5 microseconds, runs parallel to the sensor lead for 1.5 m at a distance of 5 cm. The sensor lead and its return form a loop 1 cm wide. Blue crosses show the magnetic flux passing into the loop.">
</div>
<div>

The motor current of Lecture 2 induces $2.2\ \text{V}$ in the sensor lead.

- **Origin:** a mutual inductance of $55\ \text{nH}$
- **On the circuit diagram:** two separate wires

This lecture shows which effects a circuit diagram leaves out, and at which frequencies they become important.

</div>
</div>

<!--
Clock 0:01 to 0:02 (1 min).
Ask what the circuit diagram shows for the two leads: no connection between them.
Slower clock edges gave 5.5 dB of the 8 dB that we need (Lecture 1). Later lectures return to this.
Then one point that students found unclear last time, if there is one.
-->

---
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Introduction · Poll</div>

# Voltage along a board trace

<div class="grid grid-cols-[1.5fr_1fr] gap-9 mt-4 items-center">
<TraceWave :notes="$nav.isPrintMode || $clicks >= 1" />
<div text-lg>

A circuit diagram shows this trace as a line: one voltage, no impedance.

**At which frequencies is that a good model?**

<div class="mt-4">
<Predict :mono="false" :options="['10 kHz only', '10 kHz and 30 MHz', 'All three']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:02 to 0:05 (3 min).
Poll by show of hands, write the three numbers on the board, and go on without a click. We return to the poll in the exercise on the ground trace.
Many people choose the first two, because the figure shows almost no change along the trace at 30 MHz.
Read the figure: the wavelengths are to scale. The time is slowed by a different factor in each row, so that all three move at the same speed on the screen.
At 1 GHz the trace is about 0.9 wavelengths long on the board, so one voltage cannot describe it.
At 30 MHz the voltage is nearly the same along the trace, but the trace has inductance, and that matters.
The wavelengths use an effective permittivity of 3.2 for a trace on FR-4.
-->

---
layout: section
part: 1
colour: cyan
chrome: false
---

# Limits of circuit theory

<!--
Section slide, a few seconds. When a circuit diagram is sufficient, and what to add when it is not.
-->

---
part: 1
glow: left
clicks: 3
---

<div class="eyebrow">Limits of circuit theory · On the board</div>

# Kirchhoff's voltage law from Faraday's law

<div class="grid grid-cols-[1fr_1.15fr] gap-9 mt-3 items-center">
<HiddenLoop :clicks="$clicks" />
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

**Two conditions to check:** if $L_s\,di/dt$ is not small, add an inductor to the circuit. If $\ell$ is close to $\lambda$, use the field equations.

</div>

<!--
Clock 0:05 to 0:11 (6 min).
On the board (6 min): draw the loop with source, resistor and capacitor, and shade the area inside it. The figure on the screen shows the same loop.
(1) Faraday's law round the loop. (2) Replace each side: minus V, plus V_R, plus V_C on the left, minus Ls di/dt on the right. (3) Ask when the right-hand side can be neglected, and write the two conditions: small and slow.
Circuit theory is the result of Maxwell's equations for a small, slow circuit.
Click 1: walk round the loop with the current. Click 2: the current makes flux through the loop, and the flux changes.
Ls stands for the stray inductance of the loop. It is on no diagram, exactly like the mutual inductance of the two leads.
A common working rule for the length is one tenth of a wavelength.
-->

---
part: 1
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Limits of circuit theory · In pairs, 3 minutes</div>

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
Clock 0:11 to 0:16 (5 min): 3 in pairs, 1 together.
Now go back to the poll. At 10 kHz a line is a good model: the reactance is 7.5 milliohm, and the resistance of the copper (about 70 milliohm for a trace 1 mm wide) is also small. At 30 MHz the trace must be drawn as an inductor. At 1 GHz no single component describes it.
In EMC, "ground" means a low-impedance path for current back to the source.
The inductance per centimetre is a working value for a trace far from its return. With a ground plane close below it is several times smaller; Lecture 7 explains why.
Three common assumptions about ground that do not hold (Ott, section 3.1.7): that the earth has zero impedance, that it is at one voltage, and that a circuit must be connected to it. Aircraft and satellites work without it.
Reading: Ott (2009) section 3.1.7 and sections 5.1 to 5.5; Paul et al. (3rd ed.) Ch. 5, sections 5.3 to 5.6.
-->

---
part: 1
glow: left
clicks: 1
---

<div class="eyebrow">Limits of circuit theory</div>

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
Clock 0:16 to 0:19 (3 min).
Ask for the comparison and give students time before the click.
At 30 MHz the real impedance is 0.32 ohm. The diagram suggests 0.05 ohm, six times less.
2 nH is a good 0402 or 0603 ceramic part with its vias. A leaded capacitor has 8 to 15 nH, so it resonates below 6 MHz.
Resistors and inductors have hidden parts as well; the reading for the previous slide covers them.
At 30 MHz our circuit diagram is valid only if we add the inductances that it leaves out. The rest of the lecture is about higher frequencies, where we need the field equations.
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
---

<div class="eyebrow">Divergence and curl</div>

# Divergence and curl

<div class="mb-1">

At $1\ \text{GHz}$ the fields change from point to point, so we need laws that hold at each point.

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
Clock 0:19 to 0:21 (2 min).
This opens the second half. Until now the laws were about whole loops and surfaces of any size. Now we let them shrink to a point.
Give the physical definition before the partial derivatives. Divergence asks whether flux starts or ends at this point. Curl asks whether a tiny paddle wheel placed at this point would turn.
The Cartesian forms with partial derivatives are in the handout and on the formula sheet.
-->

---
part: 2
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Divergence and curl · Poll</div>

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
Clock 0:21 to 0:26 (5 min).
Poll first (1 min), then run the demo, then repeat the poll if opinions are divided.
Kit: thick vertical wire through a card, current-limited bench supply (pulse it, the wire heats), 6 to 8 small compasses. Fallback: a phone magnetometer app.
The field of the Earth (about 50 microtesla) also acts on the needles. At 2 cm from the wire, 5 A gives the same value and 20 A gives 200 microtesla, so keep the compasses close and use a short pulse of the largest current that your supply allows.
Do not explain in detail why it is zero; the video on the next slide shows it with a test wheel.
-->

---
layout: video
part: 2
video: /videos/part2/P2-15-Curl.mp4
vtitle: Curl as local circulation
---

<div class="eyebrow">Divergence and curl</div>

# Curl of the field of a wire

::right::

<div class="label">In the video</div>

A small paddle wheel moves through the field of a wire. **Outside** the wire it does not rotate: the field on its inner side is stronger, but acts over a shorter path.

<div class="label" mt-4>Result</div>

$\nabla\times\vec{H} = \vec{J}$ holds at **each point**. The curl shows exactly where the current is.

<!--
Clock 0:26 to 0:28 (2 min).
Play once without talking. Curved field lines do not automatically mean a curl that is not zero.
-->

---
part: 2
glow: right
clicks: 2
---

<div class="eyebrow">Divergence and curl</div>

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
Clock 0:28 to 0:31 (3 min).
Click 1: divide the surface into small loops, all with the same direction. Point to one shared edge and ask what happens there. Click 2: the two arrows cancel, and only the outer edge remains.
This is also why the capacitor of Lecture 2 allowed two surfaces with the same edge.
Reading: Paul et al. App. A, pp. 683 to 692.
-->

---
part: 2
glow: left
clicks: 3
---

<div class="eyebrow">Divergence and curl</div>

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
Clock 0:31 to 0:34 (3 min).
These are the same four laws, not new ones. The key step is that S and V are arbitrary, so the integrands must be equal at every point.
Ask the class to do the step for Ampère: the curl of H equals J plus the change of D with time.
-->

---
part: 2
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Divergence and curl · In pairs, 2 minutes</div>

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
Clock 0:34 to 0:37 (3 min): 2 in pairs, 1 together.
Read each law in words: D starts and ends on charge. B never starts or ends. A changing B produces a curl of E. Both kinds of current produce a curl of H.
Faraday and Maxwell-Ampère each contain both fields. If nothing changes with time, the link between them disappears and we are back to electrostatics and magnetostatics.
Reading: Paul et al. App. B, sections B.1 to B.4, pp. 694 to 725.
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
---

<div class="eyebrow">Phasors and materials</div>

# Phasors for time-harmonic fields

<img :src="'figures/lecture3/phasor.svg'" class="fig" style="height: 225px" alt="Left: phasor F-tilde rotating anticlockwise in the complex plane at angular frequency omega with projection on the real axis. Right: corresponding cosine waveform F(t) = F_m cos(omega t + phi).">

<div class="grid grid-cols-2 gap-10 mt-3">
<div>

$$F(\vec{r}, t) = \operatorname{Re}\!\left\{\tilde{F}(\vec{r})\,e^{j\omega t}\right\}$$

</div>
<div>

$$\frac{\partial}{\partial t} \;\longrightarrow\; j\omega$$

</div>
</div>

<div class="mt-3">

A clock is a sum of sinusoids, so we solve for **one frequency at a time**. Here it is $30\ \text{MHz}$.

</div>

<!--
Clock 0:37 to 0:39 (2 min).
This should be revision from circuit theory. The new point is that a field phasor also depends on position.
The sum of sinusoids is the Fourier series of Lecture 1.
A second derivative in time becomes minus omega squared; Lecture 4 uses this.
-->

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">Phasors and materials · On the board</div>

# Conduction and displacement current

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
Clock 0:39 to 0:44 (5 min).
On the board (5 min): (1) the curl of H in phasor form. (2) Replace J by sigma E, and mark the two terms as conduction and displacement. (3) Take the ratio of the magnitudes, sigma/(omega epsilon), and write it as fx/f.
Let students calculate fx for seawater before the last click: 4 / (2 pi x 81 x 8.854e-12) = 890 MHz.
Lectures 4 and 5 both start from line 2. Lecture 4 sets sigma to zero, Lecture 5 keeps it.
Shortcut for the exam: sigma/(w eps) equals fx/f, so one calculation of fx is enough for every frequency.
The words "conductor" and "dielectric" depend on the frequency. Submarines receive at about 20 kHz, where seawater is a good conductor.
At 10 GHz seawater still absorbs strongly, because the polar water molecules cannot follow the field without loss. A model with constant sigma and epsilon leaves this out.
-->

---
part: 3
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Phasors and materials · On your own, 2 minutes</div>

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
Clock 0:44 to 0:47 (3 min): 2 on their own, 1 together.
The FR-4 conductivity is an effective value at 30 MHz: it represents the loss tangent of 0.02, which comes from the molecules and not from free charge.
The model of a constant sigma does not really hold at 6e17 Hz. The point is only that metals are good conductors through the whole radio range.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Lecture 3</div>

# Summary

<div class="answer">

**Is a circuit diagram always sufficient?** No. It does not show the inductance of a trace, or the change of the fields along it.

</div>

<div class="recap">

| Part | Main result |
|---|---|
| Limits of circuit theory | Kirchhoff's voltage law holds for a small and slow circuit. A $15\ \text{cm}$ trace has a reactance of $23\ \Omega$ at $30\ \text{MHz}$. |
| Divergence and curl | $\nabla\cdot\vec{D} = \rho_v$, $\ \nabla\cdot\vec{B} = 0$, <br>$\nabla\times\vec{E} = -\partial\vec{B}/\partial t$, $\ \nabla\times\vec{H} = \vec{J} + \partial\vec{D}/\partial t$ |
| Phasors and materials | $\nabla\times\tilde{\vec{H}} = (\sigma + j\omega\varepsilon)\,\tilde{\vec{E}}$. A material is a conductor if $\sigma \gg \omega\varepsilon$ and a dielectric if $\sigma \ll \omega\varepsilon$. |

</div>

<!--
Clock 0:47 to 0:49 (2 min).
Return to the question in the title of the lecture and ask for the answer. Go through the three rows, then ask which learning outcome needs more practice.
Return to the opening poll: only at 10 kHz is a plain line a sufficient model.
Lecture 4 starts from the two curl equations. In them each field produces the other.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 3</div>

<h1 class="cv-title">Next lecture</h1>

<div class="cv-sub">Lecture 4: Is a large power needed to exceed the emissions limit?</div>

<div class="cv-by">Plane waves in lossless media</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
-->

---
part: 1
glow: right
---

<div class="eyebrow">After the lecture</div>

# Voltage and the integration path

<div class="grid grid-cols-[1.12fr_1fr] gap-9 mt-4 items-center">
<div>
<img :src="'figures/lecture3/two-voltmeters.svg'" class="fig" style="height: 250px" alt="A circuit of a 100 ohm and a 900 ohm resistor surrounds a changing magnetic flux and carries 1 milliampere. Two voltmeters are connected to the same two points A and B. The one on the left reads minus 0.1 volts, the one on the right plus 0.9 volts.">
<div text-base mt-3>

$$V_{AB} = \int_A^B \vec{E}\cdot d\vec{l}, \qquad \oint_C \vec{E}\cdot d\vec{l} = -\frac{d\Phi}{dt}$$

</div>
</div>
<div class="math">

<div class="label">Static fields</div>

Every path from $A$ to $B$ gives the **same** voltage.

<div class="label" mt-4>Changing flux</div>

The flux induces $1\ \text{V}$ in the loop. The two meters differ by exactly this $1\ \text{V}$.

<div class="label" mt-4>At the bench</div>

An oscilloscope also reads the flux through its **probe and ground lead**. Keep this loop small.

</div>
</div>

<!--
Not part of the 50 minutes. For students to read at home, or for a lecture that ends early.
Ask before you explain: which meter shows the correct voltage? Both do.
Work through the numbers: the electromotive force is 1 V, the total resistance is 1000 ohm, so the current is 1 mA. It flows from B to A through the 100 ohm resistor and from A to B through the 900 ohm resistor.
Each meter measures the integral of E along its own leads. The paths on the left and on the right enclose a changing flux between them.
In Lecture 2 the path round a current did not change the result. Here it does.
At the bench: move the ground lead of the probe. If the ringing on the screen changes, part of the reading is magnetic pickup and not the signal.
Reading: R. H. Romer, "What do 'voltmeters' measure?", Am. J. Physics 50 (12), 1089 to 1093, 1982.
-->

---
part: 3
glow: right
clicks: 3
class: exam
---

<div class="eyebrow">After the lecture · Self-check · Exam practice, Section A, 8 marks</div>

# Review question: loss tangent

<div class="try mt-3" text-base>

Wet ground has conductivity $\sigma = 0.02\ \text{S/m}$ and relative permittivity $\varepsilon_r = 15$. **(a)** Find the crossover frequency $f_x$ where $|\vec{J}_c| = |\vec{J}_d|$. *(3 marks)* **(b)** Classify the medium at $100\ \text{kHz}$ and $2.4\ \text{GHz}$. *(3 marks)* **(&#99;)** Can a $12\ \text{cm}$ air-routed harness be treated as a lumped circuit at $1\ \text{GHz}$? *(2 marks)*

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

**(b)** Conductor, then dielectric. $\sigma/(\omega\varepsilon) = f_x/f$ is quick to check in the exam *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Lumped validity:** at $1\ \text{GHz}$ in air, $\lambda = 30\ \text{cm}$, so $\ell/\lambda = 12/30 = 0.4$ (far above $\lambda/10$). **No:** the phase changes along the harness, so one voltage and one current do not describe it *(2 marks)*.

</div>
</div>

<div class="reading mt-3">

**Before Lecture 4:** this question. **Reading:** Paul et al. (3rd ed.) App. A, pp. 683–692, App. B §B.1–B.4, pp. 694–725, Ch. 5 §5.3–5.6; Ott (2009) §3.1.7, §5.1–5.5; Sevgi (2017) §4.2, §4.5; Romer, *Am. J. Physics* 50 (12), 1089–1093, 1982.

</div>

<!--
Not part of the 50 minutes. For students to do after the lecture.
-->

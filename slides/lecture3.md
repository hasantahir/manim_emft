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
parts: ['Limits of circuit theory', 'Fields at a point', 'Phasors and materials']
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

<h1 class="cv-title">Maxwell's equations, <span>Part 2</span></h1>

<div class="cv-sub">Lecture 3: When does a circuit diagram stop being valid?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The whole lecture answers one question: when does a circuit diagram stop being valid?

- 0:00 to 0:02  The case so far: the diagram did not show the 2.2 V.
- 0:02 to 0:05  The question: one trace at three frequencies. Vote.
- 0:05 to 0:19  Kirchhoff's voltage law from Faraday's law; two voltmeters; the trace and the capacitor at 30 MHz. This answers the question for our board.
- 0:19 to 0:38  Where no diagram works we need the fields at each point: divergence, curl, experiment with compasses, the four laws. Students match them to effects in the product.
- 0:38 to 0:47  Phasors; two kinds of current; which materials conduct at 30 MHz.
- 0:47 to 0:50  Summary and the question for Lecture 4.

Kirchhoff's law needs only the integral form of Lecture 2, so it comes first. Divergence and curl follow when they are needed.
If time runs short, show the two integral theorems without the derivation that follows; the steps are in the handout.
-->

---
glow: left
---

<div class="eyebrow">The case so far · Results of lectures 1 and 2</div>

# The circuit diagram did not show this voltage

<div class="grid grid-cols-[1.4fr_1fr] gap-10 mt-5 items-center">
<div>
<img :src="'figures/lecture2/motor-sensor-loop.svg'" class="fig" style="height: 285px" alt="The motor lead, carrying a current that changes by 20 A in 0.5 microseconds, runs parallel to the sensor lead for 1.5 m at a distance of 5 cm. The sensor lead and its return form a loop 1 cm wide. Blue crosses show the magnetic flux passing into the loop.">
</div>
<div>
<div class="big-number" style="font-size: 4.6rem; color: var(--e-field)"><CountUp :value="2.2" :digits="1" /> V</div>
<div text-xl font-bold mt-1>in the sensor lead, from the motor current</div>

<div class="facts mt-6">

- **Cause:** a mutual inductance of $55\ \text{nH}$
- **On the diagram:** two separate wires
- **Still open:** the clock is $8\ \text{dB}$ over the limit at $30\ \text{MHz}$

</div>
</div>
</div>

<!--
Clock 0:00 to 0:02 (2 min).
Ask what the circuit diagram shows for the two leads: nothing between them. The effect was real all the same.
Slower clock edges gave 5.5 dB, which is not enough for the 8 dB of Lecture 1. That problem stays open.
Today's question follows: what else does a diagram leave out, and when does that matter?
Then one point that students found unclear last time, if there is one.
-->

---
glow: right
clicks: 1
class: task
---

<div class="eyebrow">The question · A board trace</div>

# When is a trace just a line?

<div class="grid grid-cols-[1.5fr_1fr] gap-9 mt-4 items-center">
<TraceWave :notes="$nav.isPrintMode || $clicks >= 1" />
<div text-lg>

The circuit diagram shows this trace as a line: one voltage, no impedance.

**At which frequencies is that a good model?**

<div class="mt-4">
<Predict :mono="false" :options="['10 kHz only', '10 kHz and 30 MHz', 'All three']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:02 to 0:05 (3 min).
Vote by hand, write the three numbers on the board, and go on without a click. We return to the vote at minute 15.
Many people choose the first two, because the figure shows almost no change along the trace at 30 MHz.
Read the figure: the wavelengths are to scale. The time is slowed by a different factor in each row, so that all three move at the same speed on the screen.
At 1 GHz the trace is about 0.9 wavelengths long on the board, so one voltage cannot describe it.
At 30 MHz the voltage is nearly the same along the trace, but the trace has inductance, and that matters.
The wavelengths use an effective permittivity of 3.2 for a trace on FR-4.
-->

---
part: 1
glow: left
clicks: 3
---

<div class="eyebrow">Limits of circuit theory · Kirchhoff's voltage law from Faraday's law</div>

# Every real loop has a hidden inductance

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

**Two checks.** If $L_s\,di/dt$ is not small, add an inductor. For $\ell$ near $\lambda$, no diagram works.

</div>

<!--
Clock 0:05 to 0:09 (4 min).
Circuit theory is not wrong. It is what Maxwell's equations give for a small, slow circuit.
Click 1: walk round the loop with the current. Click 2: the current makes flux through the loop, and the flux changes.
Ls stands for the stray inductance of the loop. It is on no diagram, exactly like the mutual inductance of the two leads.
A common working rule for the length is one tenth of a wavelength.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Limits of circuit theory · Voltage and the integration path</div>

# Two correct meters can disagree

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
Clock 0:09 to 0:11 (2 min).
Ask before you explain: which meter is wrong? Neither.
Work through the numbers: the electromotive force is 1 V, the total resistance is 1000 ohm, so the current is 1 mA. It flows from B to A through the 100 ohm resistor and from A to B through the 900 ohm resistor.
Each meter measures the integral of E along its own leads. The paths on the left and on the right enclose a changing flux between them.
In Lecture 2 the path round a current did not change the result. Here it does.
At the bench: move the ground lead of the probe and the ringing on the screen changes. If it does, part of the reading is magnetic pickup and not the signal.
Reading: R. H. Romer, "What do 'voltmeters' measure?", Am. J. Physics 50 (12), 1089 to 1093, 1982.
-->

---
part: 1
glow: right
clicks: 1
class: task
transition: view-transition
---

<div class="eyebrow">Limits of circuit theory · Exercise · In pairs, 3 minutes</div>

# Is this ground really at 0 V?

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-5 items-start">
<div class="try" text-lg>

Our $15\ \text{cm}$ trace is the **ground return** of a chip. It has $8\ \text{nH}$ per centimetre and carries $10\ \text{mA}$ at $30\ \text{MHz}$.

**1.** Find its reactance at $10\ \text{kHz}$ and at $30\ \text{MHz}$.

**2.** Find the voltage between its two ends.

**3.** At $1\ \text{GHz}$, $\lambda = 17\ \text{cm}$ on this board. Does an inductor describe the trace?

</div>
<div v-click="1" class="answers" text-lg>

**1.** $L = 120\ \text{nH}$, so $7.5\ \text{m}\Omega$ at $10\ \text{kHz}$ and $23\ \Omega$ at $30\ \text{MHz}$

**2.** $23\ \Omega \times 10\ \text{mA} =$ <span class="carry font-bold">0.23 V</span>

**3.** No. The trace is $0.9\,\lambda$ long.

</div>
</div>

<!--
Clock 0:11 to 0:15 (4 min): 3 in pairs, 1 together.
Now go back to the vote. At 10 kHz a line is a good model. At 30 MHz the trace must be drawn as an inductor. At 1 GHz no single component describes it. Who changed their mind?
The inductance per centimetre is a working value for a trace far from its return. With a ground plane close below it is several times smaller; Lecture 7 explains why.
Common myths about ground (Ott, section 3.1.7): that the earth has zero impedance, that it is at one voltage, and that a circuit must be connected to it. Aircraft and satellites work without it.
Reading: Ott (2009) section 3.1.7 and sections 5.1 to 5.5; Paul et al. (3rd ed.) Ch. 5, sections 5.3 to 5.6.
-->

---
layout: hero
chrome: false
clicks: 1
---

<h1 class="hero-title"><span class="hero-num carry">0.23<small>V</small></span> between two ends of the same ground</h1>

<div v-click="1" class="hero-sub">Ground is a path for current, not a place at 0 V.</div>

<!--
Clock 0:15 to 0:16 (1 min).
The number from the exercise grows to fill the slide. Wait a few seconds before you speak.
In EMC, "ground" means a low-impedance path back to the source.
Keep the number 0.23 V in mind. A voltage between two ends of a ground returns later in the course. Do not say where.
-->

---
part: 1
glow: left
clicks: 1
---

<div class="eyebrow">Limits of circuit theory · Real components</div>

# Above 11 MHz this capacitor is an inductor

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-4 items-center">
<div>
<img :src="'figures/lecture3/capacitor.svg'" class="fig" style="height: 335px" alt="Impedance of a 100 nF capacitor against frequency. An ideal capacitor falls steadily. The real one, with 2 nH of inductance, reaches a minimum at 11 MHz and then rises. At 30 MHz it is 0.32 ohm instead of 0.05 ohm.">
</div>
<div text-lg>

A $100\ \text{nF}$ capacitor supplies a chip with fast current. Its connections add about $2\ \text{nH}$.

$$f_0 = \frac{1}{2\pi\sqrt{LC}} = 11\ \text{MHz}$$

**Would $1\ \mu\text{F}$ be better at $30\ \text{MHz}$?**

<div v-click="1" class="dcheck mt-3">

**No.** Above $f_0$ only $L$ counts. **Shorter connections** help, a larger capacitor does not.

</div>
</div>
</div>

<!--
Clock 0:16 to 0:19 (3 min).
Ask the question and wait before the click.
At 30 MHz the real impedance is 0.32 ohm. The diagram suggests 0.05 ohm, six times less.
2 nH is a good 0402 or 0603 ceramic part with its vias. A leaded capacitor has 8 to 15 nH, so it resonates below 6 MHz.
Resistors and inductors have hidden parts as well; the reading for the previous slide covers them.
This closes the first half: at 30 MHz our diagram is valid only if we add the inductances that it leaves out. The rest of the lecture is about the case where no diagram works.
-->

---
layout: hero
chrome: false
---

<HeroWave />

<h1 class="hero-title">At 1 GHz, no circuit diagram works</h1>

<div class="hero-sub">Voltage and current change from point to point. We need laws that hold at each point.</div>

<!--
Clock 0:19 to 0:20 (1 min).
This opens the second half. The trace is about 0.9 wavelengths long on the board, as in the opening vote.
Point to two of the dots: which of them is "the voltage of the trace"?
Until now the laws were about whole loops and surfaces of any size. Now we let them shrink to a point.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Fields at a point · Where no circuit diagram works</div>

# Divergence finds sources, curl finds rotation

<img :src="'figures/lecture3/div-curl.svg'" class="fig" style="height: 212px" alt="Left: field lines leave a charge in all directions and cross a closed box around it, so the divergence is positive. Right: magnetic field arrows circulate inside a conductor and turn a paddle wheel on its axis, so the curl is not zero. It equals the current density.">

<div class="grid grid-cols-2 gap-10 mt-2">
<div>

<div class="label efield">

Divergence $\nabla\cdot\vec{F}$

</div>

Net outward **flux** per unit volume, as the closed surface shrinks to a point

$$\nabla\cdot\vec{F} = \lim_{\Delta V\to 0}\frac{1}{\Delta V}\oint_S \vec{F}\cdot d\vec{S}$$

</div>
<div>

<div class="label hfield">

Curl $\nabla\times\vec{F}$

</div>

Largest **circulation** per unit area, as the closed loop shrinks to a point

$$(\nabla\times\vec{F})\cdot\hat{n} = \lim_{\Delta S\to 0}\frac{1}{\Delta S}\oint_C \vec{F}\cdot d\vec{l}$$

</div>
</div>

<!--
Clock 0:20 to 0:22 (2 min).
Give the physical definition before the partial derivatives. Divergence asks whether flux starts or ends at this point. Curl asks whether a tiny paddle wheel placed at this point would turn.
The Cartesian forms with partial derivatives are in the handout and on the formula sheet.
-->

---
part: 2
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Fields at a point · Experiment</div>

# Does H rotate outside a wire?

<div class="say small" mt-5>

A ring of compasses surrounds a wire that carries a few amperes. The needles form a <span class="mark">circle</span>.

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
Clock 0:22 to 0:27 (5 min).
Vote first (1 min), then run the demo, then vote again if opinions are divided.
Kit: thick vertical wire through a card, current-limited bench supply (pulse it, the wire heats), 6 to 8 small compasses. Fallback: a phone magnetometer app.
Do not explain in detail why it is zero; the video on the next slide shows it with a test wheel.
-->

---
layout: video
part: 2
video: /videos/part2/P2-15-Curl.mp4
vtitle: Curl as local circulation
---

<div class="eyebrow">Fields at a point · Curl of the field of a wire</div>

# The wheel turns only where current flows

::right::

<div class="label">What to watch</div>

A small paddle wheel moves through the field of a wire. **Outside** the wire it does not rotate: the field on its inner side is stronger, but acts over a shorter path.

<div class="label" mt-4>Why it matters</div>

$\nabla\times\vec{H} = \vec{J}$ holds at **each point**. The curl shows exactly where the current is.

<!--
Clock 0:27 to 0:29 (2 min).
Play once without talking. Curved field lines do not automatically mean a curl that is not zero.
-->

---
part: 2
glow: right
clicks: 2
---

<div class="eyebrow">Fields at a point · Stokes' theorem and the divergence theorem</div>

# Shared edges cancel, the outer edge remains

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
Clock 0:29 to 0:32 (3 min).
Click 1: divide the surface into small loops, all with the same direction. Point to one shared edge and ask what happens there. Click 2: the two arrows cancel, and only the outer edge remains.
This is also why the capacitor of Lecture 2 allowed two surfaces with the same edge.
Reading: Paul et al. App. A, pp. 683 to 692.
-->

---
part: 2
glow: left
clicks: 3
---

<div class="eyebrow">Fields at a point · From the integral form to the point form</div>

# The four laws also hold at every point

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
Clock 0:32 to 0:35 (3 min).
These are the same four laws, not new ones. The key step is that S and V are arbitrary, so the integrands must be equal at every point.
Ask the class to do the step for Ampère: the curl of H equals J plus the change of D with time.
-->

---
part: 2
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Fields at a point · The four laws · In pairs, 2 minutes</div>

# Which law explains which effect?

<div class="grid grid-cols-[1fr_1.3fr] gap-10 mt-4 items-center">
<div class="try" text-lg>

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
Clock 0:35 to 0:38 (3 min): 2 in pairs, 1 together.
Read each law in words: D starts and ends on charge. B never starts or ends. A changing B produces a curl of E. Both kinds of current produce a curl of H.
Faraday and Maxwell-Ampère each contain both fields. If nothing changes with time, the link between them disappears and we are back to electrostatics and magnetostatics.
Reading: Paul et al. App. B, sections B.1 to B.4, pp. 694 to 725.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Phasors and materials · Time-harmonic fields</div>

# Phasors turn d/dt into a multiplication

<img :src="'figures/lecture3/phasor.svg'" class="fig" style="height: 240px" alt="Left: phasor F-tilde rotating anticlockwise in the complex plane at angular frequency omega with projection on the real axis. Right: corresponding cosine waveform F(t) = F_m cos(omega t + phi).">

<div class="grid grid-cols-2 gap-10 mt-3">
<div>

$$F(\vec{r}, t) = \operatorname{Re}\!\left\{\tilde{F}(\vec{r})\,e^{j\omega t}\right\}$$

</div>
<div>

$$\frac{\partial}{\partial t} \;\longrightarrow\; j\omega$$

</div>
</div>

<div class="text-center" mt-3>

A clock is a sum of sinusoids, so we solve for **one frequency at a time**. Ours is $30\ \text{MHz}$.

</div>

<!--
Clock 0:38 to 0:40 (2 min).
This should be revision from circuit theory. The new point is that a field phasor also depends on position.
The sum of sinusoids is the Fourier series of Lecture 1.
A second derivative in time becomes minus omega squared; Lecture 4 uses this.
-->

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">Phasors and materials · Conduction and displacement current</div>

# Every material carries two kinds of current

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

**Seawater ($\sigma = 4\ \text{S/m}$, $\varepsilon_r = 81$):** $f_x = 890\ \text{MHz}$. It is a good conductor at $20\ \text{kHz}$, but mostly a dielectric at $10\ \text{GHz}$.

</div>

<!--
Clock 0:40 to 0:44 (4 min).
Lectures 4 and 5 both start from line 2. Lecture 4 sets sigma to zero, Lecture 5 keeps it.
Shortcut for the exam: sigma/(w eps) equals fx/f, so one calculation of fx is enough for every frequency.
The words "conductor" and "dielectric" depend on the frequency. Submarines receive at about 20 kHz, where seawater is a good conductor.
-->

---
part: 3
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Phasors and materials · Exercise · On your own, 2 minutes</div>

# Is it a conductor at 30 MHz?

<div class="mt-5">

| Material | $\sigma\ (\text{S/m})$ | $\varepsilon_r$ | $\sigma/(\omega\varepsilon)$ | Behaviour |
|---|---|---|---|---|
| **Aluminium** (enclosure) | $3.5\times 10^7$ | $1$ | <span v-click="1">$2\times 10^{10}$</span> | <span v-click="1">Good conductor</span> |
| **Seawater** | $4$ | $81$ | <span v-click="1">$30$</span> | <span v-click="1">Conductor, not a very good one</span> |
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

<div class="eyebrow">Summary · Validity of the circuit model</div>

# At 30 MHz, draw the trace as an inductor

<div class="bento">
<div class="tile">
<svg class="pic" viewBox="0 0 92 46" aria-hidden="true"><path d="M4 23H88" stroke="currentColor" stroke-width="4" stroke-linecap="round" /></svg>
<div class="k">10 kHz</div><div class="n">7.5<small>mΩ</small></div><div class="d">Draw a line</div>
</div>
<div class="tile night">
<svg class="pic" viewBox="0 0 92 46" aria-hidden="true"><path d="M2 30H14c0-20 16-20 16 0c0-20 16-20 16 0c0-20 16-20 16 0c0-20 16-20 16 0H90" fill="none" stroke="var(--current)" stroke-width="4" stroke-linecap="round" /></svg>
<div class="k">30 MHz</div><div class="n">23<small>Ω</small></div><div class="d">Draw an inductor</div>
</div>
<div class="tile">
<svg class="pic" viewBox="0 0 92 46" aria-hidden="true"><path d="M4 23C12 0 18 0 26 23S40 46 48 23S62 0 70 23S82 44 88 26" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" /></svg>
<div class="k">1 GHz</div><div class="n">0.9<small>λ</small></div><div class="d">Solve the field equations</div>
</div>
<div class="tile full text-center">

$$\nabla\times\tilde{\vec{E}} = -j\omega\mu\tilde{\vec{H}}, \qquad \nabla\times\tilde{\vec{H}} = (\sigma + j\omega\varepsilon)\,\tilde{\vec{E}}$$

<div class="d mt-2">Each field produces the other. What happens in empty space?</div>
</div>
</div>

<div class="mt-4 text-center" text-lg>

**You can now** decide when a circuit diagram is enough, and what to add when it is not.

</div>

<!--
Clock 0:47 to 0:49 (2 min).
Point back to the opening vote: only at 10 kHz is a plain line good enough.
Ask for the answer to the question in one word. Someone will say "a wave". Do not confirm it; Lecture 4 combines the two equations and finds it.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 3 · The next question</div>

<h1 class="cv-title">How strong is the field at the <span>emissions limit</span>?</h1>

<div class="cv-sub">Lecture 4: plane waves in lossless media</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
A hint if they want one: the limit is 40 decibel microvolts per metre at 3 m. Ask them to guess the power that a product may radiate.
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

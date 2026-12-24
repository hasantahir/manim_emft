---
theme: default
title: "ENG3023 Electromagnetic Compatibility, Lecture 3: Maxwell's equations in differential form"
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 3: Maxwell's equations at a point,
  used to find when a circuit diagram stops describing a real circuit board.
  Hasan T Abbas, University of Glasgow.
block: 2
lectureTag: 'ENG3023 · Lecture 3'
parts: ['Fields at a point', 'Limits of circuit theory', 'Phasors and materials']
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
OUTLINE (50 minutes). The whole lecture answers one question: is the circuit diagram of our controller still valid at 30 MHz?

- 0:00 to 0:04  The problem: one trace at three frequencies.
- 0:04 to 0:21  Divergence and curl; experiment with compasses; from integral form to point form.
- 0:21 to 0:35  Kirchhoff's voltage law from Faraday's law; voltage and integration path; the trace and the capacitor at 30 MHz.
- 0:35 to 0:47  Phasors; conduction and displacement current; which materials conduct at 30 MHz.
- 0:47 to 0:50  Summary and link to Lecture 4.

If time runs short, show the two integral theorems without the derivation that follows; the steps are in the handout.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue ">Vote by hand</span></div>

<div class="eyebrow">Problem · A board trace</div>

# Electrical length of a trace

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-4 items-center">
<div>
<img :src="'figures/lecture3/trace-phase.svg'" class="fig" style="height: 330px" alt="Voltage along a 15 cm board trace at one instant. At 10 kHz it is the same everywhere. At 30 MHz it is almost the same. At 1 GHz it goes through most of a wavelength and changes sign twice.">
</div>
<div text-lg>

A trace on our board is $15\ \text{cm}$ long. The circuit diagram shows it as a line: one voltage, no impedance.

**At which frequencies is that a good model?**

<div class="mt-4">
<Predict :mono="false" :options="['10 kHz only', '10 kHz and 30 MHz', 'All three']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:00 to 0:04 (4 min).
Vote by hand and keep the answer for later. Many people choose the first two, because the picture shows almost no change at 30 MHz.
At 1 GHz the trace is about 0.9 wavelengths long on the board, so one voltage cannot describe it.
At 30 MHz the voltage is nearly the same along the trace, but the trace has inductance, and that matters. We calculate it in the second part of the lecture.
The wavelengths use an effective permittivity of 3.2 for a trace on FR-4.
-->

---
part: 1
glow: left
---

<div class="eyebrow">Fields at a point · Definitions</div>

# Divergence and curl

<img :src="'figures/lecture3/div-curl.svg'" class="fig mt-2" style="height: 250px" alt="Left: field lines leave a charge in all directions and cross a closed box around it, so the divergence is positive. Right: magnetic field arrows circulate inside a conductor and turn a paddle wheel on its axis, so the curl is not zero. It equals the current density.">

<div class="grid grid-cols-2 gap-10 mt-3" text-base>
<div>

<div class="label efield">

Divergence · $\nabla\cdot\vec{F}$ (scalar)

</div>

Net outward flux per unit volume as the closed surface shrinks to a point: $\nabla\cdot\vec{F} = \lim_{\Delta V\to 0}\dfrac{1}{\Delta V}\oint_S \vec{F}\cdot d\vec{S}$.

</div>
<div>

<div class="label hfield">

Curl · $\nabla\times\vec{F}$ (vector)

</div>

Maximum circulation per unit area as the closed loop shrinks to a point: $(\nabla\times\vec{F})\cdot\hat{n} = \lim_{\Delta S\to 0}\dfrac{1}{\Delta S}\oint_C \vec{F}\cdot d\vec{l}$.

</div>
</div>

<!--
Clock 0:04 to 0:07 (3 min).
Give the physical definition before the partial derivatives. Divergence asks whether flux starts or ends at this point. Curl asks whether a tiny paddle wheel placed at this point would turn.
Lecture 2 used surfaces and loops of any size. Today we let them shrink to a point.
-->

---
part: 1
glow: right
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · Vote</span></div>

<div class="eyebrow">Fields at a point · Experiment</div>

# Curl of the field of a wire

<div class="say small" mt-5>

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

Curl is **local** rotation. Outside the wire $\vec{J} = 0$, so $\nabla\times\vec{H} = 0$. The field is weaker further out, and this exactly balances the longer path.

</div>
</div>
</div>

<!--
Clock 0:07 to 0:12 (5 min).
Vote first (1 min), then run the demo, then vote again if opinions are divided.
Kit: thick vertical wire through a card, current-limited bench supply (pulse it, the wire heats), 6 to 8 small compasses. Fallback: a phone magnetometer app.
Do not explain the balance in detail; the video on the next slide shows it with a test wheel.
-->

---
layout: video
part: 1
video: /videos/part2/P2-15-Curl.mp4
vtitle: Curl as local circulation
---

<div class="eyebrow">Fields at a point · Curl</div>

# Curl as local circulation

::right::

<div class="label">What to watch</div>

A small paddle wheel moves through the field of a wire. **Outside** the wire it does not rotate. The field on its inner side is stronger, but acts over a shorter path.

<div class="label" mt-4>Why it matters</div>

$\nabla\times\vec{H} = \vec{J}$ is not zero **only where current flows**. That is what it means to write a law at a point.

<!--
Clock 0:12 to 0:14 (2 min).
Play once without talking. Curved field lines do not automatically mean a curl that is not zero.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Fields at a point · Divergence and Stokes</div>

# The divergence theorem and Stokes' theorem

<div class="mt-2 text-center">
<img :src="'figures/lecture3/theorem-cells.svg'" class="fig" style="height: 205px" alt="Left: a volume divided into small cells. Grey arrows show the outward flux of each cell. On every shared wall two arrows are opposite and cancel, and only the outward arrows on the outer surface remain. Right: a surface divided into small loops. Grey arrows show the circulation of each loop. On every shared edge two arrows are opposite and cancel, and only the circulation along the outer edge remains.">
</div>

<div class="math grid grid-cols-2 gap-10 mt-3" text-base>
<div>

$$\oint_S \vec{F}\cdot d\vec{S} = \int_V (\nabla\cdot\vec{F})\,dV$$

**Divergence theorem.** What flows out of one cell flows into the next, so the flux through shared walls cancels. Only the flux through the **outer surface** remains.

</div>
<div>

$$\oint_C \vec{F}\cdot d\vec{l} = \int_S (\nabla\times\vec{F})\cdot d\vec{S}$$

**Stokes' theorem.** The circulations on shared edges cancel. Only the **outer edge** remains, so every surface with the same edge gives the same result.

</div>
</div>

<!--
Clock 0:14 to 0:16 (2 min).
Point to one shared wall and one shared edge. Everything there is counted once in each direction and cancels, so only the outer boundary remains.
This is also why the capacitor of Lecture 2 allowed two surfaces with the same edge.
Reading: Paul et al. App. A, pp. 683 to 692.
-->

---
part: 1
glow: left
clicks: 4
---

<div class="eyebrow">Fields at a point · Derivation</div>

# Point form of Maxwell's equations: derivation

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\oint_S \vec{D}\cdot d\vec{S} = \int_V (\nabla\cdot\vec{D})\,dV = \int_V \rho_v\,dV$$

</div>
<div class="dwhy">

**1. Gauss + Divergence theorem:** rewrite surface flux as a volume integral over the same arbitrary volume $V$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\int_V \left(\nabla\cdot\vec{D} - \rho_v\right) dV = 0 \;\;\Longrightarrow\;\; \nabla\cdot\vec{D} = \rho_v$$

</div>
<div class="dwhy">

**2. Arbitrary $V$:** an integral that vanishes for *every* volume must have a zero integrand at every point

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\oint_C \vec{E}\cdot d\vec{l} = \int_S (\nabla\times\vec{E})\cdot d\vec{S} = -\int_S \frac{\partial\vec{B}}{\partial t}\cdot d\vec{S}$$

</div>
<div class="dwhy">

**3. Faraday + Stokes's theorem:** both sides are now integrals over the same arbitrary open surface $S$

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\nabla\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$

</div>
<div class="dwhy">

**4. Arbitrary $S$:** the integrands are equal at every point. The same step turns Ampère into $\nabla\times\vec{H} = \vec{J} + \partial\vec{D}/\partial t$

</div>
</div>
</div>

<div class="dcheck mt-2">

**When to use which:** the integral form for problems with symmetry, the point form for waves and field solvers.

</div>

<!--
Clock 0:16 to 0:19 (3 min).
These are the same four laws, not new ones. The key step is that V and S are arbitrary, so the integrands must be equal at every point.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Fields at a point · The four laws</div>

# Maxwell's equations in point form

<div class="mt-4">

| Law | Point form | Meaning |
|---|---|---|
| **Gauss (electric)** | $\nabla\cdot\vec{D} = \rho_v$ | <span class="efield">$\vec{D}$</span> starts and ends on charge |
| **Gauss (magnetic)** | $\nabla\cdot\vec{B} = 0$ | <span class="hfield">$\vec{B}$</span> never starts or ends |
| **Faraday** | $\nabla\times\vec{E} = -\dfrac{\partial\vec{B}}{\partial t}$ | A changing <span class="hfield">$\vec{B}$</span> produces a curl of <span class="efield">$\vec{E}$</span> |
| **Maxwell–Ampère** | $\nabla\times\vec{H} = \vec{J} + \dfrac{\partial\vec{D}}{\partial t}$ | Both kinds of current produce a curl of <span class="hfield">$\vec{H}$</span> |

</div>

<div class="say small" mt-6>

In Cartesian coordinates: $\nabla\cdot\vec{F} = \dfrac{\partial F_x}{\partial x} + \dfrac{\partial F_y}{\partial y} + \dfrac{\partial F_z}{\partial z}$, and $\nabla\times\vec{F} = \begin{vmatrix}\hat{x} & \hat{y} & \hat{z} \\ \partial_x & \partial_y & \partial_z \\ F_x & F_y & F_z\end{vmatrix}$.

</div>

<!--
Clock 0:19 to 0:21 (2 min).
Faraday and Maxwell-Ampère each contain both fields. If nothing changes with time, the link between them disappears and we are back to electrostatics and magnetostatics.
Reading: Paul et al. App. B, sections B.1 to B.4, pp. 694 to 725.
-->

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Limits of circuit theory · Derivation</div>

# Kirchhoff's voltage law from Faraday's law

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\oint_C \vec{E}\cdot d\vec{l} = -\frac{d}{dt}\int_S \vec{B}\cdot d\vec{S} = -\frac{d\Phi_m}{dt}$$

</div>
<div class="dwhy">

**1. Start from Faraday:** integrate $\vec{E}$ around a closed PCB loop containing a source $V$, resistor $R$, inductor $L$, and capacitor $C$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$-V + V_R + V_L + V_C = -L_s\,\frac{di}{dt}$$

</div>
<div class="dwhy">

**2. Stray loop flux $\Phi_m = L_s i$:** every real loop encloses some flux, so it has an inductance $L_s$ that the diagram does not show

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\ell \ll \lambda \ \text{ and }\ L_s\frac{di}{dt} \approx 0 \;\implies\; \sum v = 0$$

</div>
<div class="dwhy">

**3. When KVL holds:** the loop must be much smaller than a wavelength, *and* $L_s\,di/dt$ must be small

</div>
</div>
<div v-click="4" class="dcheck">

**Two separate checks.** If $L_s\,di/dt$ is not small, add an inductor to the diagram. If $\ell$ is not much smaller than $\lambda$, no circuit diagram works and we need the field equations.

</div>
</div>

<!--
Clock 0:21 to 0:25 (4 min).
Circuit theory is not wrong. It is what Maxwell's equations give for a small, slow circuit.
A common working rule for the first check is a length below one tenth of a wavelength.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Limits of circuit theory · Mathematics</div>

# Voltage and the integration path

<div class="grid grid-cols-[1.12fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture3/two-voltmeters.svg'" class="fig" style="height: 232px" alt="A circuit of a 100 ohm and a 900 ohm resistor surrounds a changing magnetic flux and carries 1 milliampere. Two voltmeters are connected to the same two points A and B. The one on the left reads minus 0.1 volts, the one on the right plus 0.9 volts.">
<div text-base mt-3>

$$V_{AB} = \int_A^B \vec{E}\cdot d\vec{l}, \qquad \oint_C \vec{E}\cdot d\vec{l} = -\frac{d\Phi}{dt}$$

</div>
<div class="reading mt-3">

**Reading:** R. H. Romer, "What do 'voltmeters' measure?", *Am. J. Physics* 50 (12), 1089–1093, 1982.

</div>
</div>
<div class="math" text-base>

<div class="label">Static fields: the path does not matter</div>

$\oint\vec{E}\cdot d\vec{l} = 0$, so every path from $A$ to $B$ gives the same integral. The field is **conservative**, and "the voltage between two points" has one value.

<div class="label" mt-3>Changing flux: the path matters</div>

The flux induces $1\ \text{V}$ in the loop, so $1\ \text{mA}$ flows through $1\ \text{k}\Omega$. Two meters on the **same two points** read $-0.1\ \text{V}$ and $+0.9\ \text{V}$. The difference is the $1\ \text{V}$ induced by the flux between their leads.

<div class="label" mt-3>In EMC measurements</div>

An oscilloscope reading includes the flux through the loop of the **probe and its ground lead**. Keep this loop small.

</div>
</div>

<!--
Clock 0:25 to 0:28 (3 min).
In Lecture 2 the path round a current did not change the result. Here it does, because the paths on the left and on the right enclose a changing flux between them.
Work through the numbers: the electromotive force is 1 V, the total resistance is 1000 ohm, so the current is 1 mA. It flows from B to A through the 100 ohm resistor and from A to B through the 900 ohm resistor.
Both meters are correct. Each one measures the integral of E along its own leads.
At the bench: move the ground lead of the probe and the ringing on the screen changes. If it does, part of the reading is magnetic pickup and not the signal.
-->

---
part: 2
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Work in pairs · 3 min</span></div>

<div class="eyebrow">Limits of circuit theory · Exercise</div>

# Impedance of a 15 cm trace

<div class="grid grid-cols-[1fr_1.25fr] gap-10 mt-5 items-start">
<div class="try" text-lg>

A trace has about $8\ \text{nH}$ of inductance per centimetre. Ours is $15\ \text{cm}$ long.

**1.** Find its reactance at $10\ \text{kHz}$ and at $30\ \text{MHz}$.

**2.** The trace is the **ground return** of a chip. It carries $10\ \text{mA}$ at $30\ \text{MHz}$. What is the voltage between its two ends?

**3.** At $1\ \text{GHz}$, $\lambda = 17\ \text{cm}$ on this board. Does an inductor describe the trace?

</div>
<div v-click="1" text-lg>

**1.** $L = 120\ \text{nH}$

$$\omega L = 7.5\ \text{m}\Omega\ \text{ at }10\ \text{kHz},\qquad 23\ \Omega\ \text{ at }30\ \text{MHz}$$

**2.** $V = 23 \times 0.010 = 0.23\ \text{V}$. Ground is **not** the same voltage everywhere.

**3.** No. The trace is $0.9\,\lambda$ long, so voltage and current change along it.

<div class="muted mt-4" text-base>

In EMC, "ground" means a **low-impedance path** back to the source.

</div>
</div>
</div>

<div class="reading mt-4">

**Reading:** Ott (2009) §3.1.7 (ground) and §5.1–5.5 (real components); Paul et al. (3rd ed.) Ch. 5 §5.3–5.6.

</div>

<!--
Clock 0:28 to 0:32 (4 min): 3 in pairs, 1 together.
Go back to the vote. At 10 kHz a line is a good model. At 30 MHz the trace must be drawn as an inductor. At 1 GHz no single component describes it.
The inductance per centimetre is a working value for a trace far from its return. With a ground plane close below it is several times smaller; Lecture 7 explains why.
Common myths about ground (Ott, section 3.1.7): that the earth has zero impedance, that it is at one voltage, and that a circuit must be connected to it. Aircraft and satellites work without it.
A voltage of 0.23 V between two ends of a ground is also what drives current onto cables. Lecture 10 uses this idea.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Limits of circuit theory · Real components</div>

# Self-resonance of a 100 nF capacitor

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-4 items-center">
<div>
<img :src="'figures/lecture3/capacitor.svg'" class="fig" style="height: 330px" alt="Impedance of a 100 nF capacitor against frequency. An ideal capacitor falls steadily. The real one, with 2 nH of inductance, reaches a minimum at 11 MHz and then rises. At 30 MHz it is 0.32 ohm instead of 0.05 ohm.">
</div>
<div text-lg>

A $100\ \text{nF}$ capacitor sits next to a chip to supply its fast current. With its connections it has about $2\ \text{nH}$ of inductance.

$$f_0 = \frac{1}{2\pi\sqrt{LC}} = 11\ \text{MHz}$$

Above $f_0$ it behaves as an **inductor**. At $30\ \text{MHz}$ its impedance is six times larger than the diagram suggests.

A larger capacitor does not help here. **Shorter connections** do.

</div>
</div>

<!--
Clock 0:32 to 0:35 (3 min).
Ask before showing the last line: would 1 microfarad be better at 30 MHz? No: above resonance the curve depends only on L.
2 nH is a good 0402 or 0603 ceramic part with its vias. A leaded capacitor has 8 to 15 nH, so it resonates below 6 MHz.
Resistors and inductors have hidden parts as well; the reading on the previous slide covers them.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Phasors and materials · Time-harmonic fields</div>

# Phasor representation

<img :src="'figures/lecture3/phasor.svg'" class="fig mt-2" style="height: 225px" alt="Left: phasor F-tilde rotating anticlockwise in the complex plane at angular frequency omega with projection on the real axis. Right: corresponding cosine waveform F(t) = F_m cos(omega t + phi).">

<div class="grid grid-cols-2 gap-10 mt-3" text-base>
<div>

$$F(\vec{r}, t) = \operatorname{Re}\!\left\{\tilde{F}(\vec{r})\,e^{j\omega t}\right\}, \qquad \tilde{F} = F_m e^{j\phi}$$

</div>
<div>

$$\frac{\partial}{\partial t} \;\longrightarrow\; j\omega, \qquad \frac{\partial^2}{\partial t^2} \;\longrightarrow\; -\omega^2$$

</div>
</div>

<div class="muted text-center" text-base mt-3>

A clock is a sum of sinusoids (Lecture 1), so we can solve for one frequency at a time. For our product that frequency is $30\ \text{MHz}$.

</div>

<!--
Clock 0:35 to 0:38 (3 min).
This should be revision from circuit theory. The new point is that a field phasor also depends on position.
-->

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">Phasors and materials · Derivation</div>

# Conduction and displacement current

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times\tilde{\vec{E}} = -j\omega\mu\tilde{\vec{H}}, \qquad \nabla\times\tilde{\vec{H}} = \tilde{\vec{J}} + j\omega\varepsilon\tilde{\vec{E}}$$

</div>
<div class="dwhy">

**1. Replace $\partial/\partial t \to j\omega$:** time-harmonic curl equations (with $\nabla\cdot\tilde{\vec{D}} = \tilde{\rho}_v$, $\nabla\cdot\tilde{\vec{B}} = 0$)

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\nabla\times\tilde{\vec{H}} = \left(\sigma + j\omega\varepsilon\right)\tilde{\vec{E}} = j\omega\varepsilon\!\left(1 - j\frac{\sigma}{\omega\varepsilon}\right)\tilde{\vec{E}}$$

</div>
<div class="dwhy">

**2. Substitute Ohm's law $\tilde{\vec{J}} = \sigma\tilde{\vec{E}}$:** two currents sit $90^\circ$ apart in phase

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\frac{|\tilde{\vec{J}}_c|}{|\tilde{\vec{J}}_d|} = \frac{\sigma}{\omega\varepsilon}, \qquad f_x = \frac{\sigma}{2\pi\varepsilon}$$

</div>
<div class="dwhy">

**3. Dimensionless ratio and crossover frequency $f_x$:** below $f_x$ a material acts as a conductor, above it as a dielectric

</div>
</div>
<div v-click="4" class="dcheck">

**Example, seawater ($\sigma = 4\ \text{S/m}$, $\varepsilon_r = 81$):** $f_x = 890\ \text{MHz}$. It is a good conductor at $20\ \text{kHz}$ and closer to a dielectric at $10\ \text{GHz}$. The words "conductor" and "dielectric" depend on the frequency.

</div>
</div>

<!--
Clock 0:38 to 0:43 (5 min).
Lectures 4 and 5 both start from line 2. Lecture 4 sets sigma to zero, Lecture 5 keeps it.
Shortcut for the exam: sigma/(w eps) equals fx/f, so one calculation of fx is enough for every frequency.
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">On your own · 3 min</span></div>

<div class="eyebrow">Phasors and materials · Exercise</div>

# Material classes at 30 MHz

<div class="mt-5">

| Material | $\sigma\ (\text{S/m})$ | $\varepsilon_r$ | $\sigma/(\omega\varepsilon)$ at $30\ \text{MHz}$ | Behaviour |
|---|---|---|---|---|
| **Aluminium** (enclosure) | $3.5\times 10^7$ | $1$ | <span v-click="1">$2\times 10^{10}$</span> | <span v-click="1">Good conductor</span> |
| **Seawater** | $4$ | $81$ | <span v-click="1">$30$</span> | <span v-click="1">Conductor, not a very good one</span> |
| **FR-4** (circuit board) | $1.5\times 10^{-4}$ | $4.4$ | <span v-click="1">$0.02$</span> | <span v-click="1">Dielectric with a small loss</span> |

</div>

<div class="try mt-7" text-lg>

Fill in the last two columns. Then find the frequency at which **aluminium** would stop being a good conductor.

</div>

<div v-click="1" class="mt-5" text-lg>

$f_x = \sigma/(2\pi\varepsilon_0) \approx 6\times 10^{17}\ \text{Hz}$, far above the radio spectrum. Our enclosure is a **good conductor** at every frequency in the test.

</div>

<!--
Clock 0:43 to 0:47 (4 min): 3 on their own, 1 together.
w eps0 at 30 MHz is 1.67 mS/m. Give this number if the class is slow.
The FR-4 conductivity is an effective value at 30 MHz: it represents the loss tangent of 0.02, which comes from the molecules and not from free charge.
The model of a constant sigma does not really hold at 6e17 Hz. The point is only that metals are good conductors through the whole radio range.
-->

---
class: tone-panel
part: 3
glow: left
---

<div class="eyebrow">Summary</div>

# Summary: validity of the circuit model

<div class="compact mt-4">

| Our $15\ \text{cm}$ trace | $10\ \text{kHz}$ | $30\ \text{MHz}$ | $1\ \text{GHz}$ |
|---|---|---|---|
| **Length on the board** | $10^{-5}\,\lambda$ | $0.03\,\lambda$ | $0.9\,\lambda$ |
| **Reactance** | $7.5\ \text{m}\Omega$ | $23\ \Omega$ | Not one number |
| **Good model** | Ideal conductor | An inductor | The field equations |

</div>

<div class="say small mt-7 text-center">

At $30\ \text{MHz}$ the diagram is valid only if we add the inductances it leaves out.<br>Next: <span class="mark">how strong is the field at the limit, 3 m from the product?</span>

</div>

<div class="reading mt-6">

**Before Lecture 4:** the self-check on the next slide. **Reading:** Paul et al. (3rd ed.) App. A, pp. 683–692, App. B §B.1–B.4, pp. 694–725, Ch. 5 §5.3–5.6; Ott (2009) §3.1.7, §5.1–5.5; Sevgi (2017) §4.2, §4.5.

</div>

<!--
Clock 0:47 to 0:50 (3 min).
Point back to the opening vote: only at 10 kHz is a plain line good enough.
The two curl equations now go to Lecture 4, where we combine them and find a wave.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam practice · Section A (8 marks)</span></div>

<div class="eyebrow">Self-check · Materials and circuit limits</div>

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

<!--
For students to do after the lecture.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 3</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Plane waves in lossless media</div>

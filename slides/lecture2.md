---
theme: default
title: "ENG3023 Electromagnetic Compatibility, Lecture 2: Maxwell's Equations in Integral Form"
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 2: Maxwell's equations in integral form,
  step-by-step field derivations for overhead lines and harness crosstalk, and displacement current.
  Hasan T Abbas, University of Glasgow.
block: 2
lectureTag: 'ENG3023 · Lecture 2'
parts: ["Gauss's Laws", 'Ampère & Faraday', 'Displacement Current']
highlighter: shiki
colorSchema: light
transition: fade-out
lineNumbers: false
drawings:
  persist: false
mdc: true
routerMode: hash
preload: false
fonts:
  provider: none
exportFilename: ENG3023-Lecture-2-Maxwell-Integral-Form
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Maxwell's Equations, <span>Part 1</span></h1>

<div class="cv-sub">Lecture 2: the integral form, and deriving non-contact coupling from first principles</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Calm, deliberate pacing — 19 slides for 50 minutes (~2.6–3 min/slide).

THE ARC (50 minutes):
- Opening (0:00–0:07): Brief recall + today's industrial problem (20 A motor-drive cable beside a 3.3 V sensor harness) + the four integral laws roadmap.
- Part 1, Gauss's Laws (0:07–0:19): Electric flux, step-by-step derivation of the field beneath a 400 kV UK National Grid overhead line, and why magnetic flux lines always close.
- Part 2, Ampère & Faraday (0:19–0:37): Step-by-step Ampère derivation, Faraday's law, Video 1 (loop area & flux), step-by-step integral derivation of mutual inductance M for our motor/sensor harness, and quantitative engineering levers.
- Part 3, Displacement Current (0:37–0:50): Step-by-step resolution of the capacitor paradox, Video 2 (one ring, two surfaces), how time-varying coupling creates waves, and summary.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Quiet start · 2 min reflection</span></div>

<div class="eyebrow">Opening · Recall &amp; Industrial Anchor</div>

# Can a Power Cable Reset a Sensor Without Touching It?

<div class="grid grid-cols-[1.15fr_1fr] gap-8 mt-4 items-center">
<div>
<img :src="'figures/lecture2/motor-sensor-loop.svg'" class="fig" style="height: 255px" alt="A motor-drive power cable carrying 20 A switching in 0.5 microseconds runs parallel for 1.5 m at distance 5 cm above a 3.3 V ECU sensor harness of loop width 1 cm. Blue crosses show magnetic flux into the loop and a shaded strip marks dS = l dr.">
<div class="footnote text-center mt-1">

An automotive / industrial wiring loom: power cable next to a $3.3\ \text{V}$ sensor harness

</div>
</div>
<div class="flex flex-col gap-4">
<div class="try" text-base>

**Today's problem:** A motor cable switches $20\ \text{A}$ in $0.5\ \mu\text{s}$, running $1.5\ \text{m}$ parallel to a $1\ \text{cm}$-wide sensor loop $5\ \text{cm}$ away. **Is the induced spike microvolts, millivolts, or volts?**

</div>
<div text-base>
<div class="label">Quick check from Lecture 1</div>

- Which coupling path links the two circuits?
- How does slowing the switching edge change the high-frequency spectrum?

<div v-click="1" class="ans">

**Inductive (magnetic-field) coupling** via mutual inductance $M$; doubling rise time cuts harmonics above $1/(\pi\tau_r)$ by $6\ \text{dB}$. Today we derive $M$ from Maxwell's equations.

</div>
</div>
</div>
</div>

<!--
Clock 0:00 to 0:04 (4 min).
Start quietly — no countdown timer. Invite students to guess the order of magnitude (microvolts, millivolts, or volts?) on paper before we begin. Most guess millivolts; the true answer is 2.2 V — enough to corrupt a 3.3 V logic input.
-->

---
glow: left
---

<div class="eyebrow">Roadmap</div>

# Four Integral Laws and the Fields They Link

<div class="grid grid-cols-[1.5fr_1fr] gap-8 mt-4 items-start">
<div class="compact">

| Law | Integral form | EMC role |
|---|---|---|
| **Gauss (electric)** | $\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}}$ | Charge sources <span class="efield">$\vec{E}$</span> (capacitive) |
| **Gauss (magnetic)** | $\oint_S \vec{B}\cdot d\vec{S} = 0$ | <span class="hfield">$\vec{B}$</span> loops always close |
| **Faraday** | $\oint_C \vec{E}\cdot d\vec{l} = -\dfrac{d}{dt}\int_S \vec{B}\cdot d\vec{S}$ | Changing flux induces EMF |
| **Maxwell–Ampère** | $\oint_C \vec{H}\cdot d\vec{l} = \int_S\left(\vec{J}+\dfrac{\partial\vec{D}}{\partial t}\right)\cdot d\vec{S}$ | Current &amp; $\partial\vec{D}/\partial t$ make <span class="hfield">$\vec{H}$</span> |

</div>
<div>
<div class="label">Constitutive relations</div>

$$\vec{D} = \varepsilon\vec{E}, \qquad \vec{B} = \mu\vec{H}, \qquad \vec{J} = \sigma\vec{E}$$

<div class="muted" text-sm mt-3>

- <span class="efield">$\vec{E}$ (V/m)</span>, <span class="efield">$\vec{D}$ (C/m²)</span> — always **red**
- <span class="hfield">$\vec{H}$ (A/m)</span>, <span class="hfield">$\vec{B}$ (T = Wb/m²)</span> — always **blue**
- $\varepsilon_0 = 8.854\times 10^{-12}\ \text{F/m}$, $\mu_0 = 4\pi\times 10^{-7}\ \text{H/m}$

</div>
</div>
</div>

<p class="say small" mt-5>You met these four laws in Year-2 EMFT — today we turn them from ideal physics into <span class="mark">quantitative cable, harness, and EMC-probe tools</span>.</p>

<!--
Clock 0:04 to 0:07 (3 min).
Present the full map once so students never lose sight of where we are. Remind them of the course colour convention: electric fields are always red, magnetic fields always blue.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Gauss's Laws</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Flux, symmetry,<br><span text="[#E0A82E]">and electric clearance.</span>
</h1>

---
part: 1
glow: right
---

<div class="eyebrow">Gauss's Law · Electric Field</div>

# Net Outward Flux Equals Enclosed Charge

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4 items-center">
<img :src="'figures/lecture2/gauss-sphere.svg'" class="fig" style="height: 300px" alt="A positive point charge Q at the centre of a spherical closed surface S with radial red electric flux density arrows D and outward normal area element dS.">
<div text-base>
<div class="say small mb-3">Count the normal flux crossing any closed surface — only the charge inside matters.</div>

$$\Psi_E = \oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}} = \int_V \rho_v\,dV$$

- Only the component of <span class="efield">$\vec{D}$</span> perpendicular to $d\vec{S}$ contributes ($\vec{D}\cdot\hat{n}\,dS$).
- External charges send as many lines into $S$ as out of $S$: net flux $= 0$.
- **Analytical power:** when symmetry makes $|\vec{D}|$ constant on $S$, the surface integral collapses to multiplication.

</div>
</div>

<!--
Clock 0:07 to 0:11 (4 min).
Emphasise the analytical strategy before doing the algebra: Gauss's law is ALWAYS true, but it is analytically useful for finding E only when symmetry lets us pull |D| outside the integral.
-->

---
part: 1
glow: left
clicks: 5
---

<div class="eyebrow">Analytical Tool 1 · 400 kV Overhead Power Line</div>

# Deriving the Ground-Level Electric Field

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture2/line-charge.svg'" class="fig" style="height: 210px" alt="An infinite horizontal line charge rho_l at height d = 10 m above ground, surrounded by a coaxial teal Gaussian cylinder of length L and radius r with radial red E vectors.">
<div class="footnote text-center mt-1">

UK $400\ \text{kV}$ phase: $\rho_l \approx 1.8\ \mu\text{C/m}$, height $d = 10\ \text{m}$

</div>
<div v-click="5" class="dcheck mt-2.5">

**National Grid check ($r = 10\ \text{m}$):** $E = \dfrac{1.8\times 10^{-6}}{2\pi\varepsilon_0(10)} \approx \mathbf{3.2\ \text{kV/m}}$. With the conducting earth (image charge, Lecture 7) this doubles to $\sim 6.5\ \text{kV/m}$ — beside the **$5\ \text{kV/m}$** ICNIRP $50\ \text{Hz}$ public limit.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\vec{E} = \hat{r}\,E_r(r)$$

</div>
<div class="dwhy">

**1. Model &amp; symmetry:** long uniform line $\Rightarrow$ purely radial field depending only on $r$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\oint_S \varepsilon_0 \vec{E}\cdot d\vec{S} = \underbrace{0}_{\text{end caps}} + \int_{\text{wall}} \varepsilon_0 E_r\,dS$$

</div>
<div class="dwhy">

**2. Gaussian cylinder ($r, L$):** $\vec{E} \perp d\vec{S}$ on ends; $\vec{E} \parallel d\vec{S}$ on curved wall

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\varepsilon_0 E_r (2\pi r L) = Q_{\text{enc}} = \rho_l L$$

</div>
<div class="dwhy">

**3. Pull $E_r$ out of integral:** $L$ cancels — independent of cylinder length

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\vec{E}(r) = \hat{r}\,\frac{\rho_l}{2\pi\varepsilon_0 r}$$

</div>
<div class="dwhy">

**4. Units check:** $(\text{C/m}) / (\text{F/m}\cdot\text{m}) = \text{V/m}$; decays as $1/r$

</div>
</div>
</div>
</div>

<!--
Clock 0:11 to 0:16 (5 min).
Walk calmly step by step. Highlight two habits of a skilled analyst:
1. Notice how L cancels automatically — if an arbitrary construction parameter ever survives in a final answer, stop and check your algebra!
2. Notice how we state our idealisation ("neglect the conducting ground first"), then explicitly flag where the more accurate model (image charge in Lecture 7) changes the answer by a factor of 2.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Gauss's Law · Magnetism</div>

# Why Magnetic Shielding Is Harder Than Electric Shielding

<div class="mt-5">

| Property | <span class="efield">Gauss's law — electric</span> | <span class="hfield">Gauss's law — magnetic</span> |
|---|---|---|
| **Law** | $\displaystyle\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}}$ | $\displaystyle\oint_S \vec{B}\cdot d\vec{S} = 0$ |
| **Field geometry** | Lines start on $+Q$ and terminate on $-Q$ | No magnetic monopoles: every line forms a closed loop |
| **Coupling path** | Mutual capacitance $C_{12}$ between conductors | Mutual inductance $M$ linking current loops |
| **Shielding reality** | A thin grounded foil terminates electric field lines easily | Magnetic flux cannot terminate — it must be diverted (high-$\mu_r$ steel / mu-metal) or cancelled by eddy currents |

</div>

<p class="say small" mt-6>That single zero on the right-hand side explains why <span class="mark">50 Hz transformer hum</span> passes straight through an aluminium box.</p>

<!--
Clock 0:16 to 0:19 (3 min).
Connect the abstract equation div B = 0 (closed flux = 0) straight to practical hardware: students who build audio or instrumentation amplifiers are often shocked when an aluminium enclosure blocks electric hum completely yet does nothing against a mains transformer's magnetic field. Gauss's law for B explains why.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Ampère &amp; Faraday</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Currents make flux.<br><span text="[#E0A82E]">Changing flux makes voltage.</span>
</h1>

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Ampère's Law · Magnetic Field of a Cable</div>

# Deriving $\vec{H}$ Around the Motor Power Cable

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture2/ampere-wire.svg'" class="fig" style="height: 235px" alt="A straight conductor carrying current I surrounded by concentric blue magnetic field circles H and a dashed circular Amperian contour C.">
<div v-click="4" class="dcheck mt-2.5">

**Our motor cable ($I = 20\ \text{A}$, $r = 5\ \text{cm}$):** $B_\phi = \mathbf{80\ \mu\text{T}}$ (stronger than Earth's $50\ \mu\text{T}$), switching in $0.5\ \mu\text{s}$. &nbsp; **EMC instrument link:** a split-ferrite **clamp-on current probe** applies Ampère's law in reverse — measuring common-mode cable noise without cutting a single wire!

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\vec{H} = \hat{\phi}\,H_\phi(r)$$

</div>
<div class="dwhy">

**1. Symmetry &amp; right-hand rule:** long straight cable $\Rightarrow$ concentric circles around the wire

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\oint_C \vec{H}\cdot d\vec{l} = H_\phi(2\pi r) = I_{\text{enc}} = I$$

</div>
<div class="dwhy">

**2. Circular contour of radius $r$:** $\vec{H}\parallel d\vec{l}$ and constant in magnitude on $C$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$H_\phi(r) = \frac{I}{2\pi r}, \qquad B_\phi(r) = \frac{\mu_0 I}{2\pi r}$$

</div>
<div class="dwhy">

**3. Units check:** $[H] = \text{A/m}$, $[B] = (\text{H/m})(\text{A/m}) = \text{T}$; falls as $1/r$

</div>
</div>
</div>
</div>

<!--
Clock 0:19 to 0:23 (4 min).
Mirror the exact symmetry logic of Gauss's law: pick a path where the unknown field is parallel and constant, pull it outside the integral, check units, and compute the physical number for our motor cable.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Faraday's Law · Electromagnetic Induction</div>

# Time-Varying Flux Induces a Circulating Electric Field

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-3 items-center">
<img :src="'figures/lecture2/faraday-loop.svg'" class="fig" style="height: 280px" alt="Increasing blue magnetic flux density B(t) threading surface S bounded by closed contour C, inducing a clockwise red circulating electric field E that opposes the flux change.">
<div text-base>

$$\oint_C \vec{E}\cdot d\vec{l} = -\frac{d}{dt}\int_S \vec{B}\cdot d\vec{S}$$

$$v_{\text{ind}} = -\frac{d\Phi_B}{dt}, \qquad \Phi_B = \int_S \vec{B}\cdot d\vec{S}$$

- The minus sign is **Lenz's law**: induced current opposes the change in flux.
- For sinusoidal flux $\Phi_B = B A \sin\omega t$, peak voltage is $\omega B A$ — coupling grows linearly with frequency.

<div class="lab mt-3">

**Lab 1 connection:** inductive crosstalk between adjacent traces rises with return-loop area and frequency.

</div>
</div>
</div>

<!--
Clock 0:23 to 0:26 (3 min).
Note the subtle distinction: in electrostatics, the closed line integral of E is zero (Kirchhoff's voltage law). Once B varies in time, that integral equals -dPhi/dt — a distributed EMF appears around the victim loop even with no physical battery in it.
-->

---
layout: video
part: 2
video: /videos/part2/P2-12-FaradayLaw-Blender.mp4
vtitle: Faraday's law and loop area
---

<div class="eyebrow">Ampère &amp; Faraday · Video 1 of 2</div>

# Flux, EMF, and Loop Area

::right::

<div class="label">What to watch</div>

With $\Phi_B(t) = B A\sin\omega t$, the induced voltage $v_{\text{ind}} = -d\Phi_B/dt$ peaks when the flux crosses zero — a **quarter-period phase shift**.

<div class="label" mt-4>Design intuition</div>

Watch the induced waveform shrink when the loop area halves: **tightening the signal-to-return spacing** is the first defence against magnetic pickup.

<!--
Clock 0:26 to 0:28 (2 min).
Play once quietly. Point out the quarter-period phase shift between flux and induced EMF, and how loop area directly scales the pickup.
-->

---
part: 2
glow: left
clicks: 5
---

<div class="eyebrow">Analytical Tool 2 · Solving Today's Harness Problem</div>

# Deriving Mutual Inductance $M$ by Integration

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-1 items-start">
<div>
<img :src="'figures/lecture2/motor-sensor-loop.svg'" class="fig" style="height: 205px" alt="Motor-drive cable carrying 20 A parallel to a sensor loop of length 1.5 m, width 1 cm, at distance 5 cm, showing integration strip dS = l dr at radial distance r.">
<div class="muted" text-xs mt-1.5>

**Why not $\Phi_B = BA$?** Because $B_\phi(r) \propto 1/r$ varies across the loop — integrate over strips $dS = \ell\,dr$.

</div>
<div v-click="5" class="dcheck mt-2">

**Our harness ($\ell=1.5\ \text{m},\ d=5\ \text{cm},\ w=1\ \text{cm}$):** $M = (2\times 10^{-7})(1.5)\ln(6/5) = \mathbf{54.7\ \text{nH}}$. Switching $20\ \text{A}$ in $0.5\ \mu\text{s}$ induces $|v_{\text{ind}}| = \mathbf{2.2\ \text{V}}$ on a $3.3\ \text{V}$ sensor!

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\Phi_B = \int_{d}^{d+w} B_\phi(r)\,\ell\,dr = \int_d^{d+w} \frac{\mu_0 I}{2\pi r}\,\ell\,dr$$

</div>
<div class="dwhy">

**1. Flux across strips:** $\vec{B}\perp$ loop plane, so $\vec{B}\cdot d\vec{S} = B_\phi\,\ell\,dr$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\Phi_B = \frac{\mu_0 \ell}{2\pi}\ln\!\left(1 + \frac{w}{d}\right) I \;\equiv\; M\,I$$

</div>
<div class="dwhy">

**2. Identify $M$:** geometry alone sets mutual inductance $M$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$v_{\text{ind}} = -\frac{d\Phi_B}{dt} = -M\,\frac{dI}{dt}$$

</div>
<div class="dwhy">

**3. Faraday's law:** separates geometry ($M$) from edge speed ($dI/dt$)

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$w \ll d:\;\ln\!\left(1+\frac{w}{d}\right) \approx \frac{w}{d} \;\Rightarrow\; \Phi_B \approx \frac{\mu_0 I}{2\pi d}(\ell w) = B(d)\,A$$

</div>
<div class="dwhy">

**4. Limiting-case check:** narrow distant loop recovers uniform $B(d)\,A$

</div>
</div>
</div>
</div>

<!--
Clock 0:28 to 0:34 (6 min).
This is the analytical centrepiece of Lecture 2. Do not rush a single click:
1. Ask why uniform B*A is only an approximation — B varies as 1/r across the loop.
2. Perform the logarithm integral explicitly so students see where circuit theory's "M" actually originates from Maxwell's equations.
3. Always run the Taylor-expansion limit w << d: verifying that a new exact formula collapses to the intuitive B*A limit builds genuine analytical confidence.
4. Reveal 2.2 V! Ask who guessed microvolts or millivolts at the start — a 2.2 V spike completely swamps a 3.3 V ECU input.
-->

---
part: 2
glow: right
---

<div class="cues"><span class="cue calm">Pause · engineering judgement</span></div>

<div class="eyebrow">Real-World Design Decision · Mitigating the 2.2 V Spike</div>

# Three Levers From One Equation

<div class="say small" mt-1>

$$|v_{\text{ind}}| = \underbrace{\frac{\mu_0 \ell}{2\pi}\ln\!\left(1 + \frac{w}{d}\right)}_{M}\left|\frac{dI}{dt}\right| = \mathbf{2.2\ \text{V}}$$

</div>

<div class="compact mt-2">

| Design change | Analytical factor | New spike | Practical trade-off |
|---|---|---|---|
| **1. Twist the sensor pair** | Alternating half-twists cancel flux ($-20$ to $-40\ \text{dB}$) | **$< 0.2\ \text{V}$** | Near-zero cost; standard in CAN &amp; Ethernet *(Ott §2.12)* |
| **2. Increase spacing** ($5 \to 20\ \text{cm}$) | $\ln(21/20)/\ln(6/5) = 0.27$ ($-11\ \text{dB}$) | **$0.59\ \text{V}$** | Needs physical room in vehicle loom / chassis |
| **3. Slow gate drive** ($0.5 \to 2\ \mu\text{s}$) | $1/4$ ($-12\ \text{dB}$) | **$0.55\ \text{V}$** | Higher transistor switching loss &amp; heatsink heat |

</div>

<p class="muted" text-sm mt-3><b>Practical insight (Ott §2.12):</b> a coax shield only blocks magnetic coupling when the return current actually flows on the shield; twisting cancels pickup directly in the wires — and works even at low frequencies where thin shields fail.</p>

<!--
Clock 0:34 to 0:37 (3 min).
This slide models real engineering thinking: equations do not just yield a number — they quantify trade-offs across mechanical layout (spacing), harness assembly (twisted pair), and thermal design (inverter switching loss).
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Displacement Current</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
A changing electric field<br><span text="[#E0A82E]">completes Ampère's law.</span>
</h1>

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">Analytical Tool 3 · Maxwell's Consistency Argument</div>

# Resolving the Charging-Capacitor Paradox

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture2/displacement.svg'" class="fig" style="height: 215px" alt="A charging parallel-plate capacitor with a blue circular contour C around the wire. A flat surface S1 is pierced by wire current I; a bulging dashed surface S2 passes through the dielectric gap crossed only by changing electric flux density D.">
<div class="footnote text-center mt-1.5">

Two surfaces share ring $C$ — both must give the same $\oint_C \vec{H}\cdot d\vec{l}$

</div>
<div v-click="4" class="dcheck mt-2.5">

**Units &amp; meaning:** $[\partial\vec{D}/\partial t] = (\text{C/m}^2)/\text{s} = \text{A/m}^2$. Even in empty air ($\vec{J} = 0$), a rapidly changing electric field generates a magnetic field.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$S_1:\ \oint_C \vec{H}\cdot d\vec{l} = I \quad\neq\quad S_2:\ \oint_C \vec{H}\cdot d\vec{l} = 0$$

</div>
<div class="dwhy">

**1. The contradiction:** no charge crosses the gap, yet both surfaces bound ring $C$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$Q = \int_{S_2} \vec{D}\cdot d\vec{S} \;\Rightarrow\; I = \frac{dQ}{dt} = \int_{S_2} \frac{\partial\vec{D}}{\partial t}\cdot d\vec{S}$$

</div>
<div class="dwhy">

**2. Invoke Gauss on the plate:** wire current equals rate of change of electric flux through $S_2$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\oint_C \vec{H}\cdot d\vec{l} = \int_S \left(\vec{J} + \frac{\partial\vec{D}}{\partial t}\right)\cdot d\vec{S}$$

</div>
<div class="dwhy">

**3. Maxwell–Ampère law:** adding $\vec{J}_d = \partial\vec{D}/\partial t$ makes $S_1$ and $S_2$ agree identically

</div>
</div>
</div>
</div>

<!--
Clock 0:37 to 0:42 (5 min).
Emphasise the beauty of Maxwell's analytical reasoning: he did not guess displacement current from a lab bench — he spotted a mathematical inconsistency between Ampère's law and charge conservation, used Gauss's law to fix it, and in doing so predicted radio waves.
-->

---
layout: video
part: 3
video: /videos/part2/P2-13-DisplacementCurrent-Blender.mp4
vtitle: Displacement current
---

<div class="eyebrow">Displacement Current · Video 2 of 2</div>

# One Ring, Two Surfaces

::right::

$$\oint_C \vec{H}\cdot d\vec{l} = \int_S\left(\vec{J} + \frac{\partial\vec{D}}{\partial t}\right)\cdot d\vec{S}$$

<div class="label" mt-3>What to watch</div>

On the flat disc, conduction current $\vec{J}$ threads the ring. As the surface bulges into the gap, $\vec{J}$ vanishes and <span class="efield">$\partial\vec{D}/\partial t$</span> takes over seamlessly — leaving the circulation of <span class="hfield">$\vec{H}$</span> unchanged.

<!--
Clock 0:42 to 0:44 (2 min).
Play once in silence. Let the 3D geometry anchor the algebra students just saw.
-->

---
part: 3
glow: right
---

<div class="eyebrow">The Consequence · From Static Circuits to Radiation</div>

# Time-Varying $\vec{E}$ and $\vec{H}$ Regenerate Each Other

<div class="grid grid-cols-2 gap-10 mt-6">
<div>
<div class="label">

Static fields ($\partial/\partial t = 0$)

</div>
<div text-lg mt-2>

Electric and magnetic fields are **decoupled**: charges create $\vec{E}$ (electrostatics), steady currents create $\vec{H}$ (magnetostatics). Energy stays local.

</div>
</div>
<div>
<div class="label">

Time-varying fields ($\partial/\partial t \neq 0$)

</div>
<div text-lg mt-2>

- **Faraday:** changing <span class="hfield">$\vec{B}$</span> induces circulating <span class="efield">$\vec{E}$</span>.
- **Maxwell–Ampère:** changing <span class="efield">$\vec{D}$</span> induces circulating <span class="hfield">$\vec{H}$</span>.

</div>
</div>
</div>

<p class="say" mt-8>Together they form a self-sustaining <span class="mark">electromagnetic wave</span> — allowing energy to leave a PCB and travel across a 3 m anechoic chamber.</p>

<div class="muted" text-base mt-4>

In Lecture 3 we shrink these integrals to a point (differential form); in Lecture 4 we combine them to derive the wave equation and the speed of light $c = 1/\sqrt{\mu_0\varepsilon_0}$.

</div>

<!--
Clock 0:44 to 0:47 (3 min).
Give this conceptual bridge room to breathe. Without displacement current, there are no radio waves and no radiated emissions.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Summary</div>

# Four Laws, Four Engineering Principles

<div class="sum-grid">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

**Gauss (electric):** $\oint \vec{D}\cdot d\vec{S} = Q_{\text{enc}}$ — symmetry yields $E = \rho_l/(2\pi\varepsilon_0 r)$ and governs high-voltage clearance and capacitive coupling.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

**Gauss (magnetic):** $\oint \vec{B}\cdot d\vec{S} = 0$ — magnetic flux lines always close, making low-frequency magnetic shielding far harder than electric shielding.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

**Ampère + Faraday:** integrating $B_\phi = \mu_0 I/(2\pi r)$ across a harness derives $M = \frac{\mu_0 \ell}{2\pi}\ln(1+w/d)$ and quantifies twisting, spacing, and edge-rate control.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

**Displacement current** ($\partial\vec{D}/\partial t$) resolves the capacitor paradox and couples $\vec{E}$ and $\vec{H}$ into radiating waves.

</div></div>
</div>

<p class="say small" mt-4>Next lecture: Maxwell's equations <span class="mark">at a point</span> — divergence, curl, and phasors.</p>

<div class="reading">

**Further reading — Paul (2nd ed.):** App. B (§B.2.1–B.2.3, pp. 881–900), Ch. 5 (§5.1.2), Ch. 9 (§9.8). &nbsp; **Companions:** **Ott (2009)** Ch. 2 (§2.1–2.4, §2.12, pp. 44–55, 75–79: cabling &amp; twisted pair), §18.3 (current probes); **Sevgi (2017)** §3.2, §8.6.1.

</div>

<!--
Clock 0:47 to 0:50 (3 min).
Unhurried close. Point students to Paul's Appendix B and the exam-style review question on the next slide.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam Practice · Section B (10 marks)</span></div>

<div class="eyebrow">Self-Check · Ampère &amp; Faraday Harness Coupling</div>

# Review Question: Actuator Cable Beside a Sensor Loop

<div class="try mt-3" text-base>

An actuator cable switches $15\ \text{A}$ in $0.3\ \mu\text{s}$ and runs $\ell = 1.0\ \text{m}$ parallel to a sensor loop of width $w = 1\ \text{cm}$ at spacing $d = 4\ \text{cm}$. **(a)** Derive $M$ by integrating $B_\phi(r)$ across the loop. *(5 marks)* **(b)** Find $|v_{\text{ind}}|$ and state the error of the uniform-field approximation $B(d)A$. *(5 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$M = \frac{\mu_0\ell}{2\pi}\ln\!\left(\frac{d+w}{d}\right) = (2\times 10^{-7})(1.0)\ln\!\left(\frac{5}{4}\right) = \mathbf{44.6\ \text{nH}}$$

</div>
<div class="dwhy">

**(a) Exact integral** of $B_\phi(r) = \mu_0 I/(2\pi r)$ from $r = d$ to $d + w$ *(5 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$|v_{\text{ind}}| = M\left|\frac{dI}{dt}\right| = (44.6\times 10^{-9})\frac{15}{0.3\times 10^{-6}} = \mathbf{2.23\ \text{V}}$$

</div>
<div class="dwhy">

**(b) Faraday's law:** $dI/dt = 50\ \text{A}/\mu\text{s}$ induces over $2\ \text{V}$! *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**Uniform-field comparison:** $M_{\text{approx}} = \dfrac{\mu_0\ell w}{2\pi d} = 50.0\ \text{nH}$ — overestimates by **$+12\%$** because $B_\phi$ weakens across the loop *(2 marks)*. **Examiner's tip:** always write the integral limits $d$ and $d+w$ in matching units (both cm or both m).

</div>
</div>

<!--
Optional self-check / exam walkthrough slide.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 2</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Maxwell's equations in differential form</div>

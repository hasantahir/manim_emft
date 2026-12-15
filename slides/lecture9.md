---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 9: Antennas I — Current Sources to Radiation'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 9: accelerated charges, deriving the
  retarded magnetic vector potential A with the Lorenz gauge, Hertzian dipole near & far fields,
  radiation resistance, and CISPR 32 current limits.
  Hasan T Abbas, University of Glasgow.
block: 6
lectureTag: 'ENG3023 · Lecture 9'
parts: ['Vector Potential A', 'Near & Far Fields', 'Power & EMC Limits']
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
exportFilename: ENG3023-Lecture-9-Antennas-I
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Antennas I: <span>Radiation</span></h1>

<div class="cv-sub">Lecture 9: from time-varying currents to the Hertzian dipole and EMC limits</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Calm, deliberate pacing — 18 slides for 50 minutes (~2.8 min/slide).

THE ARC (50 minutes):
- Opening (0:00–0:05): Quiet recall + today's EMC anchor (how many microamps of 100 MHz current on a 10 cm PCB trace or cable stub does it take to fail the CISPR 32 Class B 3 m limit of 40 dBuV/m?).
- Part 1, Vector Potential A (0:05–0:19): Why accelerated charges / time-varying currents radiate, two paths from J to fields, step-by-step derivation of the Lorenz-gauge Helmholtz equation and spherical Green's function (directly ported from HFCS L3!), yielding the retarded potential A.
- Part 2, Near & Far Fields (0:19–0:34): Step-by-step evolution from A to Hertzian dipole H and E fields, the 1/(kr)^3, 1/(kr)^2, 1/(kr) crossover at r = lambda/(2 pi), Video 1 (Field lines pinching off), and far-field TEM structure.
- Part 3, Power & EMC Limits (0:34–0:50): E-plane & H-plane pattern + Video 2 (3D toroidal pattern), deriving radiated power & radiation resistance R_r = 80 pi^2 (dl/lambda)^2, solving our 100 MHz CISPR 32 failure threshold (48 uA!), and summary.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Quiet start · 2 min reflection</span></div>

<div class="eyebrow">Opening · Recall &amp; EMC Compliance Anchor</div>

# How Little Current Does It Take to Fail Radiated Emissions?

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-start">
<div class="flex flex-col gap-4">
<div class="try" text-base>

**Today's practical question:** A $10\ \text{cm}$ wire or PCB trace carries a $100\ \text{MHz}$ RF current. The legal CISPR 32 Class B limit at $r = 3\ \text{m}$ is **$40\ \text{dB}\mu\text{V/m}$ ($100\ \mu\text{V/m}$)**. **Will it fail at $10\ \text{mA}$, $1\ \text{mA}$, or under $50\ \mu\text{A}$?**

</div>
<div class="muted" text-base>

In Year-2 EMFT you met dipoles as intentional transmitters. In EMC, *every* piece of copper carrying a time-varying current is an unintentional antenna — and we must also know how compliance test antennas convert fields into receiver readings.

</div>
</div>
<div text-base>
<div class="label">Quick recall from Blocks 2 &amp; 3</div>

- Why can static charges and steady DC currents never radiate?
- What marks the boundary between near field and far field?

<div v-click="1" class="ans">

Static fields have $\partial/\partial t = 0$ ($\vec{E}$ and $\vec{H}$ are decoupled); the near-to-far transition occurs at $kr = 1$, i.e. $r = \lambda/(2\pi)$ ($\approx 0.48\ \text{m}$ at $100\ \text{MHz}$).

</div>
</div>
</div>

<!--
Clock 0:00 to 0:05 (5 min).
Start quietly. Almost every student guesses milliamps; seeing that just 48 microamps fails a legal compliance test permanently changes how they think about RF layout!
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Vector Potential A</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
From a current source J<br><span text="[#E0A82E]">to the retarded potential A.</span>
</h1>

---
part: 1
glow: left
---

<div class="eyebrow">Physical Mechanism · Why Currents Radiate</div>

# Accelerated Charges Launch Transverse Field Kinks

<div class="grid grid-cols-2 gap-10 mt-5 items-start" text-base>
<div>

<div class="label">Why steady currents do not radiate</div>

- A **stationary charge** carries radial $\vec{E}$ ($1/r^2$); energy stays bound to the charge.
- A **steady DC current** carries circular $\vec{H}$ ($1/r^2$ from a short element); energy stays stored in the magnetic field.
- **Accelerating charges** (AC currents, fast digital edges, bends/ends of a wire) create transverse kinks in $\vec{E}$ that propagate outward at $c$ — falling only as **$1/r$**, so power $S \propto 1/r^2$ escapes to infinity!

</div>
<div>

<div class="label">

Analytical strategy: use $\vec{A}$ as a stepping stone

</div>

Solving $\vec{E}$ and $\vec{H}$ directly from coupled Maxwell equations with arbitrary source $\vec{J}(\vec{r}')$ is hard. Instead, we take a clean two-step detour:

1. **Source $\vec{J}$ $\longrightarrow$ Magnetic vector potential $\vec{A}$** (simple scalar Helmholtz equation per component).
2. **Potential $\vec{A}$ $\longrightarrow$ $\vec{H}$ and $\vec{E}$** (just take derivatives: $\vec{H} = \frac{1}{\mu}\nabla\times\vec{A}$).

</div>
</div>

<!--
Clock 0:05 to 0:10 (5 min).
Follows HFCS Lecture 3's clear "two ways to find radiated fields" motivation. Students grasp immediately WHY we introduce auxiliary potential A rather than viewing it as unnecessary formalism.
-->

---
part: 1
glow: right
clicks: 5
---

<div class="eyebrow">Analytical Tool 1 · Auxiliary Potential Functions</div>

# Deriving the Wave Equation for $\vec{A}$ — and Its Green's Function

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\cdot\vec{B} = 0 \;\implies\; \vec{B} = \nabla\times\vec{A}, \qquad \vec{H} = \frac{1}{\mu}\nabla\times\vec{A}$$

</div>
<div class="dwhy">

**1. Define $\vec{A}$:** because $\nabla\cdot(\nabla\times\vec{A}) \equiv 0$, Gauss's magnetic law is satisfied automatically

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\nabla\times(\vec{E} + j\omega\vec{A}) = 0 \;\implies\; \vec{E} = -\nabla\phi - j\omega\vec{A}$$

</div>
<div class="dwhy">

**2. Substitute into Faraday:** any curl-free field equals the gradient of a scalar potential $-\nabla\phi$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\nabla^2\vec{A} + k^2\vec{A} = -\mu\vec{J} \qquad\text{using }\nabla\cdot\vec{A} = -j\omega\mu\varepsilon\phi$$

</div>
<div class="dwhy">

**3. Maxwell–Ampère + Lorenz gauge:** cancels the $\nabla(\nabla\cdot\vec{A} + j\omega\mu\varepsilon\phi)$ term cleanly!

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\frac{1}{r^2}\frac{d}{dr}\!\left(r^2\frac{d\psi}{dr}\right) + k^2\psi = 0 \;\xrightarrow{\;\psi = G/r\;}\; \psi(r) = \frac{e^{-jkr}}{4\pi r}$$

</div>
<div class="dwhy">

**4. Spherical point-source Green's function:** outward travelling wave delayed by $r/c$ ($k = \omega/c$)

</div>
</div>
<div v-click="5" class="dcheck">

**Hertzian dipole ($I\Delta\ell\,\hat{z}$ at the origin):** $\vec{A}(\vec{r}) = \hat{z}\,\dfrac{\mu_0 I \Delta\ell}{4\pi r}\,e^{-jkr}$. Notice the factor $e^{-jkr}$: in the time domain, fields at distance $r$ reflect what the current did at the **retarded time** $t - r/c$!

</div>
</div>

<!--
Clock 0:10 to 0:18 (8 min).
Directly ported from HFCS Lecture 3 (with the corrected minus sign in Faraday's law)! Pause at step 3 to admire the Lorenz gauge: choosing div A = -j omega mu epsilon phi uncouples A completely from phi, turning a messy coupled vector system into three scalar Helmholtz equations.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Near &amp; Far Fields</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Three radial terms,<br><span text="[#E0A82E]">one physical crossover.</span>
</h1>

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Analytical Tool 2 · Fields of a Short Current Element</div>

# Differentiating $\vec{A}$ Separates Stored and Radiated Fields

<div class="grid grid-cols-[0.95fr_1.35fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture9/dipole-geometry.svg'" class="fig" style="height: 215px" alt="Short current element I dl along z at the origin with observation point P at spherical coordinates (r, theta), showing E_theta, H_phi, and radial Poynting vector S.">
<div v-click="4" class="dcheck mt-2">

**Far-field check ($kr \gg 1$):** drop $(kr)^{-2}$ and $(kr)^{-3}$ — $\vec{E}$ and $\vec{H}$ are strictly perpendicular, in phase, with **$E_\theta / H_\phi = \eta_0 = 377\ \Omega$**!

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$A_r = A_z\cos\theta, \qquad A_\theta = -A_z\sin\theta$$

</div>
<div class="dwhy">

**1. Project $\hat{z}$ into spherical coordinates** before taking $\nabla\times\vec{A}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$H_\phi = \frac{1}{\mu_0}(\nabla\times\vec{A})_\phi = \frac{jk I\Delta\ell\sin\theta}{4\pi r}\!\left(1 + \frac{1}{jkr}\right)e^{-jkr}$$

</div>
<div class="dwhy">

**2. Curl of $\vec{A}$:** produces $1/r$ (radiation) and $1/r^2$ (Biot–Savart induction)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$E_\theta = j\eta_0\frac{k I\Delta\ell\sin\theta}{4\pi r}\!\left(1 + \frac{1}{jkr} - \frac{1}{(kr)^2}\right)e^{-jkr}$$

</div>
<div class="dwhy">

**3. $\vec{E} = \frac{1}{j\omega\varepsilon_0}\nabla\times\vec{H}$:** adds $1/r^3$ (electrostatic dipole) plus radial $E_r \propto 1/r^2, 1/r^3$

</div>
</div>
</div>
</div>

<!--
Clock 0:18 to 0:25 (7 min).
Show how ALL three regimes of electromagnetism — electrostatics (1/r^3), magnetostatics/Biot-Savart (1/r^2), and radiation (1/r) — emerge simultaneously from a single vector potential A!
-->

---
part: 2
glow: right
---

<div class="eyebrow">Near Field vs. Far Field · The Crossover</div>

# Reactive Near Field Against Radiating Far Field

<div class="grid grid-cols-[1.1fr_1fr] gap-8 mt-3 items-center">
<div>
<img :src="'figures/lecture9/field-terms.svg'" class="fig" style="height: 260px" alt="Log-log plot of 1/(kr)^3 electrostatic, 1/(kr)^2 induction, and 1/(kr) radiation terms crossing at kr = 1 (r = lambda / 2 pi).">
</div>
<div text-base>

All three terms are equal at **$kr = 1$**, i.e. $r = \dfrac{\lambda}{2\pi}$:

- **Near field ($r \ll \lambda/2\pi$):** $1/r^3$ and $1/r^2$ dominate; energy sloshes back and forth (stored reactive energy; Lecture 1 capacitive &amp; inductive coupling).
- **Far field ($r \gg \lambda/2\pi$):** only **$1/r$** survives; wave impedance settles to $377\ \Omega$ and energy escapes permanently.

<div class="dcheck mt-3">

**EMC chamber check ($r = 3\ \text{m}$):** at $10\ \text{MHz}$, $\lambda/2\pi = 4.8\ \text{m}$ (**near field**!). At $100\ \text{MHz}$, $\lambda/2\pi = 0.48\ \text{m}$ (**far field**).

</div>
</div>
</div>

<!--
Clock 0:25 to 0:29 (4 min).
Directly ties back to Lecture 1's four coupling paths and Lecture 6's wave-impedance plot! Students see the exact crossover frequency where a 3 m EMC test chamber transitions from near field to far field (~16 MHz).
-->

---
layout: video
part: 2
video: /videos/part6/P6-54-DipoleFieldLines.mp4
vtitle: Electric field lines pinching off a dipole
---

<div class="eyebrow">Radiation Mechanism · Video 1 of 2</div>

# Electric Field Lines Pinching Off Into Space

::right::

<div class="label">What to watch</div>

Close to the oscillating dipole, field lines loop back to the charges (stored reactive energy). Around $r \sim \lambda/2\pi$, opposing branches meet, **pinch off into closed loops**, and detach permanently at speed $c$.

<div class="label" mt-4>Why the 1/r field escapes</div>

Those detached loops carry real power outward forever — no wire or return path is needed.

<!--
Clock 0:29 to 0:32 (3 min).
Play once quietly. This classic Hertzian animation makes radiation physically unforgettable.
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Power &amp; EMC Limits</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
How much power escapes —<br><span text="[#E0A82E]">and what fails CISPR 32?</span>
</h1>

---
layout: video
part: 3
video: /videos/part6/P6-55-RadiationPattern-Blender.mp4
vtitle: 3D toroidal radiation pattern of a dipole
---

<div class="eyebrow">Radiation Pattern · Video 2 of 2</div>

# The Doughnut (Toroidal) Radiation Pattern

::right::

<div class="label">What to watch</div>

Because $|E_\theta| \propto \sin\theta$, power density scales as **$\sin^2\theta$**: maximum broadside to the wire ($\theta = 90^\circ$), **zero along the wire axis** ($\theta = 0^\circ, 180^\circ$), and uniform around the azimuth $\phi$.

<div class="label" mt-4>In the chamber</div>

That is why EMC compliance chambers rotate the product on a **turntable** and scan the receive antenna in **height** — to catch the worst-case broadside lobe!

<!--
Clock 0:32 to 0:35 (3 min).
Play once quietly. Connects back to Lecture 1's anechoic chamber turntable and height-scan mast!
-->

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">Analytical Tool 3 · Total Radiated Power</div>

# Deriving Radiation Resistance $R_r$ and Directivity $D$

<div class="grid grid-cols-[0.95fr_1.35fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture9/pattern.svg'" class="fig" style="height: 215px" alt="Left: E-plane figure-eight sin^2(theta) pattern with 90-degree half-power beamwidth. Right: circular H-plane pattern.">
<div v-click="4" class="dcheck mt-2">

**Short-wire check ($\Delta\ell = 10\ \text{cm}$ at $100\ \text{MHz}$, $\lambda = 3\ \text{m}$):** $R_r = 80\pi^2(1/30)^2 = \mathbf{0.88\ \Omega}$ — a terrible *intentional* antenna, yet watch what happens to CISPR 32 next!

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$S_{\text{av}} = \frac{|E_\theta|^2}{2\eta_0} = \frac{\eta_0}{2}\!\left(\frac{k I\Delta\ell}{4\pi r}\right)^2 \sin^2\theta$$

</div>
<div class="dwhy">

**1. Far-field Poynting density:** decays as $1/r^2$, shaped by $\sin^2\theta$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$P_{\text{rad}} = \oint S_{\text{av}}\,r^2\sin\theta\,d\theta\,d\phi = 40\pi^2 I^2\!\left(\frac{\Delta\ell}{\lambda}\right)^2$$

</div>
<div class="dwhy">

**2. Integrate over sphere** ($\int_0^{2\pi} d\phi = 2\pi$, $\int_0^\pi \sin^3\theta\,d\theta = 4/3$, $\eta_0 = 120\pi$)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$R_r \equiv \frac{2 P_{\text{rad}}}{I^2} = 80\pi^2\!\left(\frac{\Delta\ell}{\lambda}\right)^2, \qquad D = \frac{S_{\text{max}}}{P_{\text{rad}}/(4\pi r^2)} = \mathbf{1.5}\ (1.76\ \text{dBi})$$

</div>
<div class="dwhy">

**3. Radiation resistance &amp; directivity:** $R_r$ grows as $f^2$ (through $1/\lambda^2$)!

</div>
</div>
</div>
</div>

<!--
Clock 0:35 to 0:42 (7 min).
Show clearly that R_r is NOT an ohmic resistor turning power into heat — it is an equivalent circuit resistance representing power that leaves the circuit forever as electromagnetic waves.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue calm">Pause · order-of-magnitude shock</span></div>

<div class="eyebrow">Answering Our Opening Compliance Question</div>

# Only 48 µA on a 10 cm Wire Fails CISPR 32 Class B!

<div class="muted" text-sm mt-1>

Evaluate broadside far field $|E_\theta| = \dfrac{\eta_0 k I \Delta\ell}{4\pi r} = \dfrac{60\pi\,I\,\Delta\ell}{\lambda r}$ at $f = 100\ \text{MHz}$ ($\lambda = 3\ \text{m}$), $\Delta\ell = 0.10\ \text{m}$, $r = 3\ \text{m}$.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$E_{\text{limit}} = 40\ \text{dB}\mu\text{V/m} \;\implies\; 10^{40/20}\ \mu\text{V/m} = \mathbf{100\ \mu\text{V/m}}$$

</div>
<div class="dwhy">

**1. Convert legal limit from $\text{dB}\mu\text{V/m}$ to linear V/m** ($10^{-4}\ \text{V/m}$)

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$I_{\text{max}} = \frac{E_{\text{limit}}\,\lambda r}{60\pi\,\Delta\ell} = \frac{(10^{-4})(3.0)(3.0)}{188.5\,(0.10)} = \mathbf{47.7\ \mu\text{A}}$$

</div>
<div class="dwhy">

**2. Invert for maximum allowable RF current:** under **$50\ \mu\text{A}$**!

</div>
</div>
<div v-click="3" class="dcheck">

**Why EMC engineers obsess over cables:** a typical digital bus carries **$10\text{–}50\ \text{mA}$** — more than $200\times$ larger than $48\ \mu\text{A}$! The *only* reason real products ever pass CISPR 32 is that equal-and-opposite return currents cancel each other — which brings us straight to **Lecture 10 (Differential vs. Common Mode)**!

</div>
</div>

<!--
Clock 0:42 to 0:45 (3 min).
Close the loop on Slide 2 with genuine impact! Students now understand VISCERALLY why a stray 50 uA ground-loop current on an attached cable fails compliance even when the board itself is well-designed.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Compliance Measurement · Turning Voltage Into Field Strength (Sevgi §5.3.1, §5.6 · Ott §18.9)</div>

# Antenna Factor $AF$ &amp; Broadband EMC Antennas

<div class="grid grid-cols-[1.08fr_1fr] gap-8 mt-3 items-start">
<div text-base>

<div class="label">

How an EMI receiver measures $E$ in $\text{dB}\mu\text{V/m}$

</div>

An EMI receiver measures only a $50\ \Omega$ port voltage $V_{\text{rec}}$. The calibrated **Antenna Factor** $AF \equiv E / V_{\text{rec}}\ [\text{m}^{-1}]$ converts it to incident field:

$$E\,[\text{dB}\mu\text{V/m}] = V_{\text{rec}}\,[\text{dB}\mu\text{V}] + AF\,[\text{dB/m}] + L_{\text{cable}}\,[\text{dB}]$$

$$AF\,[\text{dB/m}] = 20\log_{10} f_{\text{MHz}} - G_{\text{dBi}} - 29.79 \quad (50\ \Omega)$$

<div class="dcheck mt-2.5">

**Chamber check ($100\ \text{MHz}$ dipole, $G = 2.15\ \text{dBi}$):** $AF = 40 - 2.15 - 29.79 = \mathbf{8.1\ \text{dB/m}}$. In $50\ \Omega$, $\text{dB}\mu\text{V} = \text{dBm} + 107$ *(Paul 3e Eq. 1.72)*: reading $-72\ \text{dBm}$ ($35\ \text{dB}\mu\text{V}$) $+1\ \text{dB}$ cable loss gives $E = \mathbf{44.1\ \text{dB}\mu\text{V/m}}$ — **FAILS** $40\ \text{dB}\mu\text{V/m}$!

</div>
</div>
<div>
<div class="label">EMC antennas prioritise bandwidth over gain</div>
<div class="compact mt-2">

| EMC Test Antenna | Typical Band | Primary Measurement |
|---|---|---|
| **Shielded loop** | $9\ \text{kHz} - 30\ \text{MHz}$ | Near-field $H$ (MIL-STD RE101) |
| **Biconical** | $30 - 300\ \text{MHz}$ | Lower VHF radiated emissions |
| **Log-periodic (LPDA)** | $200\ \text{MHz} - 1\ \text{GHz}$ | UHF radiated emissions |
| **Bilog (hybrid)** | $30\ \text{MHz} - 2\ \text{GHz}$ | Single-sweep CISPR 32 testing |
| **Double-ridged horn** | $1 - 18\ \text{GHz}$ | Microwave emissions &amp; HIRF |

</div>
</div>
</div>

<!--
Clock 0:45 to 0:48 (3 min).
Directly bridges antenna theory to real compliance labs (Sevgi Ch. 5 & Ott Ch. 18): unlike comms antennas (maximising gain at one channel), EMC antennas are engineered for smooth, calibrated Antenna Factor across decades of frequency!
-->

---
part: 3
glow: left
---

<div class="eyebrow">Summary</div>

# Four Ideas to Carry Forward

<div class="sum-grid">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

**Retarded vector potential:** the Lorenz gauge turns Maxwell's equations into $\nabla^2\vec{A} + k^2\vec{A} = -\mu\vec{J}$, solved by $\vec{A} = \hat{z}\,\frac{\mu_0 I\Delta\ell}{4\pi r}e^{-jkr}$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

**Near vs. far field:** differentiating $\vec{A}$ yields $1/r^3$ (static), $1/r^2$ (induction), and $1/r$ (radiation) terms crossing over at $r = \lambda/(2\pi)$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

**Pattern &amp; resistance:** a short dipole radiates a toroidal $\sin^2\theta$ pattern ($D = 1.5$) with $R_r = 80\pi^2(\Delta\ell/\lambda)^2$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

**EMC reality:** just **$48\ \mu\text{A}$** at $100\ \text{MHz}$ on a $10\ \text{cm}$ wire reaches the $40\ \text{dB}\mu\text{V/m}$ CISPR 32 limit at $3\ \text{m}$.

</div></div>
</div>

<p class="say small" mt-4>Final lecture: <span class="mark">half-wave dipoles, arrays, common-mode cable radiation, and Friis links</span>.</p>

<div class="reading">

**Further reading — Paul et al. (3rd ed.):** Ch. 1 (§1.3, p. 28: dBm/dBµV), Ch. 2 (§2.1.6, pp. 60–62), Ch. 7 (§7.1.1, §7.4.3, §7.7, pp. 325–330, 356–359, 381–388). &nbsp; **Companions:** **Ott (2009)** §12.1, §18.9; **Sevgi (2017)** §5.3.1, §5.6.

</div>

<!--
Clock 0:47 to 0:50 (3 min).
Calm close.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam Practice · Section A (8 marks)</span></div>

<div class="eyebrow">Self-Check · Short Wire Far Field &amp; Radiation Resistance</div>

# Review Question: A 15 cm Wire Carrying 2 mA at 50 MHz

<div class="try mt-3" text-base>

A straight $15\ \text{cm}$ wire carries $I = 2\ \text{mA}$ at $f = 50\ \text{MHz}$ ($\lambda = 6.0\ \text{m}$). **(a)** Verify that $r = 3\ \text{m}$ is in the far field. *(2 marks)* **(b)** Compute the broadside electric field $|E_\theta|$ at $3\ \text{m}$ in $\text{dB}\mu\text{V/m}$ and compare with the $40\ \text{dB}\mu\text{V/m}$ CISPR 32 Class B limit. *(4 marks)* **(&#99;)** Find its radiation resistance $R_r$. *(2 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$r_{\text{ff}} = \frac{\lambda}{2\pi} = \frac{6.0}{2\pi} = \mathbf{0.955\ \text{m}} < 3\ \text{m}, \qquad \frac{\Delta\ell}{\lambda} = \frac{0.15}{6.0} = 0.025 \ll 1$$

</div>
<div class="dwhy">

**(a) Check both assumptions:** electrically short wire AND far-field distance *(2 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$|E_\theta| = \frac{60\pi\,I\,\Delta\ell}{\lambda r} = \frac{188.5(2\times 10^{-3})(0.15)}{(6.0)(3.0)} = \mathbf{3.14\ \text{mV/m}} = \mathbf{69.9\ \text{dB}\mu\text{V/m}}$$

</div>
<div class="dwhy">

**(b) Far field:** $20\log_{10}(3140\ \mu\text{V/m}) = 69.9\ \text{dB}\mu\text{V/m}$ — **FAILS by $+30\ \text{dB}$** *(4 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Radiation resistance:** $R_r = 80\pi^2(\Delta\ell/\lambda)^2 = 80\pi^2(0.025)^2 = \mathbf{0.49\ \Omega}$ *(2 marks)*. **Examiner's tip:** convert V/m to $\mu\text{V/m}$ ($\times 10^6$, i.e. $+120\ \text{dB}$) before taking $20\log_{10}$ for $\text{dB}\mu\text{V/m}$!

</div>
</div>

<!--
Optional self-check / exam walkthrough slide.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 9</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Antennas II — dipoles, arrays, and common-mode emissions</div>

---
theme: default
title: "ENG3023 Electromagnetic Compatibility, Lecture 3: Maxwell's Equations in Differential Form"
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 3: divergence, curl, the integral
  theorems, deriving KVL from Faraday, real dispersive materials, and time-harmonic phasors.
  Hasan T Abbas, University of Glasgow.
block: 2
lectureTag: 'ENG3023 · Lecture 3'
parts: ['Fields at a Point', 'Circuits & Materials', 'Phasors & Frequency']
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
exportFilename: ENG3023-Lecture-3-Maxwell-Differential-Form
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Maxwell's Equations, <span>Part 2</span></h1>

<div class="cv-sub">Lecture 3: point form, when circuit theory breaks down, and phasors</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Calm, deliberate pacing — 19 slides for 50 minutes (~2.6–3 min/slide).

THE ARC (50 minutes):
- Opening (0:00–0:06): Quiet recall from Lecture 2 + today's practical anchor (when does a 15 cm PCB trace stop obeying Kirchhoff's voltage law?).
- Part 1, Fields at a Point (0:06–0:21): Divergence & curl intuition, Video 1 (Curl), divergence & Stokes theorems, step-by-step derivation from integral to differential form, and all four point-form Maxwell equations.
- Part 2, Circuits & Materials (0:21–0:34): Deriving KVL from Faraday's law (from HFCS L1), circuit-to-field correspondence, real dispersive/lossy PCB & shielding materials.
- Part 3, Phasors & Frequency (0:34–0:50): Phasor representation, step-by-step phasor Maxwell equations, conduction vs. displacement crossover frequency, Video 2 (Conduction vs. Displacement), seawater & FR-4 worked check, and summary.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Quiet start · 2 min reflection</span></div>

<div class="eyebrow">Opening · Recall &amp; Practical Question</div>

# When Does Kirchhoff's Voltage Law Stop Working?

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-start">
<div class="flex flex-col gap-4">
<div class="try" text-base>

**Today's engineering question:** A $15\ \text{cm}$ copper trace on a PCB obeys KVL effortlessly at $10\ \text{kHz}$. Why does the exact same trace radiate and fail KVL at $1\ \text{GHz}$?

</div>
<div class="muted" text-base>

In Year-2 EMFT you met point-form Maxwell's equations. Today we use them to derive **exactly where circuit theory stops working** — and why real components and "ground" behave nothing like ideal schematics at RF.

</div>
</div>
<div text-base>
<div class="label">Quick recall from Lecture 2</div>

- What does $\oint_S \vec{B}\cdot d\vec{S} = 0$ tell us about magnetic shielding?
- Why did Maxwell add $\partial\vec{D}/\partial t$ to Ampère's law?

<div v-click="1" class="ans">

Magnetic flux lines always close (cannot be terminated on a foil); $\partial\vec{D}/\partial t$ resolves the charging-capacitor paradox and couples $\vec{E}$ and $\vec{H}$ into waves.

</div>
</div>
</div>

<!--
Clock 0:00 to 0:04 (4 min).
Start quietly. At 10 kHz the free-space wavelength is 30 km, so a 15 cm trace is 0.0005% of a wavelength. At 1 GHz the wavelength is 30 cm — that 15 cm trace is a half-wave dipole! Today we connect Maxwell's point equations directly to that breakdown of lumped circuit theory.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Fields at a Point</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Shrink the box and loop<br><span text="[#E0A82E]">down to a single point.</span>
</h1>

---
part: 1
glow: left
---

<div class="eyebrow">Vector Operators · Physical Meaning</div>

# Divergence and Curl as Local Flux and Circulation

<img :src="'figures/lecture3/div-curl.svg'" class="fig mt-2" style="height: 235px" alt="Left: divergence showing red electric field arrows spreading outward from a point source. Right: curl showing blue magnetic field arrows circulating around a point.">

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
Clock 0:04 to 0:08 (4 min).
Give students the physical definition before Cartesian partial derivatives. Divergence asks: is flux being created or destroyed right here? Curl asks: would a tiny paddle wheel placed right here spin?
-->

---
layout: video
part: 1
video: /videos/part2/P2-15-Curl.mp4
vtitle: Curl as local circulation
---

<div class="eyebrow">Fields at a Point · Video 1 of 2</div>

# Curl as Local Circulation

::right::

<div class="label">What to watch</div>

Place a small test wheel in the field. Around a straight current-carrying wire, the field is circular — yet **outside** the wire the wheel does not spin, because the faster inner push balances the longer outer push!

<div class="label" mt-4>Why it matters</div>

$\nabla\times\vec{H} = \vec{J}$ is non-zero **only where current actually flows**, not in the empty air outside the wire.

<!--
Clock 0:08 to 0:11 (3 min).
Play once quietly. This clears up one of the most persistent misconceptions in electromagnetics: curved field lines do NOT automatically mean non-zero curl!
-->

---
part: 1
glow: right
---

<div class="eyebrow">Two Mathematical Bridges</div>

# Divergence Theorem and Stokes's Theorem

<img :src="'figures/lecture3/theorems.svg'" class="fig mt-3" style="height: 280px" alt="Left: Divergence theorem relating surface flux over closed surface S to volume integral of divergence inside V. Right: Stokes theorem relating circulation around closed contour C to surface integral of curl over open surface S.">

<div class="grid grid-cols-2 gap-10 mt-4 text-center" text-lg>
<div>

$$\oint_S \vec{F}\cdot d\vec{S} = \int_V (\nabla\cdot\vec{F})\,dV$$

</div>
<div>

$$\oint_C \vec{F}\cdot d\vec{l} = \int_S (\nabla\times\vec{F})\cdot d\vec{S}$$

</div>
</div>

<!--
Clock 0:11 to 0:14 (3 min).
Explain the tiling intuition calmly: when you subdivide a volume into tiny cubes (or a surface into tiny loops), flux or circulation across every shared interior wall cancels in opposite directions, leaving only the outer boundary.
-->

---
part: 1
glow: left
clicks: 4
---

<div class="eyebrow">Analytical Tool 1 · Integral Form to Point Form</div>

# Deriving Differential Maxwell's Equations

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

**4. Arbitrary $S$:** integrands match point-by-point (and the exact same step turns Ampère into $\nabla\times\vec{H} = \vec{J} + \partial\vec{D}/\partial t$)

</div>
</div>
</div>

<div class="dcheck mt-2">

**Same physics, sharper microscope:** integral form suits symmetric wires and shields; differential form governs waves, PCB traces, and numerical field solvers (FEM / FDTD).

</div>

<!--
Clock 0:14 to 0:18 (4 min).
Highlight the mathematical elegance: we did NOT invent four new laws. Because V and S are completely arbitrary, the integrands themselves must be equal at every point in space.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Fields at a Point · Complete Set</div>

# Maxwell's Equations in Differential Form

<div class="mt-4">

| Law | Differential (point) form | Physical meaning at a point |
|---|---|---|
| **Gauss (electric)** | $\nabla\cdot\vec{D} = \rho_v$ | Free charge creates local divergence of <span class="efield">$\vec{D}$</span> |
| **Gauss (magnetic)** | $\nabla\cdot\vec{B} = 0$ | <span class="hfield">$\vec{B}$</span> is solenoidal (divergence-free everywhere) |
| **Faraday** | $\nabla\times\vec{E} = -\dfrac{\partial\vec{B}}{\partial t}$ | Time-varying <span class="hfield">$\vec{B}$</span> produces local curl of <span class="efield">$\vec{E}$</span> |
| **Maxwell–Ampère** | $\nabla\times\vec{H} = \vec{J} + \dfrac{\partial\vec{D}}{\partial t}$ | Conduction &amp; displacement currents produce curl of <span class="hfield">$\vec{H}$</span> |

</div>

<div class="say small" mt-6>

In Cartesian coordinates: $\nabla\cdot\vec{F} = \dfrac{\partial F_x}{\partial x} + \dfrac{\partial F_y}{\partial y} + \dfrac{\partial F_z}{\partial z}$, and $\nabla\times\vec{F} = \begin{vmatrix}\hat{x} & \hat{y} & \hat{z} \\ \partial_x & \partial_y & \partial_z \\ F_x & F_y & F_z\end{vmatrix}$.

</div>

<!--
Clock 0:18 to 0:21 (3 min).
Notice a key structural fact for Lecture 4: Faraday and Maxwell-Ampère are two coupled first-order PDEs linking E and H. Setting d/dt = 0 decouples them into electrostatics and magnetostatics.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Circuits &amp; Materials</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Circuit theory is a limit<br><span text="[#E0A82E]">of Maxwell's equations.</span>
</h1>

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Analytical Tool 2 · Bridging Fields and Circuits</div>

# Deriving KVL From Faraday's Law — and Finding Its Limit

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

**2. Stray loop flux $\Phi_m = L_s i$:** any physical loop area encloses magnetic flux — an unavoidable parasitic inductance $L_s$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\ell \ll \lambda \;\implies\; L_s\frac{di}{dt} \to 0 \;\implies\; \sum v = 0 \text{ (KVL)}$$

</div>
<div class="dwhy">

**3. Electrically small limit:** Kirchhoff's voltage law holds *only* when loop dimensions are much smaller than the wavelength $\lambda$

</div>
</div>
<div v-click="4" class="dcheck">

**Answering our opening question ($15\ \text{cm}$ trace):** at $10\ \text{kHz}$, $\lambda = 30\ \text{km}$ ($\ell/\lambda = 5\times 10^{-6}$, lumped KVL is exact). At $1\ \text{GHz}$, $\lambda = 30\ \text{cm}$ ($\ell = \lambda/2$): phase varies along the trace, stray flux dominates, and the trace becomes an antenna.

</div>
</div>

<!--
Clock 0:21 to 0:26 (5 min).
Adapted directly from HFCS Lecture 1! This single derivation answers a question every electrical engineering student quietly wonders: "Is circuit theory wrong?" No — circuit theory is the electrically small (l << lambda) limit of Maxwell's equations. EMC problems appear precisely when fast edges push harmonics past that limit.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Fields &amp; Circuits · Direct Correspondence</div>

# Every Circuit Law Has a Field-Theory Parent

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-4 items-start">
<div class="compact">

| Field relation | Circuit counterpart | Physical role |
|---|---|---|
| $\vec{J}_c = \sigma\vec{E}$ | $i = G\,v_R = v_R/R$ | Ohmic conduction loss |
| $\vec{B} = \mu\vec{H}$ | $\Phi_m = L\,i_L$ | Magnetic energy storage |
| $\vec{D} = \varepsilon\vec{E}$ | $Q = C\,v_C$ | Electric energy storage |
| $\vec{J}_d = \varepsilon\,\partial\vec{E}/\partial t$ | $i_C = C\,dv/dt$ | Displacement / capacitor current |
| $\vec{E}\times\vec{H}^*$ | $V\,I^*$ | Complex electromagnetic power |

</div>
<div text-base>

<div class="label">What changes at high frequency</div>

- **Resistance rises:** skin effect crowds current to the surface (Lecture 5).
- **Wires become inductors:** $1\ \text{cm}$ of straight wire has $\sim 8\text{–}10\ \text{nH}$ ($\sim 6.3\ \Omega$ at $100\ \text{MHz}$).
- **Gaps become capacitors:** displacement current crosses PCB gaps and enclosure seams.

</div>
</div>

<!--
Clock 0:26 to 0:29 (3 min).
Directly ties students' first- and second-year circuit intuition to field theory (from HFCS L1). Mention the rule of thumb "8-10 nH per cm of wire" — EMC engineers use it constantly to estimate lead inductance on decoupling capacitors!
-->

---
part: 2
glow: left
---

<div class="eyebrow">Real-World Hardware · Ott &amp; Sevgi Bench Essentials</div>

# Why Ideal Passives and "Ground" Fail at RF

<div class="grid grid-cols-[1.05fr_1.1fr] gap-9 mt-3 items-start">
<div>
<div class="label">Non-ideal components (Ott §5.1 · Sevgi §4.2)</div>
<div class="compact mt-2">

| Component | Hidden parasitic | Useful ceiling ($f_0$) |
|---|---|---|
| **Straight lead / trace** | $L \approx 8\text{–}10\ \text{nH/cm}$ | $j6\ \Omega/\text{cm}$ at $100\ \text{MHz}$ |
| **Electrolytic cap** | High ESR &amp; winding $L$ | $\sim 100\ \text{kHz}$ (bulk only) |
| **Leaded ceramic cap** | Lead $L \approx 8\text{–}15\ \text{nH}$ | $\sim 20\text{–}50\ \text{MHz}$ |
| **SMD ceramic (0402)** | Body $L \approx 0.4\ \text{nH}$ | $\sim 0.5\text{–}1\ \text{GHz}$ |

</div>
<div class="dcheck mt-1.5" style="font-size: 0.85rem">

**Self-resonance $f_0 = 1/(2\pi\sqrt{LC})$:** above $f_0$, a decoupling capacitor acts as an **inductor** — always place low-$L$ SMD ceramics right next to IC pins.

</div>
</div>
<div>
<div class="label">Ott's four grounding myths (Ott §3.1.7 · Sevgi §4.5)</div>
<div class="mt-2" text-sm>

- **Myth 1 — "Earth is a low-impedance path":** **False.** Soil impedance is orders of magnitude higher than copper.
- **Myth 2 — "Earth is an equipotential":** **False.** Lightning ($10\ \text{kA}/\mu\text{s}$) induces $>100\ \text{kV}$ across metres of ground.
- **Myth 3 — "Wire impedance is set by resistance":** **False.** Inductive reactance $\omega L$ dominates copper above a few kHz.
- **Myth 4 — "Low-noise circuits need earth ground":** **False.** Aircraft, satellites &amp; EVs run fine without earth!

</div>
<div class="lab mt-2.5" style="font-size: 0.85rem">

**EMC definition of ground:** not "0 V everywhere", but a **low-impedance return path** back to the source.

</div>
</div>
</div>

<!--
Clock 0:29 to 0:33 (4 min).
High-impact practical slide directly from Henry Ott (2009) and Levent Sevgi (2017). Students who already took Year-2 EMFT remember this slide for their entire engineering career: capacitors turn into inductors above self-resonance, and "ground" is never an equipotential sink!
-->

---
part: 2
glow: left
---

<div class="eyebrow">Constitutive Relations · Real Materials</div>

# Real EMC Materials Are Lossy and Frequency-Dependent

<div class="compact mt-3">

| Material | $\varepsilon_r$ | $\mu_r$ | $\sigma\ (\text{S/m})$ | Practical EMC role |
|---|---|---|---|---|
| **Air / vacuum** | $1$ | $1$ | $0$ | Reference medium ($\eta_0 \approx 377\ \Omega$) |
| **FR-4 (PCB)** | $4.4$ | $1$ | $\sim 10^{-12}$ ($\tan\delta \approx 0.02$) | Slows wave velocity by $\sqrt{4.4} \approx 2.1\times$; dielectric loss at GHz |
| **Seawater** | $81$ | $1$ | $4$ | Conductor at VLF, lossy dielectric at microwave |
| **Aluminium / Copper** | $1$ | $1$ | $3.5\text{–}5.8\times 10^7$ | High-frequency enclosures, traces, ground planes |
| **Mild steel / Mu-metal** | $1$ | $200\text{–}10^5$ | $\sim 10^6\text{–}10^7$ | Low-frequency magnetic flux diversion (falls with frequency) |

</div>

<div class="dcheck mt-4">

**Real-world nuance (dispersion):** in real substrates and ferrites, $\varepsilon(\omega)$ and $\mu(\omega)$ vary with frequency — causing **dispersion** (different harmonics travel at different speeds, distorting fast digital pulses) and **loss** (complex permittivity $\varepsilon_c$).

</div>

<!--
Clock 0:30 to 0:34 (4 min).
Students often assume epsilon, mu, and sigma are fixed constants. Highlight two practical truths: FR-4 has a loss tangent (~0.02) that attenuates multi-GHz signals, and ferrite/mu-metal permeability drops dramatically above tens of kHz.
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Phasors &amp; Frequency</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Turn time derivatives<br><span text="[#E0A82E]">into complex algebra.</span>
</h1>

---
part: 3
glow: right
---

<div class="eyebrow">Time-Harmonic Fields · Phasors</div>

# Representing Sinusoidal Fields as Phasors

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

Because any periodic waveform (like Lecture 1's trapezoidal clock) is a Fourier sum of sinusoids, solving Maxwell's equations at a single frequency $\omega$ solves them for *all* linear EMC problems.

</div>

<!--
Clock 0:34 to 0:38 (4 min).
Connect phasors directly back to Lecture 1's Fourier spectrum: phasors are not an arbitrary trick for sine waves — via Fourier analysis they unlock every digital clock and transient waveform in a linear medium.
-->

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">Analytical Tool 3 · Maxwell in the Frequency Domain</div>

# Conduction Current Against Displacement Current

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

**3. Dimensionless ratio &amp; crossover frequency $f_x$:** defines whether a material acts as a conductor or a dielectric at frequency $f$

</div>
</div>
<div v-click="4" class="dcheck">

**Worked check — Seawater ($\sigma = 4\ \text{S/m}$, $\varepsilon_r = 81$):** $f_x = \dfrac{4}{2\pi(81)(8.854\times 10^{-12})} \approx \mathbf{890\ \text{MHz}}$. At $20\ \text{kHz}$ (submarine VLF), $\sigma/\omega\varepsilon \approx 4.4\times 10^4$ (**good conductor**); at $10\ \text{GHz}$, $\sigma/\omega\varepsilon \approx 0.09$ (**lossy dielectric**).

</div>
</div>

<!--
Clock 0:38 to 0:44 (6 min).
This derivation is the direct launchpad for Lectures 4 and 5. Emphasise that "conductor" and "dielectric" are NOT fixed labels on a material — they depend on frequency through the dimensionless ratio sigma / (omega epsilon).
-->

---
layout: video
part: 3
video: /videos/part2/P2-18-ConductionDisplacement.mp4
vtitle: Conduction versus displacement current
---

<div class="eyebrow">Phasors &amp; Frequency · Video 2 of 2</div>

# Conduction Versus Displacement Current

::right::

<div class="label">What to watch</div>

As frequency sweeps upward, conduction current $|\vec{J}_c| = \sigma|\vec{E}|$ stays flat while displacement current $|\vec{J}_d| = \omega\varepsilon|\vec{E}|$ climbs linearly — crossing over at $f_x = \sigma/(2\pi\varepsilon)$.

<div class="label" mt-4>EMC takeaway</div>

A material that shields or conducts at $10\ \text{kHz}$ can look completely different at $10\ \text{GHz}$: **always check $\sigma/(\omega\varepsilon)$ at the frequency of interest.**

<!--
Clock 0:44 to 0:46 (2 min).
Play once quietly. The log-log crossover makes the dimensionless ratio immediately visual.
-->

---
part: 3
glow: right
---

<div class="cues"><span class="cue calm">Pause · order-of-magnitude check</span></div>

<div class="eyebrow">Real-World Sanity Check · Three Materials at 100 MHz</div>

# Conductor or Dielectric at 100 MHz?

<div class="compact mt-4">

| Material | $\sigma\ (\text{S/m})$ | $\varepsilon_r$ | Ratio $\sigma / (\omega\varepsilon)$ at $100\ \text{MHz}$ | Behaviour at $100\ \text{MHz}$ |
|---|---|---|---|---|
| **Copper trace** | $5.8\times 10^7$ | $1$ | $1.0\times 10^{10}$ | Overwhelmingly a **good conductor** |
| **Seawater** | $4$ | $81$ | $8.9$ | **Quasi-conductor** (both currents matter) |
| **Teflon / PTFE** | $10^{-15}$ | $2.1$ | $8.6\times 10^{-14}$ | Virtually **lossless dielectric** |

</div>

<div class="muted" text-base mt-6>

**Question for the room:** for copper, at what frequency would $\sigma/(\omega\varepsilon_0)$ finally drop to $1$? *(Check: $f_x \sim 10^{18}\ \text{Hz}$ — well into X-rays! That is why metals stay good conductors across the entire RF and microwave spectrum.)*

</div>

<!--
Clock 0:46 to 0:48 (2 min).
A calm, memorable order-of-magnitude check that bridges directly into Block 3 (Plane Waves, Lossy Media, and Shielding).
-->

---
part: 3
glow: left
---

<div class="eyebrow">Summary</div>

# Four Ideas to Carry Forward

<div class="sum-grid">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

**Divergence and Stokes's theorems** turn integral laws into point-form PDEs ($\nabla\cdot\vec{D}=\rho_v$, $\nabla\cdot\vec{B}=0$, $\nabla\times\vec{E}=-\partial\vec{B}/\partial t$, $\nabla\times\vec{H}=\vec{J}+\partial\vec{D}/\partial t$).

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

**Circuit theory is a low-frequency limit:** Faraday's law yields KVL only when $\ell \ll \lambda$; fast digital harmonics violate that limit on real PCBs.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

**Phasors ($\partial/\partial t \to j\omega$)** convert time-domain PDEs into complex spatial equations at each Fourier harmonic.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

**Material class depends on frequency:** the ratio $\sigma/(\omega\varepsilon)$ separates conductors from dielectrics at crossover $f_x = \sigma/(2\pi\varepsilon)$.

</div></div>
</div>

<p class="say small" mt-4>Next lecture: combining the two curl equations to derive <span class="mark">plane electromagnetic waves</span>.</p>

<div class="reading">

**Further reading — Paul et al. (3rd ed.):** App. A (pp. 683–692), App. B (§B.1–B.4, pp. 694–725), Ch. 1 (§1.2, pp. 9–16), Ch. 5 (§5.3–5.6), Ch. 11 (§11.1, pp. 597–605). &nbsp; **Companions:** **Ott (2009)** §3.1.7, §5.1–5.5; **Sevgi (2017)** §4.2, §4.5.

</div>

<!--
Clock 0:48 to 0:50 (2 min).
Calm close.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam Practice · Section A (8 marks)</span></div>

<div class="eyebrow">Self-Check · Material Classification &amp; Lumped Validity</div>

# Review Question: Wet Soil Across Frequency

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

$$100\ \text{kHz}:\ \frac{\sigma}{\omega\varepsilon} = \frac{f_x}{f} = \mathbf{240}\ (\text{conductor}); \qquad 2.4\ \text{GHz}:\ \frac{f_x}{f} = \mathbf{0.01}\ (\text{dielectric})$$

</div>
<div class="dwhy">

**(b) Shortcut $\sigma/(\omega\varepsilon) = f_x/f$:** fast, error-free exam check! *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Lumped validity:** at $1\ \text{GHz}$ in air, $\lambda = 30\ \text{cm}$, so $\ell/\lambda = 12/30 = 0.4$ (far above $\lambda/10$) — **no**, lumped KVL breaks down and distributed / radiation effects apply *(2 marks)*.

</div>
</div>

<!--
Optional self-check / exam walkthrough slide.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 3</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Plane waves in lossless media</div>

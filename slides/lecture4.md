---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 4: Plane Waves in Lossless Media'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 4: deriving the vector and 1D wave
  equations, proving TEM propagation, intrinsic impedance, phase velocity, and Poynting power flow.
  Hasan T Abbas, University of Glasgow.
block: 3
lectureTag: 'ENG3023 · Lecture 4'
parts: ['The Wave Equation', 'TEM Plane Waves', 'Impedance & Power']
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
exportFilename: ENG3023-Lecture-4-Plane-Waves-Lossless
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Plane Waves, <span>Lossless Media</span></h1>

<div class="cv-sub">Lecture 4: deriving wave propagation, impedance, and power flow</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Calm, deliberate pacing — 19 slides for 50 minutes (~2.6–3 min/slide).

THE ARC (50 minutes):
- Opening (0:00–0:05): Quiet recall + today's real-world anchor (a 100 mW Wi-Fi access point at 2.4 GHz: what are |E| and |H| 3 m away, and how short is the wavelength on an FR-4 PCB?).
- Part 1, The Wave Equation (0:05–0:19): Video 1 (3D Yee leapfrog mutual regeneration), step-by-step vector wave equation derivation (from HFCS L2), and Helmholtz equation.
- Part 2, TEM Plane Waves (0:19–0:33): Spherical vs. plane wave approximation, proving uniform plane waves are transverse (HFCS L2), 1D phasor ODE derivation, forward & backward waves, phase velocity & wavelength on FR-4 (Lab 2 link).
- Part 3, Impedance & Power (0:33–0:50): Step-by-step derivation of intrinsic impedance eta (and backward-wave sign flip), Poynting vector & time-average power, Video 2 (3D Poynting vector), solving the 2.4 GHz Wi-Fi compliance check, and summary.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Quiet start · 2 min reflection</span></div>

<div class="eyebrow">Opening · Recall &amp; Real-World Anchor</div>

# How Strong Is a Wi-Fi Field Three Metres Away?

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-start">
<div class="flex flex-col gap-4">
<div class="try" text-base>

**Today's practical problem:** A $2.4\ \text{GHz}$ Wi-Fi access point radiates $100\ \text{mW}$ isotropically. **What are $|\vec{E}|$ and $|\vec{H}|$ at $r = 3\ \text{m}$ — and how does $|\vec{E}|$ compare with the $3\ \text{V/m}$ residential EMC immunity standard (IEC 61000-4-3)?**

</div>
<div class="muted" text-base>

Building on your Year-2 plane-wave theory, we sharpen the analytical tools — intrinsic impedance $\eta$, **near- vs. far-field wave impedance**, and Poynting flux $\vec{S}$ — and benchmark them against real immunity limits.

</div>
</div>
<div text-base>
<div class="label">Quick recall from Lecture 3</div>

- In phasor form, what do $\partial/\partial t$ and $\partial^2/\partial t^2$ become?
- What is the source-free, lossless Maxwell curl pair?

<div v-click="1" class="ans">

$\partial/\partial t \to j\omega$ and $\partial^2/\partial t^2 \to -\omega^2$; source-free lossless curl pair: $\nabla\times\vec{E} = -\mu\frac{\partial\vec{H}}{\partial t}$ and $\nabla\times\vec{H} = \varepsilon\frac{\partial\vec{E}}{\partial t}$.

</div>
</div>
</div>

<!--
Clock 0:00 to 0:05 (5 min).
Start calmly. Students often have no physical intuition for what "1 V/m" or "3 V/m" corresponds to in everyday wireless devices. Working out the 100 mW Wi-Fi AP gives them a permanent mental benchmark.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · The Wave Equation</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Uncouple two first-order laws<br><span text="[#E0A82E]">into one wave equation.</span>
</h1>

---
layout: video
part: 1
video: /videos/part3/P3-20-LeapfrogWave-Blender.mp4
vtitle: E and H regenerate each other
---

<div class="eyebrow">The Wave Equation · Video 1 of 2</div>

# Mutual Regeneration of $\vec{E}$ and $\vec{H}$

::right::

<div class="label">What to watch</div>

A genuine 1D FDTD simulation of the two curl laws: a spatial slope in <span class="hfield">$\vec{H}$</span> drives a time rate of change in <span class="efield">$\vec{E}$</span>, which in turn drives <span class="hfield">$\vec{H}$</span> a step further on.

<div class="label" mt-4>Why it matters</div>

Neither field can propagate alone — together, Faraday and Maxwell–Ampère carry energy across empty space.

<!--
Clock 0:05 to 0:08 (3 min).
Play once in silence. Mention that this leapfrog update is the exact Yee (FDTD) algorithm inside commercial EMC solvers like CST and Ansys.
-->

---
part: 1
glow: left
clicks: 5
---

<div class="eyebrow">Analytical Tool 1 · Uncoupling Maxwell's Equations</div>

# Deriving the Vector Wave Equation

<div class="muted" text-sm mt-1>

Assume a homogeneous, linear, isotropic, source-free, lossless medium ($\rho_v = 0$, $\vec{J} = 0$, $\sigma = 0$, constant $\mu, \varepsilon$).

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times(\nabla\times\vec{E}) = -\mu\frac{\partial}{\partial t}(\nabla\times\vec{H})$$

</div>
<div class="dwhy">

**1. Take the curl of Faraday's law** to prepare to eliminate $\vec{H}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\nabla\times(\nabla\times\vec{E}) = -\mu\varepsilon\frac{\partial^2\vec{E}}{\partial t^2}$$

</div>
<div class="dwhy">

**2. Substitute Maxwell–Ampère** ($\nabla\times\vec{H} = \varepsilon\,\partial\vec{E}/\partial t$)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\nabla(\underbrace{\nabla\cdot\vec{E}}_{=\,0}) - \nabla^2\vec{E} = -\mu\varepsilon\frac{\partial^2\vec{E}}{\partial t^2}$$

</div>
<div class="dwhy">

**3. Vector identity** $\nabla\times\nabla\times\vec{E} \equiv \nabla(\nabla\cdot\vec{E}) - \nabla^2\vec{E}$, with $\nabla\cdot\vec{E} = 0$

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\nabla^2\vec{E} - \mu\varepsilon\frac{\partial^2\vec{E}}{\partial t^2} = 0 \qquad\left(\text{phasor: }\nabla^2\tilde{\vec{E}} + \beta^2\tilde{\vec{E}} = 0\right)$$

</div>
<div class="dwhy">

**4. Uncoupled 2nd-order wave equation** (and Helmholtz equation with $\beta = \omega\sqrt{\mu\varepsilon}$); $\vec{H}$ obeys the same law

</div>
</div>
<div v-click="5" class="dcheck">

**Speed check:** comparing with $\nabla^2 F - \frac{1}{u^2}\frac{\partial^2 F}{\partial t^2} = 0$ gives $u = \dfrac{1}{\sqrt{\mu\varepsilon}}$. In free space, $c = \dfrac{1}{\sqrt{\mu_0\varepsilon_0}} = \mathbf{2.998\times 10^8\ \text{m/s}}$ — Maxwell predicted the speed of light from two benchtop constants!

</div>
</div>

<!--
Clock 0:08 to 0:15 (7 min).
Adapted from HFCS Lecture 2. Walk unhurriedly through each step: note why we raise the order from 1st-order coupled to 2nd-order uncoupled, and pause at step 3 to highlight where the source-free assumption (div E = 0) enters.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · TEM Plane Waves</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
The simplest solution —<br><span text="[#E0A82E]">and the local shape of every far field.</span>
</h1>

---
part: 2
glow: right
---

<div class="eyebrow">Physical Model · Uniform Plane Waves</div>

# Far From Any Source, Spherical Waves Look Flat

<div class="grid grid-cols-2 gap-8 mt-4 items-center">
<div>
<img :src="'figures/lecture4/plane-spherical.svg'" class="fig" style="height: 225px" alt="Spherical wavefronts spreading from a point source; far away, a small patch looks like flat parallel plane wavefronts.">
<div class="footnote text-center mt-2">

At $r = 3\ \text{m}$ from a $2.4\ \text{GHz}$ antenna ($r = 24\lambda$), the wavefront is locally flat

</div>
</div>
<div>
<img :src="'figures/lecture4/plane-wave.svg'" class="fig" style="height: 225px" alt="Uniform plane wave travelling along +z with red E along x, blue H along y in phase, and gold Poynting vector S = E cross H along +z.">
<div class="footnote text-center mt-2">

Uniform plane wave: fields constant over every transverse $(x,y)$ plane

</div>
</div>
</div>

<div class="say small text-center" mt-5>

A **uniform plane wave** propagating along $\hat{z}$ depends only on $z$ and $t$: $\dfrac{\partial}{\partial x} = \dfrac{\partial}{\partial y} = 0$.

</div>

<!--
Clock 0:15 to 0:19 (4 min).
Justify the plane-wave idealisation explicitly before solving it: no real antenna creates an infinite plane wave, yet at 3 m in an anechoic chamber (or across a microwave receiver dish), a small patch of a spherical wave is indistinguishable from a plane wave.
-->

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Analytical Tool 2 · Transverse Proof &amp; 1D Solution</div>

# Proving Uniform Plane Waves Are Transverse (TEM)

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times\vec{F} \;\longrightarrow\; \hat{z}\times\frac{\partial\vec{F}}{\partial z} \qquad\left(\frac{\partial}{\partial x} = \frac{\partial}{\partial y} = 0\right)$$

</div>
<div class="dwhy">

**1. 1D simplification:** with no $x,y$ variation, $\nabla \to \hat{z}\,\partial/\partial z$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\hat{z}\cdot\!\left(\hat{z}\times\frac{\partial\vec{H}}{\partial z}\right) = 0 = \varepsilon\frac{\partial E_z}{\partial t} \;\implies\; E_z = 0,\; H_z = 0$$

</div>
<div class="dwhy">

**2. Dot with $\hat{z}$:** time-varying longitudinal components vanish — the wave is strictly **TEM** ($\vec{E}\perp\vec{H}\perp\hat{z}$)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\frac{d\tilde{E}_x}{dz} = -j\omega\mu\tilde{H}_y, \qquad \frac{d\tilde{H}_y}{dz} = -j\omega\varepsilon\tilde{E}_x \;\implies\; \frac{d^2\tilde{E}_x}{dz^2} + \beta^2\tilde{E}_x = 0$$

</div>
<div class="dwhy">

**3. Choose $\vec{E} = \hat{x}E_x(z)$:** coupled 1D phasor equations reduce to the 1D Helmholtz ODE ($\beta = \omega\sqrt{\mu\varepsilon}$)

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\tilde{E}_x(z) = \underbrace{E_0^+ e^{-j\beta z}}_{\text{forward } (+z)} + \underbrace{E_0^- e^{+j\beta z}}_{\text{backward } (-z)}$$

</div>
<div class="dwhy">

**4. General solution:** two independent travelling waves (in time: $E_0^+\cos(\omega t - \beta z)$ moves in $+z$)

</div>
</div>
</div>

<!--
Clock 0:19 to 0:25 (6 min).
Directly ported from HFCS Lecture 2! Students love seeing the 1-line proof of WHY E_z = H_z = 0 (dot product with z-hat kills z-hat cross anything) rather than just being told "plane waves are TEM".
-->

---
part: 2
glow: right
---

<div class="eyebrow">Phase Velocity &amp; Wavelength · Real Substrates</div>

# Dielectrics Slow the Wave and Shrink the Wavelength

<div class="grid grid-cols-[1.05fr_1.15fr] gap-8 mt-3 items-center">
<div>
<img :src="'figures/lecture4/snapshots.svg'" class="fig" style="height: 265px" alt="Three snapshots of a travelling cosine wave at t = 0, T/4, and T/2 showing crest advancing at phase velocity u_p and wavelength lambda = 2 pi over beta.">
</div>
<div text-base>

Follow a crest ($\omega t - \beta z = \text{const}$):

$$u_p = \frac{dz}{dt} = \frac{\omega}{\beta} = \frac{1}{\sqrt{\mu\varepsilon}} = \frac{c}{\sqrt{\mu_r\varepsilon_r}}$$

$$\lambda = \frac{2\pi}{\beta} = \frac{u_p}{f} = \frac{\lambda_0}{\sqrt{\mu_r\varepsilon_r}}$$

<div class="dcheck mt-3">

**PCB check ($2.4\ \text{GHz}$ on FR-4, $\varepsilon_r = 4.4$):** in air $\lambda_0 = 12.5\ \text{cm}$; inside FR-4, $u_p = 1.43\times 10^8\ \text{m/s}$ and $\lambda = \mathbf{6.0\ \text{cm}}$ — a $3\ \text{cm}$ trace is already $\lambda/2$!

</div>
<div class="lab mt-2" style="font-size: 0.86rem">

**Lab 2 connection:** you will measure $\lambda$ and $u_p$ on a transmission line and verify dielectric slowing directly.

</div>
</div>
</div>

<!--
Clock 0:25 to 0:30 (5 min).
Tie the formula straight to hardware: dielectric substrates (FR-4, Rogers, coax PTFE) cut wavelength by 1/sqrt(epsilon_r), meaning PCB traces become electrically long — and start acting like antennas or resonators — at HALF the frequency you would expect from free-space wavelength!
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Impedance &amp; Power</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
E and H travel locked<br><span text="[#E0A82E]">in a fixed ratio.</span>
</h1>

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">Analytical Tool 3 · Intrinsic Impedance</div>

# Deriving $\eta = E/H$ — and the Backward-Wave Sign Flip

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\tilde{E}_x^+(z) = E_0^+ e^{-j\beta z} \;\implies\; \frac{d\tilde{E}_x^+}{dz} = -j\beta E_0^+ e^{-j\beta z}$$

</div>
<div class="dwhy">

**1. Differentiate forward wave** and substitute into 1D Faraday's law $d\tilde{E}_x/dz = -j\omega\mu\tilde{H}_y$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\tilde{H}_y^+(z) = \frac{\beta}{\omega\mu}\tilde{E}_x^+(z) = \frac{\tilde{E}_x^+(z)}{\eta}, \qquad \eta \equiv \sqrt{\frac{\mu}{\varepsilon}}$$

</div>
<div class="dwhy">

**2. Solve for $\tilde{H}_y^+$:** $\vec{E}$ and $\vec{H}$ are strictly **in phase** with fixed ratio $\eta$ (units: $(\text{V/m})/(\text{A/m}) = \Omega$)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\tilde{E}_x^-(z) = E_0^- e^{+j\beta z} \;\implies\; \tilde{H}_y^-(z) = -\frac{\tilde{E}_x^-(z)}{\eta}$$

</div>
<div class="dwhy">

**3. Backward-wave check:** $d/dz$ brings down $+j\beta$, reversing $\vec{H}$ so that $\vec{E}\times\vec{H}$ points along $-\hat{z}$!

</div>
</div>
<div v-click="4" class="dcheck">

**Numbers to remember:** free space $\eta_0 = \sqrt{\mu_0/\varepsilon_0} = \mathbf{376.7 \approx 377\ \Omega}$ (or $120\pi\ \Omega$). In FR-4 ($\varepsilon_r = 4.4$), $\eta = 377/\sqrt{4.4} = \mathbf{180\ \Omega}$. That backward-wave minus sign is essential for reflection in Lecture 6!

</div>
</div>

<!--
Clock 0:30 to 0:35 (5 min).
Highlight step 3 carefully: students often forget WHY the reflected magnetic field carries a minus sign in Lecture 6. Seeing it fall naturally out of differentiating e^{+j beta z} — and confirming it physically via E x H pointing in -z — builds real analytical command.
-->

---
part: 3
glow: right
---

<div class="eyebrow">EMC Extension · Beyond Year-2 Plane Waves (Ott §6.1–6.2 · Sevgi §5.5)</div>

# Near-Field vs. Far-Field Wave Impedance $Z_w$

<div class="compact mt-3">

| Region / Source | Wave impedance $Z_w = E/H$ | Physical character | Shielding consequence (preview of L6) |
|---|---|---|---|
| **Far field** ($r \gg \lambda/2\pi$) | $Z_w = \eta_0 = \mathbf{377\ \Omega}$ | Plane wave ($\vec{E}\perp\vec{H}$ in phase) | Standard plane-wave reflection + absorption |
| **Near-field electric dipole** (high-$V$, low-$I$) | $Z_w \approx \dfrac{1}{\omega\varepsilon_0 r} \gg 377\ \Omega$ *(k$\Omega$s)* | <span class="efield">E-field dominant</span> (high-Z source) | Huge mismatch vs. metal $\eta_c \to$ **easy to reflect** |
| **Near-field magnetic loop** (low-$V$, high-$I$) | $Z_w \approx \omega\mu_0 r \ll 377\ \Omega$ *(few $\Omega$)* | <span class="hfield">H-field dominant</span> (low-Z source) | Small mismatch vs. metal $\eta_c \to$ **hard to reflect!** |

</div>

<div class="dcheck mt-4">

**Transition boundary $r = \lambda/(2\pi) \approx 0.16\lambda$:** at $100\ \text{MHz}$ ($\lambda = 3\ \text{m}$), the near field ends at **$48\ \text{cm}$** — so a $3\ \text{m}$ compliance chamber is far-field, whereas PCB-to-enclosure walls ($2\ \text{cm}$ away) are deep in the near field! At $50\ \text{Hz}$ ($\lambda = 6000\ \text{km}$), every lab is permanently near-field.

</div>

<!--
Clock 0:35 to 0:38 (3 min).
This is the exact bridge between Year-2 EMFT ("Z = 377 ohms everywhere") and real EMC engineering (Ott Ch. 6 & Sevgi Fig. 5.32). Students immediately see why a switching supply inductor 2 cm from a shield wall behaves completely differently from a far-field plane wave!
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Pause · right-hand rule check</span></div>

<div class="eyebrow">Conceptual Check · Direction of Travel</div>

# Which Way Does $\vec{H}$ Point for a Backward Wave?

<div class="say small" mt-4>

A uniform plane wave in air travels in the **$-\hat{z}$** direction. At one instant, its electric field points along **$+\hat{x}$**. Which way does its magnetic field $\vec{H}$ point?

</div>

<div class="grid grid-cols-[1fr_1.1fr] gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['+y', '-y', '+z', '-z']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

**Answer: $-\hat{y}$.** Power always flows in the direction of $\vec{E}\times\vec{H}$.

Since $\hat{x}\times(-\hat{y}) = -\hat{z}$, reversing the direction of travel while keeping $\vec{E}$ along $+\hat{x}$ must invert $\vec{H}$.

</div>
</div>

<!--
Clock 0:36 to 0:39 (3 min).
Give a quiet minute for everyone to use their right hand. One physical check that never fails: E cross H always equals the direction of propagation.
-->

---
layout: video
part: 3
video: /videos/part3/P3-24-PoyntingVector-Blender.mp4
vtitle: The Poynting vector
---

<div class="eyebrow">Impedance &amp; Power · Video 2 of 2</div>

# Power Flow: The Poynting Vector

::right::

$$\vec{S}(t) = \vec{E}(t)\times\vec{H}(t) \quad\left[\text{W/m}^2\right]$$

<div class="label" mt-3>What to watch</div>

Both $\vec{E}$ and $\vec{H}$ reverse twice every cycle — yet their cross product $\vec{E}\times\vec{H}$ pulses **strictly forward** along $+\hat{z}$, never reversing.

<div class="label" mt-3>Time-average power density</div>

$$\vec{S}_{\text{av}} = \frac{1}{2}\operatorname{Re}\!\left(\tilde{\vec{E}}\times\tilde{\vec{H}}^*\right) = \hat{z}\,\frac{|E_0|^2}{2\eta}$$

<!--
Clock 0:39 to 0:42 (3 min).
Play once quietly. Compare the formula |E_0|^2 / (2 eta) directly with circuit power V_peak^2 / (2 R) — the exact field-to-circuit correspondence from Lecture 3!
-->

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">Back to Our Wi-Fi Problem · Quantitative Evaluation</div>

# Electric &amp; Magnetic Fields 3 m From a Wi-Fi Access Point

<div class="muted" text-sm mt-1>

Given: $P_t = 100\ \text{mW}$ radiated isotropically at $f = 2.4\ \text{GHz}$; evaluate at compliance distance $r = 3\ \text{m}$ in air ($\eta_0 = 377\ \Omega$).

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$S_{\text{av}} = \frac{P_t}{4\pi r^2} = \frac{0.10\ \text{W}}{4\pi(3\ \text{m})^2} = 8.84\times 10^{-4}\ \text{W/m}^2$$

</div>
<div class="dwhy">

**1. Power spread over sphere of area $4\pi r^2$** (at $3\ \text{m} = 24\lambda$, locally a plane wave)

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$|E_0| = \sqrt{2\eta_0 S_{\text{av}}} = \sqrt{2(377)(8.84\times 10^{-4})} = \mathbf{0.82\ \text{V/m}}$$

</div>
<div class="dwhy">

**2. Invert $S_{\text{av}} = |E_0|^2/(2\eta_0)$:** peak field $0.82\ \text{V/m}$ ($\approx 0.58\ \text{V/m}$ rms)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$|H_0| = \frac{|E_0|}{\eta_0} = \frac{0.82\ \text{V/m}}{377\ \Omega} = \mathbf{2.17\ \text{mA/m}}$$

</div>
<div class="dwhy">

**3. Magnetic field from $\eta_0$:** peak $B_0 = \mu_0 H_0 \approx 2.7\ \text{nT}$

</div>
</div>
<div v-click="4" class="dcheck">

**EMC &amp; Aerospace context:** $0.58\ \text{V/m}$ rms sits below the **$3\ \text{V/m}$** IEC 61000-4-3 residential immunity test (though at $30\ \text{cm}$ it hits $5.8\ \text{V/m}$!). By contrast, aircraft avionics face radar transmitters and are tested under **RTCA DO-160 / HIRF** up to **$100\text{–}200\ \text{V/m}$**!

</div>
</div>

<!--
Clock 0:42 to 0:47 (5 min).
Close the loop on Slide 2! Point out that 1/r scaling of E: moving from 3 m down to 30 cm multiplies E by 10x (and S by 100x), which is why handheld phones held centimetres from unshielded electronics routinely exceed 3 V/m!
-->

---
part: 3
glow: right
---

<div class="eyebrow">Summary</div>

# Four Ideas to Carry Forward

<div class="sum-grid">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

**Wave equation:** taking the curl of Faraday and substituting Maxwell–Ampère yields $\nabla^2\vec{E} - \mu\varepsilon\,\partial^2\vec{E}/\partial t^2 = 0$ with speed $u = 1/\sqrt{\mu\varepsilon}$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

**TEM plane waves:** $\vec{E}\perp\vec{H}\perp\hat{z}$ with $\lambda = \lambda_0/\sqrt{\mu_r\varepsilon_r}$; dielectrics like FR-4 cut wavelength in half.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

**Intrinsic impedance:** $\eta = \sqrt{\mu/\varepsilon} \approx 377\ \Omega$ in air; a backward wave inverts $\vec{H}$ so power flows in $-\hat{z}$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

**Poynting power density:** $S_{\text{av}} = |E_0|^2/(2\eta)$ links transmitter power directly to field strengths in V/m and A/m.

</div></div>
</div>

<div class="say small" mt-4>

Next lecture: adding conductivity $\sigma$ — <span class="mark">lossy media and skin depth</span>.

</div>

<div class="reading">

**Further reading — Paul (2nd ed.):** App. B (§B.5, §B.6.1, §B.6.3, pp. 909–922), Ch. 2 (§2.2.1, §2.2.4). &nbsp; **Companions:** **Ott (2009)** §6.1–6.2 (pp. 238–243: near/far fields &amp; wave impedance); **Sevgi (2017)** §5.5 (pp. 146–148).

</div>

<!--
Clock 0:47 to 0:50 (3 min).
Unhurried close.
-->

---
part: 3
glow: left
clicks: 3
---

<div class="cues"><span class="cue exam">Exam Practice · Section A (8 marks)</span></div>

<div class="eyebrow">Self-Check · Backward Plane Wave in a Dielectric</div>

# Review Question: Fields and Power in a Lossless Substrate

<div class="try mt-3" text-base>

A $1.5\ \text{GHz}$ uniform plane wave propagates in a lossless non-magnetic dielectric ($\varepsilon_r = 9$) with $\vec{E}(z,t) = \hat{x}\,12\cos(\omega t + \beta z)\ \text{V/m}$. Find **(a)** $u_p$, $\lambda$, and $\eta$ *(3 marks)*, **(b)** the magnetic field $\vec{H}(z,t)$ *(3 marks)*, and **(&#99;)** the time-average Poynting vector $\vec{S}_{\text{av}}$ *(2 marks)*.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$u_p = \frac{c}{\sqrt{9}} = \mathbf{1.0\times 10^8\ \text{m/s}}, \quad \lambda = \frac{u_p}{f} = \mathbf{6.67\ \text{cm}}, \quad \eta = \frac{377}{\sqrt{9}} = \mathbf{125.7\ \Omega}$$

</div>
<div class="dwhy">

**(a) Medium properties:** $\sqrt{\varepsilon_r} = 3$ slows $u_p$, shrinks $\lambda$, and lowers $\eta$ *(3 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\vec{H}(z,t) = -\hat{y}\,\frac{12}{125.7}\cos(\omega t + \beta z) = -\hat{y}\,\mathbf{95.5}\cos(\omega t + \beta z)\ \text{mA/m}$$

</div>
<div class="dwhy">

**(b) Direction:** $+\beta z$ means travel in **$-\hat{z}$**; $\hat{x}\times(-\hat{y}) = -\hat{z}$ *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Time-average power:** $\vec{S}_{\text{av}} = -\hat{z}\,\dfrac{|E_0|^2}{2\eta} = -\hat{z}\,\dfrac{144}{2(125.7)} = -\hat{z}\,\mathbf{0.573\ \text{W/m}^2}$ *(2 marks)*. **Examiner's tip:** always check the sign in $(\omega t \pm \beta z)$ before writing the direction of $\vec{H}$ and $\vec{S}_{\text{av}}$.

</div>
</div>

<!--
Optional self-check / exam walkthrough slide.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 4</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Plane waves in lossy media and skin depth</div>

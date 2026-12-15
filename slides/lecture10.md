---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 10: Antennas II — Dipoles, Arrays & Cable Emissions'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 10: half-wave dipoles, directivity
  and gain, two-element array derivation, differential- vs. common-mode cable radiation,
  clamp-on ferrite mitigation, and the Friis link budget.
  Hasan T Abbas, University of Glasgow.
block: 6
lectureTag: 'ENG3023 · Lecture 10'
parts: ['Dipoles & Gain', 'Arrays & Cable Modes', 'Friis & Synthesis']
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
exportFilename: ENG3023-Lecture-10-Antennas-II
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Antennas II: <span>Arrays &amp; Cables</span></h1>

<div class="cv-sub">Lecture 10: half-wave dipoles, pattern multiplication, common-mode emissions, and Friis</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Calm, deliberate pacing — 18 slides for 50 minutes (~2.8 min/slide).

THE ARC (50 minutes):
- Opening (0:00–0:05): Quiet recall + today's EMC anchor (why 20 uA of common-mode current on a 1 m USB cable fails CISPR 32 by +12 dB while 1 mA of differential-mode current passes easily — and how a £0.50 ferrite fixes it).
- Part 1, Dipoles & Gain (0:05–0:16): Half-wave dipole (73 ohms, 2.15 dBi, 78-degree beamwidth) and antenna metrics (directivity, efficiency, gain, effective aperture).
- Part 2, Arrays & Cable Modes (0:16–0:36): Step-by-step Two-Element Array derivation with pattern multiplication & parallel-ray approximation (directly ported from HFCS L7!), Video 1 (3D Two-Element Array), applying the EXACT same array factor to Differential-Mode (alpha = pi, cancels) vs. Common-Mode (alpha = 0, adds) cables, Video 2 (3D Common-Mode Radiation), and solving our 1 m USB cable + clamp-on ferrite calculation!
- Part 3, Friis & Synthesis (0:36–0:50): Deriving the Friis transmission equation + worked 2.4 GHz link budget, Course Capstone (Source · Path · Receptor revisited across all 6 blocks), and final farewell.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Quiet start · 2 min reflection</span></div>

<div class="eyebrow">Opening · Recall &amp; Cable-Radiation Anchor</div>

# Why Does 20 µA Beat 1 mA on a USB Cable?

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-start">
<div class="flex flex-col gap-4">
<div class="try" text-base>

**Today's real EMC puzzle:** A $1\ \text{m}$ USB cable (wire spacing $s = 1\ \text{mm}$) carries **$1\ \text{mA}$** of wanted $100\ \text{MHz}$ differential signal — and passes CISPR 32 effortlessly. Add just **$20\ \mu\text{A}$** ($50\times$ smaller!) of stray common-mode current, and the cable **fails by $+12\ \text{dB}$**!

</div>
<div class="muted" text-base>

Today we derive **two-element antenna arrays** — and discover that the *exact* same phasor-interference equation governs both 5G beam steering and EMC cable radiation.

</div>
</div>
<div text-base>
<div class="label">Quick recall from Lecture 9</div>

- How does a short dipole's far field scale with current $I$, length $\Delta\ell$, and wavelength $\lambda$?
- What $100\ \text{MHz}$ current on a $10\ \text{cm}$ wire reached $40\ \text{dB}\mu\text{V/m}$ at $3\ \text{m}$?

<div v-click="1" class="ans">

$|E_\theta| = \dfrac{60\pi\,I\,\Delta\ell}{\lambda r}\sin\theta$ — proportional to $I\Delta\ell f / r$; just **$48\ \mu\text{A}$** on a $10\ \text{cm}$ wire hit the $100\ \mu\text{V/m}$ CISPR 32 limit.

</div>
</div>
</div>

<!--
Clock 0:00 to 0:05 (5 min).
Start quietly. Framing common-mode vs differential-mode cable radiation as a direct consequence of two-element array theory unifies communications and EMC into one elegant insight.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Dipoles &amp; Gain</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
From an elementary segment<br><span text="[#E0A82E]">to a real resonant antenna.</span>
</h1>

---
part: 1
glow: left
---

<div class="eyebrow">Resonant Wire Antenna · The Half-Wave Dipole</div>

# Integrating Short Elements Along $\ell = \lambda/2$

<img :src="'figures/lecture10/halfwave.svg'" class="fig mt-1" style="height: 210px" alt="Left: centre-fed half-wave dipole with sinusoidal standing-wave current I = I_0 cos(kz). Right: narrower E-plane power pattern (78-degree beamwidth) compared with the 90-degree short dipole.">

<div class="grid grid-cols-2 gap-10 mt-3" text-base>
<div>

Current vanishes at the open wire ends ($I(z) = I_0\cos kz$); summing the retarded potential along $z \in [-\lambda/4, +\lambda/4]$ gives:

$$F(\theta) = \frac{\cos\!\left(\frac{\pi}{2}\cos\theta\right)}{\sin\theta} \qquad(\text{HPBW} = \mathbf{78^\circ})$$

</div>
<div>

- **Input impedance:** $Z_{\text{in}} = \mathbf{73 + j42.5\ \Omega}$ (trim slightly to $\approx 0.48\lambda$ to cancel $+j42.5\ \Omega$ $\Rightarrow$ $73\ \Omega$ resistive, nearly matched to $50\ \Omega$ coax!).
- **Directivity:** $D = \mathbf{1.64}$ ($2.15\ \text{dBi}$), versus $1.5$ for a short dipole.

</div>
</div>

<!--
Clock 0:05 to 0:11 (6 min).
Highlight the practical contrast with Lecture 9: a short wire had R_r = 0.88 ohms (impossible to match efficiently), whereas a resonant half-wave dipole naturally presents 73 ohms — which is also why a 1.5 m cable at 100 MHz (lambda/2!) becomes a devastatingly efficient unintentional EMC emitter!
-->

---
part: 1
glow: right
---

<div class="eyebrow">Antenna Metrics · Standard Datasheet Numbers</div>

# Directivity, Efficiency, Gain, and Effective Area

<div class="compact mt-4">

| Metric | Definition | Physical meaning |
|---|---|---|
| **Directivity $D$** | $D = \dfrac{S_{\text{max}}}{P_{\text{rad}}/(4\pi r^2)} = \dfrac{4\pi}{\Omega_A}$ | How tightly the antenna focuses power compared with an isotropic sphere |
| **Radiation efficiency $e_r$** | $e_r = \dfrac{R_r}{R_r + R_{\text{loss}}}$ | Fraction of input power actually radiated (not lost as copper/dielectric heat) |
| **Gain $G$** | $G = e_r\,D$ (often in **dBi**) | Datasheet figure: focusing $\times$ efficiency (never exceeds $D$!) |
| **Effective aperture $A_e$** | $A_e = \dfrac{\lambda^2}{4\pi}\,G$ | Equivalent collecting area of a receiving antenna (universal for *any* antenna) |

</div>

<div class="dcheck mt-4">

**Real-world intuition:** an antenna is passive — high gain does not create power, it **squeezes** the radiation balloon into a narrower beam (smaller beam solid angle $\Omega_A$), sacrificing coverage in other directions.

</div>

<!--
Clock 0:11 to 0:16 (5 min).
From HFCS Lectures 3 & 8. Emphasise the universal aperture-gain identity A_e = (lambda^2 / 4 pi) G, which feeds straight into the Friis equation in Part 3.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Arrays &amp; Cable Modes</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Two wires side by side:<br><span text="[#E0A82E]">construct or cancel.</span>
</h1>

---
part: 2
glow: left
clicks: 5
---

<div class="eyebrow">Analytical Tool 1 · Two-Element Array Derivation</div>

# Two-Element Array &amp; Pattern Multiplication

<div class="muted" text-sm mt-1>

Two identical elements spaced by $d$ along $\hat{z}$ carry equal-magnitude currents $I_0 e^{+j\alpha/2}$ and $I_0 e^{-j\alpha/2}$.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\vec{E}_{\text{tot}} = \vec{E}_0(\theta)\!\left(\frac{e^{-jk R_1}}{R_1}e^{+j\alpha/2} + \frac{e^{-jk R_2}}{R_2}e^{-j\alpha/2}\right)$$

</div>
<div class="dwhy">

**1. Superposition:** sum the far fields of elements at $+d/2$ and $-d/2$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$R_{1,2} \approx r \mp \frac{d}{2}\cos\theta\ \text{(phase)}, \qquad R_{1,2} \approx r\ \text{(amp.)}$$

</div>
<div class="dwhy">

**2. Far-field parallel rays ($r \gg d$):** keep path difference $\mp\frac{d}{2}\cos\theta$ *only* in the phase

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\vec{E}_{\text{tot}} = \underbrace{\vec{E}_{\text{single}}(r,\theta)}_{\text{Element Factor}} \times \underbrace{2\cos\!\left(\frac{kd\cos\theta + \alpha}{2}\right)}_{\text{Array Factor } AF(\theta)}$$

</div>
<div class="dwhy">

**3. Pattern multiplication:** $e^{+j\psi/2} + e^{-j\psi/2} = 2\cos(\psi/2)$ with $\psi = kd\cos\theta + \alpha$

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$|AF| = \begin{cases} 2\left|\cos\!\left(\tfrac{kd}{2}\cos\theta\right)\right|, & \alpha = 0\ \text{(in phase)} \\[2pt] 2\left|\sin\!\left(\tfrac{kd}{2}\cos\theta\right)\right|, & \alpha = \pi\ \text{(opposite)} \end{cases}$$

</div>
<div class="dwhy">

**4. Two phase regimes:** steer beams with $\alpha$ — or compare common- vs. differential-mode cables!

</div>
</div>
<div v-click="5" class="dcheck">

**EMC insight ($d = s \ll \lambda$):** in-phase ($\alpha=0$, **common mode**) gives $|AF|\approx 2$ (fields **add**); opposite ($\alpha=\pi$, **differential mode**) gives $|AF|\approx ks\cos\theta \ll 1$ (fields **cancel**).

</div>
</div>

<!--
Clock 0:16 to 0:24 (8 min).
Directly ported from HFCS Lecture 7! Pause at step 2 to explain the classic analytical subtlety of antenna theory: why we can drop d/2 in the denominator 1/R (0.1% error) yet MUST keep it in e^{-j k R} (a half-wavelength shift flips the sign by 180 degrees!). Then celebrate step 5 — the exact same array factor explains EMC differential vs common mode!
-->

---
layout: video
part: 2
video: /videos/part6/P6-59-TwoElementArray-Blender.mp4
vtitle: Two-element antenna array
---

<div class="eyebrow">Arrays · Video 1 of 2</div>

# Steering the Beam With Phase $\alpha$

::right::

<div class="label">What to watch</div>

Keeping element spacing $d = \lambda/2$ fixed and varying only the electronic phase shift $\alpha$ swings the main lobe smoothly from **broadside** ($\alpha = 0$) to **end-fire** ($\alpha = \pm\pi$) — with zero moving parts.

<div class="label" mt-4>Real-world systems</div>

This is the physical engine of **5G mmWave beamforming**, **automotive radar**, and **satellite phased arrays**.

<!--
Clock 0:24 to 0:27 (3 min).
Play once quietly.
-->

---
part: 2
glow: right
---

<div class="eyebrow">EMC Application · Differential- vs. Common-Mode Currents</div>

# Every Two-Wire Cable Carries Two Distinct Modes

<img :src="'figures/lecture10/cm-dm.svg'" class="fig mt-1" style="height: 220px" alt="Top: differential-mode equal and opposite currents on two wires whose far fields nearly cancel (scaling as f^2 l s). Bottom: common-mode currents flowing in the same direction returning via stray capacitance whose far fields add (scaling as f l).">

<div class="grid grid-cols-2 gap-10 mt-3" text-base>
<div>

<div class="label">

Differential mode ($\alpha = \pi$, wanted signal)

</div>

$$|E_{\text{DM,max}}| = \frac{120\pi^2\,I_{\text{DM}}\,\ell\,s}{\lambda^2 r} \propto \mathbf{f^2\,\ell\,s}$$

Fields nearly cancel by factor $2\pi s/\lambda \ll 1$.

</div>
<div>

<div class="label text-warm">

Common mode ($\alpha = 0$, stray asymmetry)

</div>

$$|E_{\text{CM,max}}| = \frac{60\pi\,I_{\text{CM}}\,\ell}{\lambda r} \propto \mathbf{f\,\ell}$$

No cancellation — ratio at equal current is $\dfrac{\lambda}{2\pi s}$!

</div>
</div>

<!--
Clock 0:27 to 0:31 (4 min).
Connect the two formulas directly back to the Array Factor on Slide 7: E_DM is simply E_CM multiplied by the out-of-phase array factor k s = 2 pi s / lambda!
-->

---
layout: video
part: 2
video: /videos/part6/P6-60-CommonModeRadiation-Blender.mp4
vtitle: Differential- versus common-mode radiation
---

<div class="eyebrow">Cable Emissions · Video 2 of 2</div>

# Why Common-Mode Currents Dominate Emissions

::right::

<div class="label">What to watch</div>

With equal-and-opposite **differential** currents, red and blue far-field waves overlap out of phase and almost vanish. A tiny **common-mode** current flowing the same way on both wires adds constructively and lights up the room.

<div class="label" mt-4>Where common mode comes from</div>

Ground bounce across PCB return impedance drives the cable shield or wire bundle relative to earth — returning via stray capacitance.

<!--
Clock 0:31 to 0:34 (3 min).
Play once quietly.
-->

---
part: 2
glow: left
clicks: 3
---

<div class="cues"><span class="cue calm">Pause · compliance fix</span></div>

<div class="eyebrow">Answering Our Opening USB Puzzle · Ferrite Mitigation</div>

# 1 mA Differential Passes; 20 µA Common Mode Fails by +12 dB

<div class="muted" text-sm mt-1>

$1\ \text{m}$ USB cable ($s = 1\ \text{mm}$) at $f = 100\ \text{MHz}$ ($\lambda = 3\ \text{m}$), measured at $r = 3\ \text{m}$ against CISPR 32 Class B ($40\ \text{dB}\mu\text{V/m} = 100\ \mu\text{V/m}$).

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$|E_{\text{DM}}| = \frac{120\pi^2(10^{-3})(1)(10^{-3})}{(3)^2(3)} = 43.9\ \mu\text{V/m} = \mathbf{32.8\ \text{dB}\mu\text{V/m}}$$

</div>
<div class="dwhy">

**1. $1\ \text{mA}$ differential mode:** **PASSES** with $7.2\ \text{dB}$ margin (cancellation factor $\lambda/2\pi s = 477\times$!)

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$|E_{\text{CM}}| = \frac{60\pi(20\times 10^{-6})(1)}{(3)(3)} = 419\ \mu\text{V/m} = \mathbf{52.4\ \text{dB}\mu\text{V/m}}$$

</div>
<div class="dwhy">

**2. $20\ \mu\text{A}$ common mode ($50\times$ smaller!):** **FAILS** by **$+12.4\ \text{dB}$**!

</div>
</div>
<div v-click="3" class="dcheck">

**Why a £0.50 clamp-on ferrite fixes it:** wrapping both wires through a ferrite core adds **$Z_{\text{CM}} \approx 300\ \Omega$** to the common-mode loop ($\sim 50\ \Omega$), cutting $I_{\text{CM}}$ by $50/350$ (**$-16.9\ \text{dB}$** $\Rightarrow 35.5\ \text{dB}\mu\text{V/m}$, **PASS!**) — while opposite differential fluxes cancel inside the ferrite, leaving the USB data untouched!

</div>
</div>

<!--
Clock 0:34 to 0:38 (4 min).
Close the loop on Slide 2! Students will never look at the plastic cylinder on their laptop charger or USB cable the same way again — they now know the exact Maxwell + array physics inside it!
-->

---
part: 2
glow: right
---

<div class="eyebrow">Bench Engineering · Ferrite Physics &amp; Diagnostics (Ott §5.7, §18.8 · Sevgi §10.2.3)</div>

# How Ferrites Absorb RF Noise — and Ott's EMC Crash Cart

<div class="grid grid-cols-[1.1fr_1fr] gap-8 mt-3 items-center">
<div>
<img :src="'figures/lecture10/ferrite-impedance.svg'" class="fig" style="height: 245px" alt="Log-log impedance plot of a NiZn ferrite bead from 1 MHz to 1 GHz showing inductive reactance X_L peaking around 15 MHz and resistive loss R dominating from 20 to 300 MHz so RF common-mode energy is dissipated as heat.">
<div class="footnote text-center mt-1">

$Z(f) = R(f) + jX_L(f)$: above $\sim 20\ \text{MHz}$, **NiZn** ferrites are **resistive** — turning CM noise into heat without ringing! (*MnZn* serves $< 5\ \text{MHz}$.)

</div>
</div>
<div>
<div class="label">Ott's precompliance crash cart (§18.8)</div>
<div class="mt-2" text-sm>

- **1. Split-core RF current probe:** clamps around cables to find the worst $I_{\text{CM}}$ offender in minutes.
- **2. Near-field $H$ &amp; $E$ sniffer probes:** pinpoint leaking PCB clocks, regulators, and enclosure seams.
- **3. Clamp-on NiZn ferrites:** looping a cable $N$ times multiplies impedance by **$N^2$** ($2$ turns $\Rightarrow 4\times Z_{\text{CM}}$).
- **4. Conductive copper tape:** seals lid seams during tests to separate chassis leakage from cable radiation.
- **5. SMD decoupling &amp; series-$R$ kit:** trims edge rates ($f_2 = 1/\pi\tau_r$) and bypasses IC pins on the spot.

</div>
</div>
</div>

<!--
Clock 0:38 to 0:41 (3 min).
Two unforgettable real-world engineering takeaways from Ott (2009) and Sevgi (2017): (1) a ferrite bead is NOT a lossless choke at 100 MHz — its real resistance R(f) absorbs noise cleanly as heat; (2) every EMC engineer keeps a "crash cart" of five simple diagnostic items to debug hardware before booking an expensive chamber!
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Friis &amp; Synthesis</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Closing the radio link —<br><span text="[#E0A82E]">and the entire course.</span>
</h1>

---
part: 3
glow: right
clicks: 3
---

<div class="eyebrow">Analytical Tool 2 · Wireless &amp; Interference Link Budget</div>

# Deriving the Friis Transmission Equation

<div class="grid grid-cols-[0.95fr_1.35fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture10/friis.svg'" class="fig" style="height: 195px" alt="Transmitting antenna with power P_t and gain G_t radiating spherical wavefronts to a receiving antenna at distance r with gain G_r and effective aperture A_e.">
<div v-click="3" class="dcheck mt-2.5">

**$2.4\ \text{GHz}$ Wi-Fi link ($r = 100\ \text{m}$, $\lambda = 0.125\ \text{m}$):** $\text{FSPL} = 20\log_{10}\!\left(\frac{4\pi\cdot 100}{0.125}\right) = \mathbf{80.0\ \text{dB}}$. With $P_t = +20\ \text{dBm}$ ($100\ \text{mW}$) and $0\ \text{dBi}$ antennas, $P_r = \mathbf{-60\ \text{dBm}}$ ($1\ \text{nW}$ — still $25\ \text{dB}$ above sensitivity!).

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$S_{\text{av}}(r) = \frac{P_t\,G_t}{4\pi r^2}, \qquad P_r = S_{\text{av}}(r)\,A_e = S_{\text{av}}(r)\,\frac{\lambda^2}{4\pi}G_r$$

</div>
<div class="dwhy">

**1. Power density $\times$ receiver effective area $A_e$** (far field, polarisation- and impedance-matched)

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{P_r}{P_t} = (1-|\Gamma_t|^2)(1-|\Gamma_r|^2)\,G_t G_r\!\left(\frac{\lambda}{4\pi r}\right)^2, \qquad P_r\big|_{\text{dBm}} = P_t + G_t + G_r - \text{FSPL}$$

</div>
<div class="dwhy">

**2. Friis equation (with L8 mismatch factors!):** $\text{FSPL} = 20\log_{10}(4\pi r/\lambda)$ rises $6\ \text{dB}$ per distance doubling!

</div>
</div>
</div>
</div>

<!--
Clock 0:40 to 0:45 (5 min).
Point out that Friis applies equally to wanted links (Wi-Fi, satellites) AND unwanted interference budgets (estimating how much power a mobile transmitter couples into a victim receiver!).
-->

---
part: 3
glow: left
---

<div class="eyebrow">Course Synthesis · Full Circle</div>

# Source, Coupling Path, and Receptor — Now Quantified

<div class="compact mt-2" style="font-size: 0.82rem; line-height: 1.32">

| Block | Core physics &amp; analytical tool | Practical engineering capability |
|---|---|---|
| **1 · EMC** | Trapezoid spectrum ($\operatorname{sinc}^2$), crosstalk TF | Bound harmonics; slow $\tau_r$ ($f_2 = 1/\pi\tau_r$) for CISPR 32 |
| **2 · Maxwell** | Integral/diff. laws, KVL limit, real passives | Derive $M$; spot ground myths &amp; self-resonant caps |
| **3 · Shielding** | Wave eq., $Z_w$, $\delta$, $SE = R+A+B$, cavities | Size shields, 360° glands, honeycomb vents &amp; slots |
| **4 · BVPs** | Boundary conditions, Laplace, images, FDM | Compute coax $C'$, PCB $3h$ rule, avoid ground slots |
| **5 · Smith** | Circle map $\Gamma(z)$, S-params, L-nets, stubs | Match loads ($S_{11} < -10\ \text{dB}$) with SMD or stubs |
| **6 · Antennas** | Retarded $\vec{A}$, $AF$, arrays, ferrites, Friis | Convert $V\to E$, predict $48\ \mu\text{A}$ limits, choke CM |

</div>

<p class="say small text-center" mt-2 style="font-size: 0.96rem">Every EMC failure decomposes into <span class="mark">source, path, and receptor</span> — and you now own the tools for all three.</p>

<div class="reading">

**Further reading — Paul et al. (3rd ed.):** Ch. 5 (§5.8–5.9, pp. 258–264: ferrites), Ch. 7 (§7.2–7.5, §7.8, pp. 332–368, 388–390), Ch. 8 (§8.1, pp. 398–414), Ch. 11 (§11.5). &nbsp; **Companions:** **Ott (2009)** §5.7, §12.3–12.4, §18.8; **Sevgi (2017)** §4.6, §5.2, §10.2.3.

</div>

<!--
Clock 0:45 to 0:50 (5 min).
Unhurried, proud final synthesis tying all 10 lectures back to Lecture 1 Slide 2.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam Practice · Section B (10 marks)</span></div>

<div class="eyebrow">Self-Check · UAV Telemetry Link Budget</div>

# Review Question: 2.4 GHz UAV-to-Ground Friis Link

<div class="try mt-3" text-base>

A UAV transmits $P_t = 250\ \text{mW}$ ($+24\ \text{dBm}$) at $2.4\ \text{GHz}$ ($\lambda = 0.125\ \text{m}$) via a half-wave dipole ($G_t = 2.15\ \text{dBi}$) to a ground-station array ($G_r = 10\ \text{dBi}$) at range $r = 2\ \text{km}$. **(a)** Find the free-space path loss in dB. *(4 marks)* **(b)** Compute $P_r$ in dBm and the fade margin above a $-90\ \text{dBm}$ receiver sensitivity. *(4 marks)* **(&#99;)** How does $P_r$ change if range doubles to $4\ \text{km}$? *(2 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\text{FSPL} = 20\log_{10}\!\left(\frac{4\pi r}{\lambda}\right) = 20\log_{10}\!\left(\frac{4\pi\cdot 2000}{0.125}\right) = \mathbf{106.1\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) Free-space path loss:** check $4\pi r/\lambda = 2.01\times 10^5$ *(4 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$P_r = P_t + G_t + G_r - \text{FSPL} = 24 + 2.15 + 10 - 106.1 = \mathbf{-70.0\ \text{dBm}}$$

</div>
<div class="dwhy">

**(b) Received power:** $20.0\ \text{dB}$ margin above $-90\ \text{dBm}$ sensitivity *(4 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Doubling range ($2 \to 4\ \text{km}$):** since $P_r \propto 1/r^2$, received power drops by $20\log_{10}(2) = \mathbf{6.0\ \text{dB}}$ to $-76.0\ \text{dBm}$ (still $14\ \text{dB}$ margin!) *(2 marks)*. **Examiner's tip:** always keep $r$ and $\lambda$ in metres before taking $20\log_{10}$.

</div>
</div>

<!--
Optional self-check / exam walkthrough slide.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · End of Lectures</div>

<h1 class="cv-title">Thank you. <span>Good luck!</span></h1>

<div class="cv-sub">Tutorials, past papers, handouts, and all 61 animations remain on the course portal</div>

---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 6: Reflection and Shielding'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 6: deriving normal-incidence reflection
  and transmission, TL–EM duality, shielding effectiveness SE = R + A + B, near-field wave
  impedance, and enclosure aperture leakage.
  Hasan T Abbas, University of Glasgow.
block: 3
lectureTag: 'ENG3023 · Lecture 6'
parts: ['Reflection & Duality', 'Shielding Effectiveness', 'Near Fields & Apertures']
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
exportFilename: ENG3023-Lecture-6-Reflection-Shielding
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Reflection &amp; <span>Shielding</span></h1>

<div class="cv-sub">Lecture 6: boundary reflection, shielding effectiveness, and why seams limit real enclosures</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Calm, deliberate pacing — 19 slides for 50 minutes (~2.6–3 min/slide).

THE ARC (50 minutes):
- Opening (0:00–0:05): Quiet recall + today's real-world anchor (why a 1 mm aluminium ECU enclosure with >200 dB solid-wall shielding drops to 14 dB once you cut a 10 cm cooling slot — plus losing phone signal in a lift!).
- Part 1, Reflection & Duality (0:05–0:19): Step-by-step derivation of Gamma and tau from tangential continuity, Video 1 (Reflection & standing waves), special cases, and TL <-> EM Field Theory Duality table (from HFCS L4) linking to Labs 2 & 3.
- Part 2, Shielding Effectiveness (0:19–0:34): Physical anatomy of SE = R + A + B, step-by-step derivation of two-face reflection loss R = 20 log10(eta_0 / 4|eta_s|) and absorption A = 8.69 t/delta, and worked 1 mm aluminium ECU calculation at 1 MHz.
- Part 3, Near Fields & Apertures (0:34–0:50): Near-field wave impedance (electric vs. magnetic sources) & SE across frequency, Video 2 (3D Slot leakage), aperture formula SE_slot = 20 log10(lambda / 2 l_max) + engineering fix (10 cm slot -> array of 1 cm holes), and summary.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Quiet start · 2 min reflection</span></div>

<div class="eyebrow">Opening · Recall &amp; Hardware Paradox</div>

# Why Does a 200 dB Metal Box Fail at 14 dB?

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-start">
<div class="flex flex-col gap-4">
<div class="try" text-base>

**Today's engineering paradox:** A solid **$1\ \text{mm}$ aluminium** automotive ECU enclosure blocks over **$200\ \text{dB}$** of plane-wave energy at $1\ \text{MHz}$. Yet cut a single **$10\ \text{cm}$ cooling slot** and test at $300\ \text{MHz}$, and shielding collapses to **$14\ \text{dB}$**.

</div>
<div class="muted" text-base>

You notice the same physics whenever your mobile signal vanishes inside a metal lift — and returns near the door gap. Today we derive the exact mathematics of both solid shields and apertures.

</div>
</div>
<div text-base>
<div class="label">Quick recall from Lecture 5</div>

- How many decibels of attenuation occur in one skin depth $\delta$?
- What is the intrinsic impedance of copper at $1\ \text{MHz}$ compared with air?

<div v-click="1" class="ans">

$8.69\ \text{dB}$ per skin depth ($20\log_{10} e$); copper's $|\eta_c| \approx 0.37\ \text{m}\Omega$ versus $377\ \Omega$ in air — a million-to-one impedance mismatch!

</div>
</div>
</div>

<!--
Clock 0:00 to 0:05 (5 min).
Start quietly. Combine the everyday elevator-signal hook (from HFCS L1) with the real hardware paradox of an automotive ECU enclosure.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Reflection &amp; Duality</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Impedance mismatch<br><span text="[#E0A82E]">sends the wave back.</span>
</h1>

---
part: 1
glow: left
clicks: 4
---

<div class="eyebrow">Analytical Tool 1 · Normal Incidence Recall → Shielding</div>

# Deriving Reflection $\Gamma$ and Transmission $\tau$

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture6/reflection.svg'" class="fig" style="height: 215px" alt="Normal-incidence plane wave at z = 0 between medium 1 (eta_1) and medium 2 (eta_2), showing incident, reflected (inverted H), and transmitted waves.">
<div v-click="4" class="dcheck mt-2.5">

**Limiting checks:**
- Matched ($\eta_2 = \eta_1$): $\Gamma = 0$, $\tau = 1$ (zero reflection)
- Perfect conductor ($\eta_2 \to 0$): $\Gamma = -1$, $\tau = 0$ (total reflection, $E_{\text{tan}} = 0$)
- Power balance: $|\Gamma|^2 + \frac{\eta_1}{\eta_2}|\tau|^2 = 1$

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$E_{i0} + E_{r0} = E_{t0}, \qquad \frac{E_{i0} - E_{r0}}{\eta_1} = \frac{E_{t0}}{\eta_2}$$

</div>
<div class="dwhy">

**1. Continuity of tangential $\vec{E}$ and $\vec{H}$ at $z = 0$:** minus sign on $H_r$ because it travels in $-\hat{z}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\eta_2(E_{i0} - E_{r0}) = \eta_1(E_{i0} + E_{r0}) \;\implies\; \Gamma \equiv \frac{E_{r0}}{E_{i0}} = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}$$

</div>
<div class="dwhy">

**2. Eliminate $E_{t0}$:** solve directly for the field reflection coefficient $\Gamma$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\tau \equiv \frac{E_{t0}}{E_{i0}} = 1 + \Gamma = \frac{2\eta_2}{\eta_1 + \eta_2}$$

</div>
<div class="dwhy">

**3. Substitute back for $\tau$:** reflected power fraction is $|\Gamma|^2$, transmitted fraction is $1 - |\Gamma|^2$

</div>
</div>
</div>
</div>

<!--
Clock 0:05 to 0:12 (7 min).
Walk calmly through the algebra rather than flashing boxed formulas. Point back to Lecture 4's backward-wave sign flip: without that minus sign in H_r = -E_r/eta_1, you would get the wrong formula!
-->

---
layout: video
part: 1
video: /videos/part3/P3-28-ReflectionBoundary.mp4
vtitle: Reflection at a boundary
---

<div class="eyebrow">Reflection · Video 1 of 2</div>

# Incident Plus Reflected: Standing Waves

::right::

<div class="label">What to watch</div>

A plane wave in air ($\eta_1 = 377\ \Omega$) strikes three interfaces in turn: matched ($\Gamma=0$), glass ($\varepsilon_r=4, \Gamma=-1/3$), and a perfect conductor ($\Gamma=-1$).

<div class="label" mt-4>Look closely</div>

As $|\Gamma|$ rises, the incident and reflected waves interfere to form a **standing-wave envelope** in medium 1 — peaking at $1+|\Gamma|$ and dipping to $1-|\Gamma|$.

<!--
Clock 0:12 to 0:15 (3 min).
Play once quietly. Note that for glass (epsilon_r = 4, eta_2 = 188.5 ohms), Gamma = -1/3 so reflected POWER is |Gamma|^2 = 1/9 (~11%), not 1/3!
-->

---
part: 1
glow: right
---

<div class="eyebrow">Unifying Framework · Directly Connecting Labs 2 &amp; 3</div>

# Plane Waves and Transmission Lines Obey the Same Algebra

<div class="compact mt-4">

| Quantity | Uniform Plane Wave (Medium $1 \to 2$) | Transmission Line (Line $Z_0 \to$ Load $Z_L$) |
|---|---|---|
| **Transverse fields / variables** | Electric $E_x$, Magnetic $H_y$ | Voltage $V$, Current $I$ |
| **Characteristic impedance** | $\eta_1 = \sqrt{\mu_1/\varepsilon_1}$, $\;\eta_2$ | $Z_0 = \sqrt{L'/C'}$, $\;Z_L$ |
| **Reflection coefficient** | $\Gamma = \dfrac{\eta_2 - \eta_1}{\eta_2 + \eta_1}$ | $\Gamma_L = \dfrac{Z_L - Z_0}{Z_L + Z_0}$ (VNA $S_{11}$) |
| **Transmission coefficient** | $\tau = \dfrac{2\eta_2}{\eta_1 + \eta_2} = 1 + \Gamma$ | $T = \dfrac{2Z_L}{Z_0 + Z_L} = 1 + \Gamma_L$ |
| **Standing wave in region 1** | $E_1 = E_0 e^{-j\beta_1 z}(1 + \Gamma e^{+j2\beta_1 z})$ | $V_1 = V_0 e^{-j\beta z}(1 + \Gamma_L e^{+j2\beta z})$ |

</div>

<div class="lab mt-4">

**Labs 2 &amp; 3 connection:** every reflection you observe on the VNA ($S_{11}$) and oscilloscope step-response bench uses this exact duality — replace $(\eta_1, \eta_2)$ by $(Z_0, Z_L)$.

</div>

<!--
Clock 0:15 to 0:19 (4 min).
Directly adapted from HFCS Lecture 4 (with corrected signs!). This table saves students huge cognitive load: they realise shielding reflection (Lecture 6), transmission-line labs (Labs 2 & 3), and the Smith Chart (Lecture 8) are literally one mathematical structure.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Shielding Effectiveness</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Three hundred ohms<br><span text="[#E0A82E]">against half a milliohm.</span>
</h1>

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Analytical Tool 2 · Solid Metal Shield</div>

# Deriving $SE = R + A + B$ Across Two Faces

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture6/shield.svg'" class="fig" style="height: 200px" alt="Metal shield of thickness t and impedance eta_s in air showing reflection at entry face (R), exponential absorption across thickness (A), and internal re-reflections (B).">
<div v-click="4" class="dcheck mt-2">

**Scaling &amp; re-reflections ($SE = R + A + B$):**
- $R$ falls $10\ \text{dB/dec}$ ($|\eta_s|\propto\sqrt{f}$); $A$ climbs with $\sqrt{f}$ ($t/\delta$).
- $B = 20\log_{10}|1 - q^2 e^{-2\gamma t}| \le 0$ is negligible once $A \gtrsim 10\ \text{dB}$.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\tau_1 = \frac{2\eta_s}{\eta_0 + \eta_s} \approx \frac{2\eta_s}{\eta_0}, \qquad \tau_2 = \frac{2\eta_0}{\eta_0 + \eta_s} \approx 2$$

</div>
<div class="dwhy">

**1. Two faces ($|\eta_s| \ll \eta_0$):** tiny fraction enters face 1; field **doubles** at exit face 2

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{E_t}{E_i} \approx \tau_1\tau_2\,e^{-t/\delta} \approx \frac{4\eta_s}{\eta_0}\,e^{-t/\delta}$$

</div>
<div class="dwhy">

**2. Multiply both faces + internal decay** (for thickness $t \gtrsim \delta$)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$SE = 20\log_{10}\!\left|\frac{E_i}{E_t}\right| = \underbrace{20\log_{10}\frac{\eta_0}{4|\eta_s|}}_{R\ (\text{reflection})} + \underbrace{8.686\,\frac{t}{\delta}}_{A\ (\text{absorption})}$$

</div>
<div class="dwhy">

**3. Convert to decibels:** reflection and absorption separate cleanly into additive terms

</div>
</div>
</div>
</div>

<!--
Clock 0:19 to 0:27 (8 min).
Take your time here — students are always surprised by tau_2 ~ 2 (why does the electric field DOUBLE as it leaves metal into air? Because the exit face looks like an open circuit, Gamma_2 ~ +1, so 1 + Gamma_2 ~ 2!). That explains the factor of 4 in R = 20 log10(eta_0 / 4 |eta_s|).
-->

---
part: 2
glow: right
clicks: 3
---

<div class="eyebrow">Worked Hardware Calculation · 1 mm Aluminium ECU Box</div>

# Solid-Wall Shielding of Our Automotive Enclosure

<div class="muted" text-base mt-1>

Evaluate a solid $t = 1\ \text{mm}$ aluminium wall ($\sigma = 3.5\times 10^7\ \text{S/m}$, $\mu_r = 1$) for a plane wave at $f = 1\ \text{MHz}$.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\delta = \frac{1}{\sqrt{\pi(10^6)(4\pi\times 10^{-7})(3.5\times 10^7)}} = \mathbf{85.1\ \mu\text{m}}, \qquad |\eta_s| = \frac{\sqrt{2}}{\sigma\delta} = \mathbf{0.475\ \text{m}\Omega}$$

</div>
<div class="dwhy">

**1. Material parameters at $1\ \text{MHz}$:** wall is $t/\delta = 11.8$ skin depths thick

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$R = 20\log_{10}\!\left(\frac{377}{4 \times 4.75\times 10^{-4}}\right) = \mathbf{106\ \text{dB}}, \qquad A = 8.686\left(\frac{1000}{85.1}\right) = \mathbf{102\ \text{dB}}$$

</div>
<div class="dwhy">

**2. Compute $R$ and $A$:** since $A = 102\ \text{dB} \gg 10\ \text{dB}$, multiple-reflection correction $B \approx 0\ \text{dB}$

</div>
</div>
<div v-click="3" class="dcheck">

**Solid-wall total:** $SE = 106 + 102 + 0 = \mathbf{208\ \text{dB}}$! By contrast, a modern **CFRP carbon-fibre aircraft fuselage** ($\sigma \sim 2\times 10^4\ \text{S/m}$, $\delta \approx 3.6\ \text{mm}$ at $1\ \text{MHz}$) needs embedded copper mesh for lightning/HIRF shielding — and *every* enclosure is limited by **near-field magnetism** and **seams/apertures**.

</div>
</div>

<!--
Clock 0:27 to 0:32 (5 min).
Pause on that astonishing number (208 dB) and ask: if solid aluminium is already 208 dB, why do EMC engineers spend so much money on gaskets, fingerstock, and enclosure design? That sets up Part 3!
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Near Fields &amp; Apertures</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Two realities that break<br><span text="[#E0A82E]">the solid-wall ideal.</span>
</h1>

---
part: 3
glow: left
---

<div class="eyebrow">Reality 1 · Near-Field Wave Impedance</div>

# Low-Frequency Magnetic Sources Bypass Reflection Loss

<div class="grid grid-cols-2 gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture6/wave-impedance.svg'" class="fig" style="height: 225px" alt="Wave impedance Z_w against r/lambda: electric sources start high (thousands of ohms) and fall to 377 ohms; magnetic sources start very low (ohms) and rise to 377 ohms.">
<div class="footnote text-center mt-1">

Near a magnetic loop ($r \ll \lambda/2\pi$), $Z_w \approx \omega\mu_0 r \ll 377\ \Omega$

</div>
</div>
<div>
<img :src="'figures/lecture6/se-plot.svg'" class="fig" style="height: 225px" alt="Shielding effectiveness of 0.5 mm copper from 100 Hz to 1 MHz: plane-wave SE stays above 135 dB, whereas near-field magnetic SE collapses to 6 dB at 100 Hz.">
<div class="footnote text-center mt-1">

$0.5\ \text{mm}$ copper: $135\ \text{dB}$ for plane waves, only **$6\ \text{dB}$** for a $100\ \text{Hz}$ magnetic loop!

</div>
</div>
</div>

<div class="say small text-center" mt-2.5>

Replace $\eta_0$ by $Z_w$ in $R = 20\log_{10}\frac{Z_w}{4|\eta_s|}$: when $Z_w$ is tiny, reflection collapses — use **high-$\mu_r$ steel** to divert magnetic flux (and maximise $A \propto \sqrt{\mu_r}$).

</div>

<!--
Clock 0:32 to 0:38 (6 min).
Connect directly back to Lecture 2's Gauss law for magnetism: now students see the quantitative curve showing WHY 0.5 mm copper drops to 6 dB at 100 Hz against a nearby transformer or motor coil!
-->

---
layout: video
part: 3
video: /videos/part3/P3-32-SlotLeakage-Blender.mp4
vtitle: A slot acts as an antenna
---

<div class="eyebrow">Reality 2 · Video 2 of 2</div>

# A Slot Cuts Shield Currents — and Radiates

::right::

<div class="label">What to watch</div>

Induced surface currents on a metal enclosure must detour around a slot, building a voltage across its edges — turning the gap into a **slot antenna**.

<div class="label" mt-4>Worst case</div>

When the longest slot dimension $\ell_{\text{max}}$ reaches **$\lambda/2$**, the slot resonates and shielding drops to **$0\ \text{dB}$** (it can even amplify fields locally!).

<!--
Clock 0:38 to 0:41 (3 min).
Play once quietly. Emphasise that it is the LONGEST linear dimension (seam length), NOT the area of the hole, that destroys shielding!
-->

---
part: 3
glow: right
clicks: 2
---

<div class="cues"><span class="cue calm">Pause · enclosure redesign</span></div>

<div class="eyebrow">Closing Our Opening Paradox · Aperture Budget</div>

# Why the 10 cm Slot Drops 208 dB to 14 dB — and How to Fix It

<div class="grid grid-cols-[1.1fr_1fr] gap-10 mt-4 items-start">
<div text-base>

For a single slot of maximum length $\ell_{\text{max}} < \lambda/2$:

$$SE_{\text{slot}} \approx 20\log_{10}\!\left(\frac{\lambda}{2\,\ell_{\text{max}}}\right)\ \text{dB}$$

For $n$ identical holes within $\lambda/2$ of each other (same total area, each of length $\ell$):

$$SE_{n\ \text{holes}} \approx 20\log_{10}\!\left(\frac{\lambda}{2\ell}\right) - 10\log_{10}(n)$$

</div>
<div class="flex flex-col gap-3">
<div v-click="1" class="try" text-base>

**1. Single $10\ \text{cm}$ cooling slot at $300\ \text{MHz}$ ($\lambda = 1\ \text{m}$):**

$$SE_{\text{slot}} = 20\log_{10}\!\left(\frac{1.0}{2 \times 0.10}\right) = 20\log_{10}(5) = \mathbf{14\ \text{dB}}$$

The $208\ \text{dB}$ aluminium wall is completely bypassed!

</div>
<div v-click="2" class="dcheck" style="margin-top: 0">

**2. Practical fix — replace with ten $1\ \text{cm}$ round holes** (or add conductive gasket screws every $1\ \text{cm}$):

$$SE = 20\log_{10}(50) - 10\log_{10}(10) = 34 - 10 = \mathbf{24\ \text{dB}}$$

*(And a $5\ \text{mm}$ honeycomb vent waveguide pushes it past **$60\ \text{dB}$** while keeping airflow!)*

</div>
</div>
</div>

<!--
Clock 0:41 to 0:44 (3 min).
Close the loop on Slide 2! Students walk away with a priceless real-world EMC rule: split every long slot into small perforations, place lid-fastener screws at <= lambda/20 spacing, and filter every cable that crosses the shield boundary.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Reality 3 · Cables Crossing the Shield (Ott §2.11, §2.15 · Sevgi §10.4.1)</div>

# Cable Shield Terminations: Pigtails vs. 360° Glands

<div class="grid grid-cols-[1.15fr_1fr] gap-8 mt-3 items-center">
<div>
<img :src="'figures/lecture6/pigtail-gland.svg'" class="fig" style="height: 270px" alt="Comparison of a poor pigtail cable shield termination concentrating shield current onto a single inductive wire versus a 360-degree circumferential coaxial gland bonding uniformly to the enclosure bulkhead.">
</div>
<div text-base>

<div class="label">

Transfer impedance $Z_T$ (shield quality)

</div>

$$Z_T \equiv \frac{V_{\text{inner}}}{\ell\,I_{\text{shield}}}\quad\left[\text{m}\Omega/\text{m}\right]$$

- **Lower $Z_T$ = better shield:** braided shields leak above $\sim 1\ \text{MHz}$ as weave inductance rises; **foil + braid** keeps $Z_T$ low to GHz.
- **Why pigtails fail (Ott §2.15.1):** bunching a braid into a $2\ \text{cm}$ wire adds $\sim 20\ \text{nH}$ ($12\ \Omega$ at $100\ \text{MHz}$) and breaks circumferential current symmetry — turning the cable into an antenna!
- **Golden rule:** always terminate cable shields **360°** around the perimeter right at the enclosure bulkhead (BNC/N connector or EMC cable gland).

</div>
</div>

<!--
Clock 0:44 to 0:46 (2 min).
One of Henry Ott's most famous practical lessons: "Most shielded cable problems are the result of improper shield terminations." Never let a cable shield enter a metal box via a pigtail!
-->

---
part: 3
glow: right
---

<div class="eyebrow">Real Enclosures · Vents, Gaskets &amp; Cavity Resonance (Ott §6.11–6.17 · Sevgi §10.3)</div>

# Waveguide Vents, Gaskets, and Negative Shielding

<div class="grid grid-cols-2 gap-8 mt-3 items-start">
<div>
<div class="label">Waveguide-below-cutoff vents &amp; gaskets (Ott §6.11–6.12)</div>
<div text-sm mt-2>

Turn a cooling hole into a short tube of width $w$ and depth $d$ operating far below cutoff ($f \ll f_c = c/2w$):

$$A_{\text{rect}} \approx 27.3\,\frac{d}{w}\ \text{dB}, \qquad A_{\text{circ}} \approx 32\,\frac{d}{D}\ \text{dB}$$

- A **honeycomb vent** with depth $d = 3w$ delivers **$> 80\ \text{dB}$** while passing full cooling airflow!
- **Conductive gaskets &amp; corrosion:** compress seams with fingerstock/elastomer gaskets — and match electrochemical potentials (bare copper on aluminium corrodes in humid aerospace/marine service, creating an insulating seam!).

</div>
</div>
<div>
<div class="label text-warm">Cavity resonance &amp; negative SE (Ott §6.17 · Sevgi §7.3)</div>
<div text-sm mt-2>

A closed metal box $(l \times h \times w)$ is a **cavity resonator** with resonant frequencies:

$$f_{kmn} = 150\sqrt{\left(\frac{k}{l}\right)^2 + \left(\frac{m}{h}\right)^2 + \left(\frac{n}{w}\right)^2}\ \text{MHz}$$

- **Example ($30\times 20\times 10\ \text{cm}$ box):** lowest mode ($k=1,m=1,n=0$) resonates at **$901\ \text{MHz}$**!
- At resonance, internal standing waves can **amplify fields by $20\text{–}40\ \text{dB}$** — producing **negative shielding effectiveness**! Fix by damping with RF absorber foam or adding internal partitions.

</div>
</div>
</div>

<!--
Clock 0:46 to 0:48 (2 min).
Year-2 EMFT never warns students that a shielded metal box can actually AMPLIFY internal noise at its cavity modes (negative SE in Sevgi Fig. 10.18). Paired with honeycomb vents and galvanic corrosion, this gives students true senior-level EMC enclosure mastery.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Summary</div>

# Four Ideas to Carry Forward

<div class="sum-grid">
  <div class="numrow"><span class="big-number text-gradient" text-3xl>1</span><div text-base>

**Boundary reflection:** $\Gamma = (\eta_2-\eta_1)/(\eta_2+\eta_1)$ and $\tau = 1+\Gamma$ — identical algebra to transmission lines ($Z_0, Z_L$) in Labs 2 &amp; 3.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-3xl>2</span><div text-base>

**Solid metal shield:** $SE = R + A + B$ with $R = 20\log_{10}(\eta_0/4|\eta_s|)$ and $A = 8.69\,(t/\delta)\ \text{dB}$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-3xl>3</span><div text-base>

**Low-frequency magnetic fields** have tiny wave impedance $Z_w \ll 377\ \Omega$, collapsing reflection — use high-$\mu_r$ ferrous shields.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-3xl>4</span><div text-base>

**Real enclosures are limited by seams and cables:** $SE_{\text{slot}} \approx 20\log_{10}(\lambda/2\ell_{\text{max}})$; replace long slots with arrays of small holes.

</div></div>
</div>

<p class="say small" mt-2.5>Next: <span class="mark">Tutorial 1</span> on plane waves &amp; shielding, then <span class="mark">Block 4: Boundary Value Problems</span>.</p>

<div class="reading">

**Further reading — Paul (2nd ed.):** Ch. 7 (§7.6.2), Ch. 10 (§10.1–10.5, pp. 713–750). &nbsp; **Companions:** **Ott (2009)** §2.15 (pp. 84–94: pigtails), §6.10–6.17 (pp. 267–296: vents, gaskets &amp; cavities); **Sevgi (2017)** §7.3, §10.3–10.4.

</div>

<!--
Clock 0:47 to 0:50 (3 min).
Calm finish to Block 3.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam Practice · Section B (10 marks)</span></div>

<div class="eyebrow">Self-Check · Solid Shield vs. Lid Seam</div>

# Review Question: 0.5 mm Copper Box With a 5 cm Seam

<div class="try mt-3" text-base>

A $t = 0.5\ \text{mm}$ copper enclosure ($\sigma = 5.8\times 10^7\ \text{S/m}$) has $\delta = 66\ \mu\text{m}$ and $|\eta_s| = 0.37\ \text{m}\Omega$ at $1\ \text{MHz}$. **(a)** Compute the solid-wall plane-wave $SE = R + A + B$ at $1\ \text{MHz}$. *(5 marks)* **(b)** A $5\ \text{cm}$ gasketless lid seam is tested at $600\ \text{MHz}$ ($\lambda = 50\ \text{cm}$): find $SE_{\text{slot}}$, and recalculate if screws divide it into five $1\ \text{cm}$ gaps. *(5 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$R = 20\log_{10}\!\left(\frac{377}{4\times 3.7\times 10^{-4}}\right) = \mathbf{108\ \text{dB}}, \quad A = 8.686\,\frac{500}{66} = \mathbf{65.8\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) Solid wall ($1\ \text{MHz}$):** $A \gg 10\ \text{dB} \Rightarrow B \approx 0$; total $SE = \mathbf{174\ \text{dB}}$ *(5 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$SE_{\text{slot}} = 20\log_{10}\!\left(\frac{50\ \text{cm}}{2\times 5\ \text{cm}}\right) = 20\log_{10}(5) = \mathbf{14.0\ \text{dB}}$$

</div>
<div class="dwhy">

**(b) Single $5\ \text{cm}$ seam at $600\ \text{MHz}$:** collapses shielding to $14\ \text{dB}$ *(2 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**Five $1\ \text{cm}$ gaps:** $SE = 20\log_{10}\!\left(\dfrac{50}{2\times 1}\right) - 10\log_{10}(5) = 28.0 - 7.0 = \mathbf{21.0\ \text{dB}}$ *(3 marks)*. **Examiner's tip:** always state explicitly *why* you set $B \approx 0$ ($A \gtrsim 10\ \text{dB}$) to earn the full method mark.

</div>
</div>

<!--
Optional self-check / exam walkthrough slide.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 6</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Tutorial 1 &amp; Block 4 — Boundary value problems</div>

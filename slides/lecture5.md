---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 5: Lossy Media and Skin Depth'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 5: deriving the complex propagation
  constant, loss tangent, good-conductor skin depth, and practical PCB/shielding/submarine cases.
  Hasan T Abbas, University of Glasgow.
block: 3
lectureTag: 'ENG3023 · Lecture 5'
parts: ['Complex Propagation', 'Media Classes', 'Skin Depth in Practice']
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
exportFilename: ENG3023-Lecture-5-Lossy-Media-Skin-Depth
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Lossy Media &amp; <span>Skin Depth</span></h1>

<div class="cv-sub">Lecture 5: attenuation, complex impedance, and how deep fields penetrate copper</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Calm, deliberate pacing — 19 slides for 50 minutes (~2.6–3 min/slide).

THE ARC (50 minutes):
- Opening (0:00–0:05): Quiet recall + today's real-world anchor (why standard 35 um PCB copper is "thin" at 100 kHz yet "thick" at 100 MHz, and why submarines need 20 kHz VLF).
- Part 1, Complex Propagation (0:05–0:19): Step-by-step derivation of gamma = alpha + j beta and complex eta from lossy Maxwell equations, Video 1 (3D decaying helix), and physical interpretation of alpha (Np/m -> dB/m).
- Part 2, Media Classes (0:19–0:31): Physical origins of loss (conduction + polarisation, from HFCS L2), loss tangent tan(delta) = sigma/(omega epsilon), clean comparison across good dielectrics, quasi-conductors, and good conductors, plus quiet seawater check.
- Part 3, Skin Depth in Practice (0:31–0:50): Step-by-step derivation of skin depth delta and conductor impedance eta_c (including the 45-degree phase lag), Video 2 (Skin depth in copper), worked engineering table (35 um PCB foil, silver plating, 20 kHz submarine depth), and summary.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Quiet start · 2 min reflection</span></div>

<div class="eyebrow">Opening · Recall &amp; Practical Anchor</div>

# Why Does a 35 µm PCB Trace Change Behaviour With Frequency?

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-start">
<div class="flex flex-col gap-4">
<div class="try" text-base>

**Year-2 EMFT vs. EMC reality:** textbook EMFT often treats metals as impenetrable PECs ($\sigma\to\infty$). In EMC, finite conductivity governs trace loss, shield absorption, and submarine communications:
1. Standard $1\ \text{oz}$ PCB copper is **$35\ \mu\text{m}$** thick — why does DC use the full wire while $100\ \text{MHz}$ crowds into the top **$6.6\ \mu\text{m}$**?
2. Why can a submerged submarine receive **$20\ \text{kHz}$ VLF** through seawater, yet lose $100\ \text{MHz}$ FM within centimetres?

</div>
</div>
<div text-base>
<div class="label">Quick recall from Lectures 3 &amp; 4</div>

- What dimensionless ratio separates conductors from dielectrics?
- In a lossless medium ($\sigma = 0$), what are $\beta$ and $\eta$?

<div v-click="1" class="ans">

Ratio $\sigma/(\omega\varepsilon)$; in a lossless medium, $\beta = \omega\sqrt{\mu\varepsilon}$ and $\eta = \sqrt{\mu/\varepsilon}$ (purely real — no attenuation). Today we turn $\sigma > 0$ on.

</div>
</div>
</div>

<!--
Clock 0:00 to 0:05 (5 min).
Start quietly. Both questions — PCB trace resistance/shielding and submarine communications — are governed by the exact same formula we will derive today: skin depth.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Complex Propagation</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Conductivity turns β<br><span text="[#E0A82E]">into a complex number γ.</span>
</h1>

---
part: 1
glow: left
clicks: 5
---

<div class="eyebrow">Analytical Tool 1 · Plane Waves With Conductivity</div>

# Deriving the Complex Propagation Constant $\gamma$

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times\tilde{\vec{E}} = -j\omega\mu\tilde{\vec{H}}, \qquad \nabla\times\tilde{\vec{H}} = (\sigma + j\omega\varepsilon)\tilde{\vec{E}}$$

</div>
<div class="dwhy">

**1. Lossy curl pair:** conduction current $\sigma\tilde{\vec{E}}$ now sits alongside displacement current $j\omega\varepsilon\tilde{\vec{E}}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{d^2\tilde{E}_x}{dz^2} - \gamma^2\tilde{E}_x = 0, \qquad \gamma \equiv \sqrt{j\omega\mu(\sigma + j\omega\varepsilon)} = \alpha + j\beta$$

</div>
<div class="dwhy">

**2. Eliminate $\tilde{H}_y$ (same move as Lecture 4):** replace $j\omega\varepsilon \to \sigma + j\omega\varepsilon$ everywhere!

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\tilde{E}_x(z) = E_0 e^{-\gamma z} = E_0 e^{-\alpha z} e^{-j\beta z}$$

</div>
<div class="dwhy">

**3. Forward wave:** $\alpha\ [\text{Np/m}]$ decays amplitude; $\beta\ [\text{rad/m}]$ advances phase

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\eta_c = \frac{\tilde{E}_x}{\tilde{H}_y} = \sqrt{\frac{j\omega\mu}{\sigma + j\omega\varepsilon}} = |\eta_c|\,e^{j\theta_\eta}$$

</div>
<div class="dwhy">

**4. Complex intrinsic impedance:** $\vec{H}$ now lags $\vec{E}$ by angle $\theta_\eta \in [0^\circ, 45^\circ]$

</div>
</div>
<div v-click="5" class="dcheck">

**Lossless sanity check ($\sigma = 0$):** $\gamma = \sqrt{(j\omega)^2\mu\varepsilon} = j\omega\sqrt{\mu\varepsilon}$ ($\alpha = 0$), and $\eta_c = \sqrt{\mu/\varepsilon}$ ($\theta_\eta = 0^\circ$) — recovering Lecture 4 identically!

</div>
</div>

<!--
Clock 0:05 to 0:12 (7 min).
Point out the unifying analytical shortcut: you do NOT have to re-derive everything from scratch for lossy media — replacing permittivity epsilon by the complex permittivity epsilon_c = epsilon - j sigma/omega (i.e. j omega epsilon -> sigma + j omega epsilon) automatically generates every lossy formula!
-->

---
layout: video
part: 1
video: /videos/part3/P3-25-PropagationSpiral-Blender.mp4
vtitle: Complex propagation constant as a helix
---

<div class="eyebrow">Complex Propagation · Video 1 of 2</div>

# $e^{-\gamma z} = e^{-\alpha z} e^{-j\beta z}$ as a Shrinking Helix

::right::

<div class="label">What to watch</div>

In the complex plane, $e^{-j\beta z}$ winds around a circle once per wavelength $\lambda = 2\pi/\beta$, while $e^{-\alpha z}$ pulls the radius exponentially inward toward zero.

<div class="label" mt-4>Real-world waveform</div>

$$E_x(z,t) = E_0\,e^{-\alpha z}\cos(\omega t - \beta z)$$

<!--
Clock 0:12 to 0:15 (3 min).
Play once quietly. Watching the helix contract makes the real part alpha (decay) and imaginary part beta (phase rotation) unforgettable.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Attenuation Units · Nepers and Decibels</div>

# Converting Attenuation Into Engineering Decibels

<div class="grid grid-cols-[1.15fr_1fr] gap-8 mt-3 items-center">
  <div>
    <img :src="'figures/lecture5/lossy-wave.svg'" class="fig" style="height: 235px" alt="A red cosine wave decaying exponentially inside gold dashed envelopes E_0 e to the minus alpha z, compared against a lossless cosine behind it.">
  </div>
  <div text-base>

The field amplitude drops by $e^{-\alpha z}$ over distance $z$:

$$\text{Loss in dB} = 20\log_{10}\!\left(\frac{|E(0)|}{|E(z)|}\right) = 20\log_{10}\!\left(e^{\alpha z}\right)$$

$$\alpha_{\text{dB}} = \left(20\log_{10} e\right)\alpha = \mathbf{8.686\,\alpha}\ \text{dB/m}$$

<div class="dcheck mt-3">

**Rule of thumb:** every distance $z = 1/\alpha$ (one Neper, or one skin depth $\delta$) attenuates the field to $e^{-1} \approx 37\%$ — which is always **$8.69\ \text{dB}$**!

</div>
  </div>
</div>

<!--
Clock 0:15 to 0:19 (4 min).
Show the one-line derivation of 8.686 = 20 log10(e) so students never treat "8.7 dB per skin depth" as a magic constant.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Media Classes</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Two physical mechanisms,<br><span text="[#E0A82E]">three engineering regimes.</span>
</h1>

---
part: 2
glow: left
---

<div class="eyebrow">Material Physics · Loss Tangent</div>

# Where Loss Comes From — and How We Classify Media

<div class="muted" text-base mt-1>

In real materials, energy dissipates through **free-electron conduction** ($\sigma\vec{E}$) and **molecular dipole friction** (polarisation loss $\varepsilon''$): together they set the effective loss tangent $\tan\delta_\ell = \dfrac{\sigma_{\text{eff}}}{\omega\varepsilon'}$.

</div>

<img :src="'figures/lecture5/media-classes.svg'" class="fig mt-2" style="height: 92px" alt="Number line of sigma over omega epsilon showing three regimes: good dielectric below 0.01, general lossy medium between 0.01 and 100, and good conductor above 100.">

<div class="compact mt-2" style="font-size: 0.85rem">

| Regime | Criterion | $\alpha$ and $\beta$ | Intrinsic impedance $\eta_c$ | Examples |
|---|---|---|---|---|
| **Good dielectric** | $\sigma/\omega\varepsilon \ll 1$ | $\alpha \approx \sigma\eta/2$, $\;\beta \approx \omega\sqrt{\mu\varepsilon}$ | $\eta_c \approx \sqrt{\mu/\varepsilon}$ ($\theta_\eta \approx 0^\circ$) | Air, PTFE, FR-4 |
| **General lossy** | $0.01 < \sigma/\omega\varepsilon < 100$ | Exact $\gamma = \sqrt{j\omega\mu(\sigma+j\omega\varepsilon)}$ | Complex ($0^\circ < \theta_\eta < 45^\circ$) | Seawater near $1\ \text{GHz}$ |
| **Good conductor** | $\sigma/\omega\varepsilon \gg 1$ | $\alpha \approx \beta \approx \sqrt{\pi f\mu\sigma}$ | $\eta_c \approx (1+j)\sqrt{\pi f\mu/\sigma}$ ($45^\circ$) | Copper, Al, VLF seawater |

</div>

<!--
Clock 0:19 to 0:25 (6 min).
Connect physical intuition (from HFCS L2 dielectric polarisation + conductors) directly to the three approximations so students know WHEN an approximation is valid instead of applying formulas blindly.
-->

---
part: 2
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Pause · classify before calculating</span></div>

<div class="eyebrow">Analytical Habit · Check the Regime First</div>

# How Should We Model Seawater at 100 MHz?

<div class="say small" mt-4>

Seawater has $\sigma = 4\ \text{S/m}$ and $\varepsilon_r = 81$. At $f = 100\ \text{MHz}$, which approximation is valid?

</div>

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-5 items-start">
  <Predict :mono="false" :options="['Good dielectric', 'Good conductor', 'General lossy (use exact formulas)', 'Lossless']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-base>

Compute the dimensionless ratio first:

$$\frac{\sigma}{\omega\varepsilon} = \frac{4}{2\pi(10^8)(81)(8.854\times 10^{-12})} \approx \mathbf{8.9}$$

Since $8.9$ is neither $\ll 1$ nor $\gg 100$, **both** conduction and displacement currents matter — we must evaluate the exact complex square root $\gamma = \sqrt{j\omega\mu(\sigma+j\omega\varepsilon)}$.

</div>
</div>

<!--
Clock 0:25 to 0:29 (4 min).
Model the core analytical habit: NEVER plug straight into a simplified formula until you have computed sigma / (omega epsilon)!
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Skin Depth in Practice</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
High-frequency currents<br><span text="[#E0A82E]">live near the surface.</span>
</h1>

---
part: 3
glow: left
clicks: 5
---

<div class="eyebrow">Analytical Tool 2 · Good-Conductor Approximation</div>

# Deriving Skin Depth $\delta$ and Surface Impedance $\eta_c$

<div class="grid grid-cols-[0.95fr_1.35fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture5/skin-depth.svg'" class="fig" style="height: 220px" alt="Field magnitude inside a conductor decaying exponentially as E_0 e to the minus z over delta, reaching 37% at delta, 14% at 2 delta, and 5% at 3 delta.">
<div v-click="5" class="dcheck mt-2.5">

**Copper benchmark ($\sigma = 5.8\times 10^7\ \text{S/m}$):**
$$\delta_{\text{Cu}} \approx \frac{66.1\ \text{mm}}{\sqrt{f/\text{Hz}}}$$
At $1\ \text{MHz}$, $\delta = 66\ \mu\text{m}$ and $|\eta_c| = \mathbf{0.37\ \text{m}\Omega}$ (versus $377\ \Omega$ in air!).

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\gamma = \sqrt{j\omega\mu(\sigma + j\omega\varepsilon)} \approx \sqrt{j\omega\mu\sigma}$$

</div>
<div class="dwhy">

**1. Good-conductor limit ($\sigma \gg \omega\varepsilon$):** drop $j\omega\varepsilon$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\sqrt{j} = e^{j\pi/4} = \frac{1+j}{\sqrt{2}} \;\implies\; \gamma \approx (1+j)\sqrt{\pi f\mu\sigma}$$

</div>
<div class="dwhy">

**2. Evaluate $\sqrt{j}$:** gives $\alpha = \beta = \sqrt{\pi f\mu\sigma}$ (equal decay and phase rate!)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\delta \equiv \frac{1}{\alpha} = \frac{1}{\sqrt{\pi f\mu\sigma}} \qquad\left(e^{-z/\delta} = e^{-1} \approx 37\%\text{ at }z=\delta\right)$$

</div>
<div class="dwhy">

**3. Define skin depth $\delta$:** scales as $1/\sqrt{f}$ — $100\times$ higher frequency cuts $\delta$ by $10\times$

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\eta_c \approx \sqrt{\frac{j\omega\mu}{\sigma}} = (1+j)\sqrt{\frac{\pi f\mu}{\sigma}} = \frac{1+j}{\sigma\delta}$$

</div>
<div class="dwhy">

**4. Conductor impedance:** tiny magnitude, fixed $45^\circ$ phase, equals sheet resistance $R_s = 1/(\sigma\delta)$ times $(1+j)$

</div>
</div>
</div>
</div>

<!--
Clock 0:29 to 0:36 (7 min).
Every single step here feeds straight into Lecture 6 (shielding effectiveness). Pause on step 4: writing eta_c = (1+j)/(sigma delta) shows physically that a thick metal block carries RF current exactly as if it were a uniform sheet of thickness delta!
-->

---
layout: video
part: 3
video: /videos/part3/P3-27-SkinDepth.mp4
vtitle: A wave entering copper
---

<div class="eyebrow">Skin Depth · Video 2 of 2</div>

# A Wave Entering Copper

::right::

<div class="label">What to watch</div>

Inside a good conductor, $\alpha = \beta = 1/\delta$ — so the wavelength inside copper is $\lambda_{\text{Cu}} = 2\pi\delta$. The wave decays to $5\%$ within $3\delta$ — **less than half of one wavelength**!

<div class="label" mt-4>Physical mechanism</div>

Time-varying $\vec{B}$ induces **eddy currents** (Faraday + Ohm) that cancel the incident field deeper inside the metal.

<!--
Clock 0:36 to 0:39 (3 min).
Play once quietly. Point out how brutally short the wavelength is inside copper (at 1 MHz, delta = 66 um so lambda_Cu = 0.41 mm, versus 300 m in air — a speed drop of nearly a million!).
-->

---
part: 3
glow: right
---

<div class="eyebrow">Real-World Practicalities · Engineering Numbers</div>

# Skin Depth Across Real Hardware &amp; Environments

<div class="compact mt-3">

| Frequency | Copper ($\mu_r=1$) | Mild steel ($\mu_r \approx 500$) | Mu-metal ($\mu_r \approx 30{,}000$) | Seawater ($\sigma = 4$) | Engineering consequence |
|---|---|---|---|---|---|
| **$50\ \text{Hz}$** | $9.3\ \text{mm}$ | $1.0\ \text{mm}$ | **$0.32\ \text{mm}$** | $35.6\ \text{m}$ | High-$\mu_r$ alloys divert $50\ \text{Hz}$ flux where copper fails |
| **$20\ \text{kHz}$** | $0.47\ \text{mm}$ | $50\ \mu\text{m}$ | $\mu_r$ rolling off | **$1.78\ \text{m}$** | Submarine VLF ($4.9\ \text{dB/m}$): penetrates $15\ \text{m}$ ($73\ \text{dB}$) |
| **$100\ \text{kHz}$** | **$209\ \mu\text{m}$** | $23\ \mu\text{m}$ | — | $0.80\ \text{m}$ | $35\ \mu\text{m}$ PCB foil is $0.17\delta$ — uniform $J$, low absorption |
| **$100\ \text{MHz}$** | **$6.6\ \mu\text{m}$** | — | — | $2.5\ \text{cm}$ | $35\ \mu\text{m}$ PCB foil is $5.3\delta$ — $R_{\text{AC}}$ climbs as $\sqrt{f}$ |
| **$10\ \text{GHz}$** | **$0.66\ \mu\text{m}$** | — | — | — | Waveguides are **silver-plated** ($\sim 3\ \mu\text{m}$): core carries $0\%$ |

</div>

<div class="dcheck mt-3">

**Magnetic-alloy caveat (Ott §6.8 · Sevgi Tables 3.3–3.4):** Mu-metal ($\mu_r \sim 30{,}000$) and Permalloy ($\sim 80{,}000$) shine at $50\ \text{Hz}$–$10\ \text{kHz}$, but **$\mu_r$ drops steeply with frequency**, **saturates in strong fields**, and degrades if dropped or bent after annealing!

</div>

<!--
Clock 0:39 to 0:45 (6 min).
Linger on this table — it gives students concrete, career-long engineering intuition across power, PCB design, microwave waveguides, and submarine communications.
-->

---
part: 3
glow: left
---

<div class="eyebrow">EMC Design Implications</div>

# Three Practical Consequences of Skin Depth

<div class="grid grid-cols-3 gap-7 mt-5" text-base>
<div>
<div class="label">1. AC resistance &amp; surface finish</div>

For a round wire of radius $a \gg \delta$, $R_{\text{AC}}/R_{\text{DC}} \approx a/(2\delta) \propto \sqrt{f}$ *(Ott §5.5.3)*: a $1\ \text{mm}$-diameter copper wire at $10\ \text{MHz}$ has **$12\times$** its DC resistance! At $1\ \text{GHz}$ ($\delta_{\text{Cu}} = 2.1\ \mu\text{m}$), roughness and ENIG nickel plating dominate loss.

</div>
<div>
<div class="label">2. Thin foil shields at RF</div>

Even **$25\ \mu\text{m}$ aluminium foil** is $3\delta$ thick at $100\ \text{MHz}$ ($26\ \text{dB}$ absorption alone, plus $>80\ \text{dB}$ reflection) — yet transparent at $50\ \text{Hz}$ ($0.002\delta$).

</div>
<div>
<div class="label">3. Litz wire &amp; plated tubes</div>

Switching-supply transformers at $100\ \text{kHz}$ twist insulated thin strands (**Litz wire**) thinner than $\delta$ so copper isn't wasted in the dark core.

</div>
</div>

<div class="lab mt-6">

**Looking ahead to Lecture 6:** skin depth $\delta$ sets the **absorption loss** $A = 8.69\,(t/\delta)\ \text{dB}$ inside a metal shield, while $|\eta_c|$ sets the **reflection loss** $R$ at its faces.

</div>

<!--
Clock 0:45 to 0:48 (3 min).
Three concrete hardware facts every practising electronics engineer encounters: ENIG nickel plating loss at GHz, kitchen/shielding foil vs 50 Hz mains, and Litz wire in power converters.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Summary</div>

# Four Ideas to Carry Forward

<div class="sum-grid">
  <div class="numrow"><span class="big-number text-gradient" text-3xl>1</span><div text-base>

**Complex propagation:** conductivity replaces $j\omega\varepsilon \to \sigma + j\omega\varepsilon$, giving $\gamma = \alpha + j\beta = \sqrt{j\omega\mu(\sigma+j\omega\varepsilon)}$ and decay $e^{-\alpha z}$ ($8.686\,\alpha\ \text{dB/m}$).

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-3xl>2</span><div text-base>

**Check $\sigma/(\omega\varepsilon)$ first:** classifies a medium at your frequency as a good dielectric ($\ll 1$), general lossy, or good conductor ($\gg 1$).

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-3xl>3</span><div text-base>

**Skin depth:** $\delta = 1/\sqrt{\pi f\mu\sigma}$ falls as $1/\sqrt{f}$; every skin depth attenuates fields by $8.69\ \text{dB}$ ($37\%$).

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-3xl>4</span><div text-base>

**Conductor impedance:** $\eta_c = (1+j)/(\sigma\delta)$ has tiny milliohm magnitude and a $45^\circ$ phase lag — the key to metallic reflection in Lecture 6.

</div></div>
</div>

<p class="say small" mt-3>Next lecture: <span class="mark">reflection and shielding</span> — and why one slot can ruin a 200 dB enclosure.</p>

<div class="reading">

**Further reading — Paul (2nd ed.):** App. B (§B.6.2, §B.6.4–B.6.5, pp. 918–927), Ch. 5 (§5.1.1, §5.2). &nbsp; **Companions:** **Ott (2009)** §5.5 (pp. 208–215: AC wire resistance), §6.4, §6.8 (pp. 260–265: magnetic shields); **Sevgi (2017)** §3.3, §4.2.1.

</div>

<!--
Clock 0:48 to 0:50 (2 min).
Calm close.
-->

---
part: 3
glow: left
clicks: 3
---

<div class="cues"><span class="cue exam">Exam Practice · Section A (8 marks)</span></div>

<div class="eyebrow">Self-Check · Skin Depth &amp; Surface Impedance</div>

# Review Question: Avionics Bay Aluminium Wall at 4 MHz

<div class="try mt-3" text-base>

An avionics bay wall is $t = 0.5\ \text{mm}$ aluminium ($\sigma = 3.5\times 10^7\ \text{S/m}$, $\mu_r = 1$). At $f = 4\ \text{MHz}$, **(a)** justify the good-conductor approximation and find the skin depth $\delta$ *(3 marks)*, **(b)** compute the absorption loss $A$ in dB *(3 marks)*, and **(&#99;)** find the complex surface impedance $\eta_c$ *(2 marks)*.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\frac{\sigma}{\omega\varepsilon_0} = 1.6\times 10^{11} \gg 100 \;\implies\; \delta = \frac{1}{\sqrt{\pi f\mu_0\sigma}} = \mathbf{42.5\ \mu\text{m}}$$

</div>
<div class="dwhy">

**(a) Check regime first**, then evaluate $\delta$ *(3 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$A = 8.686\,\frac{t}{\delta} = 8.686\,\frac{500\ \mu\text{m}}{42.5\ \mu\text{m}} = \mathbf{102\ \text{dB}}$$

</div>
<div class="dwhy">

**(b) Absorption loss:** wall is $11.8$ skin depths thick *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Complex impedance:** $\eta_c = \dfrac{1+j}{\sigma\delta} = (1+j)\,0.67\ \text{m}\Omega \;\Rightarrow\; |\eta_c| = \mathbf{0.95\ \text{m}\Omega}\,\angle 45^\circ$ *(2 marks)*. **Examiner's tip:** writing $\eta_c = (1+j)/(\sigma\delta)$ avoids re-typing $\pi f\mu/\sigma$ and prevents arithmetic slips.

</div>
</div>

<!--
Optional self-check / exam walkthrough slide.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 5</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Reflection at boundaries and electromagnetic shielding</div>

---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 1: Introduction to EMC'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 1: real-world compliance,
  the source–path–receptor model, coupling-path circuit analysis, and deriving the
  trapezoidal spectral envelope.
  Hasan T Abbas, University of Glasgow.
block: 1
lectureTag: 'ENG3023 · Lecture 1'
parts: ['What Is EMC?', 'Coupling Paths', 'Spectra & Mitigation']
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
exportFilename: ENG3023-Lecture-1-Introduction-to-EMC
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Introduction to <span>EMC</span></h1>

<div class="cv-sub">Lecture 1: real-world interference, coupling paths, and signal spectra</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Welcome. Take a calm, unhurried pace throughout — 19 slides for 50 minutes (roughly 3 minutes per slide).

THE ARC (50 minutes):
- Opening (0:00–0:07): Three everyday safety-critical questions + course overview.
- Part 1, What Is EMC? (0:07–0:17): A real CISPR 32 radiated-emissions failure, UK legal framework, and the source–path–receptor model.
- Part 2, Coupling Paths (0:17–0:32): The four mechanisms, step-by-step derivation of the capacitive crosstalk transfer function, Video 1 (magnetic-field coupling), and a quiet diagnostic pause.
- Part 3, Spectra & Mitigation (0:32–0:50): Why a 50 MHz clock radiates at 250 MHz, step-by-step derivation of the trapezoidal envelope, fixing our failing board by slowing the rise time, Video 2 (rise-time effect), mitigation levers, and summary.

Additional animations (common-impedance, capacitive, radiated, trapezoid intro) remain available on the course portal for independent review.
-->

---
glow: right
clicks: 3
---

<div class="eyebrow">Opening · Everyday Practicalities</div>

# Three Questions for Today

<div class="flex flex-col gap-6 mt-7">
  <div v-click="1" class="numrow"><span class="big-number text-gradient" text-4xl>1</span><span><b class="say small">Have you ever wondered why phones must be placed in airplane mode during take-off and landing?</b> <span text-lg>Radiated emissions can couple into sensitive avionics and navigation receivers.</span></span></div>
  <div v-click="2" class="numrow"><span class="big-number text-gradient" text-4xl>2</span><span><b class="say small">Why are mobile phones restricted on petrol-station forecourts whilst refuelling?</b> <span text-lg>RF energy, switching currents, or electrostatic discharge can pose an ignition or metering-interference risk around flammable vapour.</span></span></div>
  <div v-click="3" class="numrow"><span class="big-number text-gradient" text-4xl>3</span><span><b class="say small">Why must wireless devices be kept away from pacemakers and sensitive hospital equipment?</b> <span text-lg>Unintended electromagnetic fields can disrupt life-critical sensors and implanted electronics.</span></span></div>
</div>

<p class="say small" mt-8>All three are <span class="mark">electromagnetic compatibility</span> problems: a source, a coupling path, and a susceptible receptor.</p>

<!--
Clock 0:00 to 0:04 (4 min).
Pause briefly after each question to let students reflect. Do not rush to answers. Every case in aviation, hazardous atmospheres, and medicine comes down to the same engineering discipline: controlling unintended electromagnetic energy.
-->

---
glow: left
---

<div class="eyebrow">The Course</div>

# ENG3023 at a Glance

<div class="grid grid-cols-[1.4fr_1fr] gap-8 mt-3 items-start">
<div>

<table class="compact" style="font-size: 0.84rem; line-height: 1.32">
  <thead><tr><th style="width:9%">Block</th><th style="width:43%">Topic</th><th>Engineering capability</th></tr></thead>
  <tbody>
    <tr><td><b>1</b></td><td>Introduction to EMC</td><td>Diagnose source, path, receptor; bound spectra</td></tr>
    <tr><td><b>2</b></td><td>Maxwell's equations &amp; EMC</td><td>Calculate coupling from integral &amp; point laws</td></tr>
    <tr><td><b>3</b></td><td>Plane waves &amp; shielding</td><td>Size enclosures for skin depth &amp; shielding loss</td></tr>
    <tr><td><b>4</b></td><td>Boundary value problems</td><td>Apply boundary conditions, images, Laplace</td></tr>
    <tr><td><b>5</b></td><td>Smith chart &amp; matching</td><td>Design lumped-element &amp; stub matches</td></tr>
    <tr><td><b>6</b></td><td>Antennas &amp; radiation</td><td>Estimate wire &amp; common-mode emissions</td></tr>
  </tbody>
</table>

</div>
<div>
  <div class="label">Assessment</div>
  <div class="flex gap-8 items-end mt-1">
    <div><div class="big-number text-gradient" text-4xl>85%</div><div text-sm mt-1>exam (Sec. A + 2/3 Sec. B)</div></div>
    <div><div class="big-number text-warm" text-4xl>15%</div><div text-sm mt-1>three labs</div></div>
  </div>
  <div class="label" mt-4>Three concurrent laboratories</div>
  <ul text-sm>
    <li><b>Lab 1:</b> Crosstalk between parallel traces</li>
    <li><b>Lab 2:</b> Electromagnetic transmission line (VNA)</li>
    <li><b>Lab 3:</b> Step response — reflections and ringing</li>
  </ul>
  <p class="footnote" mt-3>Core texts: C. R. Paul, F. T. Ulaby, D. M. Pozar. Full reading list, extra animations, and lab sheets are on Moodle and the course portal.</p>
</div>
</div>

<!--
Clock 0:04 to 0:07 (3 min).
One composed overview slide rather than five administrative slides. Emphasise that every block builds towards real measurement and design skills — understanding the physics, modelling analytically, and verifying in the lab.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · What Is EMC?</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Every product must pass<br><span text="[#E0A82E]">before it can be sold.</span>
</h1>

---
part: 1
glow: right
---

<div class="eyebrow">Real-World Anchor · Compliance Testing</div>

# A Product Fails in the Anechoic Chamber

<div class="grid grid-cols-[1.35fr_1fr] gap-8 mt-3 items-center">
<div>
<img :src="'figures/lecture1/cispr-mask.svg'" class="fig" style="height: 295px" alt="CISPR 32 Class B 3 m radiated emissions plot from 30 MHz to 1 GHz. The legal limit line sits at 40 dBuV/m up to 230 MHz and 47 dBuV/m above 230 MHz. Odd harmonics of a 50 MHz digital clock appear as vertical stems; the 3rd harmonic at 150 MHz exceeds the limit by 8 dB and the 5th harmonic at 250 MHz exceeds it by 6 dB, failing compliance.">
<div class="footnote text-center mt-1">

Measured $3\ \text{m}$ radiated emissions of a $50\ \text{MHz}$ microcontroller board ($\tau_r = 2\ \text{ns}$)

</div>
</div>
<div text-base>
<div class="say small mb-4">No electronic product can legally enter the UK or EU market without meeting EMC limits.</div>

- **Law:** UK EMC Regulations 2016 (UKCA) and EU Directive 2014/30/EU (CE).
- **Three criteria:** does not disturb others, tolerates its environment, and does not disturb itself.
- **Today's question:** how do we bring those $150$ and $250\ \text{MHz}$ peaks below the limit — without redesigning the entire product?

</div>
</div>

<!--
Clock 0:07 to 0:12 (5 min).
Linger on this plot — this is what real EMC engineers stare at in a compliance lab (3 m semi-anechoic chamber, £2,000+ per day of test time).
Notice the fundamental clock is only 50 MHz, yet the compliance failure is at 150 MHz (3rd harmonic, +8 dB) and 250 MHz (5th harmonic, +6 dB). By the end of this lecture we will derive the mathematics behind those peaks and bring both under the limit quantitatively.
-->

---
part: 1
glow: left
---

<div class="eyebrow">What Is EMC? · From Field Failure to Model</div>

# Source, Coupling Path, and Receptor

<div class="grid grid-cols-2 gap-8 mt-4 items-center">
  <div>
    <img :src="'figures/lecture1/emi-scenario.svg'" class="fig" style="height: 245px" alt="A house with a rooftop aerial and a faulty TV booster radiates electric-field wavefronts towards an aircraft. Labels identify source (emission), path (air radiation), and receptor (immunity).">
    <div class="footnote text-center mt-2">Real case: a faulty domestic TV booster radiating into the 108–137 MHz aviation band</div>
  </div>
  <div>
    <img :src="'figures/lecture1/three-elements.svg'" class="fig" style="height: 245px" alt="Block diagram showing Source, Coupling Path (conduction or radiation), and Receptor, with practical engineering examples under each column.">
    <div class="footnote text-center mt-2">Every EMC problem maps onto three elements</div>
  </div>
</div>

<p class="say small text-center" mt-6>Attenuate <span class="mark">any one</span> of the three elements and the interference disappears.</p>

<!--
Clock 0:12 to 0:17 (5 min).
Walk calmly from the concrete aviation incident (left) to the universal engineering model (right).
Notice that high-speed PCB traces appear in both Source and Receptor columns: a circuit can disturb itself (signal integrity, criterion 3).
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Coupling Paths</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Four ways energy<br><span text="[#E0A82E]">reaches a victim circuit.</span>
</h1>

---
part: 2
glow: right
---

<div class="eyebrow">Coupling Paths · The Four Mechanisms</div>

# Conducted, Near-Field, and Far-Field Coupling

<img :src="'figures/lecture1/coupling-mechanisms.svg'" class="fig mt-2" style="height: 350px" alt="Four schematics: 1 common impedance through shared return Z_g; 2 electric-field capacitive coupling i = C12 dv/dt; 3 magnetic-field inductive coupling v = M di/dt; 4 radiated far-field coupling with E perpendicular to H at distance much greater than lambda over 2 pi.">

<div class="say small text-center" mt-3>

**Conducted:** path 1 &nbsp;·&nbsp; **Near field** ($r \ll \lambda/2\pi$): paths <span class="efield">2</span> and <span class="hfield">3</span> &nbsp;·&nbsp; **Far field** ($r \gg \lambda/2\pi$): path 4.

</div>

<!--
Clock 0:17 to 0:21 (4 min).
Take time to read all four diagrams aloud:
1. Shared return impedance Z_g — wire resistance and inductance carry source current into the receptor reference.
2. Electric field (capacitive) — driven by voltage swings dv/dt; dominates in high-impedance circuits.
3. Magnetic field (inductive) — driven by current swings di/dt; dominates in low-impedance power loops.
4. Radiated (far field) — E and H propagate together once distance exceeds about lambda / (2 pi) (~0.5 m at 100 MHz).
-->

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Analytical Tool 1 · Capacitive Crosstalk</div>

# Deriving the Crosstalk Transfer Function

<div class="grid grid-cols-[1.02fr_1.28fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture1/capacitive-coupling.svg'" class="fig" style="height: 205px" alt="Circuit model of two parallel wires above a ground plane: Line 1 (source) couples through mutual capacitance C12 to Line 2 (receptor) with ground capacitance C2 and parallel termination R_eq.">
<div v-click="4" class="dcheck mt-3">

**PCB check:** $C_{12}=0.5\ \text{pF}$, $C_2=5\ \text{pF}$, $R_{\text{eq}}=50\ \Omega$ $\Rightarrow$ $f_c = 579\ \text{MHz}$. At $100\ \text{MHz}$, $|V_2/V_1| \approx 1.6\%$ ($-36\ \text{dB}$); halve $R_{\text{eq}}$ or double spacing to halve pickup.

</div>
<div class="lab mt-2" style="font-size: 0.86rem">

**Lab 1:** sweep frequency and load resistance on a parallel-trace fixture to measure both regimes.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$j\omega C_{12}(V_1 - V_2) = \left(\frac{1}{R_{\text{eq}}} + j\omega C_2\right)V_2$$

</div>
<div class="dwhy">

**1. KCL at receptor node** with $R_{\text{eq}} = R_{S2}\parallel R_{L2}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{V_2}{V_1} = \frac{j\omega R_{\text{eq}} C_{12}}{1 + j\omega R_{\text{eq}}(C_{12} + C_2)}$$

</div>
<div class="dwhy">

**2. Solve for $V_2/V_1$:** a single-pole high-pass transfer function

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\left|\frac{V_2}{V_1}\right| \approx \begin{cases} \omega R_{\text{eq}} C_{12}, & \omega R_{\text{eq}} C_{\text{tot}} \ll 1 \\[3pt] \dfrac{C_{12}}{C_{12}+C_2}, & \omega R_{\text{eq}} C_{\text{tot}} \gg 1 \end{cases}$$

</div>
<div class="dwhy">

**3. Limiting regimes:** rises $+20\ \text{dB/dec}$, then flattens to a divider

</div>
</div>
</div>
</div>

<!--
Clock 0:21 to 0:27 (6 min).
Work through this calmly, one click at a time — this is our first guided analytical derivation.
1. State the model: two short parallel traces (electrically short compared with wavelength) so lumped capacitances C12 and C2 apply.
2. KCL at node 2 gives the exact ratio without guessing.
3. Always inspect both limits: below the corner frequency, lower termination resistance R_eq cuts capacitive crosstalk proportionally; above the corner, the circuit is purely a capacitive divider C12 / (C12 + C2).
4. Sanity check with realistic FR-4 numbers so students feel the order of magnitude (picofarads, tens of millivolts).
-->

---
layout: video
part: 2
video: /videos/lecture1/L1-3-MagneticFieldCoupling.mp4
vtitle: Magnetic-field coupling
---

<div class="eyebrow">Coupling Paths · Video 1 of 2</div>

# Magnetic-Field (Inductive) Coupling

::right::

<div class="label">What to watch</div>

Time-varying current $i_1(t)$ sets up <span class="hfield">magnetic flux</span> (blue) that threads the area of the neighbouring loop, inducing a series voltage:

$$v_2 = M\,\frac{di_1}{dt}$$

<div class="label" mt-4>Engineering rule</div>

Every reduction in **receptor loop area** directly reduces $M$. Route signals close to their return conductor — in Lecture 2 we will derive $M$ from Ampère's and Faraday's laws.

<!--
Clock 0:27 to 0:29 (2 min).
Play the silent 30-second animation once without talking, then let the single equation settle. Notice the symmetry with capacitive coupling: electric couples in parallel (i = C dv/dt), magnetic couples in series (v = M di/dt).
-->

---
part: 2
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Pause · discuss with a neighbour</span></div>

<div class="eyebrow">Diagnostic Check · Coupling Paths</div>

# Which Path Dominates Here?

<div class="say small" mt-5>A 24 V DC motor drive and a millivolt temperature-sensor amplifier share a thin PCB ground track. Every time the motor starts, the sensor reading jumps.</div>

<div class="grid grid-cols-[1fr_1.1fr] gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Common-impedance coupling', 'Electric-field (capacitive) coupling', 'Magnetic-field (inductive) coupling', 'Far-field radiated coupling']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

**Primary path: common impedance.** The motor's return current flows through the shared ground track impedance $Z_g = R + j\omega L$, adding a voltage error $I_{\text{motor}} Z_g$ directly in series with the sensor input.

**Practical fix:** separate high-current power returns from sensitive analogue returns (star ground or a low-impedance solid ground plane).

</div>
</div>

<!--
Clock 0:29 to 0:32 (3 min).
No countdown timer — give the room an unhurried minute to talk quietly, then ask for reasoning rather than just a letter. Acknowledge students who mention inductive coupling: motor start-up also has high di/dt, so magnetic coupling can coexist, but the diagnostic clue is the shared thin ground track.
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Spectra &amp; Mitigation</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Why a 50 MHz clock<br><span text="[#E0A82E]">fails at 250 MHz.</span>
</h1>

---
part: 3
glow: left
---

<div class="eyebrow">Spectra · Harmonics of a Digital Signal</div>

# A Sharp Edge Requires High-Frequency Harmonics

<img :src="'figures/lecture1/square-spectrum.svg'" class="fig mt-2" style="height: 205px" alt="Left: a square wave with its fundamental sine and partial sum of odd harmonics 1 to 15. Right: discrete odd harmonic lines falling as 1/n.">

<div class="eq text-center" mt-2>

$$v(t) = \frac{4A}{\pi}\sum_{n\ \text{odd}} \frac{1}{n}\sin(2\pi n f_0 t)$$

</div>

<div class="say small text-center" mt-2>

A $50\ \text{MHz}$ clock has harmonics at $150,\ 250,\ 350\ \text{MHz}\dots$ — directly inside the <span class="mark">CISPR 32</span> and aviation bands, where short PCB cables radiate efficiently.

</div>

<!--
Clock 0:32 to 0:35 (3 min).
Connect directly back to our compliance failure on Slide 5: the clock rate is only 50 MHz, yet its odd harmonics land at 150 MHz (3rd) and 250 MHz (5th). An ideal square wave falls only as 1/n (-20 dB/decade) forever — real digital drivers have finite rise time tau_r, which gives us an engineering lever.
-->

---
part: 3
glow: right
clicks: 4
---

<div class="eyebrow">Analytical Tool 2 · Fourier Envelope</div>

# Where the Two Spectral Corners Come From

<div class="muted" text-base mt-1>

Model a real digital clock as a symmetrical trapezoid of amplitude $A$, pulse width $\tau$, rise/fall time $\tau_r$, and period $T = 1/f_0$.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$v''(t) \;\longrightarrow\; \text{four impulses of area }\pm\frac{A}{\tau_r}$$

</div>
<div class="dwhy">

**Differentiate twice:** ramps become steps ($\times j\omega$), steps become impulses ($\times (j\omega)^2$)

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$|c_n| = 2A\,\frac{\tau}{T}\left|\operatorname{sinc}(n f_0 \tau)\right|\left|\operatorname{sinc}(n f_0 \tau_r)\right|$$

</div>
<div class="dwhy">

**Divide by $(j2\pi n f_0)^2$:** exact harmonic amplitudes, where $\operatorname{sinc}(x) = \dfrac{\sin(\pi x)}{\pi x}$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$f_1 = \frac{1}{\pi\tau} \;\;(-20\ \text{dB/dec}), \qquad f_2 = \frac{1}{\pi\tau_r} \;\;(-40\ \text{dB/dec})$$

</div>
<div class="dwhy">

**Upper bound $|\sin(\pi x)| \le 1$:** flat $2A\tau/T$, then $1/f$ above $f_1$, then $1/f^2$ above $f_2$

</div>
</div>
<div v-click="4" class="dcheck">

**Sanity check ($\tau_r \to 0$):** as the edge becomes infinitely sharp, $f_2 \to \infty$ and $\operatorname{sinc}(n f_0 \tau_r) \to 1$, recovering the ideal square-wave $1/n$ roll-off. Above $f_2$, the envelope scales as **$1/\tau_r$**.

</div>
</div>

<!--
Clock 0:35 to 0:41 (6 min).
This derivation is a hallmark of analytical mastery: instead of asking students to memorise "1/(pi tau) and 1/(pi tau_r)", we show in three clean steps that differentiating twice turns a trapezoid into four impulses whose Fourier transform is trivial.
Point out the symmetry of the two sinc factors: pulse width tau governs the first corner; rise time tau_r governs the second corner. And the tau_r -> 0 check confirms consistency with the previous slide.
-->

---
part: 3
glow: left
clicks: 2
---

<div class="eyebrow">Back to Our Failing Board · Quantitative Fix</div>

# Bringing the 50 MHz Clock Under the Limit

<div class="grid grid-cols-[1.12fr_1fr] gap-7 mt-2 items-center">
<div>
<img :src="'figures/lecture1/trapezoid-bound.svg'" class="fig" style="height: 255px" alt="Time-domain trapezoid with fast and slow rise times alongside its log-log spectral envelope showing the flat region, -20 dB/decade region above 1/(pi tau), and -40 dB/decade region above 1/(pi tau_r).">
</div>
<div class="flex flex-col gap-2.5">
<div text-sm>

Failing board: $f_0 = 50\ \text{MHz}$ ($\tau = 10\ \text{ns}$), $\tau_r = 2\ \text{ns}$ $\Rightarrow$ $f_1 = 31.8\ \text{MHz}$, $f_2 = \mathbf{159\ \text{MHz}}$.

</div>
<div v-click="1" class="try" text-sm>

**Design change:** add a $33\ \Omega$ series resistor (or lower GPIO drive) to slow $\tau_r$ from **$2\ \text{ns}$ to $6\ \text{ns}$** ($8\ \text{ns}$ flat top): $f_2' = 1/(\pi\cdot 6\ \text{ns}) = \mathbf{53.1\ \text{MHz}}$.

</div>
<div v-click="2" class="dcheck" style="margin-top: 0; font-size: 0.88rem">

**Result on both failing peaks:**
- $150\ \text{MHz}$: $-20\log_{10}(150/53.1) = \mathbf{-9.0\ \text{dB}}$ ($+8 \to -1.0\ \text{dB}$, **PASS**)
- $250\ \text{MHz}$: $-20\log_{10}(6/2) = \mathbf{-9.5\ \text{dB}}$ ($+6 \to -3.5\ \text{dB}$, **PASS**)

</div>
</div>
</div>

<!--
Clock 0:41 to 0:44 (3 min).
Close the loop on Slide 5! A single £0.01 series resistor or software drive-strength setting turns an +8 dB compliance failure into a pass — while preserving the 50 MHz clock frequency and timing margin. That is the power of analytical EMC design over trial-and-error shielding.
-->

---
layout: video
part: 3
video: /videos/lecture1/L1-6-RiseTimeEffect.mp4
vtitle: Effect of the rise time
---

<div class="eyebrow">Spectra · Video 2 of 2</div>

# Effect of the Rise Time

::right::

<div class="label">What to watch</div>

As $\tau_r$ increases, the second corner $f_2 = 1/(\pi\tau_r)$ slides left and every high-frequency harmonic above it drops.

<div class="label" mt-4>Notice what stays unchanged</div>

The pulse width $\tau$ — and therefore the fundamental clock and low harmonics — remain intact. **Always use the slowest edge your timing budget allows.**

<!--
Clock 0:44 to 0:46 (2 min).
Play once in silence. Let students watch the high-order stems sink while the low harmonics hold steady.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Mitigation &amp; Self-Compatibility</div>

# Engineering Hierarchy — and Signal Integrity

<div class="grid grid-cols-[1.15fr_1fr] gap-8 mt-3 items-center">
  <div>
    <img :src="'figures/lecture1/prevention.svg'" class="fig" style="height: 255px" alt="Source, coupling path, and receptor with three numbered mitigation levers: 1 suppress emission at source, 2 weaken coupling path by layout or shielding, 3 increase receptor immunity.">
    <div class="footnote text-center mt-2">Cost rises left to right: fix at the source in design, not with last-minute shields</div>
  </div>
  <div>
    <div class="label">Self-compatibility (Signal Integrity)</div>
    <p text-base>A board can fail its own logic timing long before it reaches an anechoic chamber:</p>
    <ul mt-2 text-base>
      <li><b>Reflections:</b> impedance mismatch causes overshoot and ringing.</li>
      <li><b>Crosstalk:</b> nearby traces inject false transitions.</li>
    </ul>
    <div class="lab mt-3">
      <b>Lab 3 connection:</b> you will drive a fast step into open, shorted, and matched lines and measure ringing directly on the oscilloscope.
    </div>
  </div>
</div>

<!--
Clock 0:46 to 0:48 (2 min).
Emphasise the practical engineering hierarchy: slowing an edge or tightening a PCB return loop costs pennies during design; retrofitting a shielded enclosure after a chamber failure costs orders of magnitude more.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Summary</div>

# Four Ideas to Carry Forward

<div class="sum-grid">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><span text-lg><b>EMC is a legal and safety requirement:</b> every failure decomposes into a <b>source</b>, a <b>coupling path</b>, and a <b>receptor</b>.</span></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

**Four coupling paths:** common impedance ($I Z_g$), <span class="efield">capacitive</span> ($C_{12}\,dv/dt$), <span class="hfield">inductive</span> ($M\,di/dt$), and far-field radiation ($r \gg \lambda/2\pi$).

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

**Analytical insight:** capacitive crosstalk behaves as a high-pass filter; a trapezoidal clock rolls off at $-20$ then $-40\ \text{dB/dec}$ past $f_2 = 1/(\pi\tau_r)$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><span text-lg><b>Design hierarchy:</b> control rise times and return loops at the source first — before adding shields.</span></div>
</div>

<p class="say small" mt-5>Next lecture: <span class="mark">Maxwell's equations</span> — deriving electric and magnetic coupling directly from the field laws.</p>

<div class="reading">

**Further reading — Paul (2nd ed.):** Ch. 1 (§1.1–1.5, pp. 1–42), Ch. 2 (§2.1.2, §2.1.4, §2.2.4, pp. 55–82), Ch. 3 (§3.2.1–3.2.2, pp. 118–137), and Ch. 9 (§9.4.1, pp. 595–604).

</div>

<!--
Clock 0:48 to 0:50 (2 min).
Calm, clean finish. Point students to Paul's exact chapters and the optional self-check exam question on the next slide.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam Practice · Section A (8 marks)</span></div>

<div class="eyebrow">Self-Check · Trapezoidal Clock Spectrum</div>

# Review Question: Bounding a 25 MHz Clock

<div class="try mt-3" text-base>

A $25\ \text{MHz}$ digital clock ($50\%$ duty cycle, amplitude $A = 3.3\ \text{V}$) has rise and fall times $\tau_r = 4\ \text{ns}$. **(a)** Calculate both spectral corner frequencies $f_1$ and $f_2$. *(4 marks)* **(b)** If a series resistor increases $\tau_r$ to $10\ \text{ns}$, by how many dB are harmonics above $80\ \text{MHz}$ reduced? *(4 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$T = \frac{1}{25\ \text{MHz}} = 40\ \text{ns} \;\Rightarrow\; \tau = 20\ \text{ns}, \qquad f_1 = \frac{1}{\pi\tau} = \mathbf{15.9\ \text{MHz}}$$

</div>
<div class="dwhy">

**(a) First corner:** $50\%$ duty cycle sets pulse width $\tau = T/2$ *(2 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$f_2 = \frac{1}{\pi\tau_r} = \frac{1}{\pi(4\ \text{ns})} = \mathbf{79.6\ \text{MHz}}, \qquad f_2' = \frac{1}{\pi(10\ \text{ns})} = \mathbf{31.8\ \text{MHz}}$$

</div>
<div class="dwhy">

**(a–b) Second corner** shifts down by $2.5\times$ when $\tau_r$ slows $4 \to 10\ \text{ns}$ *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(b) High-frequency reduction ($f > 79.6\ \text{MHz}$):** envelope scales as $1/\tau_r$, giving $20\log_{10}(10/4) = \mathbf{8.0\ \text{dB}}$ reduction *(3 marks)*. **Examiner's tip:** always check that $\tau_r \ll \tau$ (here $10\ \text{ns} < 20\ \text{ns}$, leaving a valid flat top).

</div>
</div>

<!--
Optional in-class walkthrough or independent post-lecture exam practice. Click step-by-step to verify against hand working.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 1</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Maxwell's equations in integral form</div>

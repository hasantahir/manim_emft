---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 8: The Smith Chart and Matching Networks'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 8: deriving the Smith chart resistance
  and reactance circles, reading VSWR and return loss, admittance inversion, L-network design,
  and single-stub matching.
  Hasan T Abbas, University of Glasgow.
block: 5
lectureTag: 'ENG3023 · Lecture 8'
parts: ['Building the Chart', 'Reading & Rotating', 'Matching Networks']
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
exportFilename: ENG3023-Lecture-8-Smith-Chart-Matching
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">The Smith Chart &amp; <span>Matching</span></h1>

<div class="cv-sub">Lecture 8: deriving the circle geometry and designing real RF matching networks</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Calm, deliberate pacing — 18 slides for 50 minutes (~2.8 min/slide).

THE ARC (50 minutes):
- Opening (0:00–0:05): Quiet recall + today's real RF hardware problem (matching an antenna/front-end load Z_L = 20 + j40 ohms to a 50-ohm coaxial line at 1 GHz, where 38.5% of power bounces back!).
- Part 1, Building the Chart (0:05–0:19): Reflection coefficient Gamma(d) rotating along a line, step-by-step derivation of the Smith chart Resistance & Reactance Circle equations (directly from HFCS L5!), and Video 1 (Möbius map bending the z-plane into the unit disc).
- Part 2, Reading & Rotating (0:19–0:31): Reading normalised impedance, |Gamma|, VSWR, and Return Loss (Lab 2 VNA link!), admittance as a 180-degree half-turn, and the four lumped-element trajectories (series L/C on r-circles, shunt L/C on g-circles).
- Part 3, Matching Networks (0:31–0:50): Step-by-step L-network design for Z_L = 20 + j40 ohms at 1 GHz comparing BOTH real SMD solutions (low-pass 4.77 pF / 7.96 nH vs. DC-blocking 1.59 pF / 3.18 pF), Video 2 (L-network match), single-stub microstrip matching above 2 GHz (HFCS L5), bandwidth trade-off, and summary.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Quiet start · 2 min reflection</span></div>

<div class="eyebrow">Opening · Recall &amp; RF Hardware Anchor</div>

# Why Does 38% of Your Transmitter Power Bounce Back?

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-start">
<div class="flex flex-col gap-4">
<div class="try" text-base>

**Today's design problem:** A $1\ \text{GHz}$ RF antenna presents $Z_L = 20 + j40\ \Omega$ to a $Z_0 = 50\ \Omega$ coaxial feed. Nearly **$38.5\%$ of the transmitter power reflects back** ($\text{VSWR} = 4.3$, $\text{RL} = 4.2\ \text{dB}$). **How do we eliminate that reflection with just two lossless components?**

</div>
<div class="muted" text-base>

In RF and EMC, reflections waste power, detune amplifiers, and create standing waves that radiate along feed cables. Today we derive the **Smith chart** and design two real SMD solutions.

</div>
</div>
<div text-base>
<div class="label">Quick recall from Lecture 6 &amp; Lab 2</div>

- What is the load reflection coefficient $\Gamma_L$ on a line of impedance $Z_0$?
- What is the reflected power fraction in terms of $\Gamma_L$?

<div v-click="1" class="ans">

$\Gamma_L = \dfrac{Z_L - Z_0}{Z_L + Z_0}$, and reflected power fraction is $|\Gamma_L|^2$. For $Z_L = 20 + j40\ \Omega$ on $50\ \Omega$, $|\Gamma_L| = 0.62 \Rightarrow |\Gamma_L|^2 = 38.5\%$.

</div>
</div>
</div>

<!--
Clock 0:00 to 0:05 (5 min).
Start quietly. Remind students that the blank Smith chart handout is on the course portal and Moodle — we will use it live in Tutorial 2!
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Building the Chart</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Every passive impedance<br><span text="[#E0A82E]">lives inside the unit disc.</span>
</h1>

---
part: 1
glow: left
clicks: 4
---

<div class="eyebrow">Analytical Tool 1 · Deriving the Smith Chart Equations</div>

# Resistance and Reactance Circles in the $\Gamma$-Plane

<div class="muted" text-sm mt-1>

Define normalised impedance $z = Z/Z_0 = r + jx$ and complex reflection coefficient $\Gamma = \Gamma_r + j\Gamma_i = (z - 1)/(z + 1)$.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$z = r + jx = \frac{1 + \Gamma}{1 - \Gamma} = \frac{(1 + \Gamma_r) + j\Gamma_i}{(1 - \Gamma_r) - j\Gamma_i}$$

</div>
<div class="dwhy">

**1. Invert $\Gamma(z)$:** rationalise by multiplying top and bottom by $(1-\Gamma_r) + j\Gamma_i$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$r = \frac{1 - \Gamma_r^2 - \Gamma_i^2}{(1-\Gamma_r)^2 + \Gamma_i^2}, \qquad x = \frac{2\Gamma_i}{(1-\Gamma_r)^2 + \Gamma_i^2}$$

</div>
<div class="dwhy">

**2. Separate real &amp; imaginary parts:** passive loads ($r \ge 0$) force $\Gamma_r^2 + \Gamma_i^2 \le 1$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\begin{aligned}\left(\Gamma_r - \frac{r}{1+r}\right)^2 + \Gamma_i^2 &= \left(\frac{1}{1+r}\right)^2 \\[3pt] (\Gamma_r - 1)^2 + \left(\Gamma_i - \frac{1}{x}\right)^2 &= \left(\frac{1}{x}\right)^2\end{aligned}$$

</div>
<div class="dwhy">

**3. Complete the square:** constant-$r$ and constant-$x$ loci are exact **orthogonal circles** tangent at $(1,0)$

</div>
</div>
<div v-click="4" class="dcheck">

**Anchor checks:** $r = 1$ has centre $(0.5, 0)$ and radius $0.5$ — it passes straight through the **matched centre $(0,0)$**! Upper half ($\Gamma_i > 0$) is **inductive ($x > 0$)**; lower half ($\Gamma_i < 0$) is **capacitive ($x < 0$)**.

</div>
</div>

<!--
Clock 0:05 to 0:13 (8 min).
Directly ported from HFCS Lecture 5! Most students treat the Smith chart as mysterious graph paper until they see these three lines of algebra: completing the square turns z = (1+Gamma)/(1-Gamma) straight into the resistance and reactance circle equations!
-->

---
layout: video
part: 1
video: /videos/part5/P5-42-MobiusMap.mp4
vtitle: Bending the z-plane into the Smith chart
---

<div class="eyebrow">Building the Chart · Video 1 of 2</div>

# Bending the Right Half-Plane Into a Disc

::right::

<div class="label">What to watch</div>

The Möbius map $\Gamma = (z-1)/(z+1)$ folds the entire infinite passive impedance half-plane ($r \ge 0$) cleanly inside the unit circle $|\Gamma| \le 1$.

<div class="label" mt-4>Three landmarks to memorise</div>

- **Left rim $(-1,0)$:** short circuit ($z = 0$)
- **Centre $(0,0)$:** matched ($z = 1$, i.e. $Z = Z_0$)
- **Right rim $(+1,0)$:** open circuit ($z = \infty$)

<!--
Clock 0:13 to 0:16 (3 min).
Play once quietly. Watching the rectangular grid warp continuously into the Smith chart makes the equations on the previous slide click permanently.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Anatomy of the Chart</div>

# Navigating the Immittance Grid

<div class="grid grid-cols-[1.05fr_1fr] gap-8 mt-3 items-center">
<div>
<img :src="'figures/lecture8/smith-chart.svg'" class="fig" style="height: 295px" alt="Smith chart showing constant resistance circles r = 0.2 to 5, constant reactance arcs +/- j0.2 to j5, short circuit at left, match at centre, open circuit at right.">
</div>
<div text-base>

- **Real axis:** purely resistive loads ($x = 0$).
- **Outer rim ($r = 0$, $|\Gamma| = 1$):** purely reactive loads — $100\%$ power reflected.
- **Moving along a lossless line** of length $d$ toward the generator multiplies $\Gamma$ by $e^{-j2\beta d}$: a **clockwise rotation** at constant radius $|\Gamma|$ (one full $360^\circ$ turn $= \lambda/2$!).

<div class="lab mt-4">

**Lab 2 connection (Why S-parameters replace $Z/Y$ at RF · Sevgi §4.8):** true open circuits radiate and short circuits carry lead inductance (and destabilise amplifiers). A VNA terminates ports in $50\ \Omega$ and plots $S_{11}(f) = \Gamma(f)$ straight onto this chart!

</div>
</div>
</div>

<!--
Clock 0:16 to 0:19 (3 min).
Point out the physical beauty of the chart: lossless transmission line rotation is simply a compass arc around the centre!
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Reading &amp; Rotating</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Read VSWR, return loss,<br><span text="[#E0A82E]">and admittance by sight.</span>
</h1>

---
part: 2
glow: left
---

<div class="eyebrow">Reading the Chart · Worked Point</div>

# Extracting $|\Gamma|$, VSWR, and Return Loss From One Plot

<div class="grid grid-cols-[1.05fr_1fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture8/smith-read.svg'" class="fig" style="height: 265px" alt="Normalised load z = 1.2 + j0.6 plotted on the Smith chart showing radius |Gamma| = 0.28 at 56 degrees and dashed circle crossing the real axis at VSWR = 1.77.">
</div>
<div text-base>

Example load $Z_L = 60 + j30\ \Omega$ on $Z_0 = 50\ \Omega$ $\Rightarrow$ $z_L = 1.2 + j0.6$:

- **Reflection magnitude:** distance from centre $= |\Gamma| = \mathbf{0.28}$ ($\angle 56^\circ$).
- **VSWR:** swing a compass to the right-hand real axis ($r > 1$) $\Rightarrow$ $\text{VSWR} = \dfrac{1+|\Gamma|}{1-|\Gamma|} = \mathbf{1.77}$.
- **Return loss:** $\text{RL} = -20\log_{10}|\Gamma| = \mathbf{11.1\ \text{dB}}$ (only $|\Gamma|^2 = 7.8\%$ power reflected).

<div class="dcheck mt-2">

**Admittance $y = 1/z$ in one move:** since $y = \dfrac{1-\Gamma}{1+\Gamma} = \dfrac{1+(-\Gamma)}{1-(-\Gamma)}$, converting impedance $\leftrightarrow$ admittance is a **$180^\circ$ rotation** straight across the centre!

</div>
</div>
</div>

<!--
Clock 0:19 to 0:25 (6 min).
Highlight the 1-line proof of admittance inversion: replacing Gamma by -Gamma flips (1+Gamma)/(1-Gamma) upside down! No messy complex division needed on a Smith chart.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Matching Moves · Four Lumped-Element Trajectories</div>

# How Series and Shunt Components Move a Point

<div class="compact mt-4">

| Component added | Algebra | Circle followed | Direction on the Smith chart |
|---|---|---|---|
| **Series inductor $L$** | $z \to z + j\omega L / Z_0$ | Constant resistance **$r$** | **Clockwise** (upward toward $+j\infty$) |
| **Series capacitor $C$** | $z \to z - j/(\omega C Z_0)$ | Constant resistance **$r$** | **Anticlockwise** (downward toward $-j\infty$) |
| **Shunt capacitor $C$** | $y \to y + j\omega C Z_0$ | Constant conductance **$g$** | **Clockwise** on $g$-circle (downward in $z$-chart) |
| **Shunt inductor $L$** | $y \to y - jZ_0/(\omega L)$ | Constant conductance **$g$** | **Anticlockwise** on $g$-circle (upward in $z$-chart) |

</div>

<div class="say small text-center" mt-6>

**The entire L-network strategy in one sentence:** ride a **$g$-circle** (shunt) or **$r$-circle** (series) onto the target **$r = 1$** or **$g = 1$** circle, then ride that circle straight into the centre!

</div>

<!--
Clock 0:25 to 0:30 (5 min).
Verify the physical sanity check: adding a series L increases +jx (moves toward upper inductive half); adding a shunt C increases +jb (moves toward capacitive lower half of the z-chart).
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Matching Networks</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Two lossless elements<br><span text="[#E0A82E]">cancel 38% reflection to zero.</span>
</h1>

---
part: 3
glow: left
clicks: 5
---

<div class="eyebrow">Analytical Tool 2 · Solving Our 1 GHz Antenna Problem</div>

# L-Network Match: $20 + j40\ \Omega$ at $1\ \text{GHz}$

<div class="grid grid-cols-[0.98fr_1.32fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture8/smith-lmatch.svg'" class="fig" style="height: 205px" alt="Smith chart showing load z_L = 0.4 + j0.8 moving along the g = 0.5 circle to r = 1 at 1 - j1 (Solution 1, gold) or 1 + j1 (Solution 2, dashed), then into the centre.">
<div v-click="5" class="dcheck mt-2">

**EMC choice:** Solution 1 (shunt $C$, series $L$) is a **low-pass filter** — matching $1\ \text{GHz}$ while attenuating $2, 3\ \text{GHz}$ harmonics! Solution 2 blocks DC bias.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$z_L = \frac{20+j40}{50} = 0.4 + j0.8 \;\implies\; y_L = \frac{1}{z_L} = 0.5 - j1.0$$

</div>
<div class="dwhy">

**1. Normalise &amp; invert:** $g_L = 0.5 < 1$, so place the **shunt** element at the load

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$g = \frac{1}{1+x^2} = 0.5 \;\implies\; x = \pm 1 \;\implies\; z_1 = 1 \mp j1,\;\; y_1 = 0.5 \pm j0.5$$

</div>
<div class="dwhy">

**2. Intersect $g = 0.5$ with $r = 1$:** yields two exact lossless matching paths!

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\Delta b = +1.5 \;\Rightarrow\; C_p = \frac{1.5}{\omega Z_0} = \mathbf{4.77\ \text{pF}}, \quad \Delta x = +1 \;\Rightarrow\; L_s = \frac{Z_0}{\omega} = \mathbf{7.96\ \text{nH}}$$

</div>
<div class="dwhy">

**3. Solution 1 (gold, via $z_1 = 1 - j1$):** shunt capacitor + series inductor (low-pass!)

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\Delta b = +0.5 \;\Rightarrow\; C_p = \mathbf{1.59\ \text{pF}}, \quad \Delta x = -1 \;\Rightarrow\; C_s = \frac{1}{\omega Z_0} = \mathbf{3.18\ \text{pF}}$$

</div>
<div class="dwhy">

**4. Solution 2 (dashed, via $z_1 = 1 + j1$):** shunt capacitor + series capacitor (DC-blocking)

</div>
</div>
</div>
</div>

<!--
Clock 0:30 to 0:38 (8 min).
Work through every single line calmly — students see the Smith chart graphical path AND the exact algebra agree to three significant figures, AND finish with a real EMC engineering trade-off (choosing the low-pass topology to reject PA harmonics!).
-->

---
layout: video
part: 3
video: /videos/part5/P5-47-LNetworkMatch.mp4
vtitle: Designing an L-network on the Smith chart
---

<div class="eyebrow">Matching Networks · Video 2 of 2</div>

# Watching the L-Network Walk Into the Centre

::right::

<div class="label">What to watch</div>

Step 1 slides along the constant-conductance circle $g = 0.5$ until it touches $r = 1$. Step 2 slides along $r = 1$ straight to $(0,0)$ — where $\Gamma = 0$ and $100\%$ of available power reaches the load.

<div class="label" mt-4>Notice the two paths</div>

Every L-network outside the $r = 1$ and $g = 1$ circles has **two valid solutions** — pick the one whose frequency response and standard SMD values suit your circuit.

<!--
Clock 0:38 to 0:41 (3 min).
Play once quietly.
-->

---
part: 3
glow: right
---

<div class="cues"><span class="cue calm">Pause · microwave reality</span></div>

<div class="eyebrow">Above 2 GHz · Distributed Stub Matching &amp; Bandwidth</div>

# Single-Stub PCB Matching &amp; Line Constants

<div class="grid grid-cols-2 gap-10 mt-3 items-start">
<div text-base>

<div class="label">Why printed stubs replace SMD inductors at GHz</div>

Above $\sim 2\text{–}3\ \text{GHz}$, parasitic capacitance makes SMD inductors self-resonate. Instead, print two PCB trace segments:

1. **Line length $d$:** rotate $y_L$ clockwise at constant $|\Gamma|$ onto the **$g = 1$** circle ($y = 1 + jb$).
2. **Shunt open/short stub $\ell_s$:** adds pure susceptance $-jb$ to pull straight into $(0,0)$.

</div>
<div text-base>

<div class="label">Real-world bandwidth check</div>

- A match is exact at **one frequency $f_0$**; away from $f_0$, $\omega L$, $1/(\omega C)$, and $\beta d$ drift off $(0,0)$.
- Practical RF specs ask for **$S_{11} < -10\ \text{dB}$** ($|\Gamma| < 0.316$, $\text{VSWR} < 1.92$, $>90\%$ delivered) across the band.
- Higher load $Q = |X_L|/R_L$ means narrower bandwidth — Tutorial 2 practises both L-network and stub design!

</div>
</div>

<div class="dcheck mt-3">

**Ott's universal transmission-line identity (§5.6.4):** every uniform line with impedance $Z_0$ and dielectric $\varepsilon_r$ satisfies $L' = \dfrac{Z_0\sqrt{\varepsilon_r}}{c}$ and $C' = \dfrac{\sqrt{\varepsilon_r}}{c Z_0}$ — so *every* $50\ \Omega$ FR-4 trace ($\varepsilon_r \approx 4$) has **$L' = 333\ \text{nH/m}$** and **$C' = 133\ \text{pF/m}$** regardless of geometry!

</div>

<!--
Clock 0:41 to 0:47 (6 min).
Connects HFCS Lecture 5's stub-matching workflow directly to practical microwave PCB engineering and sets up Tutorial 2 cleanly.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Summary</div>

# Four Ideas to Carry Forward

<div class="sum-grid">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

**Smith chart geometry:** inverting $\Gamma = (z-1)/(z+1)$ maps constant-$r$ and constant-$x$ lines into orthogonal circles inside the unit disc $|\Gamma| \le 1$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

**Reading &amp; rotating:** radius gives $|\Gamma|$ (and VSWR on the right axis); moving toward the generator rotates clockwise ($\lambda/2$ per turn); admittance is a $180^\circ$ rotation.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

**L-network matching:** ride a $g$- or $r$-circle onto $r=1$ or $g=1$, then into $(0,0)$ — choose the **low-pass** topology when harmonic suppression matters for EMC.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

**Distributed matching:** at microwave frequencies, a line length $d$ plus a printed stub $\ell_s$ replaces self-resonant SMD parts.

</div></div>
</div>

<p class="say small" mt-4>Next: <span class="mark">Tutorial 2</span> (hands-on Smith chart design), then <span class="mark">Block 6: Antennas &amp; Radiation</span>.</p>

<div class="reading">

**Further reading — Paul (2nd ed.):** Ch. 4 (§4.5, pp. 260–273), Ch. 7 (§7.4.5). &nbsp; **Companions:** **Ott (2009)** §5.6 (pp. 215–225: transmission lines); **Sevgi (2017)** §4.8 (pp. 89–95: S-parameters), §10.7.4 (pp. 280–286: matching); Pozar Ch. 2 &amp; 5.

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

<div class="cues"><span class="cue exam">Exam Practice · Section B (10 marks)</span></div>

<div class="eyebrow">Self-Check · VSWR &amp; Low-Pass L-Network Design</div>

# Review Question: Matching $Z_L = 100\ \Omega$ to $50\ \Omega$ at 500 MHz

<div class="try mt-3" text-base>

A $Z_0 = 50\ \Omega$ coaxial feed drives a resistive load $Z_L = 100\ \Omega$ at $f = 500\ \text{MHz}$. **(a)** Compute $\Gamma_L$, VSWR, and return loss in dB. *(4 marks)* **(b)** Design a **low-pass** L-network (shunt $C_p$ at the load + series $L_s$) to match $Z_L$ to $50\ \Omega$ at $500\ \text{MHz}$. *(6 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$z_L = 2.0 \;\Rightarrow\; \Gamma_L = \frac{2-1}{2+1} = \mathbf{\frac{1}{3}}, \quad \text{VSWR} = \mathbf{2.0}, \quad \text{RL} = 20\log_{10}(3) = \mathbf{9.5\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) Mismatch metrics:** $|\Gamma_L|^2 = 1/9 = 11.1\%$ power reflected *(4 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$y_L = 0.5 \;\xrightarrow{\;\Delta b = +0.5\;}\; y_1 = 0.5 + j0.5 \iff z_1 = 1 - j1 \;\xrightarrow{\;\Delta x = +1\;}\; z = 1$$

</div>
<div class="dwhy">

**(b) Smith chart path:** ride $g = 0.5$ to $r = 1$ at $1 - j1$, then cancel $-j1$ with $+j1$ *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**Component values ($\omega = 2\pi\cdot 500\ \text{MHz}$):** $C_p = \dfrac{0.5}{\omega Z_0} = \mathbf{3.18\ \text{pF}}$, $L_s = \dfrac{Z_0}{\omega} = \mathbf{15.9\ \text{nH}}$ *(3 marks)*. **Examiner's tip:** confirm $r_L = 2 > 1$ (equivalently $g_L = 0.5 < 1$) so the **shunt** element sits on the load side!

</div>
</div>

<!--
Optional self-check / exam walkthrough slide.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 8</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Tutorial 2 — Worked Smith chart matching problems</div>

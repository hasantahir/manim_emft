---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Revision 1: EMC, Maxwell, BVPs & Antennas'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Revision 1: worked exam-style tutorial
  problems covering Blocks 1, 2, 4, and 6 (clock spectra, crosstalk, Maxwell integral laws,
  coaxial Laplace, images, finite differences, common-mode cable radiation, and arrays).
  Hasan T Abbas, University of Glasgow.
block: 2
lectureTag: 'ENG3023 · Revision 1'
parts: ['Spectra & Maxwell', 'BVPs & Images', 'Antennas & Cables']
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
exportFilename: ENG3023-Revision-1-Worked-Problems
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Revision 1: <span>Worked Problems</span></h1>

<div class="cv-sub">Exam-style practice across Blocks 1, 2, 4, and 6 (EMC, Maxwell, BVPs &amp; Antennas)</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Revision Session 1 (50 minutes). Fills every course block not covered by Tutorial 1 (Block 3) and Tutorial 2 (Block 5).
Work calmly through 7 structured problems in pairs, revealing each derivation step only after students have attempted the setup.
-->

---
glow: left
---

<div class="eyebrow">Reference</div>

# Core Relations for Today's Problems

<div class="grid grid-cols-2 gap-8 mt-4" text-sm>
<div>

<div class="label">Blocks 1 &amp; 2 · Spectra, Crosstalk &amp; Maxwell</div>

- **Trapezoidal corners:** $f_1 = \dfrac{1}{\pi\tau}$ ($-20\ \text{dB/dec}$), $f_2 = \dfrac{1}{\pi\tau_r}$ ($-40\ \text{dB/dec}$)
- **Capacitive crosstalk:** $\dfrac{V_2}{V_1} = \dfrac{j\omega R_{\text{eq}} C_{12}}{1 + j\omega R_{\text{eq}}(C_{12}+C_2)}$
- **Wire magnetic field:** $H_\phi = \dfrac{I}{2\pi r}$, $\;B_\phi = \dfrac{\mu_0 I}{2\pi r}$
- **Parallel-loop mutual inductance:** $M = \dfrac{\mu_0\ell}{2\pi}\ln\!\left(\dfrac{d+w}{d}\right)$, $\;v = -M\dfrac{dI}{dt}$

</div>
<div>

<div class="label">Blocks 4 &amp; 6 · BVPs, Images &amp; Antennas</div>

- **Coaxial capacitance:** $C' = \dfrac{2\pi\varepsilon}{\ln(b/a)}$, $\;E_{\max} = \dfrac{V_0}{a\ln(b/a)}$
- **PCB return current:** $f(|x|\le x_0) = \dfrac{2}{\pi}\arctan\!\left(\dfrac{x_0}{h}\right)$
- **5-point Laplace stencil:** $V_{i,j} = \frac{1}{4}(V_{\text{N}}+V_{\text{S}}+V_{\text{E}}+V_{\text{W}})$
- **Cable emissions ($r = 3\ \text{m}$):** $|E_{\text{CM}}| = \dfrac{60\pi I_{\text{CM}}\ell}{\lambda r}$, $|E_{\text{DM}}| = \dfrac{120\pi^2 I_{\text{DM}}\ell s}{\lambda^2 r}$
- **Two-element array factor:** $AF(\theta) = 2\cos\!\left(\dfrac{kd\cos\theta + \alpha}{2}\right)$

</div>
</div>

<!--
Keep this one-page reference open while students attempt the problems on paper.
-->

---
part: 1
glow: right
clicks: 3
---

<div class="cues"><span class="cue calm">Work in pairs · ~5 min</span></div>

<div class="eyebrow">Problem 1 · Block 1 (Crosstalk &amp; Spectra)</div>

# Parallel PCB Traces Carrying a 40 MHz Clock

<div class="try mt-3" text-base>

Two short parallel PCB traces have $C_{12} = 0.8\ \text{pF}$, $C_2 = 7.2\ \text{pF}$, and $R_{\text{eq}} = 50\ \Omega$. Line 1 carries a $40\ \text{MHz}$ clock ($50\%$ duty cycle, $\tau_r = 2.5\ \text{ns}$). Find **(a)** the crosstalk corner frequency $f_c$ and $|V_2/V_1|$ in dB at $40\ \text{MHz}$ and at $f \gg f_c$, and **(b)** both clock spectral corners $f_1, f_2$.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$f_c = \frac{1}{2\pi R_{\text{eq}}(C_{12}+C_2)} = \frac{1}{2\pi(50)(8.0\times 10^{-12})} = \mathbf{398\ \text{MHz}}$$

</div>
<div class="dwhy">

**(a) High-pass corner:** $40\ \text{MHz} \ll f_c$, so we sit in the linear $+20\ \text{dB/dec}$ regime

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\small \left|\frac{V_2}{V_1}\right|_{40\ \text{MHz}} \approx \omega R_{\text{eq}} C_{12} = 0.0101 = \mathbf{-40.0\ \text{dB}}, \qquad \text{ceiling} = \frac{0.8}{8.0} = \mathbf{-20.0\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) Both regimes:** rises $+20\ \text{dB/dec}$ up to $398\ \text{MHz}$, then flattens at $-20\ \text{dB}$

</div>
</div>
<div v-click="3" class="dcheck">

**(b) Clock corners ($T = 25\ \text{ns} \Rightarrow \tau = 12.5\ \text{ns}$):** $f_1 = \dfrac{1}{\pi(12.5\ \text{ns})} = \mathbf{25.5\ \text{MHz}}$, $f_2 = \dfrac{1}{\pi(2.5\ \text{ns})} = \mathbf{127\ \text{MHz}}$. Harmonics above $127\ \text{MHz}$ fall at $-40\ \text{dB/dec}$ while capacitive pickup rises at $+20\ \text{dB/dec}$!

</div>
</div>

---
part: 1
glow: left
clicks: 3
---

<div class="cues"><span class="cue calm">Work in pairs · ~4 min</span></div>

<div class="eyebrow">Problem 2 · Block 2 (Ampère's Law &amp; Coaxial Shielding)</div>

# Magnetic Field Inside and Outside a Coaxial Cable

<div class="try mt-3" text-base>

A coaxial sensor cable (inner radius $a = 0.5\ \text{mm}$, outer braid inner radius $b = 2.0\ \text{mm}$) carries $I = 5\ \text{A}$ down the core and returns $-5\ \text{A}$ uniformly on the braid. **(a)** Find $H_\phi$ and $B_\phi$ at $r = 1.0\ \text{mm}$ between the conductors. **(b)** Prove $\vec{H} = 0$ outside the braid ($r > b$) and state the EMC consequence.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\oint_C \vec{H}\cdot d\vec{l} = H_\phi(2\pi r) = I \;\implies\; H_\phi = \frac{5}{2\pi(10^{-3})} = \mathbf{796\ \text{A/m}}$$

</div>
<div class="dwhy">

**(a) Amperian circle at $r = 1.0\ \text{mm}$:** encloses only the inner current $+5\ \text{A}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$B_\phi = \mu_0 H_\phi = (4\pi\times 10^{-7})(796) = \mathbf{1.00\ \text{mT}}$$

</div>
<div class="dwhy">

**(a) Flux density** inside the non-magnetic dielectric ($\mu_r = 1$)

</div>
</div>
<div v-click="3" class="dcheck">

**(b) Outside the braid ($r > b$):** $I_{\text{enc}} = (+5\ \text{A}) + (-5\ \text{A}) = \mathbf{0} \;\implies\; H_\phi(2\pi r) = 0 \;\implies\; \vec{H} = 0$. Coaxial geometry confines magnetic flux completely inside the cable — *provided* return current stays on the braid rather than taking a stray ground-loop path!

</div>
</div>

---
part: 1
glow: right
clicks: 3
---

<div class="cues"><span class="cue calm">Work in pairs · ~5 min</span></div>

<div class="eyebrow">Problem 3 · Block 2 (Faraday Induction)</div>

# Switching Inverter Bus Next to a Control Loop

<div class="try mt-3" text-base>

A $25\ \text{kHz}$ sinusoidal inverter cable ($I_{\text{peak}} = 40\ \text{A}$) runs $\ell = 0.8\ \text{m}$ parallel to a rectangular control loop of width $w = 2\ \text{cm}$ at separation $d = 8\ \text{cm}$. **(a)** Calculate the mutual inductance $M$. **(b)** Find the peak induced voltage $V_{\text{peak}}$ and suggest two practical mitigations.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$M = \frac{\mu_0\ell}{2\pi}\ln\!\left(\frac{d+w}{d}\right) = (2\times 10^{-7})(0.8)\ln\!\left(\frac{10}{8}\right) = \mathbf{35.7\ \text{nH}}$$

</div>
<div class="dwhy">

**(a) Exact strip integral:** $\ln(1.25) = 0.2231$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$V_{\text{peak}} = \omega M I_{\text{peak}} = 2\pi(25\times 10^3)(35.7\times 10^{-9})(40) = \mathbf{224\ \text{mV}}$$

</div>
<div class="dwhy">

**(b) Sinusoidal Faraday law:** $|j\omega M I_{\text{peak}}| = \omega M I_{\text{peak}}$

</div>
</div>
<div v-click="3" class="dcheck">

**Practical fixes:** (1) **Twist the control pair** (cancels net loop area by $>20\ \text{dB}$); (2) **route the inverter return right beside its supply cable** (turns the single wire into a tight differential pair so external $B$ cancels as $1/r^2$!).

</div>
</div>

---
part: 2
glow: left
clicks: 3
---

<div class="cues"><span class="cue calm">Work in pairs · ~5 min</span></div>

<div class="eyebrow">Problem 4 · Block 4 (Laplace's Equation)</div>

# Capacitance and Peak Stress in a PTFE Coaxial Cable

<div class="try mt-3" text-base>

A PTFE coaxial cable ($\varepsilon_r = 2.1$) has inner conductor radius $a = 1.0\ \text{mm}$ and outer shield radius $b = 3.5\ \text{mm}$. **(a)** Calculate its capacitance per unit length $C'$. **(b)** With $V_0 = 100\ \text{V}$ applied, find where the electric field is strongest and compute $E_{\max}$.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$C' = \frac{2\pi\varepsilon_r\varepsilon_0}{\ln(b/a)} = \frac{2\pi(2.1)(8.854\times 10^{-12})}{\ln(3.5)} = \mathbf{93.3\ \text{pF/m}}$$

</div>
<div class="dwhy">

**(a) Cylindrical Laplace solution:** $\ln(3.5) = 1.253$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$E_r(r) = \frac{V_0}{r\ln(b/a)} \;\implies\; E_{\max} = E_r(a) = \frac{100}{(10^{-3})(1.253)} = \mathbf{79.8\ \text{kV/m}}$$

</div>
<div class="dwhy">

**(b) Peak field sits at inner surface $r = a$** (smallest radius $\Rightarrow$ highest field!)

</div>
</div>
<div v-click="3" class="dcheck">

**Safety margin:** $79.8\ \text{kV/m}$ is $250\times$ below PTFE's dielectric breakdown strength ($\sim 20\ \text{MV/m}$). Notice that $E_{\max}$ is minimised for a fixed outer radius $b$ when $b/a = e \approx 2.72$!

</div>
</div>

---
part: 2
glow: right
clicks: 3
---

<div class="cues"><span class="cue calm">Work in pairs · ~4 min</span></div>

<div class="eyebrow">Problem 5 · Block 4 (Finite Differences &amp; Images)</div>

# Grid Relaxation and PCB Return-Current Width

<div class="try mt-3" text-base>

**(a)** A square shielded channel has top wall at $100\ \text{V}$ and its other three walls grounded ($0\ \text{V}$). Using a coarse grid with one central interior node, find the centre potential $V_c$ from the 5-point Laplace stencil. **(b)** A trace sits $h = 0.3\ \text{mm}$ above a ground plane: what percentage of return current stays within $\pm 0.9\ \text{mm}$?

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$V_c = \frac{V_{\text{top}} + V_{\text{bottom}} + V_{\text{left}} + V_{\text{right}}}{4} = \frac{100 + 0 + 0 + 0}{4} = \mathbf{25.0\ \text{V}}$$

</div>
<div class="dwhy">

**(a) Exact by symmetry:** even a single-node stencil hits the exact centre potential ($25\ \text{V}$)!

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{x_0}{h} = \frac{0.9\ \text{mm}}{0.3\ \text{mm}} = 3 \;\implies\; f = \frac{2}{\pi}\arctan(3) = \mathbf{79.5\%}$$

</div>
<div class="dwhy">

**(b) PCB $3h$ rule:** nearly $80\%$ of high-frequency return current hugs $|x| \le 3h$

</div>
</div>
<div v-click="3" class="dcheck">

**Layout lesson:** keep adjacent sensitive traces at least $3h$ away (centre-to-centre) and never place a ground-plane split within $\pm 3h$ of a fast clock trace!

</div>
</div>

---
part: 3
glow: left
clicks: 3
---

<div class="cues"><span class="cue calm">Work in pairs · ~5 min</span></div>

<div class="eyebrow">Problem 6 · Block 6 (Common-Mode Cable Radiation)</div>

# Sizing a Clamp-On Ferrite for a 150 MHz Cable

<div class="try mt-3" text-base>

A $0.5\ \text{m}$ unshielded cable carries $I_{\text{CM}} = 30\ \mu\text{A}$ at $150\ \text{MHz}$ ($\lambda = 2.0\ \text{m}$). **(a)** Find the broadside field at $r = 3\ \text{m}$ in $\text{dB}\mu\text{V/m}$ against the $40\ \text{dB}\mu\text{V/m}$ CISPR 32 limit. **(b)** Assuming a $50\ \Omega$ common-mode loop impedance, what minimum ferrite impedance $Z_{\text{CM}}$ gives $\ge 15\ \text{dB}$ suppression?

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$|E_{\text{CM}}| = \frac{60\pi(30\times 10^{-6})(0.5)}{(2.0)(3.0)} = \mathbf{471\ \mu\text{V/m}} = \mathbf{53.5\ \text{dB}\mu\text{V/m}}$$

</div>
<div class="dwhy">

**(a) Far field:** $20\log_{10}(471) = 53.5\ \text{dB}\mu\text{V/m}$ — **FAILS by $+13.5\ \text{dB}$**

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\small 15\ \text{dB} \iff 10^{15/20} = 5.62\times \;\implies\; \frac{50 + Z_{\text{CM}}}{50} \ge 5.62 \;\implies\; Z_{\text{CM}} \ge \mathbf{231\ \Omega}$$

</div>
<div class="dwhy">

**(b) Current divider:** adding series $Z_{\text{CM}}$ cuts $I_{\text{CM}}$ by $50/(50 + Z_{\text{CM}})$

</div>
</div>
<div v-click="3" class="dcheck">

**Hardware selection:** choose a standard clamp-on ferrite rated $\ge 250\text{–}300\ \Omega$ at $150\ \text{MHz}$ (check the manufacturer's impedance-vs-frequency curve!).

</div>
</div>

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue calm">Work in pairs · ~5 min</span></div>

<div class="eyebrow">Problem 7 · Block 6 (Two-Element Array)</div>

# Steering a Half-Wavelength Two-Element Array

<div class="try mt-3" text-base>

Two identical isotropic elements are spaced by $d = \lambda/2$ along the $z$-axis. **(a)** Write $|AF(\theta)|$ for in-phase excitation ($\alpha = 0$) and locate all maxima and nulls. **(b)** Repeat when the phase shift is changed to $\alpha = \pi$, and name both array types.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\alpha = 0:\quad |AF(\theta)| = 2\left|\cos\!\left(\frac{\pi}{2}\cos\theta\right)\right|$$

</div>
<div class="dwhy">

**(a) Broadside array:** max ($2$) at $\theta = \mathbf{90^\circ}$; nulls at $\theta = \mathbf{0^\circ, 180^\circ}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\alpha = \pi:\quad |AF(\theta)| = 2\left|\sin\!\left(\frac{\pi}{2}\cos\theta\right)\right|$$

</div>
<div class="dwhy">

**(b) End-fire array:** maxima ($2$) flip to $\theta = \mathbf{0^\circ, 180^\circ}$; null at $\theta = \mathbf{90^\circ}$

</div>
</div>
<div v-click="3" class="dcheck">

**Sanity check:** at $d = \lambda/2$, signals travelling along $\theta = 0^\circ$ experience an extra $\pi$ path-length delay — so $\alpha = 0$ cancels end-fire, while $\alpha = \pi$ compensates the delay and beams strictly along the axis!

</div>
</div>

---
part: 3
glow: left
---

<div class="eyebrow">Exam Discipline</div>

# Five Habits That Save Marks in Every Problem

<div class="flex flex-col gap-2.5 mt-4">
<div class="numrow"><span class="big-number text-gradient" text-3xl>1</span><div text-base>

**Check the regime before picking a formula:** compute $\sigma/(\omega\varepsilon)$, $kr = 2\pi r/\lambda$, or $A$ vs. $10\ \text{dB}$ first.

</div></div>
<div class="numrow"><span class="big-number text-gradient" text-3xl>2</span><div text-base>

**Keep SI units consistent:** convert $\text{cm} \to \text{m}$, $\mu\text{m} \to \text{m}$, $\text{MHz} \to \text{Hz}$ before substituting.

</div></div>
<div class="numrow"><span class="big-number text-gradient" text-3xl>3</span><div text-base>

**Watch $20\log_{10}$ vs. $10\log_{10}$:** fields, voltages, and currents use $20\log_{10}$; powers and hole counts ($n$) use $10\log_{10}$.

</div></div>
<div class="numrow"><span class="big-number text-gradient" text-3xl>4</span><div text-base>

**Check signs &amp; directions physically:** $\vec{E}\times\vec{H}$ always points along the wave; $r_L > 1$ starts with a shunt element.

</div></div>
<div class="numrow"><span class="big-number text-gradient" text-3xl>5</span><div text-base>

**Write one sentence of engineering judgement:** state whether a limit passes or fails and name one practical fix.

</div></div>
</div>

<!--
Wrap up Revision 1 calmly; remind students that Revision 2 walks through a complete mock Section A + Section B exam paper.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Revision 1</div>

<h1 class="cv-title">Well done. <span>Questions?</span></h1>

<div class="cv-sub">Next: Revision 2 — Full Mock Exam Walkthrough (Section A &amp; Section B)</div>

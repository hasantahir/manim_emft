---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 7: Boundary Value Problems'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 7: interface boundary conditions,
  Poisson & Laplace equations, coaxial capacitance, method of images & PCB return current,
  and Taylor-series finite differences.
  Hasan T Abbas, University of Glasgow.
block: 4
lectureTag: 'ENG3023 · Lecture 7'
parts: ['Boundary Conditions', 'Laplace & Images', 'Numerical Solvers']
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
exportFilename: ENG3023-Lecture-7-Boundary-Value-Problems
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Boundary Value <span>Problems</span></h1>

<div class="cv-sub">Lecture 7: interface laws, images, PCB return currents, and finite differences</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Calm, deliberate pacing — 18 slides for 50 minutes (~2.8 min/slide).

THE ARC (50 minutes):
- Opening (0:00–0:05): Quiet recall + today's PCB anchor (where does return current flow beneath a high-speed trace over a ground plane, and why does a split plane ruin EMC?).
- Part 1, Boundary Conditions (0:05–0:17): Deriving all four boundary conditions from pillbox & loop integrals (HFCS L1), dielectric refraction, and PEC shield boundary conditions (surface charge & current).
- Part 2, Laplace & Images (0:17–0:35): Poisson & Laplace equations, step-by-step coaxial cable capacitance derivation, Uniqueness theorem, Method of Images + Video 1 (Method of Images), and deriving the PCB ground-plane return-current profile (closing Lecture 2's 400 kV ground-doubling note and Lab 1!).
- Part 3, Numerical Solvers (0:35–0:50): Step-by-step Taylor-series finite-difference derivation (from HFCS L6!), Video 2 (Laplace grid relaxation), commercial EM solver landscape (FEM vs. FDTD, from HFCS L6), and summary.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Quiet start · 2 min reflection</span></div>

<div class="eyebrow">Opening · Recall &amp; PCB Layout Anchor</div>

# Where Does Return Current Flow in a Ground Plane?

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-start">
<div class="flex flex-col gap-4">
<div class="try" text-base>

**Today's PCB question:** A high-speed clock trace runs at height $h = 0.2\ \text{mm}$ above a solid copper ground plane. Does its return current spread evenly across the whole board — or crowd into a narrow strip underneath the trace? **And how wide is that strip?**

</div>
<div class="muted" text-base>

Building on your Year-2 electrostatics, we push deeper into **boundary conditions**, **Laplace's equation**, **images**, **measured PCB return-path discontinuities**, and **numerical finite differences**.

</div>
</div>
<div text-base>
<div class="label">Quick recall from Block 3</div>

- Why do real metal enclosures rarely achieve their solid-wall shielding?
- How did we get $\Gamma$ at a boundary in Lecture 6?

<div v-click="1" class="ans">

Seams, slots, and unshielded cables dominate enclosure leakage; $\Gamma$ came from enforcing continuity of tangential $\vec{E}$ and $\vec{H}$ across the interface — today we derive all four boundary conditions rigorously.

</div>
</div>
</div>

<!--
Clock 0:00 to 0:05 (5 min).
Start quietly. Every PCB designer hears "never route a clock over a split ground plane" — today we derive the exact Lorentzian current distribution that proves why!
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Boundary Conditions</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Four interface rules<br><span text="[#E0A82E]">from four integral laws.</span>
</h1>

---
part: 1
glow: left
---

<div class="eyebrow">Interface Laws · Pillbox &amp; Loop Limits</div>

# Shrinking a Pillbox and Loop Across Any Boundary

<img :src="'figures/lecture7/pillbox.svg'" class="fig mt-1" style="height: 165px" alt="An interface between medium 1 and medium 2 with surface charge rho_s. A Gaussian pillbox and thin rectangular Amperian loop straddle the boundary as height delta h shrinks to zero.">

<div class="compact mt-3">

| Integral law | Geometry ($\Delta h \to 0$) | General boundary condition | Source-free dielectrics ($\sigma_1, \sigma_2 < \infty$) |
|---|---|---|---|
| **Faraday** | Thin loop | $\hat{n}\times(\vec{E}_1 - \vec{E}_2) = 0$ | $E_{1t} = E_{2t}$ (**tangential $\vec{E}$ continuous**) |
| **Gauss (E)** | Thin pillbox | $\hat{n}\cdot(\vec{D}_1 - \vec{D}_2) = \rho_s$ | $D_{1n} = D_{2n}$ (when $\rho_s = 0$) |
| **Ampère** | Thin loop | $\hat{n}\times(\vec{H}_1 - \vec{H}_2) = \vec{J}_s$ | $H_{1t} = H_{2t}$ (when $\vec{J}_s = 0$) |
| **Gauss (B)** | Thin pillbox | $\hat{n}\cdot(\vec{B}_1 - \vec{B}_2) = 0$ | $B_{1n} = B_{2n}$ (**normal $\vec{B}$ continuous**) |

</div>

<!--
Clock 0:05 to 0:11 (6 min).
Adapted with HFCS Lecture 1's clean progression: derivatives blow up right at a material discontinuity, which is why we go back to the INTEGRAL laws of Lecture 2 to derive boundary conditions! Notice that as height delta_h -> 0, volume charge and flux enclosed by the thin loop vanish, leaving only surface charge rho_s and surface current J_s.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Boundary Conditions · Two Special Cases</div>

# Dielectric Refraction and Perfect Conductors (Shields)

<div class="grid grid-cols-2 gap-8 mt-3 items-start">
<div>
<img :src="'figures/lecture7/refraction.svg'" class="fig" style="height: 185px" alt="Electric field line refracting at an interface between dielectric 1 and higher-permittivity dielectric 2.">
<div class="label mt-2">

Case 1 · Dielectric interface ($\rho_s = 0$)

</div>
<div text-sm>

$E_{1t} = E_{2t}$ and $\varepsilon_1 E_{1n} = \varepsilon_2 E_{2n}$ give field-line refraction:

$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{\varepsilon_1}{\varepsilon_2}$$

Higher-$\varepsilon_r$ substrates pull electric field lines closer to parallel with the surface.

</div>
</div>
<div>
<img :src="'figures/lecture7/conductor.svg'" class="fig" style="height: 185px" alt="Above a perfect conductor, electric field lines arrive normal to the surface terminating on surface charge rho_s, and magnetic field lines run tangential above surface current J_s.">
<div class="label mt-2">

Case 2 · Perfect conductor ($\vec{E}_2 = \vec{H}_2 = 0$)

</div>
<div text-sm>

$$\hat{n}\times\vec{E}_1 = 0, \qquad \hat{n}\cdot\vec{D}_1 = \rho_s$$

$$\hat{n}\times\vec{H}_1 = \vec{J}_s, \qquad \hat{n}\cdot\vec{B}_1 = 0$$

$\vec{E}$ hits metal strictly **perpendicular**; $\vec{H}$ skims strictly **tangential**, inducing shield current $\vec{J}_s$.

</div>
</div>
</div>

<!--
Clock 0:11 to 0:16 (5 min).
Look at Case 2 on the right: this directly explains Lecture 6's slot antenna! Tangential H along a metal enclosure wall forces surface current J_s = n x H to flow across the metal; any seam perpendicular to J_s interrupts that current and radiates.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Laplace &amp; Images</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Solve the potential once,<br><span text="[#E0A82E]">know the fields everywhere.</span>
</h1>

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Analytical Tool 1 · Laplace's Equation in Cylindrical Coordinates</div>

# Deriving the Capacitance of a Coaxial Cable

<div class="muted" text-sm mt-1>

In a charge-free dielectric ($\rho_v = 0$), $\vec{E} = -\nabla V$ turns Gauss's law $\nabla\cdot(\varepsilon\vec{E}) = \rho_v$ into **Laplace's equation** $\nabla^2 V = 0$.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\frac{1}{r}\frac{d}{dr}\!\left(r\frac{dV}{dr}\right) = 0 \;\implies\; r\frac{dV}{dr} = A \;\implies\; V(r) = A\ln r + B$$

</div>
<div class="dwhy">

**1. Cylindrical symmetry ($V = V(r)$ only):** integrate twice between inner radius $a$ and outer shield $b$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$V(a) = V_0,\; V(b) = 0 \;\implies\; V(r) = V_0\,\frac{\ln(b/r)}{\ln(b/a)}$$

</div>
<div class="dwhy">

**2. Apply boundary conditions:** fixes both integration constants $A$ and $B$ uniquely

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$E_r = -\frac{dV}{dr} = \frac{V_0}{r\ln(b/a)}, \qquad Q' = \varepsilon E_r(a)\cdot 2\pi a = \frac{2\pi\varepsilon V_0}{\ln(b/a)}$$

</div>
<div class="dwhy">

**3. Differentiate for $\vec{E}$ and apply $\rho_s = \varepsilon E_r(a)$:** find charge per unit length $Q'$

</div>
</div>
<div v-click="4" class="dcheck">

**Capacitance per unit length:** $C' = \dfrac{Q'}{V_0} = \dfrac{2\pi\varepsilon}{\ln(b/a)}$. **RG-58 coax check** ($b/a \approx 3.3$, polyethylene $\varepsilon_r = 2.25$): $C' = \dfrac{2\pi(2.25\varepsilon_0)}{\ln(3.3)} \approx \mathbf{105\ \text{pF/m}}$ (datasheet: $101\ \text{pF/m}$ — matches within $4\%$!).

</div>
</div>

<!--
Clock 0:16 to 0:23 (7 min).
Walk calmly through this classic BVP recipe: (1) write PDE in matching coordinate system, (2) integrate, (3) enforce boundary conditions, (4) differentiate for E and compute engineering capacitance C'. Checking RG-58 against its real datasheet value (~101 pF/m) proves the formula works on real cables!
-->

---
part: 2
glow: right
---

<div class="eyebrow">Uniqueness &amp; Method of Images</div>

# Replace a Conducting Ground Plane by a Virtual Image

<img :src="'figures/lecture7/images.svg'" class="fig mt-2" style="height: 170px" alt="Left: charge +q at height h above a grounded plane. Right: plane replaced by an image charge -q at depth h producing identical field lines in the upper half-space.">

<div class="grid grid-cols-2 gap-8 mt-4" text-base>
<div>

<div class="label">Why images are exact (Uniqueness Theorem)</div>

Any potential $V$ that satisfies $\nabla^2 V = -\rho_v/\varepsilon$ inside a region **and** matches the boundary values is the **only** solution. Because $+q$ at $+h$ and $-q$ at $-h$ force $V = 0$ across the $z = 0$ mid-plane, the upper half-space solution is exact!

</div>
<div>

<div class="label">Closing Lecture 2's 400 kV Pylon Note</div>

Right beneath a line charge $+\rho_l$ at height $d = 10\ \text{m}$, the image $-\rho_l$ at $-d$ adds an **equal downward field** — doubling our Lecture 2 ground-level field from $3.2\ \text{kV/m}$ to **$6.4\ \text{kV/m}$**!

</div>
</div>

<!--
Clock 0:23 to 0:27 (4 min).
Explicitly remind students that the image solution is ONLY valid in the real half-space (z >= 0) — below the ground plane (z < 0), the real field is zero inside the metal!
-->

---
layout: video
part: 2
video: /videos/part4/P4-38-MethodOfImages.mp4
vtitle: Building the image solution
---

<div class="eyebrow">Method of Images · Video 1 of 2</div>

# Building the Image Solution

::right::

<div class="label">What to watch</div>

Adding the opposite image at $-h$ bends every electric field line to strike the $z = 0$ plane at exactly **$90^\circ$** — satisfying $\hat{n}\times\vec{E} = 0$ automatically.

<div class="label" mt-4>For currents too</div>

A horizontal current $+I$ above a ground plane creates an **opposite image $-I$** beneath it — modelling the return current flowing in the copper plane.

<!--
Clock 0:27 to 0:30 (3 min).
Play once quietly.
-->

---
part: 2
glow: left
clicks: 3
---

<div class="eyebrow">Answering Our Opening PCB Question · Return Current</div>

# How Tightly Does Return Current Crowd Beneath a Trace?

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$H_x(x,0) = 2\cdot\frac{I}{2\pi\sqrt{h^2+x^2}}\,\frac{h}{\sqrt{h^2+x^2}} = \frac{I}{\pi}\,\frac{h}{h^2 + x^2}$$

</div>
<div class="dwhy">

**1. Superpose trace $+I$ at $+h$ and image $-I$ at $-h$:** vertical $H_z$ cancels at $z = 0$; horizontal $H_x$ doubles

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$J_s(x) = -\frac{I}{\pi}\,\frac{h}{h^2+x^2}, \qquad f(|x|\le x_0) = \frac{2}{\pi}\arctan\!\left(\frac{x_0}{h}\right)$$

</div>
<div class="dwhy">

**2. PEC rule $\vec{J}_s = \hat{n}\times\vec{H}$:** integrate across $[-x_0, x_0]$ for enclosed return fraction

</div>
</div>
<div v-click="3" class="dcheck">

**4-layer PCB reality ($h = 0.2\ \text{mm}$):** $50\%$ of high-frequency return current flows within $|x| \le h$ ($0.4\ \text{mm}$ strip) and **$80\%$** within $|x| \le 3h$ (**$1.2\ \text{mm}$ strip**)! Cutting a split in the ground plane beneath that strip forces current around the slot, exploding loop area and radiated emissions.

</div>
</div>

<div class="lab mt-2" style="font-size: 0.88rem">

**Lab 1 connection (Crosstalk):** for $x \gg h$, $J_s(x)/J_s(0) \approx (h/x)^2$ *(Ott §10.6.1)* — halving trace height $h$ cuts crosstalk by **$4\times$ ($-12\ \text{dB}$)** without widening board spacing!

</div>

<!--
Clock 0:30 to 0:33 (3 min).
Every practising PCB layout engineer uses the "3h spacing rule" and "never cross a ground split". Here, students derive BOTH rules in two clean lines from Method of Images + boundary condition J_s = n x H!
-->

---
part: 2
glow: right
---

<div class="eyebrow">Hardware Proof · Measured PCB Ground-Plane Slots (Ott §16.3.1, Table 16-1)</div>

# Measured Ground-Plane Slots (Ott Table 16-1)

<div class="grid grid-cols-[1.08fr_1fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture7/ground-slot.svg'" class="fig" style="height: 255px" alt="Three PCB ground plane cases: solid plane with tight return current underneath the trace, slotted plane forcing return current into a wide radiating detour, and a row of non-overlapping vias letting current weave between holes cleanly.">
</div>
<div>
<div class="label">Drop across 1 in of plane (10 MHz, 3 ns edge)</div>
<div class="compact mt-2">

| Ground-plane geometry | Measured $V_{\text{gnd}}$ | Penalty |
|---|---|---|
| **Solid copper plane** | **$15\ \text{mV}$** | $0\ \text{dB}$ |
| **$0.5\ \text{in}$ slot** | $26\ \text{mV}$ | $+4.8\ \text{dB}$ |
| **$1.0\ \text{in}$ slot** | $49\ \text{mV}$ | $+10.3\ \text{dB}$ |
| **$1.5\ \text{in}$ slot** | **$75\ \text{mV}$** | **$+14.0\ \text{dB}$ ($5\times$!)** |
| **15 non-overlapping vias (1 in)** | **$15\ \text{mV}$** | **$0\ \text{dB}$!** |

</div>
</div>
</div>

<div class="dcheck mt-3">

**PCB takeaway (Ott §16.3.1 · Sevgi §10.6):** never route fast clocks across a split plane — and leave copper webs between connector via antipads so high-frequency return current never detours!

</div>

<!--
Clock 0:33 to 0:36 (3 min).
Students love real lab data: Ott's Table 16-1 proves quantitatively why overlapping via antipads ("Swiss cheese" slots) blow up ground-plane impedance by +14 dB, while keeping tiny copper bridges between holes drops the penalty back to 0 dB!
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Numerical Solvers</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
When geometry is arbitrary,<br><span text="[#E0A82E]">turn calculus into algebra.</span>
</h1>

---
part: 3
glow: right
clicks: 4
---

<div class="eyebrow">Analytical Tool 2 · Finite-Difference Method</div>

# Deriving the 5-Point Laplace Stencil From Taylor Series

<div class="grid grid-cols-[0.95fr_1.35fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture7/stencil.svg'" class="fig" style="height: 210px" alt="Square finite-difference grid of spacing h showing node V_{i,j} connected to its four neighbours.">
<div v-click="4" class="dcheck mt-2.5">

**Physical meaning:** at every charge-free node, Laplace's equation says the potential equals the **exact average of its four neighbours** — accurate to $O(h^2)$!

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$V(x \pm h) = V(x) \pm h V'(x) + \frac{h^2}{2}V''(x) \pm \frac{h^3}{6}V'''(x) + O(h^4)$$

</div>
<div class="dwhy">

**1. Taylor-expand forward and backward** around grid node $x$ with spacing $h$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$V''(x) = \frac{V(x+h) - 2V(x) + V(x-h)}{h^2} + O(h^2)$$

</div>
<div class="dwhy">

**2. Add the two series:** odd derivatives ($V', V'''$) cancel automatically!

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} = 0 \;\implies\; V_{i,j} = \frac{V_{i+1,j} + V_{i-1,j} + V_{i,j+1} + V_{i,j-1}}{4}$$

</div>
<div class="dwhy">

**3. Apply in $x$ and $y$:** PDE becomes a simple algebraic average iterated over the grid

</div>
</div>
</div>
</div>

<!--
Clock 0:35 to 0:41 (6 min).
Directly enriched from HFCS Lecture 6! Showing the Taylor expansion explains WHY central differencing achieves second-order accuracy O(h^2) instead of treating the 4-neighbour average as an unmotivated recipe.
-->

---
layout: video
part: 3
video: /videos/part4/P4-36-LaplaceRelaxation.mp4
vtitle: Watching a finite-difference grid relax
---

<div class="eyebrow">Numerical Solvers · Video 2 of 2</div>

# Watching the Grid Relax to the Unique Solution

::right::

<div class="label">What to watch</div>

Starting from zero inside a rectangular shielded channel with a fixed top voltage, repeated averaging sweeps inward from the boundaries until every interior node stops changing.

<div class="label" mt-4>Why it always works</div>

By the **Uniqueness Theorem**, whichever initial guess you start from, relaxation converges to the **exact same potential**.

<!--
Clock 0:41 to 0:44 (3 min).
Play once quietly.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Industrial Practice · Commercial EM Solvers</div>

# How Modern EMC &amp; RF Software Scales This Up

<div class="compact mt-4">

| Method | Commercial tools | Core discretisation | Best EMC / RF use case |
|---|---|---|---|
| **FDTD** *(Time domain)* | CST Studio, OpenEMS | Central differences in space &amp; time (Yee lattice, Lecture 4) | Broadband transient EMI, full-chassis shielding &amp; slots (one run $\to$ FFT) |
| **FEM** *(Frequency domain)* | Ansys HFSS, COMSOL | Tetrahedral finite elements solving $\nabla\times\nabla\times\vec{E} - k^2\vec{E} = 0$ | Curved connectors, vias, cavities, high-$Q$ filters at discrete frequencies |
| **MoM** *(Surface integral)* | FEKO, NEC | Discretises *only* metal surfaces &amp; wires (no air-box mesh) | Wire harnesses, car-body antennas, open-area radiation |

</div>

<div class="dcheck mt-4">

**Engineering discipline:** software never replaces physics — always verify a 3D solver against an **analytical bound** (coax $C'$, image return current, or $SE_{\text{slot}}$) before trusting a mesh!

</div>

<!--
Clock 0:44 to 0:47 (3 min).
Adapted from HFCS Lecture 6's EM Simulation Methods overview. Gives students clear vocabulary for industrial tools they will meet in placements and final-year projects.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Summary</div>

# Four Ideas to Carry Forward

<div class="sum-grid">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

**Boundary conditions** come from shrinking a pillbox and loop: tangential $\vec{E}$ and normal $\vec{B}$ are always continuous; on a PEC shield, $\hat{n}\cdot\vec{D} = \rho_s$ and $\hat{n}\times\vec{H} = \vec{J}_s$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

**Laplace's equation ($\nabla^2 V = 0$)** yields exact cable parameters like coaxial $C' = 2\pi\varepsilon/\ln(b/a)$ ($\sim 105\ \text{pF/m}$ for RG-58).

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

**Method of images** proves $80\%$ of PCB high-frequency return current flows within $|x| \le 3h$ directly under the trace — explaining the $3h$ rule and why split ground planes radiate.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

**Taylor-series finite differences** turn $\nabla^2 V = 0$ into a 4-neighbour average ($O(h^2)$) — the foundation behind FDTD and FEM field solvers.

</div></div>
</div>

<p class="say small" mt-4>Next block: <span class="mark">The Smith Chart and Impedance Matching</span> (Lecture 8 &amp; Tutorial 2).</p>

<div class="reading">

**Further reading — Paul (2nd ed.):** App. B (§B.3, §B.7), Ch. 7 (§7.6.1), Ch. 11 (§11.2.4–11.2.5). &nbsp; **Companions:** **Ott (2009)** §10.6 (pp. 391–409: plane current distribution), §16.1–16.3 (pp. 622–635: slots &amp; stackup); **Sevgi (2017)** §10.6; Ulaby Ch. 4.

</div>

<!--
Clock 0:47 to 0:50 (3 min).
Calm close.
-->

---
part: 3
glow: left
clicks: 3
---

<div class="cues"><span class="cue exam">Exam Practice · Section A (8 marks)</span></div>

<div class="eyebrow">Self-Check · Refraction &amp; PCB Return-Current Width</div>

# Review Question: Dielectric Interface &amp; Image Plane

<div class="try mt-3" text-base>

**(a)** An electric field line in air ($\varepsilon_{r1} = 1$) strikes a charge-free FR-4 surface ($\varepsilon_{r2} = 4.4$) at $\theta_1 = 30^\circ$ from the normal. Find the angle $\theta_2$ inside the FR-4. *(4 marks)* **(b)** A PCB clock trace lies $h = 0.25\ \text{mm}$ above a solid ground plane. Find the total strip width ($2x_0$) carrying **$75\%$** of the high-frequency return current. *(4 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\tan\theta_2 = \frac{\varepsilon_{r2}}{\varepsilon_{r1}}\tan\theta_1 = 4.4\tan 30^\circ = 2.540 \;\implies\; \theta_2 = \mathbf{68.5^\circ}$$

</div>
<div class="dwhy">

**(a) Field-line refraction:** higher $\varepsilon_r$ bends $\vec{E}$ closer to the surface *(4 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{2}{\pi}\arctan\!\left(\frac{x_0}{h}\right) = 0.75 \;\implies\; \frac{x_0}{h} = \tan(67.5^\circ) = 2.414$$

</div>
<div class="dwhy">

**(b) Invert cumulative current integral** ($\frac{3\pi}{8}\ \text{rad} = 67.5^\circ$) *(2 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**Total strip width:** $x_0 = 2.414(0.25\ \text{mm}) = 0.604\ \text{mm} \;\Rightarrow\; 2x_0 = \mathbf{1.21\ \text{mm}}$ *(2 marks)*. **Examiner's tip:** read carefully whether the question asks for half-width $x_0$ or total strip width $2x_0$!

</div>
</div>

<!--
Optional self-check / exam walkthrough slide.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 7</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: The Smith chart and matching networks</div>

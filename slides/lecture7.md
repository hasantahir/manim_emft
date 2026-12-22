---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 7: Boundary Value Problems'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 7: boundary conditions at dielectric and
  conducting interfaces; Poisson's and Laplace's equations; uniqueness, the method of images,
  separation of variables and numerical relaxation.
  Hasan T Abbas, University of Glasgow.
block: 4
lectureTag: 'ENG3023 · Lecture 7'
parts: ['Boundary Conditions', 'Poisson and Laplace', 'Uniqueness and Images', 'Solving Laplace']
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

<div class="cv-kicker">ENG3023 · Electromagnetic Compatibility</div>

<h1 class="cv-title">Boundary Value <span>Problems</span></h1>

<div class="cv-sub">Lecture 7: what the edges of a problem decide about the inside</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes).
Part 1, boundary conditions, 0:02 to 0:15 (P4-33, P4-34, P4-35, refraction example).
Part 2, Poisson's and Laplace's equations, 0:15 to 0:25 (P4-40, coaxial capacitance exercise).
Part 3, uniqueness and the method of images, 0:25 to 0:36 (P4-37, P4-38).
Part 4, separation of variables and relaxation, 0:36 to 0:48 (P4-39, P4-36, hand relaxation).
Close, 0:48 to 0:50.
-->

---
glow: right
clicks: 1
---

<!-- active-learning -->

<div class="cues"><span class="cue">Warm-up · no notes</span><Countdown :seconds="120" label="recall" /></div>

<div class="eyebrow">Warm-up</div>

# Two Questions from Last Time

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-6">
<div class="flex flex-col gap-5">
<div class="try">

**1.** A wave in air meets glass ($\varepsilon_r = 4$) at normal incidence. What is $\Gamma$?

<div v-click="1" class="ans">

$\Gamma = (188.5 - 377)/(188.5 + 377) = -1/3$.

</div>
</div>
<div class="try">

**2.** Name the three terms of shielding effectiveness.

<div v-click="1" class="ans">

Reflection $R$, absorption $A$, multiple re-reflections $B$.

</div>
</div>
</div>
<div>

<div class="label">Common questions</div>

- Why is a magnetic field near a source hard to shield? *Low wave impedance means little reflection loss.*
- When can I drop $B$? *When $A$ exceeds about 10 dB.*

</div>
</div>

<!--
Clock: first 3 minutes. Retrieval practice: students answer both on paper with no notes (2 min), then click to reveal.
"You asked": replace these with the top two answers to last lecture's Menti question "What is still unclear?", one line of response each. The ones here are the usual sticking points.
-->

---
glow: right
---

<div class="eyebrow">Today · Motivating Problem</div>

# Why Boundary Value Problems?

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-start">
<div>

Maxwell's equations hold everywhere, but an engineering problem is determined by its **boundaries**: a trace above a ground plane, a cable inside a shield, or a metallic enclosure.

A **boundary value problem** asks: given the governing PDE inside a region and values on its boundary, what is the field? Trace capacitance, enclosure fields, and numerical field solvers all rest on this framework.

</div>
<div>
<div class="try" text-base>

**Today's problem:** A PCB trace runs $1\ \text{mm}$ above a solid ground plane. **How is its return current distributed across the plane, and what happens if a slot cuts the plane beneath the trace?**

</div>
<p class="say small" mt-5>Maxwell's equations specify how a field varies; <span class="mark">boundary conditions</span> fix the unique solution.</p>
</div>
</div>

<!--
Clock 0:03 to 0:05 (2 min). Introduce the PCB return-current problem and motivate boundary conditions, Laplace's equation, and image theory.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Boundary Conditions</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
What crosses an interface,<br><span text="[#E0A82E]">and what jumps.</span>
</h1>

---
part: 1
glow: left
---

<div class="eyebrow">Boundary Conditions</div>

# Four Conditions from Four Laws

<img :src="'figures/lecture7/pillbox.svg'" class="fig mt-1" style="height: 170px" alt="An interface between medium 1 and medium 2 carries surface charge rho s. A Gauss pillbox straddles it, with D 1n above and D 2n below; its height delta h shrinks to zero. A thin rectangular loop also straddles it, with tangential fields E 1t above and E 2t below.">

<div class="grid grid-cols-[1fr_1.4fr] gap-10 mt-2 items-center">
<div class="say small">

Shrink a pillbox (Gauss) and a thin loop (Faraday, Ampère) onto the interface; only the faces parallel to it survive.

</div>
<div class="compact">

| Law | Condition at the interface |
|---|---|
| Gauss, $\oint \vec{D}\cdot d\vec{S} = Q$ | $D_{1n} - D_{2n} = \rho_s$ |
| Gauss for $\vec{B}$, $\oint \vec{B}\cdot d\vec{S} = 0$ | $B_{1n} = B_{2n}$ |
| Faraday | $E_{1t} = E_{2t}$ |
| Ampère | $\hat{n}\times(\vec{H}_1 - \vec{H}_2) = \vec{J}_s$ ($H_{1t} - H_{2t} = J_s$, with $\vec{J}_s\perp\vec{H}_t$) |

</div>
</div>

<!--
Clock 0:02 to 0:05 (3 min). With no surface current, tangential H is continuous; with no surface charge, normal D is continuous. Lecture 6 used the tangential conditions to derive Gamma.
-->

---
layout: video
part: 1
video: /videos/part4/P4-33-PillboxBoundary.mp4
vtitle: Pillbox and loop at an interface
---

<div class="eyebrow">Boundary Conditions</div>

# Shrinking the Pillbox

::right::

<div class="label">Idea</div>

As the pillbox height goes to zero its sides vanish, leaving only the flux through top and bottom: normal $\vec{D}$ jumps by $\rho_s$. A loop of zero area encloses no changing flux: tangential $\vec{E}$ is continuous.

<div class="label">Learning outcome</div>

Derive the boundary conditions from the integral laws.

<!--
Clock 0:05 to 0:07 (2 min).
-->

---
part: 1
glow: right
clicks: 1
---

<div class="eyebrow">Boundary Conditions</div>

# Field Lines Refract at a Dielectric Interface

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-2 items-center">
  <img :src="'figures/lecture7/refraction.svg'" class="fig" style="height: 270px" alt="A red field line in medium 1 meets the interface at theta 1 from the normal and continues into medium 2, which has higher permittivity, at a larger angle theta 2. Tangential E and normal epsilon E are continuous.">
  <div>

With no surface charge, $E_{1t} = E_{2t}$ and $\varepsilon_1E_{1n} = \varepsilon_2E_{2n}$, so

$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{\varepsilon_1}{\varepsilon_2}$$

**Example.** $\varepsilon_{r1} = 2$, $\varepsilon_{r2} = 5$, and $\vec{E}_1 = 3\hat{x} + 4\hat{n}$ V/m at the interface. Find $\vec{E}_2$.

<div v-click="1">

$E_{2t} = 3$, $E_{2n} = \tfrac{2}{5}(4) = 1.6$, so $\vec{E}_2 = 3\hat{x} + 1.6\hat{n}$ V/m

$\theta_1 = 36.9^\circ$, $\theta_2 = 61.9^\circ$: the line bends **away** from the normal in the denser medium.

</div>
</div>
</div>

<!--
Clock 0:07 to 0:10 (3 min). n-hat is the unit normal pointing from medium 1 into medium 2.
-->

---
layout: video
part: 1
video: /videos/part4/P4-34-FieldLineRefraction.mp4
vtitle: Refraction of field lines
---

<div class="eyebrow">Boundary Conditions</div>

# Raising $\varepsilon_2$

::right::

<div class="label">Idea</div>

Lines of $\vec{D}$ cross an interface at $35^\circ$. The tangential part of $\vec{E}$ is kept and the normal part scaled by $\varepsilon_1/\varepsilon_2$; as $\varepsilon_2$ rises the lines bend further from the normal.

<div class="label">Learning outcome</div>

Apply $\tan\theta_1/\tan\theta_2 = \varepsilon_1/\varepsilon_2$.

<!--
Clock 0:10 to 0:11 (1 min).
-->

---
part: 1
glow: left
---

<div class="eyebrow">Boundary Conditions</div>

# At a Perfect Conductor

<img :src="'figures/lecture7/conductor.svg'" class="fig mt-2" style="height: 175px" alt="Above a perfect conductor, red E lines arrive normal to the surface and end on positive surface charges; blue H lines run parallel to the surface above a surface current J s flowing out of the page.">

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

Inside a perfect conductor all fields vanish, so medium 2 contributes nothing:

$$E_t = 0,\qquad D_n = \rho_s$$

$$H_t = J_s,\qquad B_n = 0$$

</div>
<div>

- <span class="efield">$\vec{E}$</span> meets the surface at right angles; the surface is an equipotential.
- <span class="hfield">$\vec{H}$</span> skims along the surface, carried by $\vec{J}_s$.
- A real metal at high frequency behaves almost the same, within a few skin depths.

</div>
</div>

<!--
Clock 0:11 to 0:13 (2 min).
-->

---
layout: video
part: 1
video: /videos/part4/P4-35-ConductorBoundary.mp4
vtitle: Fields at a perfect conductor
---

<div class="eyebrow">Boundary Conditions</div>

# Charges and Currents on a Shield

::right::

<div class="label">Idea</div>

No field can exist inside, so tangential $\vec{E}$ and normal $\vec{B}$ vanish at the surface. $\vec{E}$ lines end on surface charge; $\vec{H}$ is carried by surface current. A shield works by carrying exactly the charges and currents that cancel the field inside.

<div class="label">Learning outcome</div>

State the four conditions at a conductor and link them to shielding.

<!--
Clock 0:13 to 0:15 (2 min).
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Poisson and Laplace</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
One equation<br><span text="[#E0A82E]">for the potential.</span>
</h1>

---
part: 2
glow: right
---

<div class="eyebrow">Poisson and Laplace</div>

# From Gauss's Law to Poisson's Equation

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

In a static, linear, homogeneous region, $\nabla\cdot\vec{D} = \rho_v$ and $\vec{E} = -\nabla V$ give

$$\nabla^2 V = -\frac{\rho_v}{\varepsilon}\qquad\text{(Poisson)}$$

and, where there is no charge,

$$\nabla^2 V = 0\qquad\text{(Laplace)}$$

Most EMC geometries (conductors at fixed voltages, charge-free space between) need only Laplace.

</div>
<div class="compact">

The Laplacian in the three coordinate systems

| | $\nabla^2 V$ |
|---|---|
| Cartesian | $\dfrac{\partial^2 V}{\partial x^2} + \dfrac{\partial^2 V}{\partial y^2} + \dfrac{\partial^2 V}{\partial z^2}$ |
| Cylindrical | $\dfrac{1}{\rho}\dfrac{\partial}{\partial\rho}\left(\rho\dfrac{\partial V}{\partial\rho}\right) + \dfrac{1}{\rho^2}\dfrac{\partial^2 V}{\partial\phi^2} + \dfrac{\partial^2 V}{\partial z^2}$ |
| Spherical | $\dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial V}{\partial r}\right) + \cdots$ |

</div>
</div>

<!--
Clock 0:15 to 0:18 (3 min). Show the full spherical form from the formula sheet if needed.
-->

---
layout: video
part: 2
video: /videos/part4/P4-40-PoissonCurvature.mp4
vtitle: Poisson's equation as curvature
---

<div class="eyebrow">Poisson and Laplace</div>

# Curvature Means Charge

::right::

<div class="label">Idea</div>

Between two plates with no charge, $V$ is a straight line. Add a layer of positive charge and $V$ bends downward there only; outside it $V$ stays straight, so $\vec{E}$ is uniform on each side and jumps across the charge.

<div class="label">Learning outcome</div>

Read $d^2V/dx^2 = -\rho_v/\varepsilon$ as a statement about curvature.

<!--
Clock 0:18 to 0:20 (2 min).
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">Poisson and Laplace · Exercise</div>

# Capacitance of a Coaxial Cable

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

A coaxial cable has inner radius $a$, outer radius $b$, $V = V_0$ on the inner conductor and $V = 0$ on the outer. Laplace in cylindrical coordinates, with $V = V(\rho)$ only:

$$\frac{1}{\rho}\frac{d}{d\rho}\left(\rho\frac{dV}{d\rho}\right) = 0$$

1. Solve for $V(\rho)$.
2. Find the capacitance per metre.
3. Evaluate it for $a = 0.45$ mm, $b = 1.47$ mm, $\varepsilon_r = 2.25$.

</div>
<div v-click="1">

Integrate twice: $V = A\ln\rho + B$; the boundary values give

$$V(\rho) = V_0\,\frac{\ln(b/\rho)}{\ln(b/a)}$$

$E_\rho = V_0/[\rho\ln(b/a)]$, $\rho_s = \varepsilon E_\rho$ at $\rho = a$, so

$$C' = \frac{2\pi\varepsilon}{\ln(b/a)}$$

$C' = \dfrac{2\pi(2.25)(8.854\times10^{-12})}{\ln 3.27} \approx 106$ pF/m, close to a common 50 $\Omega$ cable.

</div>
</div>

<!--
Clock 0:20 to 0:25 (5 min).
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Uniqueness and Images</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Any solution that fits<br><span text="[#E0A82E]">is the solution.</span>
</h1>

---
part: 3
glow: right
---

<div class="eyebrow">Uniqueness and Images</div>

# The Uniqueness Theorem

<div class="grid grid-cols-[1.1fr_1fr] gap-10 mt-6">
<div>

If $V$ satisfies Poisson's (or Laplace's) equation in a region **and** takes the given values on its boundary, then it is the **only** such solution.

*Sketch.* If $V_1$ and $V_2$ both fit, $W = V_1 - V_2$ satisfies Laplace with $W = 0$ on the boundary. Then

$$\int_v |\nabla W|^2\,dv = \oint_S W\,\nabla W\cdot d\vec{S} = 0$$

so $\nabla W = 0$ everywhere and $W = 0$.

</div>
<div>

- Any valid construction is admissible: trial solution (ansatz), symmetry, images, series, or numerics.
- Once a solution satisfies both the PDE and all boundary conditions, it is **unique**.
- The same principle lets a numerical field solver verify convergence.

</div>
</div>

<!--
Clock 0:25 to 0:28 (3 min).
-->

---
layout: video
part: 3
video: /videos/part4/P4-37-Uniqueness.mp4
vtitle: Two methods, one answer
---

<div class="cues"><span class="cue opt">Self-study clip</span></div>

<div class="eyebrow">Uniqueness and Images</div>

# Two Methods, One Answer

::right::

<div class="label">Idea</div>

A line charge above a grounded plane, solved twice: once by writing down an image charge, once by relaxing a grid with the same charge and boundary values. The two sets of equipotentials lie on top of each other.

<div class="label">Learning outcome</div>

Explain why a clever guess, such as an image, is a valid method.

<!--
Clock 0:28 to 0:30 (2 min).
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">Demo · Laplace · Predict</div>

# Where Is the 50% Line?

<div class="say small" mt-4 mr-32>

Conductive paper: a small dot electrode at 10 V, 10 cm from a straight bar at 0 V. Where does the 5 V line cross between them?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['About halfway', 'Closer to the bar', 'Much closer to the dot']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

In 2D the dot is a line charge and the bar a ground plane; by images $V \propto \ln(r_2/r_1)$. The 50% line needs $r_2/r_1 = \sqrt{2d/a} \approx 10$, about 1.8 cm from the dot.

The potential drops steeply near a small electrode: sharp points have strong fields.

</div>
</div>

<!--
Live demo, about 8 minutes, run as predict, observe, explain: vote on Menti (1 min); if 30 to 70 percent are right, two minutes with a neighbour and re-vote; run the demo; a pair who changed their mind explains; click to reveal. Kit: Teledeltos paper with silver-paint electrodes (two bars; dot and bar; bars with a floating circle), 10 V supply, a multimeter per group. Groups mark 2, 5 and 8 V points. Fallback: pre-marked photographed sheets.
To make room, set the video that follows as pre-lecture viewing and spend less time on it in class.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Uniqueness and Images</div>

# The Method of Images

<img :src="'figures/lecture7/images.svg'" class="fig mt-1" style="height: 165px" alt="Left: a charge plus q at height h above a grounded plane, with red field lines arriving normal to the plane. Right: the plane removed and an image charge minus q placed at depth h; the field lines above the dashed V = 0 mid-plane are identical, and continue smoothly to the image.">

<div class="grid grid-cols-2 gap-10 mt-2">
<div>

Replace the plane by an image $-q$ at depth $h$. Above the plane

$$V = \frac{q}{4\pi\varepsilon}\left(\frac{1}{R_+} - \frac{1}{R_-}\right)$$

which is zero on the plane: the boundary condition holds, so by uniqueness this is the field.

</div>
<div>

The induced surface charge is

$$\rho_s = \varepsilon E_n = -\frac{qh}{2\pi\left(x^2 + y^2 + h^2\right)^{3/2}}$$

and it adds up to exactly $-q$.

</div>
</div>

<!--
Clock 0:30 to 0:32 (2 min). Valid only in the real region (above the plane).
-->

---
layout: video
part: 3
video: /videos/part4/P4-38-MethodOfImages.mp4
vtitle: Method of images
---

<div class="eyebrow">Uniqueness and Images</div>

# Building the Image

::right::

<div class="label">Idea</div>

A charge's own field meets a grounded plane at an angle, so the plane would not be an equipotential. Add an image $-q$ below and remove the plane: the mid-plane is at $V = 0$ and every line crosses it at right angles. Keep the real half.

<div class="label">Learning outcome</div>

Replace a ground plane by an image and find the induced charge.

<!--
Clock 0:32 to 0:34 (2 min).
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Vote by hand</span><Countdown :seconds="30" label="commit" /></div>

<div class="eyebrow">Uniqueness and Images</div>

# Predict: Where Images Apply

<div class="say small" mt-6>

A charge $+q$ sits at height $h$ above a grounded conducting plane ($z = 0$). We replace the plane by an image $-q$ at $z = -h$ and compute $V(x,y,z)$ from the pair. Where is this potential valid?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Above the plane (z ≥ 0) only', 'Everywhere in space', 'Below the plane (z ≤ 0) only', 'Only on the plane z = 0']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

Only in the **real** region $z \ge 0$. Inside the grounded conductor ($z < 0$) the true field is **zero**—the image charge is a mathematical substitute, not a real charge sitting below the metal.

</div>
</div>

<!--
Clock 0:33 to 0:35 (2 min). Catches the most common exam error on image-theory problems.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Uniqueness and Images</div>

# Images in EMC: a Trace over a Ground Plane

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

A wire of radius $a$ at height $h$ above a ground plane behaves like the wire plus its image at depth $h$:

$$C' = \frac{2\pi\varepsilon}{\cosh^{-1}(h/a)} \approx \frac{2\pi\varepsilon}{\ln(2h/a)}$$

For $a = 0.5$ mm, $h = 5$ mm in air: $C' \approx 18.6$ pF/m.

<div class="lab">

<b>Lab 1 connection (Crosstalk):</b> moving a trace closer to the ground plane pulls its field lines into the plane and reduces mutual capacitance $C_{12}$ and loop area.

</div>

</div>
<div>

- The return current flows in the plane **under** the trace, like the image current.
- The loop formed by the current and its image has area set by $h$: halve $h$, halve the loop.
- Smaller loops mean less radiation (Lecture 9) and less crosstalk (lab).
- A slot in the plane under a trace forces the return current around it, and the loop grows.

</div>
</div>

<!--
Clock 0:34 to 0:36 (2 min). Link to the crosstalk lab.
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · Solving Laplace</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Series on paper,<br><span text="[#E0A82E]">grids on a computer.</span>
</h1>

---
part: 4
glow: left
---

<div class="eyebrow">Solving Laplace</div>

# Separation of Variables

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

A trough of width $a$ and height $b$: the top at $V_0$, the other three sides grounded. Try $V = X(x)\,Y(y)$:

$$\frac{X''}{X} = -\frac{Y''}{Y} = -k^2$$

The grounded sides allow $X = \sin(n\pi x/a)$ and $Y = \sinh(n\pi y/a)$. Match the top with a Fourier sine series:

</div>
<div>

$$V(x,y) = \frac{4V_0}{\pi}\sum_{n\ \text{odd}}\frac{1}{n}\,\sin\frac{n\pi x}{a}\,\frac{\sinh(n\pi y/a)}{\sinh(n\pi b/a)}$$

- Each term satisfies Laplace and the three grounded sides.
- The sum of terms matches the top.
- Below the top, high $n$ dies away fast: a few terms are enough inside.

</div>
</div>

<!--
Clock 0:36 to 0:39 (3 min).
-->

---
layout: video
part: 4
video: /videos/part4/P4-39-SeparationOfVariables.mp4
vtitle: Separation of variables as a Fourier series
---

<div class="cues"><span class="cue opt">Self-study clip</span></div>

<div class="eyebrow">Solving Laplace</div>

# Building the Trough Term by Term

::right::

<div class="label">Idea</div>

Terms $\sin(n\pi x/a)\sinh(n\pi y/a)$ are added one at a time; their sum converges to $V_0$ along the top, with the Gibbs overshoot at the corners, and fills in the potential inside.

<div class="label">Learning outcome</div>

Build a series solution and judge how many terms are needed.

<!--
Clock 0:39 to 0:41 (2 min).
-->

---
part: 4
glow: right
---

<div class="eyebrow">Solving Laplace</div>

# Finite Differences: Laplace as an Average

<div class="grid grid-cols-[1fr_1.3fr] gap-10 mt-2 items-center">
  <img :src="'figures/lecture7/stencil.svg'" class="fig" style="height: 230px" alt="A square grid with spacing h. The node V i,j, red, is joined to its four neighbours V i plus 1,j, V i minus 1,j, V i,j plus 1 and V i,j minus 1.">
  <div>

Replace derivatives by differences on a grid of spacing $h$:

$$V_{i,j} = \frac{1}{4}\left(V_{i+1,j} + V_{i-1,j} + V_{i,j+1} + V_{i,j-1}\right) + \frac{h^2\rho_v}{4\varepsilon}$$

- Laplace: each node is the **average** of its neighbours.
- Fix the boundary nodes, guess the inside, sweep repeatedly until nothing changes (relaxation).
- Commercial EMC solvers use the same idea on far larger grids (finite differences, finite elements).

</div>
</div>

<!--
Clock 0:41 to 0:43 (2 min).
-->

---
layout: video
part: 4
video: /videos/part4/P4-36-LaplaceRelaxation.mp4
vtitle: Laplace's equation by relaxation
---

<div class="eyebrow">Solving Laplace</div>

# Watching the Grid Relax

::right::

<div class="label">Idea</div>

A box with its top at $V_0$ and the other walls grounded starts at $V = 0$ inside. Each sweep sets every cell to the average of its neighbours; the potential relaxes inward until it stops changing. Then $\vec{E} = -\nabla V$ crosses the equipotentials at right angles.

<div class="label">Learning outcome</div>

Describe the relaxation method and the mean-value property.

<!--
Clock 0:43 to 0:45 (2 min).
-->

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="180" label="click to start" /></div>

<div class="eyebrow">Solving Laplace · Exercise</div>

# Relax a Grid by Hand

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

A square box is divided into a $3\times3$ grid of cells, leaving four interior nodes. The top wall is at $100$ V; the other walls are grounded.

By symmetry, call the two upper nodes $V_a$ and the two lower nodes $V_b$. Find them.

</div>
<div v-click="1">

Each node is the average of its four neighbours:

$$V_a = \tfrac{1}{4}(100 + 0 + V_a + V_b),\qquad V_b = \tfrac{1}{4}(V_a + 0 + V_b + 0)$$

So $3V_b = V_a$ and $3V_a = 100 + V_b$, giving

$$V_a = 37.5\ \text{V},\qquad V_b = 12.5\ \text{V}$$

<div class="say small">

Check: rotate the problem four ways and add. Every wall is then at $100$ V, so every node is $100$ V; the four nodes must average $25$ V, and $(37.5 + 12.5)/2 = 25$.

</div>
</div>
</div>

<!--
Clock 0:45 to 0:48 (3 min).
-->

---
part: 4
glow: bottom
---

<div class="eyebrow">Explore · Live notebook</div>

# Relax the Grid Yourself

<Notebook name="l7_laplace_relaxation" title="Laplace relaxation against the series solution" />

<!--
3 to 5 minutes, right after the hand exercise. Step the sweeps from 0: the potential creeps in from the lid and the red E arrows appear. Read the centre value approaching 0.25 V0. Switch to SOR: the same answer in a few per cent of the sweeps. Ask why it must be the same answer (uniqueness).
Click into the notebook to use it; PageDown/PageUp still change slides, Escape returns focus to the deck. Python starts one slide ahead; the first load needs internet (about 10 s). Offline fallback: marimo run notebooks/l7_laplace_relaxation.py on the lecture PC.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Back to the Problem</div>

# Concentrated Beneath the Trace

<div class="mt-6" text-lg>

In the quasi-TEM limit, the high-frequency return-current density on the ground plane follows the same Lorentzian distribution as the electrostatic image charge:

$$J_s(x) \propto \frac{h}{h^2 + x^2}$$

Half of the return current flows within $\pm h = \pm 1\ \text{mm}$ directly beneath the trace.

A slot cut under the trace forces return current to detour around it, enlarging the loop area, increasing inductance, and raising radiated emissions. Never route a high-speed trace across a split reference plane.

</div>

<!--
2 minutes. Lorentzian current distribution from the image of a line current.
-->

---
part: 4
glow: right
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# Solve Laplace Numerically

<div class="say small" mt-3>Have AI code a relaxation solver for the potential in a trough or around a strip.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Write a Python relaxation solver for Laplace's equation in a rectangular trough with the lid at 1 V and the other walls at 0 V. Plot equipotentials and compare with the separation-of-variables series.”

</div>
<div class="verify">

**Then verify it**

- Numerical and series solutions agree to 1%
- Field lines meet the walls at right angles
- Compare with the conductive-paper measurement

</div>
</div>

<div class="ai-foot">Copilot is available with your UofG account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
2 minutes in class; the task itself is after the lecture. A good extension: ask the AI to add a grounded plane and compare with the method of images.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

Tangential $\vec{E}$ and normal $\vec{B}$ are continuous; normal $\vec{D}$ jumps by $\rho_s$ and tangential $\vec{H}$ by $J_s$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

At a conductor $\vec{E}$ is normal and $\vec{H}$ tangential; field lines refract as $\tan\theta_1/\tan\theta_2 = \varepsilon_1/\varepsilon_2$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

$\nabla^2V = -\rho_v/\varepsilon$, and by uniqueness any solution that fits the boundary is the solution.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

Images for planes, series for simple boxes, relaxation for everything else.

</div></div>
</div>

<p class="say small" mt-6>Next lecture: matching networks on the Smith chart.</p>

<div class="skills"><b>Skills you used today:</b> modelling a real geometry with an idealised one; numerical thinking (relaxation); mapping a field experimentally and comparing with theory.</div>

<!--
Clock 0:48 to 0:50.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 7</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: the Smith chart</div>

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

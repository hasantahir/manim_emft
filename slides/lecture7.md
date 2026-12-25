---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 7: Boundary value problems'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 7: boundary conditions, Laplace's equation,
  images, separation of variables and finite differences, used to find the return current below a trace.
  Hasan T Abbas, University of Glasgow.
block: 4
text: large
lectureTag: 'ENG3023 · Lecture 7'
parts: ['Boundary conditions', "Laplace's equation and images", 'Finite regions']
topics:
  - ["tangential and normal fields", "surface current on a metal"]
  - ["Poisson's and Laplace's equations", "method of images", "return current density", "slot in a ground plane", "one ground plane or two", "design of a board layout"]
  - ["potential on a resistive sheet", "finite-difference method"]
board: "the return current density under a trace, and the finite-difference formula."
highlighter: shiki
colorSchema: auto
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
figure: figures/lecture7/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Does the return current always take the shortest path?</h1>

<div class="cv-sub">Lecture 7: Boundary value problems</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The example of this lecture is the return current in the ground plane of our board: first for a solid plane, then for a plane with a slot.
- 0:00 to 0:04  Learning outcomes, outline and introduction.
- 0:04 to 0:07  Part 1, Boundary conditions: Tangential and normal fields; surface current on a metal.
- 0:07 to 0:38  Part 2, Laplace's equation and images: Poisson's and Laplace's equations; method of images; return current density; slot in a ground plane; one ground plane or two; design of a board layout.
- 0:38 to 0:49  Part 3, Finite regions: Potential on a resistive sheet; finite-difference method.
- 0:49 to 0:50  Next lecture, and questions.
On the board: the return current density under a trace, and the finite-difference formula. The sheet "Board notes" has the lines to write.
The tangential boundary conditions were derived in Lecture 6.
The capacitance of a coaxial cable is a worked example after the closing slide, for students to do at home. Revision 1 uses it.
The separation of variables and the boundary between two dielectrics are after the closing slide and in the handout.
Two parts have no single answer: the discussion of one or two ground planes, and the design of the layout. Let students speak first, and ask for the calculation behind each statement.
-->

---
glow: left
---

<div class="eyebrow">Introduction</div>

# Learning outcomes

After this lecture you will be able to:

<div class="outcomes">

- Apply the boundary conditions for tangential and normal fields
- Use the method of images to calculate the return current in a ground plane
- Explain how frequency and a slot change the path of the return current
- Place the parts of a board so that their return currents stay apart
- Choose a method for a static field, and use finite differences on a small grid

</div>

<!--
Clock 0:00 to 0:01 (1 min), for this slide and the next one.
Start with the question in the title of the lecture: ask for a show of hands, and do not give the answer yet. The summary answers it.
Read the outcomes aloud. The summary at the end returns to them.
-->

---
glow: right
---

<div class="eyebrow">Introduction</div>

# Outline

<Outline />

<!--
Within the first minutes. Name the three parts, and tell students which derivations are written on the board, so that they have paper ready.
-->

---
glow: left
---

<div class="eyebrow">Introduction</div>

# Emission paths of the enclosure

<Routes class="mt-5" :states="['out', 'unlikely', 'now', 'open']" :notes="['Shielding of about 650 dB', 'Shielding of about 34 dB', 'Lectures 7 and 9', 'Lecture 10']" />

<!--
Clock 0:01 to 0:02 (1 min).
Review the two results of Lecture 6. We continue with the board, because we designed it and know its current. This lecture finds where the return current flows; Lecture 9 calculates the field.
Then one point that students found unclear last time, if there is one.
-->

---
glow: right
class: task
---

<div class="eyebrow">Introduction · On your own, 1 minute</div>

# Exercise: return current in a ground plane

<div class="grid grid-cols-2 gap-12 mt-5 px-6">
<ReturnPath mode="ask" title="1 kHz" />
<ReturnPath mode="ask" title="30 MHz" button />
</div>

<div class="grid grid-cols-[1fr_1.05fr] gap-10 mt-9 items-center">
<div text-lg>

Below the trace is a solid copper **ground plane**. The current must return to the clock through it.

</div>
<div class="try" text-xl>

**Sketch the return current** at $1\ \text{kHz}$ and at $30\ \text{MHz}$.

</div>
</div>

<!--
Clock 0:02 to 0:04 (2 min): 1 to explain, 1 to sketch.
We look at the board from above. The trace is on the top side, the plane covers the whole bottom side.
Every current returns to its source. The circuit diagram shows only a ground symbol and does not say where.
Tell students to keep the sketch. They compare it with the calculation in the exercise after the derivation.
The calculation needs two tools: the boundary conditions at a metal surface, and the method of images.
-->

---
layout: section
part: 1
colour: pink
chrome: false
---

# Boundary conditions

<!--
Section slide, a few seconds. What the fields do at a surface.
-->

---
part: 1
glow: left
---

<div class="eyebrow">Boundary conditions</div>

# Boundary conditions for tangential and normal fields

<img :src="'figures/lecture7/pillbox.svg'" class="fig mt-1" style="height: 165px" alt="An interface between medium 1 and medium 2 with surface charge rho_s. The normal points from medium 2 to medium 1. A Gaussian pillbox and a thin rectangular loop enclose a part of the surface, and their height delta h shrinks to zero.">

<div class="compact mt-3">

| Integral law | At any surface | Between two dielectrics |
|---|---|---|
| **Faraday**, Lecture 6 | $\hat{n}\times(\vec{E}_1 - \vec{E}_2) = 0$ | $E_{1t} = E_{2t}$ |
| **Ampère**, Lecture 6 | $\hat{n}\times(\vec{H}_1 - \vec{H}_2) = \vec{J}_s$ | $H_{1t} = H_{2t}$ if $\vec{J}_s = 0$ |
| **Gauss (E)**, new | $\hat{n}\cdot(\vec{D}_1 - \vec{D}_2) = \rho_s$ | $D_{1n} = D_{2n}$ if $\rho_s = 0$ |
| **Gauss (B)**, new | $\hat{n}\cdot(\vec{B}_1 - \vec{B}_2) = 0$ | $B_{1n} = B_{2n}$ |

</div>

<!--
Clock 0:04 to 0:07 (3 min).
The first two rows are known from Lecture 6: ask the class for them. Only the pillbox is new.
At a metal surface the fields below are zero. The second row then gives the surface current J_s = n x H, which we use today. The first row says that E is perpendicular to the metal.
Do Gauss for E in detail and let them do Gauss for B. When the height goes to zero, the flux through the side vanishes and the pillbox holds no more volume charge. Only charge on the surface can remain.
The normal D jumps by the surface charge. The normal B never jumps, because there is no magnetic charge.
Reading: Paul et al. App. B, section B.3, pp. 720 to 724.
-->

---
layout: section
part: 2
colour: green
chrome: false
---

# Laplace's equation and images

<!--
Section slide, a few seconds. How to replace a metal plane by an image, and where the return current flows.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Laplace's equation and images</div>

# Poisson's and Laplace's equations

<div class="muted" text-base mt-1>

With $\vec{E} = -\nabla V$, Gauss's law becomes **Poisson's equation** $\nabla^2 V = -\rho_v/\varepsilon$. Where there is no charge it is **Laplace's equation** $\nabla^2 V = 0$.

</div>

<div class="grid grid-cols-[1.2fr_1fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture7/laplace-surface.svg'" class="fig" style="width: 430px" alt="The potential between two electrodes and a frame at zero volts, drawn as a height in 3D. It rises smoothly to the first electrode and falls smoothly to the second, without any other peak or valley. A ring marks points at equal distance from a dot; the average potential on the ring equals the potential at the dot.">
<div class="math" text-base mt-1>

Height: the potential $V(x, y)$

</div>
</div>
<div class="math" text-base>

<div class="label">Average value</div>

Each point is the **average** of a charge-free circle or sphere round it.

<div class="label" mt-3>No maximum between the conductors</div>

The strongest field is always **at a surface**. Electrical breakdown starts there.

<div class="label" mt-3>Uniqueness</div>

Charges and boundary values determine **one** field. Images, grids and measurements must agree.

</div>
</div>

<!--
Clock 0:07 to 0:09 (2 min).
Poisson's equation in words: charge bends the potential. Without charge the potential has no curvature of its own, and its shape comes only from the boundaries.
Read the picture: the height is the potential. It behaves like a stretched membrane fixed at the frame and at the two electrodes.
The ring and the dot show the average property. The average round the ring is equal to the value at the dot.
Uniqueness in one line: the difference of two solutions satisfies Laplace's equation and is zero on the whole boundary, so its maximum and its minimum are both zero.
Everything after this slide relies on uniqueness: images, the series, the grid and the resistive sheet.
The field maximum: each component of E also satisfies Laplace's equation, so the magnitude of E has no maximum inside a charge-free region.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Laplace's equation and images</div>

# The method of images

<img :src="'figures/lecture7/images.svg'" class="fig mt-2" style="height: 225px" alt="Left: field lines from a charge +q end at right angles on a grounded plane, whose colour shows the induced charge, largest directly below q. Right: the plane is replaced by an image charge -q, and the field lines above the plane are identical.">

<div class="grid grid-cols-2 gap-8 mt-4" text-base>
<div>

<div class="label">Why the result is exact: uniqueness</div>

The pair gives $V = 0$ on the plane, and above it the charge is the same. By uniqueness, this is **the** solution there.

</div>
<div>

<div class="label">The 400 kV line of Lecture 2</div>

The image adds an **equal field** at the ground: $6.5\ \text{kV/m}$, not $3.2\ \text{kV/m}$.

</div>
</div>

<!--
Clock 0:09 to 0:11 (2 min).
The 400 kV line of Lecture 2 is a line charge at a height of 10 m. Its image at the same depth doubles the field at the ground.
We may guess a solution. If it satisfies the equation and the boundary values, uniqueness says that it is the solution.
The image is a calculation tool, not a real charge. The solution is valid only above the plane. Inside the metal the field is zero.
Reading: Paul et al. App. B, section B.7, pp. 741 to 744.
-->

---
layout: video
part: 2
video: /videos/part4/P4-38-MethodOfImages.mp4
vtitle: Field of the image solution
clicks: 1
class: task
---

<div class="eyebrow">Laplace's equation and images · Poll</div>

# Images of charges and currents

::right::

<div class="label">In the video</div>

With the image charge, $\vec{E}$ meets the plane at **right angles** everywhere.

<div class="label" mt-4>Poll</div>

A trace above the plane carries $+I$. Its **image current** flows the

<Predict class="mt-1" :mono="false" :options="['same way', 'opposite way']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />

<div v-click="1" mt-2>

Only then is $\vec{H}$ **parallel** to the metal.

</div>

<!--
Clock 0:11 to 0:13 (2 min): the video, then the poll.
Play once without talking. Then the poll.
The reason: the current is moving charge. The image of a positive charge that moves to the right is a negative charge that moves to the right, which is a current to the left.
The second check is the boundary condition: at the plane the vertical parts of H from the trace and from the image must cancel, because the normal B is zero at the metal.
-->

---
part: 2
glow: right
clicks: 3
---

<div class="eyebrow">Laplace's equation and images · On the board</div>

# Return current density

<div class="grid grid-cols-[1.1fr_1fr] gap-8 items-center">
<div class="deriv stack">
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

**2. Metal surface, $\vec{J}_s = \hat{n}\times\vec{H}$:** the integral from $-x_0$ to $x_0$ gives the fraction $f$ of the return current

</div>
</div>
<div v-click="3" class="dcheck">

**Result:** $50\%$ of the return current flows within $|x| \le h$, and $80\%$ within $|x| \le 3h$.

</div>
</div>
<div>
<img :src="'figures/lecture7/return-density.svg'" class="fig" style="height: 325px" alt="A trace with current I above a ground plane. Magnetic field lines circle the trace and are squeezed against the plane. The plane is coloured by the return current density, which flows in the opposite direction and is largest directly below the trace.">
</div>
</div>

<div class="lab mt-2">

**Lab 1:** between traces that are far apart compared with $h$, half the height gives a quarter of the crosstalk ($-12\ \text{dB}$).

</div>

<!--
Clock 0:13 to 0:19 (6 min).
On the board (6 min): draw the plane from the side, the trace +I at height h and the image at depth h, and a point at distance x on the plane. (1) H of each current is I / (2 pi rho) with rho the square root of h squared + x squared. The vertical parts cancel and the horizontal parts add; the cosine of the angle is h / rho. (2) The surface current is n cross H. (3) Integrate from minus x0 to x0: the arctangent.
Let students calculate the fraction for x0 = h (50 percent) and x0 = 3h (80 percent).
Line 1 uses Ampère's law for the trace and for its image. Line 2 is the boundary condition of the metal surface.
This holds at high frequency, when the current takes the path of least inductance. At low frequency it takes the path of least resistance and spreads out.
For Lab 1: far from the trace, J(x)/J(0) is close to (h/x) squared (Ott, section 10.6.1).
Three heights on each side of the trace make a strip six heights wide. The width depends only on the height of the trace.
Reading: Ott (2009) section 10.6, pp. 391 to 409.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

<div class="eyebrow">Laplace's equation and images · On your own, 2 minutes</div>

# Exercise: width of the return current

<div class="grid grid-cols-[1fr_1fr_1.05fr] gap-7 mt-4 items-end">
<ReturnPath mode="low" title="1 kHz: least resistance" />
<ReturnPath mode="high" title="30 MHz: least inductance" button />
<div>
<img :src="'figures/lecture7/return-width.svg'" class="fig" style="height: 200px" alt="Return-current density in the plane against distance from a trace that is 1.6 mm above it. Half of the current flows within 1.6 mm on each side, 80 percent within 4.8 mm.">
</div>
</div>

<div class="grid grid-cols-[1fr_1.35fr] gap-10 mt-6 items-center">
<div text-lg>

Our two-layer board: $h = 1.6\ \text{mm}$, so $80\%$ flows in a strip $9.6\ \text{mm}$ wide.

</div>
<div>
<div class="try" text-lg>

**1.** Compare with your sketch.  **2.** With $h = 0.2\ \text{mm}$, how wide is the strip for $80\%$?

</div>
<div v-click="1" class="mt-3" text-xl>

$2 \times 3h = \mathbf{1.2\ mm}$, eight times narrower

</div>
</div>
</div>

<!--
Clock 0:19 to 0:22 (3 min): 2 for the task, 1 together.
Many students draw the short path at both frequencies. Discuss why the path depends on frequency: least resistance at low frequency, least inductance at high frequency.
Between the two cases the path changes gradually, somewhere between a few kilohertz and some hundred kilohertz for a board like this.
Current that returns directly below the trace encloses a very small area. Lecture 9 calculates how much less this pair radiates than the trace alone.
-->

---
part: 2
glow: right
clicks: 3
---

<div class="eyebrow">Laplace's equation and images</div>

# Slot in a ground plane

<div class="grid grid-cols-[1.35fr_1fr] gap-10 mt-3 items-center">
<PlaneCut :clicks="$clicks" />
<div>

Voltages measured by Ott across $1$ inch of the ground plane of a test board.

<div v-click="1" class="mt-4">

**With a slot** the current flows round it. The voltage is $5$ times larger ($+14\ \text{dB}$).

</div>
<div v-click="2" class="mt-4">

**With separate holes** the current passes between them.

</div>
<div v-click="3" class="mt-4">

**Design guideline:** route fast signals over an unbroken ground plane.


</div>
</div>
</div>

<!--
Clock 0:22 to 0:24 (2 min).
One click per plane. Ask students for an estimate before the slot appears.
These are measured values from Ott's test board, with a 10 MHz clock with 3 ns edges. They are not values of our board: there the voltage depends on the current. The ratio is the point. One inch is 25.4 mm.
A row of vias or connector pins whose clearances touch each other is a slot. Leave copper between the holes.
Lecture 10 uses the 75 mV again as a source of current on a cable.
Reading: Ott (2009) sections 16.1 to 16.3, Table 16-1; Sevgi (2017) section 10.6.
Images need an infinite plane. Real boards have edges, slots and connectors.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

<div class="eyebrow">Laplace’s equation and images · In pairs, 3 minutes</div>

# Discussion: one ground plane or two

<div class="grid grid-cols-2 gap-11 mt-3 items-start" text-lg>
<div>
<img :src="'figures/lecture7/planes-two.svg'" class="fig" style="height: 158px" alt="A board from above. A gap divides the ground plane, except for a bridge at the lower edge. The sensor and the converter are on the left. The clock, the motor driver and the power connector are on the right, and the motor current stays on the right.">

**Engineer A:** two planes with a bridge keep the motor current away from the sensor.

</div>
<div>
<img :src="'figures/lecture7/planes-one.svg'" class="fig" style="height: 158px" alt="The same board with one ground plane. The motor current flows from the motor driver to the power connector and spreads over the plane.">

**Engineer B:** one plane is better. A trace across the gap has no return path below it.

</div>
</div>

<div class="mt-1" text-lg>

**1.** For the clock, the share of the return current further than $x$ to one side is about $h/(\pi x)$. Calculate it for $x = 20\ \text{mm}$, $h = 1.6\ \text{mm}$. <span v-click="1" class="ans">$2.5\,\%$</span>

**2.** Which statement can you support, and for which current? Write a **claim** and a **calculation**.

</div>

<div class="footnote mt-1">

H. W. Ott, “Partitioning and layout of a mixed-signal PCB” (2001); Texas Instruments, SLYT512 (2013)

</div>

<!--
Clock 0:24 to 0:28 (4 min): 3 in pairs, 1 to collect the claims.
Click after about one minute. The formula is the arctangent of the derivation for x much larger than h: 1.6 / (3.14 x 20) = 2.5 percent.
Both layouts are used in practice, and both have support in application notes and textbooks.
If a pair is stuck: which path does the motor current take at low frequency, and which path does the clock current take?
Collect one argument for each statement before the next slide.
-->

---
part: 2
glow: right
clicks: 1
---

<div class="eyebrow">Laplace’s equation and images · Discussion</div>

# Two currents in one ground plane

<div class="grid grid-cols-[1fr_1.5fr] gap-9 mt-3 items-start">
<div>
<img :src="'figures/lecture7/planes-areas.svg'" class="fig" style="height: 186px" alt="One ground plane with three areas, marked by dashed lines. Left: sensor and converter. Upper right: clock and USB connector, with the return current below the trace. Lower right: motor driver beside the power connector, with the motor current between them.">
</div>
<div class="rows-ten">

| | Clock, $30\ \text{MHz}$ | Motor, $2\ \text{A}$ average |
|---|---|---|
| **Path** | Below the trace | Over the whole plane |
| **At the sensor** | $2.5\,\%$ of the current | Up to $1\ \text{mV}$ |

<div class="mt-3" text-lg>

Engineer A is concerned with the motor, and engineer B with the clock. One solid plane with separate **areas** serves both.

</div>
</div>
</div>

<div v-click="1" class="mt-3" text-lg>

**In research:** Turner and co-workers measured the magnetic field above a working chip with a layer of diamond. The image covers $3.7 \times 3.7\ \text{mm}$ and shows details of about $10\ \mu\text{m}$.

**Open point:** an image shows $\vec{B}$ above the chip. Is there only **one** distribution of current that produces it?

</div>

<div class="footnote mt-3">

M. J. Turner et al., *Phys. Rev. Applied* 14, 014097 (2020)

</div>

<!--
Clock 0:28 to 0:30 (2 min).
The motor: a plane of 35 micrometre copper has 0.5 milliohm for each square. 2 A through one square gives 1 mV. One step of a 12-bit converter at 3.3 V is 0.8 mV.
A gap is a possible answer when no fast trace has to cross it. This is seldom true for long, because somebody adds a trace later.
Click for the research example. Defects in the diamond emit light that depends on the magnetic field, so a camera can see the field. The authors recognised which circuits on the chip were active.
Open point: uniqueness works from the sources to the field. In the other direction it holds for one thin layer of current, but not for several layers. Different currents at different depths can give the same field above the chip.
-->

---
part: 2
glow: left
class: task
---

<div class="eyebrow">Laplace’s equation and images · Design, in pairs, 4 minutes</div>

# Design task: placing the parts of a board

<div class="grid grid-cols-[1.12fr_1fr] gap-11 mt-3 items-start">
<div text-lg>

A board of $100 \times 60\ \text{mm}$ carries a power connector, a motor driver ($2\ \text{A}$), a processor with a $30\ \text{MHz}$ clock, a USB connector, and a sensor with a converter.

**Place the parts and choose the planes** so that

- the motor current gives less than $0.08\ \text{mV}$ below the sensor, a tenth of one step of the converter
- at most $1\,\%$ of the clock current returns below the sensor

**Given:** a plane has $0.5\ \text{m}\Omega$ for each square, and the share beyond $x$ is $h/(\pi x)$.

</div>
<div class="try" text-lg>

**Write down**

**1.** a sketch with every return current

**2.** the voltage and the distance

**3.** one disadvantage

**4.** the assumption that you would test first

<div class="mt-6">

**Three ways to begin:** move the parts, change the height $h$, or take one part off the board.

</div>
</div>
</div>

<!--
Clock 0:30 to 0:35 (5 min): 1 to explain, 4 in pairs.
There is no single answer. Accept any design that has a calculation or a clear reason.
Ask for the return currents in a second colour. A sketch that shows only the parts is not finished.
Walk round and look for designs that differ. Choose three for the board: one that moves the parts, one that changes the plane, and one that uses a second board.
If a pair is stuck: draw the motor current first. Where does it enter the board, and where does it leave?
-->

---
part: 2
glow: right
clicks: 2
---

<div class="eyebrow">Laplace’s equation and images</div>

# Comparison of designs

<div class="rows-ten mt-3">

| | Design | At the sensor | Disadvantage |
|---|---|---|---|
| **1** | The motor current passes below the sensor | $0.3\ \text{mV}$ | Four times too much |
| **2** | Motor driver at the power connector, sensor $60\ \text{mm}$ away | $0.02\ \text{mV}$ | Uses the full length |
| **3** | The same, with the plane $0.2\ \text{mm}$ below the traces | $0.02\ \text{mV}$ | Four layers |
| **4** | A gap, with a bridge at the converter | Near zero | No trace may cross |
| **5** | Motor driver on a board of its own | Zero | One more cable |

</div>

<div v-click="1" class="mt-3" text-lg>

**From the formula:** a share of $1\,\%$ needs $x = 32\,h$. This is $51\ \text{mm}$ for $h = 1.6\ \text{mm}$, and $6\ \text{mm}$ for $h = 0.2\ \text{mm}$. The height of the trace decides how close the parts may be.

</div>
<div v-click="2" class="mt-2" text-lg>

**To discuss:** the motor current switches at $20\ \text{kHz}$, with edges of $50\ \text{ns}$. Which part of it returns below the trace?

</div>

<!--
Clock 0:35 to 0:38 (3 min).
Start with the designs on the board, and use the table to compare them. These are examples, not the answers.
Design 1: 2 A x 0.5 milliohm x 20 mm / 60 mm = 0.33 mV, for a sensor area of 20 mm.
Design 2: the current between two points 20 mm apart spreads like the field of two charges. At 60 mm the voltage across 20 mm is about 0.02 mV.
Design 4 works only as long as every trace between the areas crosses at the bridge.
Design 5 moves the problem to a cable, the subject of Lecture 10.
To discuss: on this board the change from one path to the other is at about 40 kHz (the estimate is in the handout). The average and the first harmonic mostly spread. The higher harmonics of the edges, up to about 6 MHz, return below the trace.
Ask for one sentence of reflection: which part of your design came from the formula, and which part did not?
-->

---
layout: section
part: 3
colour: cyan
chrome: false
---

# Finite regions

<!--
Section slide, a few seconds. Two methods for regions with walls on all sides.
-->

---
part: 3
glow: left
clicks: 1
class: task
---

<div class="eyebrow">Finite regions · Poll</div>

# Experiment: potential on a resistive sheet

<div class="mt-4">

On a resistive sheet, a small dot is at $10\ \text{V}$ and a bar $10\ \text{cm}$ away is at $0\ \text{V}$. Where between them is the potential $5\ \text{V}$?

</div>

<div class="grid grid-cols-[1fr_1.2fr] gap-12 mt-6 items-start">
<div>
<div class="label">Distance from the dot</div>
<div class="mt-3">
<Predict :mono="false" :options="['About 2 cm', '5 cm', 'About 8 cm']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Measured distance:** ______ cm

</div>
<div v-click="1" class="mt-4">

| Calculation | Distance |
|---|---|
| **Images** (infinite sheet) | $1.8\ \text{cm}$ |
| **Grid** (real sheet with edges) | $2.3\ \text{cm}$ |

The potential falls steeply near a small electrode. The image solution leaves out the **edges** of the sheet. We need methods for finite regions.

</div>
</div>
</div>

<!--
Clock 0:38 to 0:42 (4 min).
Poll first, then measure with a multimeter under the visualiser and move the probe until it shows 5 V.
Kit: Velostat sheet 280 x 210 mm with a copper-tape bar and a 4 mm silver dot, bench supply at 10 V, multimeter. Have a photographed sheet with the 2, 5 and 8 V lines as a fallback.
Current in a thin sheet obeys Laplace's equation, so the sheet is an analogue computer for this problem.
With images: V is proportional to ln(r2/r1), and 5 V needs r2/r1 = sqrt(2d/a), about 10 for a dot radius of 2 mm.
Click after the measurement. The image value is too small because the real sheet has edges. The grid value includes them; the next slides explain how such a grid works.
Expected on the real sheet: 8 V at 0.5 cm, 5 V at 2.3 cm, 2 V at 6.4 cm.
-->

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">Finite regions · On the board</div>

# Finite-difference method

<div class="grid grid-cols-[0.95fr_1.35fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture7/stencil.svg'" class="fig" style="height: 210px" alt="Square finite-difference grid of spacing delta showing node V_{i,j} connected to its four neighbours.">
<div v-click="4" class="dcheck mt-2.5">

**Meaning:** without charge, the potential at each point is the **average of its four neighbours**. The error falls as $\Delta^2$.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$V(x \pm \Delta) = V(x) \pm \Delta V'(x) + \frac{\Delta^2}{2}V''(x) \pm \frac{\Delta^3}{6}V'''(x) + O(\Delta^4)$$

</div>
<div class="dwhy">

**1. Taylor series, forward and backward** from grid point $x$, spacing $\Delta$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$V''(x) = \frac{V(x+\Delta) - 2V(x) + V(x-\Delta)}{\Delta^2} + O(\Delta^2)$$

</div>
<div class="dwhy">

**2. Add the two series:** odd derivatives ($V', V'''$) cancel

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} = 0 \;\implies\; V_{i,j} = \frac{V_{i+1,j} + V_{i-1,j} + V_{i,j+1} + V_{i,j-1}}{4}$$

</div>
<div class="dwhy">

**3. Apply in $x$ and $y$:** the differential equation becomes an average, repeated over the grid

</div>
</div>
</div>
</div>

<!--
Clock 0:42 to 0:46 (4 min).
On the board (4 min): draw the five points of the stencil. (1) The two Taylor series, one below the other. (2) Add them, and solve for the second derivative. (3) The same in y, then set the sum to zero: V is the average of its four neighbours.
Leave the last line on the board for the exercise on the next slide.
Images and series work only for simple shapes. For a real board with slots and components we need a grid.
Delta is the distance between grid points.
Ask: what does the error do if we halve the grid spacing? It falls to a quarter, but the number of points in two dimensions is four times larger.
-->

---
part: 3
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Finite regions · On your own, 1 minute</div>

# Exercise: a grid with one point

<div class="grid grid-cols-[1fr_1.35fr] gap-12 items-start">
<div>
<img :src="'figures/lecture7/one-node.svg'" class="fig" style="height: 300px" alt="A square metal channel. The lid is at 10 volts and the other three sides are at 0 volts. A grid with one point in the centre connects to the middle of each side.">
</div>
<div>
<div text-lg>

The lid of a square channel is at $10\ \text{V}$, the other sides at $0\ \text{V}$. **Find $V$ at the grid point.**

</div>
<Predict class="mt-1" :options="['5 V', '3.3 V', '2.5 V']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
<div v-click="1" class="mt-4">

$V = \tfrac14(10 + 0 + 0 + 0) = 2.5\ \text{V}$. The series solution gives the **same** value.

Halfway to the lid, $3 \times 3$ points give $5.27\ \text{V}$. The exact value is $5.41\ \text{V}$.

</div>
</div>
</div>

<!--
Clock 0:46 to 0:48 (2 min): 1 alone, 1 together.
The second point is halfway from the centre to the lid. A grid of 7 by 7 points gives 5.36 V there.
Everyone can do this calculation: it is the average of four numbers.
Why is one point exact in the centre? Add four such channels, each with a different side at 10 V. Together all sides are at 10 V, so the potential is 10 V everywhere, and each channel gives a quarter. Uniqueness again.
Elsewhere the grid is only an approximation. Close to the lid the field changes quickly, so we need more points there.
A field solver repeats this calculation for every point until the values no longer change. The video of this process is after the closing slide.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Lecture 7</div>

# Summary

<div class="answer">

**Does the return current always take the shortest path?** No. At high frequency it flows below the trace, where the inductance is lowest.

</div>

<div class="recap">

| Part | Main result |
|---|---|
| Boundary conditions | At a metal surface $\vec{E}$ is perpendicular to the surface, and the surface current is $\vec{J}_s = \hat{n}\times\vec{H}$. |
| Laplace's equation and images | At $30\ \text{MHz}$, $80\%$ of the return current flows within three heights of the trace. At $1\ \text{kHz}$ it takes the path of least resistance. One solid plane with separate areas serves both. |
| Finite regions | Without charge, the potential at each point is the average of its neighbours. Finite differences use this for any shape. |

</div>

<!--
Clock 0:48 to 0:49 (1 min).
Return to the question in the title of the lecture and ask for the answer. Go through the three rows, then ask which learning outcome needs more practice.
Ask: which of the three methods would you use for a trace close to the edge of a board? A grid.
Three results to remember: E is perpendicular to metal and the surface current is n cross H; 80 percent of the return current is within three heights; Laplace's equation makes each point the average of its neighbours.
Lecture 9 calculates the field of the signal current and its return current together.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 7</div>

<h1 class="cv-title">Next lecture</h1>

<div class="cv-sub">Lecture 8: Does an antenna accept all the power sent to it?</div>

<div class="cv-by">The Smith chart and matching</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
The board also carries a 2.4 GHz radio, and its antenna radiates only part of the power it receives. Lecture 8 looks at this antenna. Lecture 9 returns to the 30 MHz field of the board.
-->

---
glow: right
---

<div class="eyebrow">After the lecture</div>

# Dielectric and conducting boundaries

<div class="grid grid-cols-2 gap-8 mt-3 items-start">
<div>
<img :src="'figures/lecture7/refraction.svg'" class="fig" style="height: 185px" alt="Electric field line bending at an interface between dielectric 1 and higher-permittivity dielectric 2.">
<div class="label mt-2">

Case 1 · Dielectric interface ($\rho_s = 0$)

</div>
<div text-sm>

$E_{1t} = E_{2t}$ and $\varepsilon_1 E_{1n} = \varepsilon_2 E_{2n}$, so

$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{\varepsilon_1}{\varepsilon_2}$$

A higher $\varepsilon_r$ bends the line towards the surface.

</div>
</div>
<div>
<img :src="'figures/lecture7/conductor.svg'" class="fig" style="height: 185px" alt="Above a perfect conductor. Left: electric field lines point down at right angles to the surface and end on negative surface charge. Right: the magnetic field points to the right along the surface, and the surface current flows into the page.">
<div class="label mt-2">

Case 2 · Perfect conductor ($\vec{E}_2 = \vec{H}_2 = 0$)

</div>
<div text-sm>

$$\hat{n}\times\vec{E}_1 = 0, \qquad \hat{n}\cdot\vec{D}_1 = \rho_s$$

$$\hat{n}\times\vec{H}_1 = \vec{J}_s, \qquad \hat{n}\cdot\vec{B}_1 = 0$$

The surface current is $\vec{J}_s = \hat{n}\times\vec{H}$.

</div>
</div>
</div>

<!--
Not part of the 50 minutes. For students to read at home; the review question practises the left-hand case.
The left-hand case is the board material. Show the result; the review question practises it.
The right-hand case is the one we need today. If we know H at the surface of the ground plane, we know the current in it.
Check the signs in the figure. The normal points up. E points down, so rho_s is negative. H points to the right, so n cross H points into the page.
It is also the wall current of Lecture 6: a slot radiates when it lies across this current.
Our copper plane at 30 MHz is about three skin depths thick, so treating it as a perfect conductor is a good approximation.
-->

---
glow: right
---

<div class="eyebrow">After the lecture</div>

# Separation of variables

<div class="grid grid-cols-[1fr_1.3fr] gap-7 mt-2 items-start">
<div>
<img :src="'figures/lecture7/separation.svg'" class="fig" style="width: 372px" alt="Left: a square metal channel of width a with its lid at voltage V0 and the other three sides at zero. The equipotentials for 5 to 90 percent of V0 crowd at the two upper corners and spread out below. Right: the potential across the channel at four depths below the lid. At 0.02 a the profile is almost flat, at 0.1 a it is rounded, and at 0.3 a and 0.6 a it is a single half sine that becomes smaller.">
<div v-click="4" class="dcheck mt-3">

**Physical meaning:** fine detail disappears first. Deeper down only $n = 1$ is left, and it falls by $e^{\pi} = 23$, or $\mathbf{27\ \text{dB}}$, for each width $a$.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$V = X(x)\,Y(y) \;\implies\; \frac{X''}{X} = -\frac{Y''}{Y} = -k^2$$

</div>
<div class="dwhy">

**1. Try a product:** one side depends on $x$ only, the other on $y$ only, so both are the **same constant**

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$X_n = \sin\frac{n\pi x}{a}, \qquad Y_n = \sinh\frac{n\pi y}{a}$$

</div>
<div class="dwhy">

**2. Three sides at $V = 0$:** a whole number $n$ of half sines must fit into the width, so $k = n\pi/a$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$V = \frac{4V_0}{\pi}\sum_{n\ \text{odd}}\frac{1}{n}\,\sin\frac{n\pi x}{a}\,\frac{\sinh(n\pi y/a)}{\sinh(n\pi b/a)}$$

</div>
<div class="dwhy">

**3. Lid at $V_0$:** add the terms as a Fourier series, as for the clock signal in Lecture 1

</div>
</div>
</div>
</div>

<!--
Not part of the 50 minutes. For students to read at home, or for a lecture that ends early.
Show all lines at once. Explain only line 2 and the physical meaning on the left; the steps are in the handout.
A rectangular region has flat sides, so a product of one function of x and one function of y can satisfy the boundary conditions. The method of images does not help here.
Why a constant: change x only. The right side does not change, so the left side cannot change either.
Why sinh and not exp: Y must be zero at the bottom, y = 0. Far below the lid the ratio of the two sinh terms behaves like exp(-n pi d / a), with d the depth below the lid.
Uniqueness again: the sum satisfies Laplace's equation and all four boundary values, so it is the solution.
Check: in the centre of a square channel the series gives V0/4. By symmetry this must be so, because four such problems, one for each side, add up to V0 everywhere.
EMC use: a metal channel that is deeper than it is wide keeps fields out. Honeycomb ventilation panels use the same decay, 27 dB for each width of depth, as long as the cell is much smaller than the wavelength.
The video and the notebook after the closing slide solve the same channel on a grid.
-->

---
layout: video
part: 3
video: /videos/part4/P4-36-LaplaceRelaxation.mp4
vtitle: Iterative solution on a finite-difference grid
---

<div class="eyebrow">After the lecture</div>

# Iterative solution

::right::

<div class="label">In the video</div>

Every point starts at zero and becomes the average of its neighbours, again and again, until it reaches the **series solution**.

<div class="label" mt-4>Field solvers in industry</div>

They also divide the region or its surfaces into small cells, and solve Maxwell's equations for them (CST, Ansys HFSS, FEKO).

<!--
Not part of the 50 minutes. For students to read at home, or for a lecture that ends early.
Play once without talking. Any starting values lead to the same result, because the solution is unique.
A plane with a slot at 30 MHz needs Maxwell's equations on the grid, not Laplace's equation, but the principle is the same.
Always compare a field solver with a case that you can calculate, such as the return current of today.
The main methods: CST uses finite integration, which is close to finite differences. HFSS uses finite elements. FEKO uses the method of moments for the currents on surfaces.
Reading: Paul et al. Ch. 7, section 7.8.
-->

---
part: 3
glow: left
clicks: 3
class: exam
---

<div class="eyebrow">After the lecture · Self-check · Exam practice, Section A, 8 marks</div>

# Review question: boundaries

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

**Total strip width:** $x_0 = 2.414(0.25\ \text{mm}) = 0.604\ \text{mm} \;\Rightarrow\; 2x_0 = \mathbf{1.21\ \text{mm}}$ *(2 marks)*. Check whether the question asks for $x_0$ or for the total width $2x_0$.

</div>
</div>

<div class="reading mt-4">

**Before Lecture 8:** this question and the worked example on the next slide. **Reading:** Paul et al. (3rd ed.) App. B §B.3, §B.7, pp. 720–724, 741–744, Ch. 7 §7.6.1, §7.8, Ch. 11 §11.2.4–11.2.5; Ott (2009) §10.6, §16.1–16.3; Sevgi (2017) §10.6.

</div>

<!--
Not part of the 50 minutes. For students to do after the lecture.
-->

---
part: 3
glow: left
clicks: 4
class: exam
---

<div class="eyebrow">After the lecture · Worked example · 10 minutes at home</div>

# Capacitance of a coaxial cable

<div class="muted" text-sm mt-1>

With $\vec{E} = -\nabla V$, Gauss's law becomes **Poisson's equation** $\nabla^2 V = -\rho_v/\varepsilon$. Without charge ($\rho_v = 0$) it is **Laplace's equation** $\nabla^2 V = 0$.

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

**2. Apply boundary conditions:** they fix both constants $A$ and $B$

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

**Capacitance per unit length:** $C' = \dfrac{Q'}{V_0} = \dfrac{2\pi\varepsilon}{\ln(b/a)}$. **RG-58 cable** ($b/a \approx 3.3$, polyethylene $\varepsilon_r = 2.25$): $C' = \dfrac{2\pi(2.25\varepsilon_0)}{\ln(3.3)} \approx \mathbf{105\ \text{pF/m}}$ (datasheet: $101\ \text{pF/m}$).

</div>
</div>

<!--
Not part of the 50 minutes. Students work through it at home; the steps are also in the Lecture 7 handout.
Revision 1 has a problem of this kind, so point students to this slide.
The dielectric of the cable holds no free charge, so Laplace's equation applies.
The steps are always the same: write the equation in suitable coordinates, integrate, use the boundary values, differentiate to get E, then find the charge.
Lecture 10 uses the capacitance between a cable and its surroundings.
-->

---
part: 3
glow: bottom
glowOpacity: 0
---

<div class="eyebrow">Backup · Live notebook</div>

# Potential in a shielded channel

<Notebook name="l7_laplace_relaxation" title="Laplace relaxation against the series solution" />

<!--
Not part of the 50 minutes.
For questions, for a lecture that ends early, or for students at home.
This is the channel of the slide Separation of Variables. Step the sweeps from 0: the potential enters from the lid. The centre value approaches V0/4. Change to SOR: the same answer with far fewer sweeps. It must be the same answer, because the solution is unique.
Then compare with the series and count how many terms are needed near the lid and in the centre.
Click into the notebook to use it. PageDown and PageUp still change slides, and Escape returns to the slides. Python starts one slide earlier. The first start needs the internet and takes 10 to 20 seconds. Without internet: marimo run notebooks/l7_laplace_relaxation.py on the lecture PC.
-->

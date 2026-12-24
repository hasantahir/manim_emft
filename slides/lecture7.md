---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 7: Boundary value problems'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 7: boundary conditions, Laplace's equation,
  images, separation of variables and finite differences, used to find the return current below a trace.
  Hasan T Abbas, University of Glasgow.
block: 4
lectureTag: 'ENG3023 · Lecture 7'
parts: ['Boundary conditions', 'Laplace and images', 'Finite regions']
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

<h1 class="cv-title">Boundary value <span>problems</span></h1>

<div class="cv-sub">Lecture 7: Where does the return current of a trace flow?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). Two questions. Where does the return current flow in the ground plane of our board? And if the plane is not solid, how do we calculate the field?

- 0:00 to 0:01  The case so far.
- 0:01 to 0:04  Question 1: students sketch the return current at two frequencies.
- 0:04 to 0:09  Boundary conditions: the normal components, dielectrics and metals.
- 0:09 to 0:18  Laplace's equation, images, and a vote on the image of a current.
- 0:18 to 0:26  The return current density; students compare it with their sketch and calculate a four-layer board.
- 0:26 to 0:29  Question 2: the plane is cut.
- 0:29 to 0:34  Experiment with a resistive sheet: images are not exact here.
- 0:34 to 0:46  Separation of variables, finite differences, a grid with one point, animation.
- 0:46 to 0:50  Summary and the question for Lecture 8.

The tangential boundary conditions were derived in Lecture 6.
The capacitance of a coaxial cable is a worked example after the closing slide, for students to do at home. Revision 1 uses it.
If time runs short, show only the result of the separation of variables.
-->

---
glow: left
---

<div class="eyebrow">The case so far</div>

# Routes out of the enclosure

<div class="grid grid-cols-[1fr_1.25fr] gap-9 mt-6 items-center">
<div>
<img :src="'figures/lecture6/case-box.svg'" class="fig" style="height: 255px" alt="Cross-section of the product: an aluminium enclosure with 1 mm walls and a 10 cm ventilation slot. Inside, a circuit board carries a 10 MHz clock, a motor driver and a 2.4 GHz radio. A motor lead and a sensor lead leave on the left, and there is a USB port on the right.">
</div>
<div>

| Route at $30\ \text{MHz}$ | Verdict |
|---|---|
| Through the wall | Ruled out: about $650\ \text{dB}$ |
| Through the slot | Unlikely: about $34\ \text{dB}$ |
| **Currents on the circuit board** | **Today**: where do they flow? |
| Currents on the leads and the USB cable | Open |

</div>
</div>

<!--
Clock 0:00 to 0:01 (1 min).
Ask for the verdicts before you read them out. We take the board first, because we designed it and know its current.
Do not point to the last row. It stays open until Lecture 10.
Then one point that students found unclear last time, if there is one.
-->

---
glow: right
---

<div class="cues"><span class="cue calm">On your own · 2 min</span></div>

<div class="eyebrow">Question 1 · Where does the current return?</div>

# Return current in a plane

<div class="mt-2 text-center">
<img :src="'figures/lecture7/return-sketch.svg'" class="fig" style="height: 255px" alt="Two views of the same circuit board from above. A U-shaped trace leads from the clock to the load over a solid ground plane. Students draw the return current at 1 kHz and at 30 MHz.">
</div>

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-5 items-start">
<div text-lg>

A clock signal goes to the load along the trace. Below the trace is a solid copper plane. The current must return to the clock through this **ground plane**.

</div>
<div class="try" text-lg>

**Sketch the return current** at $1\ \text{kHz}$ and at $30\ \text{MHz}$. Is it the same path?

</div>
</div>

<!--
Clock 0:01 to 0:04 (3 min): 1 to explain, 2 to sketch.
We look at the board from above. The trace is on the top side, the plane covers the whole bottom side.
Every current returns to its source. The circuit diagram shows only a ground symbol and does not say where.
Do not give the answer now. They compare the sketch with the calculation at minute 22, so they must keep it.
The answer needs two tools: the boundary conditions at a metal surface, and the method of images.
-->

---
part: 1
glow: left
---

<div class="eyebrow">Boundary conditions · What must match in the normal direction?</div>

# Electromagnetic boundary conditions

<img :src="'figures/lecture7/pillbox.svg'" class="fig mt-1" style="height: 165px" alt="An interface between medium 1 and medium 2 with surface charge rho_s. A Gaussian pillbox and thin rectangular Amperian loop straddle the boundary as height delta h shrinks to zero.">

<div class="compact mt-3">

| Integral law | Geometry ($\Delta h \to 0$) | General boundary condition | Between two dielectrics |
|---|---|---|---|
| **Faraday** (Lecture 6) | Thin loop | $\hat{n}\times(\vec{E}_1 - \vec{E}_2) = 0$ | $E_{1t} = E_{2t}$ |
| **Ampère** (Lecture 6) | Thin loop | $\hat{n}\times(\vec{H}_1 - \vec{H}_2) = \vec{J}_s$ | $H_{1t} = H_{2t}$ if $\vec{J}_s = 0$ |
| **Gauss (E)** | Thin pillbox | $\hat{n}\cdot(\vec{D}_1 - \vec{D}_2) = \rho_s$ | $D_{1n} = D_{2n}$ if $\rho_s = 0$ |
| **Gauss (B)** | Thin pillbox | $\hat{n}\cdot(\vec{B}_1 - \vec{B}_2) = 0$ | $B_{1n} = B_{2n}$ |

</div>

<!--
Clock 0:04 to 0:07 (3 min).
The first two rows are known from Lecture 6: ask the class for them. Only the pillbox is new.
Do Gauss for E in detail and let them do Gauss for B. When the height goes to zero, the flux through the side vanishes and the pillbox holds no more volume charge. Only charge on the surface can remain.
The normal D jumps by the surface charge. The normal B never jumps, because there is no magnetic charge.
Reading: Paul et al. App. B, section B.3, pp. 720 to 724.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Boundary conditions · What happens at FR-4 and at copper?</div>

# Dielectric and conductor boundaries

<div class="grid grid-cols-2 gap-8 mt-3 items-start">
<div>
<img :src="'figures/lecture7/refraction.svg'" class="fig" style="height: 185px" alt="Electric field line refracting at an interface between dielectric 1 and higher-permittivity dielectric 2.">
<div class="label mt-2">

Case 1 · Dielectric interface ($\rho_s = 0$)

</div>
<div text-sm>

$E_{1t} = E_{2t}$ and $\varepsilon_1 E_{1n} = \varepsilon_2 E_{2n}$ give field-line refraction:

$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{\varepsilon_1}{\varepsilon_2}$$

In the material with the higher $\varepsilon_r$, the field line is closer to the surface.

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

$\vec{E}$ is **perpendicular** to the metal, $\vec{H}$ is **parallel** to it, and a surface current $\vec{J}_s = \hat{n}\times\vec{H}$ flows.

</div>
</div>
</div>

<!--
Clock 0:07 to 0:09 (2 min).
The left-hand case is the board material. Show the result; the review question practises it.
The right-hand case is the one we need today. If we know H at the surface of the ground plane, we know the current in it.
It is also the wall current of Lecture 6: a slot radiates when it lies across this current.
Our copper plane at 30 MHz is about three skin depths thick, so treating it as a perfect conductor is a good approximation.
-->

---
part: 2
glow: left
---

<div class="eyebrow">Laplace and images · What fixes the field above the plane?</div>

# Properties of Laplace's equation

<div class="muted" text-base mt-1>

With $\vec{E} = -\nabla V$, Gauss's law becomes **Poisson's equation** $\nabla^2 V = -\rho_v/\varepsilon$. Where there is no charge it is **Laplace's equation** $\nabla^2 V = 0$.

</div>

<div class="grid grid-cols-[1.2fr_1fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture7/laplace-surface.svg'" class="fig" style="width: 430px" alt="The potential between two electrodes and a frame at zero volts, drawn as a height in 3D. It rises smoothly to the first electrode and falls smoothly to the second, without any other peak or valley. A ring marks points at equal distance from a dot; the average potential on the ring equals the potential at the dot.">
<div class="math text-center" text-base mt-1>

Height: the potential $V(x, y)$ between two electrodes

</div>
</div>
<div class="math" text-base>

<div class="label">Average value</div>

Where $\nabla^2 V = 0$, the potential at a point is the **average** of the potential on any circle or sphere round it. Finite differences use this property.

<div class="label" mt-3>No maximum between the conductors</div>

An average is never above the largest value, so the highest $V$ and the **strongest field** occur **at a surface**. Electrical breakdown starts there.

<div class="label" mt-3>Uniqueness</div>

The charges and the boundary values determine **one** field. Image charges, numerical methods and measurements must therefore agree.

</div>
</div>

<!--
Clock 0:09 to 0:12 (3 min).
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

<div class="eyebrow">Laplace and images · Can we replace the plane?</div>

# The method of images

<img :src="'figures/lecture7/images.svg'" class="fig mt-2" style="height: 225px" alt="Left: field lines from a charge +q end at right angles on a grounded plane, whose colour shows the induced charge, largest directly below q. Right: the plane is replaced by an image charge -q, and the field lines above the plane are identical.">

<div class="grid grid-cols-2 gap-8 mt-4" text-base>
<div>

<div class="label">Why the result is exact: uniqueness</div>

The charge and its image give $V = 0$ on the plane $z = 0$, and above the plane the charge is the same. Both conditions of the real problem are satisfied, so the solution above the plane is **the** solution.

</div>
<div>

<div class="label">The 400 kV line of Lecture 2</div>

Directly below a line charge $+\rho_l$ at height $d = 10\ \text{m}$, the image $-\rho_l$ at $-d$ adds an **equal field** in the same direction. The field at ground level is $6.4\ \text{kV/m}$, not $3.2\ \text{kV/m}$.

</div>
</div>

<!--
Clock 0:12 to 0:15 (3 min).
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
---

<div class="cues"><span class="cue ">Vote by hand</span></div>

<div class="eyebrow">Laplace and images · And for a current?</div>

# Field of the image solution

::right::

<div class="label">What to watch</div>

With the opposite image charge at $-h$, $\vec{E}$ is **perpendicular** to the plane at every point of it.

<div class="label" mt-4>Vote</div>

A trace above the plane carries $+I$. Which way does its **image current** flow?

<Predict class="mt-1" :mono="false" :options="['Same direction', 'Opposite direction']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />

<div v-click="1" mt-2>

Only then is $\vec{H}$ **parallel** to the metal, as the boundary condition requires.

</div>

<!--
Clock 0:15 to 0:18 (3 min): 1 for the video, 1 for the vote, 1 for the answer.
Play once without talking. Then the vote.
The reason: the current is moving charge. The image of a positive charge that moves to the right is a negative charge that moves to the right, which is a current to the left.
The second check is the boundary condition: at the plane the vertical parts of H from the trace and from the image must cancel, because the normal B is zero at the metal.
-->

---
part: 2
glow: right
clicks: 3
---

<div class="eyebrow">Laplace and images · How wide is the return path?</div>

# Return current density below a trace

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

**Result:** $50\%$ of the return current flows within $|x| \le h$, and $80\%$ within $|x| \le 3h$. The height of the trace alone sets the width of the return path.

</div>
</div>
<div>
<img :src="'figures/lecture7/return-density.svg'" class="fig" style="height: 325px" alt="A trace with current I above a ground plane. Magnetic field lines circle the trace and are squeezed against the plane. The plane is coloured by the return current density, which flows in the opposite direction and is largest directly below the trace.">
</div>
</div>

<div class="lab mt-2" style="font-size: 0.88rem">

**Lab 1:** for $x \gg h$, $J_s(x)/J_s(0) \approx (h/x)^2$. Half the height gives a quarter of the crosstalk ($-12\ \text{dB}$) at the same distance *(Ott §10.6.1)*.

</div>

<!--
Clock 0:18 to 0:22 (4 min).
Line 1 uses Ampère's law for the trace and for its image. Line 2 is the boundary condition of the metal surface.
This holds at high frequency, when the current takes the path of least inductance. At low frequency it takes the path of least resistance and spreads out.
Reading: Ott (2009) section 10.6, pp. 391 to 409.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue calm">Compare and calculate · 3 min</span></div>

<div class="eyebrow">Question 1 · The answer</div>

# Return current at 1 kHz and 30 MHz

<div class="grid grid-cols-[1.2fr_1fr] gap-8 mt-3 items-center">
<div>
<img :src="'figures/lecture7/return-current.svg'" class="fig" style="height: 190px" alt="At 1 kHz the return current takes the short direct path from the load to the clock and spreads out. At 30 MHz it follows the trace, directly below it.">
</div>
<div>
<img :src="'figures/lecture7/return-width.svg'" class="fig" style="height: 205px" alt="Return-current density in the plane against distance from a trace that is 1.6 mm above it. Half of the current flows within 1.6 mm on each side, 80 percent within 4.8 mm.">
</div>
</div>

<div class="grid grid-cols-2 gap-10 mt-4">
<div text-lg>

At $1\ \text{kHz}$ the current takes the path of least **resistance**. At $30\ \text{MHz}$ it takes the path of least **inductance**, below the trace.

On our two-layer board, $h = 1.6\ \text{mm}$, and $80\%$ flows in a strip $9.6\ \text{mm}$ wide.

</div>
<div>
<div class="try" text-lg>

**1.** Correct your sketch.

**2.** On a four-layer board, $h = 0.2\ \text{mm}$. How wide is the strip that carries $80\%$?

</div>
<div v-click="1" class="mt-3" text-lg>

$2 \times 3h = \mathbf{1.2\ mm}$, eight times narrower.

</div>
</div>
</div>

<!--
Clock 0:22 to 0:26 (4 min): 3 for the task, 1 together.
Many draw the short path at both frequencies. Ask who had to change the sketch, and why.
Between the two cases the path changes gradually, somewhere between a few kilohertz and some hundred kilohertz for a board like this.
Current that returns directly below the trace encloses a very small area. Lecture 9 calculates how much less this pair radiates than the trace alone.
This answers question 1.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Question 2 · What if the plane is cut?</div>

# Effect of a slot in the ground plane

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-2 items-center">
<div>
<img :src="'figures/lecture7/ground-slot.svg'" class="fig" style="height: 335px" alt="Return current of a trace over three planes. Over a solid plane it flows straight, 15 mV. A 1.5 inch slot forces it around the slot, 75 mV. A row of separate holes lets it pass between the holes, 15 mV.">
</div>
<div>
<div class="label">Ott’s test board, across 1 inch of plane</div>
<div class="compact mt-2">

| Plane | Voltage | Change |
|---|---|---|
| Solid | $15\ \text{mV}$ | $0\ \text{dB}$ |
| Slot $0.5\ \text{in}$ | $26\ \text{mV}$ | $+4.8\ \text{dB}$ |
| Slot $1\ \text{in}$ | $49\ \text{mV}$ | $+10.3\ \text{dB}$ |
| Slot $1.5\ \text{in}$ | $75\ \text{mV}$ | $+14.0\ \text{dB}$ |
| 15 holes | $15\ \text{mV}$ | $0\ \text{dB}$ |

</div>
<div class="mt-4" text-lg>

Never route a fast signal across a gap in its ground plane.

A plane with a slot has **no simple image**. How do we calculate its field?

</div>
</div>
</div>

<!--
Clock 0:26 to 0:29 (3 min).
These are measured values from Ott's test board, with a 10 MHz clock with 3 ns edges. They are not values of our board: there the voltage depends on the current. The ratio is the point. One inch is 25.4 mm.
A row of vias or connector pins whose clearances touch each other is a slot. Leave copper between the holes.
Keep the number 75 mV in mind; the voltage across a cut plane returns later in the course. Do not say where.
Reading: Ott (2009) sections 16.1 to 16.3, Table 16-1; Sevgi (2017) section 10.6.
Then the second question. Images need an infinite plane. Real boards have edges, slots and connectors.
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · Vote</span></div>

<div class="eyebrow">Finite regions · Is the image solution still correct?</div>

# Equipotential measurement

<div class="say small" mt-4>

On a resistive sheet, a small dot is at $10\ \text{V}$ and a bar $10\ \text{cm}$ away is at $0\ \text{V}$. Where between them is the potential <span class="mark">5 V</span>?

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
Clock 0:29 to 0:34 (5 min).
Vote first, then measure with a multimeter under the visualiser and move the probe until it shows 5 V.
Kit: Velostat sheet 280 x 210 mm with a copper-tape bar and a 4 mm silver dot, bench supply at 10 V, multimeter. Have a photographed sheet with the 2, 5 and 8 V lines as a fallback.
Current in a thin sheet obeys Laplace's equation, so the sheet is an analogue computer for this problem.
With images: V is proportional to ln(r2/r1), and 5 V needs r2/r1 = sqrt(2d/a), about 10 for a dot radius of 2 mm.
Click after the measurement. The image value is too small because the real sheet has edges. The grid value includes them; the next slides explain how such a grid works.
Expected on the real sheet: 8 V at 0.5 cm, 5 V at 2.3 cm, 2 V at 6.4 cm.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Finite regions · What if all sides are flat?</div>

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
Clock 0:34 to 0:38 (4 min).
A rectangular region has flat sides, so a product of one function of x and one function of y can satisfy the boundary conditions. The images of the last slides do not help here.
Why a constant: change x only. The right side does not change, so the left side cannot change either.
Why sinh and not exp: Y must be zero at the bottom, y = 0. Far below the lid the ratio of the two sinh terms behaves like exp(-n pi d / a), with d the depth below the lid.
Uniqueness again: the sum satisfies Laplace's equation and all four boundary values, so it is the solution.
Check: in the centre of a square channel the series gives V0/4. By symmetry this must be so, because four such problems, one for each side, add up to V0 everywhere.
EMC use: a metal channel that is deeper than it is wide keeps fields out. Honeycomb ventilation panels use the same decay, 27 dB for each width of depth, as long as the cell is much smaller than the wavelength.
The next slides solve the same channel on a grid.
-->

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">Finite regions · What if there is no formula?</div>

# The finite-difference method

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
Clock 0:38 to 0:42 (4 min).
Images and series work only for simple shapes. For a real board with slots and components we need a grid.
Delta is the distance between grid points.
Ask: what does the error do if we halve the grid spacing? It falls to a quarter, but the number of points in two dimensions is four times larger.
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">On your own · 1 min</span></div>

<div class="eyebrow">Finite regions · How good is a grid with one point?</div>

# Potential at the centre of a channel

<div class="grid grid-cols-[1fr_1.35fr] gap-12 mt-5 items-center">
<div>
<img :src="'figures/lecture7/one-node.svg'" class="fig" style="height: 325px" alt="A square metal channel. The lid is at 10 volts and the other three sides are at 0 volts. A grid with one point in the centre connects to the middle of each side.">
</div>
<div>
<div text-lg>

A square channel has its lid at $10\ \text{V}$ and its other sides at $0\ \text{V}$. The grid has **one** point. What is its potential?

</div>
<Predict class="mt-3" :options="['5 V', '3.3 V', '2.5 V']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
<div v-click="1" class="mt-4">

$V = \tfrac14(10 + 0 + 0 + 0) = 2.5\ \text{V}$. The series solution gives the **same** value.

Halfway from the centre to the lid the exact value is $5.41\ \text{V}$. A grid with $3 \times 3$ points gives $5.27\ \text{V}$, and $7 \times 7$ points give $5.36\ \text{V}$.

</div>
</div>
</div>

<!--
Clock 0:42 to 0:44 (2 min): 1 alone, 1 together.
Everyone can do this calculation: it is the average of four numbers.
Why is one point exact in the centre? Add four such channels, each with a different side at 10 V. Together all sides are at 10 V, so the potential is 10 V everywhere, and each channel gives a quarter. Uniqueness again.
Elsewhere the grid is only an approximation. Close to the lid the field changes quickly, so we need more points there.
-->

---
layout: video
part: 3
video: /videos/part4/P4-36-LaplaceRelaxation.mp4
vtitle: Iterative solution on a finite-difference grid
---

<div class="eyebrow">Finite regions · How does a computer solve it?</div>

# Iterative solution of Laplace's equation

::right::

<div class="label">What to watch</div>

The shielded channel again, with a fixed voltage at the top. Starting from zero inside, every point is replaced by the average of its neighbours, until the values converge to the **series solution**.

<div class="label" mt-4>Field solvers in industry</div>

They solve Maxwell's equations in the same way, on a grid or mesh: **finite differences** (CST), **finite elements** (Ansys HFSS), or **currents on surfaces** (FEKO).

<!--
Clock 0:44 to 0:46 (2 min).
Play once without talking. Any starting values lead to the same result, because the solution is unique.
A plane with a slot at 30 MHz needs Maxwell's equations on the grid, not Laplace's equation, but the principle is the same. This answers question 2.
Always compare a field solver with a case that you can calculate, such as the return current of today.
Reading: Paul et al. Ch. 7, section 7.8.
-->

---
class: tone-panel
part: 3
glow: right
---

<div class="eyebrow">Summary</div>

# Summary: return current of a trace

<div class="compact mt-4">

| Question | Answer |
|---|---|
| **1. Where does the current return?** | At $1\ \text{kHz}$ on the short path. At $30\ \text{MHz}$ below the trace: $80\%$ within $\pm 3h$, which is $\pm 4.8\ \text{mm}$ on our board |
| **2. What if the plane is cut?** | The current flows round the slot. On Ott's test board the voltage across the plane rose from $15$ to $75\ \text{mV}$ |
| **How do we calculate the field?** | Infinite plane: images. Flat sides: a series. Any shape: a grid |

</div>

<div class="say small mt-6 text-center">

On our board, signal and return stay <span class="mark">close together</span>. How much field is left?

</div>

<div class="mt-5 text-center" text-lg>

**You can now** predict where a return current flows and choose a method to calculate a field.

</div>

<div class="reading mt-5">

**Before Lecture 8:** the review question and the worked example (coaxial cable) after the closing slide. **Reading:** Paul et al. (3rd ed.) App. B §B.3, §B.7, pp. 720–724, 741–744, Ch. 7 §7.6.1, §7.8, Ch. 11 §11.2.4–11.2.5; Ott (2009) §10.6, §16.1–16.3; Sevgi (2017) §10.6.

</div>

<!--
Clock 0:46 to 0:49 (3 min).
Ask for the two answers before you show them. Then ask: which of the three methods would you use for a trace close to the edge of a board? A grid.
The voltages are Ott's measured values with fast clock edges. They show the ratio; on our board the values depend on the current.
Three results to remember: E is perpendicular to metal and the surface current is n cross H; 80 percent of the return current is within three heights; Laplace's equation makes each point the average of its neighbours.
The board stays on the list of open routes. Lecture 9 calculates the field that is left.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 7 · The next question</div>

<h1 class="cv-title">Why is <span>38%</span> of the radio’s power reflected?</h1>

<div class="cv-sub">Lecture 8: the Smith chart and impedance matching, for the one antenna on our board that should radiate</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
The board also carries a 2.4 GHz radio, and its antenna radiates only part of the power it receives. Lecture 8 leaves the 30 MHz fault for a week and looks at this antenna. Lecture 9 returns to the fault.
-->

---
part: 3
glow: left
clicks: 3
---

<div class="cues"><span class="cue exam">Exam practice · Section A (8 marks)</span></div>

<div class="eyebrow">After the lecture · Self-check</div>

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

<!--
Not part of the 50 minutes. For students to do after the lecture.
-->

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">After the lecture · Worked example</div>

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
The recipe is always the same: write the equation in suitable coordinates, integrate, use the boundary values, differentiate to get E, then find the charge.
Lecture 10 uses the capacitance between a cable and its surroundings.
-->

---
part: 3
glow: bottom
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

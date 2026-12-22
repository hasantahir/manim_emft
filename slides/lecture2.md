---
theme: default
title: "ENG3023 Electromagnetic Compatibility, Lecture 2: Maxwell's Equations in Integral Form"
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 2: Maxwell's equations in integral
  form, used to calculate the voltage that a motor lead induces in a sensor lead next to it.
  Hasan T Abbas, University of Glasgow.
block: 2
lectureTag: 'ENG3023 · Lecture 2'
parts: ["Gauss's Laws", "Ampère & Faraday", "Displacement Current"]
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
exportFilename: ENG3023-Lecture-2-Maxwell-Integral-Form
layout: cover
figure: figures/lecture2/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Maxwell's Equations, <span>Part 1</span></h1>

<div class="cv-sub">Lecture 2: How much voltage does a motor current induce in a sensor lead?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>Hasan.Abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The whole lecture answers one question: how much voltage does the motor lead induce in the sensor lead?

- 0:00 to 0:06  The problem, a vote, and the four laws.
- 0:06 to 0:15  Gauss's laws: field of a power line; what a grounded screen can and cannot do.
- 0:15 to 0:30  Ampère, closed-path integrals and Faraday; video; experiment with a falling magnet.
- 0:30 to 0:40  Mutual inductance of the two leads: 2.2 V; exercise on reducing it.
- 0:40 to 0:48  Displacement current; video; how fields leave a circuit.
- 0:48 to 0:50  Summary and link to Lecture 3.

If time runs short, show only the result of the 400 kV derivation and leave the steps for reading.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue ">Vote by hand</span></div>

<div class="eyebrow">Problem · Interference in a sensor lead</div>

# Magnetic Coupling of Two Leads

<div class="grid grid-cols-[1.3fr_1fr] gap-9 mt-5 items-center">
<div>
<img :src="'figures/lecture2/motor-sensor-loop.svg'" class="fig" style="height: 290px" alt="The motor lead, carrying a current that changes by 20 A in 0.5 microseconds, runs parallel to the sensor lead for 1.5 m at a distance of 5 cm. The sensor lead and its return form a loop 1 cm wide. Blue crosses show the magnetic flux passing into the loop.">
</div>
<div text-lg>

Each time the motor starts, the $3.3\ \text{V}$ sensor signal of our controller shows a voltage pulse. The two leads run side by side.

The motor current changes by $20\ \text{A}$ in $0.5\ \mu\text{s}$. **How large is the voltage induced in the sensor lead?**

<div class="mt-4">
<Predict :mono="false" :options="['Microvolts', 'Millivolts', 'Volts']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:00 to 0:04 (4 min).
Recall from Lecture 1: this is path 3, magnetic coupling, and it is an immunity problem inside our own product.
Vote by hand, but do not click yet. Most people choose millivolts. Come back and click after the mutual inductance slide, or click now if you prefer a surprise first and an explanation later.
The two leads run side by side because they leave the enclosure at the same place.
-->

---
glow: left
---

<div class="eyebrow">Problem · Governing equations</div>

# Maxwell's Equations in Integral Form

<div class="grid grid-cols-[1.5fr_1fr] gap-8 mt-4 items-start">
<div class="compact">

| Law | Integral form | Physical meaning |
|---|---|---|
| **Gauss (electric)** | $\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}}$ | <span class="efield">$\vec{E}$</span> starts and ends on charge |
| **Gauss (magnetic)** | $\oint_S \vec{B}\cdot d\vec{S} = 0$ | <span class="hfield">$\vec{B}$</span> lines always close |
| **Faraday** | $\oint_C \vec{E}\cdot d\vec{l} = -\dfrac{d}{dt}\int_S \vec{B}\cdot d\vec{S}$ | A changing flux induces a voltage |
| **Maxwell–Ampère** | $\oint_C \vec{H}\cdot d\vec{l} = \int_S\left(\vec{J}+\dfrac{\partial\vec{D}}{\partial t}\right)\cdot d\vec{S}$ | Current &amp; $\partial\vec{D}/\partial t$ produce <span class="hfield">$\vec{H}$</span> |

</div>
<div>
<div class="label">Constitutive relations</div>

$$\vec{D} = \varepsilon\vec{E}, \qquad \vec{B} = \mu\vec{H}, \qquad \vec{J} = \sigma\vec{E}$$

<div class="muted" text-sm mt-3>

- <span class="efield">$\vec{E}$ (V/m)</span>, <span class="efield">$\vec{D}$ (C/m²)</span>  are always **red**
- <span class="hfield">$\vec{H}$ (A/m)</span>, <span class="hfield">$\vec{B}$ (T = Wb/m²)</span>  are always **blue**
- $\varepsilon_0 = 8.854\times 10^{-12}\ \text{F/m}$, $\mu_0 = 4\pi\times 10^{-7}\ \text{H/m}$

</div>
</div>
</div>

<p class="say small" mt-5>You met these laws in second year. Today we use <span class="mark">two of them</span>, Ampère and Faraday, to calculate the voltage in the sensor lead.</p>

<!--
Clock 0:04 to 0:06 (2 min).
Do not go through the table line by line. Point to the two laws that solve today's problem: the motor current makes a magnetic field (Ampère), and the changing flux makes a voltage (Faraday).
Colours are the same in every lecture: electric field red, magnetic field blue.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Gauss's Laws · Electric field</div>

# Gauss's Law for the Electric Field

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-4 items-center">
<div>
  <Loop3D src="videos3d/lecture2/gauss-law.mp4" :height="325" alt="A looping 3D view of a positive point charge inside a closed surface drawn as a grey cage. Red electric flux density lines point radially outward and each crosses the surface once, marked by a dot. The surface slowly bends from a sphere into a lumpy shape and back; teal arrows show the outward surface elements dS tilting with it. The flux through it stays Q." />
</div>
<div class="math" text-base>

$$\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}}$$

<div class="label" mt-3>Physical meaning</div>

$|\vec{D}|$ falls as $1/r^2$ and the area of a sphere grows as $r^2$. Their product, the flux, is the same for **every closed surface** round the charge. The integral measures the charge enclosed, not the shape.

<div class="label" mt-3>Use</div>

When symmetry makes $|\vec{D}|$ constant on $S$, it comes out of the integral and we can solve for the field.

<div class="reading mt-5">

**Reading:** Paul et al. (3rd ed.) App. B §B.2.1–B.2.3, pp. 701–718.

</div>
</div>
</div>

<!--
Clock 0:06 to 0:09 (3 min).
The clip loops, so talk over it. The law is always true, whatever the shape of the surface. It helps us to find E only when the charge has enough symmetry to make |D| constant on the surface we choose.
Charges outside send as many lines in as out, so they add no net flux.
-->

---
part: 1
glow: left
clicks: 5
---

<div class="eyebrow">Gauss's Laws · Worked example</div>

# Electric Field of a 400 kV Line

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture2/line-charge.svg'" class="fig" style="height: 210px" alt="An infinite horizontal line charge rho_l at height d = 10 m above ground, surrounded by a coaxial teal Gaussian cylinder of length L and radius r with radial red E vectors.">
<div class="footnote text-center mt-1">

UK $400\ \text{kV}$ phase: $\rho_l \approx 1.8\ \mu\text{C/m}$, height $d = 10\ \text{m}$

</div>
<div v-click="5" class="dcheck mt-2.5">

**At $r = 10\ \text{m}$:**

$$E = \frac{1.8\times 10^{-6}}{2\pi\varepsilon_0(10)} \approx 3.2\ \text{kV/m}$$

The conducting ground doubles this (Lecture 7).

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\vec{E} = \hat{r}\,E_r(r)$$

</div>
<div class="dwhy">

**1. Model &amp; symmetry:** long uniform line $\Rightarrow$ purely radial field depending only on $r$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\oint_S \varepsilon_0 \vec{E}\cdot d\vec{S} = \underbrace{0}_{\text{end caps}} + \int_{\text{wall}} \varepsilon_0 E_r\,dS$$

</div>
<div class="dwhy">

**2. Gaussian cylinder ($r, L$):** $\vec{E} \perp d\vec{S}$ on ends; $\vec{E} \parallel d\vec{S}$ on curved wall

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\varepsilon_0 E_r (2\pi r L) = Q_{\text{enc}} = \rho_l L$$

</div>
<div class="dwhy">

**3. Take $E_r$ out of the integral:** $L$ cancels, so its value does not matter

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\vec{E}(r) = \hat{r}\,\frac{\rho_l}{2\pi\varepsilon_0 r}$$

</div>
<div class="dwhy">

**4. Units check:** $(\text{C/m}) / (\text{F/m}\cdot\text{m}) = \text{V/m}$; decays as $1/r$

</div>
</div>
</div>
</div>

<!--
Clock 0:09 to 0:13 (4 min).
Two habits to point out. First, L was our own choice, so it must cancel; if it does not, check the algebra. Second, we ignored the ground, and we said so. Lecture 7 adds it with an image charge and the field doubles to about 6.4 kV/m.
For comparison, the ICNIRP reference level for the public at 50 Hz is 5 kV/m. Real lines have three phases whose fields partly cancel, so the measured field is lower than this single-phase estimate.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Gauss's Laws · Consequences</div>

# Shielding Electric and Magnetic Fields

<div class="mt-5">

| | <span class="efield">Electric field</span> | <span class="hfield">Magnetic field</span> |
|---|---|---|
| **Gauss's law** | $\displaystyle\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}}$ | $\displaystyle\oint_S \vec{B}\cdot d\vec{S} = 0$ |
| **Field lines** | Start on positive charge, end on negative charge | Have no ends: every line closes on itself |
| **Grounded foil** | Lines end on the foil, so little gets through | Lines cannot end there; at low frequency they pass through |
| **What works** | Any grounded conductor | High-$\mu_r$ steel, or eddy currents at higher frequency |

</div>

<p class="say small" mt-8>A grounded screen round our sensor lead stops capacitive coupling, but <span class="mark">not the magnetic coupling</span> from the motor lead.</p>

<!--
Clock 0:13 to 0:15 (2 min).
The zero on the right-hand side is the whole reason: there is no magnetic charge for a line to end on.
Example: an aluminium box blocks the electric field of a mains transformer, but its 50 Hz magnetic field passes straight through. Lecture 6 calculates this case.
A screen does help with magnetic coupling when it is connected at both ends, because then a return current can flow in it (Ott, section 2.12).
-->

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Ampère &amp; Faraday · Field of a current</div>

# Magnetic Field of the Motor Lead

<div class="grid grid-cols-[1fr_1.15fr] gap-8 mt-3 items-start">
<div>
  <Loop3D src="videos3d/lecture2/ampere-law.mp4" :height="250" alt="A looping 3D view of a vertical copper wire carrying current I upward. Blue circles of magnetic field H surround it in two horizontal planes, anticlockwise seen from above, with arrowheads that move round more slowly further out. A dashed closed path C with teal elements dl wobbles and tilts around the wire while still linking it once." />
<div v-click="4" class="dcheck mt-3">

**Motor lead, $I = 20\ \text{A}$, $r = 5\ \text{cm}$:** $B_\phi = 80\ \mu\text{T}$. The Earth's field is about $50\ \mu\text{T}$.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\vec{H} = \hat{\phi}\,H_\phi(r)$$

</div>
<div class="dwhy">

**1. Symmetry &amp; right-hand rule:** long straight cable $\Rightarrow$ concentric circles around the wire

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\oint_C \vec{H}\cdot d\vec{l} = H_\phi(2\pi r) = I_{\text{enc}} = I$$

</div>
<div class="dwhy">

**2. Circular contour of radius $r$:** $\vec{H}\parallel d\vec{l}$ and constant in magnitude on $C$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$H_\phi(r) = \frac{I}{2\pi r}, \qquad B_\phi(r) = \frac{\mu_0 I}{2\pi r}$$

</div>
<div class="dwhy">

**3. Units check:** $[H] = \text{A/m}$, $[B] = (\text{H/m})(\text{A/m}) = \text{T}$; falls as $1/r$

</div>
</div>
</div>
</div>

<!--
Clock 0:15 to 0:18 (3 min).
Same method as Gauss: choose a path on which the unknown field is parallel and constant, take it out of the integral, then check the units.
The path in the clip changes its shape and its angle, and the circulation of H stays equal to I. The next slide explains why.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Ampère &amp; Faraday · Mathematics</div>

# Closed-Path Integrals and Enclosed Current

<div class="mt-1 text-center">
<img :src="'figures/lecture2/closed-paths.svg'" class="fig" style="height: 195px" alt="View along a wire that carries current I towards the viewer, with blue circular lines of the magnetic field. Three dashed closed paths. A circle round the wire: the integral of H is I. An irregular path round the wire: the integral is also I. An irregular path beside the wire that does not enclose it: the integral is zero.">
</div>

<div class="math grid grid-cols-2 gap-10 mt-2">
<div text-base>

<div class="label">Why the path does not change the result</div>

A step $d\vec{l}$ at distance $r$ advances by $r\,d\phi$ along $\vec{H}$:

$$\vec{H}\cdot d\vec{l} = \frac{I}{2\pi r}\,r\,d\phi = \frac{I}{2\pi}\,d\phi$$

The distance $r$ cancels. Only the **total angle** of the path round the wire remains.

</div>
<div text-base>

<div class="label">Physical meaning</div>

The field is weaker further out, but the path is longer in the same proportion. The integral measures the **current enclosed**, not the field at one point.

<div class="label" mt-2>In EMC measurements</div>

A **clamp-on current probe** measures the total current of a cable, wherever the cable lies inside the ring.

</div>
</div>

<!--
Clock 0:18 to 0:21 (3 min).
Point to the three paths in turn. In the third one, the part of the path near the wire is short and in a strong field, the part further away is long and in a weak field, and the two contributions have opposite signs. A result of zero does not mean that H is zero on the path.
Ask: what does the integral give round a pair of wires with currents I and minus I? Zero, although H is not zero between the wires. This is why a probe round a whole cable measures only the common-mode current (Lecture 10).
Compare with Gauss's law two slides earlier: any closed surface round a charge gives Q. The next lecture shows an integral that does depend on the path: the voltage in a changing magnetic field.
A real probe is a ferrite ring with a winding. The ferrite makes its reading almost independent of the position of the cable.
Reading: Paul et al. (3rd ed.) App. B, section B.2.
-->

---
layout: video
part: 2
video: /videos/part2/P2-12-FaradayLaw-Blender.mp4
vtitle: Faraday's law and loop area
---

<div class="eyebrow">Ampère &amp; Faraday · Induction</div>

# Faraday's Law and Loop Area

::right::

$$v_{\text{ind}} = -\frac{d\Phi_B}{dt}, \qquad \Phi_B = \int_S \vec{B}\cdot d\vec{S}$$

The minus sign is **Lenz's law**: the induced current opposes the change in flux.

<div class="label" mt-4>What to watch</div>

When is the voltage largest: when the flux is largest, or when it **changes fastest**?

Then see what happens when the loop is half as large.

<div class="reading mt-4">

**Reading:** Paul et al. App. B §B.2; Ott (2009) §2.1–2.4.

</div>

<!--
Clock 0:21 to 0:24 (3 min).
Play once without talking, then ask the question again. The voltage peaks when the flux passes through zero, a quarter of a period later.
For flux BA sin(wt) the peak voltage is wBA, so the coupling grows in proportion to frequency and to loop area.
With no changing flux the integral of E round a loop is zero, which is Kirchhoff's voltage law. Lecture 3 starts from this point.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span></div>

<div class="eyebrow">Ampère &amp; Faraday · Experiment</div>

# Induced Voltage in a Coil

<div class="say small" mt-5>

A magnet falls through a coil connected to an oscilloscope. We drop it again from <span class="mark">twice the height</span>.

</div>

<div class="grid grid-cols-[1.1fr_1fr] gap-12 mt-7 items-start">
<div>
<div class="label">What happens to the voltage pulse?</div>
<div class="mt-3">
<Predict :mono="false" :options="['Same peak, same area', 'Larger peak, same area', 'Larger peak, larger area']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Record two values for each drop**

Peak: ______ mV, then ______ mV

Area: ______ mV s, then ______ mV s

</div>
<div v-click="1" class="mt-5">

A faster magnet changes the flux faster, so the peak rises. The area is $\int v\,dt = N\Delta\Phi$, which depends only on the magnet and the coil.

</div>
</div>
</div>

<!--
Clock 0:24 to 0:30 (6 min).
Vote first (1 min). If 30 to 70 percent are right, a minute with a neighbour and vote again. Then drop the magnet twice.
Kit: coil of a few hundred turns on a clear tube, neodymium magnet, oscilloscope on single shot with its area measurement switched on. Magnets pinch: keep them away from phones and cards.
Twice the height gives a speed about 1.4 times larger, so expect the peak to rise by roughly 40 percent.
If there is time: hold a straight pair of wires near a sealed low-voltage transformer, then a twisted pair, and watch the 50 Hz pickup fall. It prepares the exercise that follows.
-->

---
part: 2
glow: right
clicks: 5
---

<div class="eyebrow">Ampère &amp; Faraday · Worked example</div>

# Mutual Inductance of the Two Leads

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-1 items-start">
<div>
<img :src="'figures/lecture2/motor-sensor-loop.svg'" class="fig" style="height: 205px" alt="Motor-drive cable carrying 20 A parallel to a sensor loop of length 1.5 m, width 1 cm, at distance 5 cm, showing integration strip dS = l dr at radial distance r.">
<div class="muted" text-xs mt-1.5>

**Why not $\Phi_B = BA$?** The field falls as $1/r$ across the loop, so we integrate over strips $dS = \ell\,dr$.

</div>
<div v-click="5" class="dcheck mt-2">

**Our leads:** $M = (2\times 10^{-7})(1.5)\ln(6/5) = 54.7\ \text{nH}$, and $20\ \text{A}$ in $0.5\ \mu\text{s}$ gives

$$|v_{\text{ind}}| = 54.7\ \text{nH}\times 40\ \text{A}/\mu\text{s} = \mathbf{2.2\ V}$$

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\Phi_B = \int_{d}^{d+w} B_\phi(r)\,\ell\,dr = \int_d^{d+w} \frac{\mu_0 I}{2\pi r}\,\ell\,dr$$

</div>
<div class="dwhy">

**1. Flux across strips:** $\vec{B}\perp$ loop plane, so $\vec{B}\cdot d\vec{S} = B_\phi\,\ell\,dr$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\Phi_B = \frac{\mu_0 \ell}{2\pi}\ln\!\left(1 + \frac{w}{d}\right) I \;\equiv\; M\,I$$

</div>
<div class="dwhy">

**2. Identify $M$:** geometry alone sets mutual inductance $M$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$v_{\text{ind}} = -\frac{d\Phi_B}{dt} = -M\,\frac{dI}{dt}$$

</div>
<div class="dwhy">

**3. Faraday's law:** $M$ holds the geometry, $dI/dt$ the speed of the edge

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$w \ll d:\;\ln\!\left(1+\frac{w}{d}\right) \approx \frac{w}{d} \;\Rightarrow\; \Phi_B \approx \frac{\mu_0 I}{2\pi d}(\ell w) = B(d)\,A$$

</div>
<div class="dwhy">

**4. Check:** for a narrow, distant loop we recover $B(d)\,A$

</div>
</div>
</div>
</div>

<!--
Clock 0:30 to 0:36 (6 min).
This is the main calculation of the lecture, so take it step by step.
Ask why B times A is only an approximation before showing the integral.
The logarithm is where the M of circuit theory comes from: it depends on geometry alone.
Then go back to the vote. 2.2 V on a 3.3 V signal is large enough to be read as a wrong value.
Current step: 20 A in 0.5 us is 40 A per microsecond.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue calm">Work in pairs · 3 min</span></div>

<div class="eyebrow">Ampère &amp; Faraday · Exercise</div>

# Reducing the Induced Voltage

<div class="grid grid-cols-[1fr_1.35fr] gap-10 mt-5 items-start">
<div class="try" text-lg>

$$|v| = \frac{\mu_0\ell}{2\pi}\ln\!\left(1+\frac{w}{d}\right)\frac{dI}{dt}$$

Find the new voltage when we

**1.** move the leads from $5$ to $20\ \text{cm}$ apart

**2.** slow the edge from $0.5$ to $2\ \mu\text{s}$

**3.** twist the sensor wires together

What does each change **cost**?

</div>
<div v-click="1" class="compact">

| Change | New voltage | Cost |
|---|---|---|
| **1. Spacing** | $2.2 \times \dfrac{\ln(21/20)}{\ln(6/5)} = 0.59\ \text{V}$ | Space for the cables |
| **2. Slower edge** | $2.2 \times \dfrac{0.5}{2} = 0.55\ \text{V}$ | More heat in the driver |
| **3. Twisting** | Below $0.2\ \text{V}$ | Almost nothing |

<div class="muted mt-4" text-base>

In a twisted pair, neighbouring half-turns see the flux in opposite directions, so their voltages cancel by $20$ to $40\ \text{dB}$.

</div>
</div>
</div>

<div class="reading mt-5">

**Reading:** Paul et al. (3rd ed.) Ch. 9 §9.6, pp. 529–549 (twisted wires); Ott (2009) §2.12.

</div>

<!--
Clock 0:36 to 0:40 (4 min): 3 in pairs, 1 together.
The formula gives two of the answers. The third needs the picture of the flux through each half-turn.
Moving the leads four times further apart does not reduce the voltage four times, but 3.7 times, because of the logarithm.
Ask which change they would make first. Twisting costs nothing and also works at low frequency, where thin screens do not.
-->

---
part: 3
glow: right
clicks: 4
---

<div class="eyebrow">Displacement Current · Derivation</div>

# Displacement Current in a Capacitor

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture2/displacement.svg'" class="fig" style="height: 215px" alt="A charging parallel-plate capacitor with a blue circular contour C around the wire. A flat surface S1 is pierced by wire current I; a bulging dashed surface S2 passes through the dielectric gap crossed only by changing electric flux density D.">
<div class="footnote text-center mt-1.5">

Two surfaces share the ring $C$, so both must give the same circulation of $\vec{H}$

</div>
<div v-click="4" class="dcheck mt-2.5">

**Units &amp; meaning:** $[\partial\vec{D}/\partial t] = (\text{C/m}^2)/\text{s} = \text{A/m}^2$. Even in air, where $\vec{J} = 0$, a changing electric field makes a magnetic field.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$S_1:\ \oint_C \vec{H}\cdot d\vec{l} = I \quad\neq\quad S_2:\ \oint_C \vec{H}\cdot d\vec{l} = 0$$

</div>
<div class="dwhy">

**1. The contradiction:** no charge crosses the gap, yet both surfaces bound ring $C$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$Q = \int_{S_2} \vec{D}\cdot d\vec{S} \;\Rightarrow\; I = \frac{dQ}{dt} = \int_{S_2} \frac{\partial\vec{D}}{\partial t}\cdot d\vec{S}$$

</div>
<div class="dwhy">

**2. Invoke Gauss on the plate:** wire current equals rate of change of electric flux through $S_2$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\oint_C \vec{H}\cdot d\vec{l} = \int_S \left(\vec{J} + \frac{\partial\vec{D}}{\partial t}\right)\cdot d\vec{S}$$

</div>
<div class="dwhy">

**3. Maxwell–Ampère law:** adding $\vec{J}_d = \partial\vec{D}/\partial t$ makes $S_1$ and $S_2$ agree

</div>
</div>
</div>
</div>

<!--
Clock 0:40 to 0:44 (4 min).
Why it matters to us: a cable that ends in the air still carries current at high frequency, because the displacement current completes the circuit. That is how the USB cable radiates in Lecture 10.
Maxwell found this term from an inconsistency in the mathematics, not from an experiment.
-->

---
layout: video
part: 3
video: /videos/part2/P2-13-DisplacementCurrent-Blender.mp4
vtitle: Displacement current
---

<div class="eyebrow">Displacement Current · 3D view</div>

# Ampère–Maxwell Law: Surface Independence

::right::

$$\oint_C \vec{H}\cdot d\vec{l} = \int_S\left(\vec{J} + \frac{\partial\vec{D}}{\partial t}\right)\cdot d\vec{S}$$

<div class="label" mt-3>What to watch</div>

On the flat disc, conduction current $\vec{J}$ crosses the surface. When the surface moves into the gap, $\vec{J}$ is zero and <span class="efield">$\partial\vec{D}/\partial t$</span> takes its place.

<div class="label" mt-3>Physical meaning</div>

The total current has no divergence, so every surface with the **same edge** carries the same total current. The circulation of <span class="hfield">$\vec{H}$</span> can have only one value.

<!--
Clock 0:44 to 0:46 (2 min).
Play once without talking. The ring stays still; only the surface moves.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Displacement Current · Consequence</div>

# Coupled Time-Varying Fields

<div class="grid grid-cols-2 gap-10 mt-6">
<div>
<div class="label">

Static fields ($\partial/\partial t = 0$)

</div>
<div text-lg mt-2>

Charges produce $\vec{E}$ and steady currents produce $\vec{H}$. The two fields are **independent**, and their energy stays near the source.

</div>
</div>
<div>
<div class="label">

Time-varying fields ($\partial/\partial t \neq 0$)

</div>
<div text-lg mt-2>

- **Faraday:** changing <span class="hfield">$\vec{B}$</span> induces circulating <span class="efield">$\vec{E}$</span>.
- **Maxwell–Ampère:** changing <span class="efield">$\vec{D}$</span> induces circulating <span class="hfield">$\vec{H}$</span>.

</div>
</div>
</div>

<p class="say small" mt-9>Each changing field induces the other, so energy can propagate away from the circuit as an <span class="mark">electromagnetic wave</span>. This is what the test antenna receives at 3 m.</p>

<!--
Clock 0:46 to 0:48 (2 min).
Without displacement current there would be no radio and no radiated emissions.
Lecture 4 combines the two laws and finds the speed of the wave.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Summary</div>

# Summary: Voltage Induced in the Sensor Lead

<div class="compact mt-4">

| Law | What we used it for | Result |
|---|---|---|
| **Gauss** | Field of a line of charge | $E = \rho_l/(2\pi\varepsilon_0 r)$ |
| **Gauss, magnetic** | Why a grounded foil does not stop $\vec{B}$ | Field lines have no ends |
| **Ampère** | Field of the motor lead | $B = \mu_0 I/(2\pi r) = 80\ \mu\text{T}$ at $5\ \text{cm}$ |
| **Faraday** | Voltage in the sensor lead | $M = 54.7\ \text{nH}$, so $2.2\ \text{V}$; below $0.2\ \text{V}$ if twisted |

</div>

<div class="say small mt-6 text-center">

No circuit diagram of this product shows $M$, yet it carries the interference.<br>Next: <span class="mark">when does a circuit diagram stop being valid?</span>

</div>

<div class="reading mt-5">

**Before Lecture 3:** the self-check on the next slide. **Reading:** Paul et al. (3rd ed.) App. B §B.2, pp. 701–718, Ch. 5 §5.1.2, pp. 229–230, Ch. 9 §9.6, pp. 529–549; Ott (2009) §2.1–2.4, §2.12; Sevgi (2017) §3.2.

</div>

<!--
Clock 0:48 to 0:50 (2 min).
Go back to the vote at the start. The answer is volts, and one step of the calculation decides it: 40 amperes per microsecond is a very fast change.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam Practice · Section B (10 marks)</span></div>

<div class="eyebrow">Self-Check · Mutual inductance</div>

# Review Question: Inductance

<div class="try mt-3" text-base>

An actuator cable switches $15\ \text{A}$ in $0.3\ \mu\text{s}$ and runs $\ell = 1.0\ \text{m}$ parallel to a sensor loop of width $w = 1\ \text{cm}$ at spacing $d = 4\ \text{cm}$. **(a)** Derive $M$ by integrating $B_\phi(r)$ across the loop. *(5 marks)* **(b)** Find $|v_{\text{ind}}|$ and state the error of the uniform-field approximation $B(d)A$. *(5 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$M = \frac{\mu_0\ell}{2\pi}\ln\!\left(\frac{d+w}{d}\right) = (2\times 10^{-7})(1.0)\ln\!\left(\frac{5}{4}\right) = \mathbf{44.6\ \text{nH}}$$

</div>
<div class="dwhy">

**(a) Exact integral** of $B_\phi(r) = \mu_0 I/(2\pi r)$ from $r = d$ to $d + w$ *(5 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$|v_{\text{ind}}| = M\left|\frac{dI}{dt}\right| = (44.6\times 10^{-9})\frac{15}{0.3\times 10^{-6}} = \mathbf{2.23\ \text{V}}$$

</div>
<div class="dwhy">

**(b) Faraday's law:** $dI/dt = 50\ \text{A}/\mu\text{s}$ induces over $2\ \text{V}$ *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**Uniform-field comparison:** $M_{\text{approx}} = \dfrac{\mu_0\ell w}{2\pi d} = 50.0\ \text{nH}$, too large by **$+12\%$** because $B_\phi$ weakens across the loop *(2 marks)*. **Examiner's tip:** always write the integral limits $d$ and $d+w$ in matching units (both cm or both m).

</div>
</div>

<!--
For students to do after the lecture. Part (a) repeats the main derivation with new numbers.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 2</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Maxwell's equations at a point, and the limits of circuit theory</div>

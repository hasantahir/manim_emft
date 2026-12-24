---
theme: default
title: "ENG3023 Electromagnetic Compatibility, Lecture 2: Maxwell's equations in integral form"
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 2: Maxwell's equations in integral
  form, used to calculate the voltage that a motor lead induces in a sensor lead next to it.
  Hasan T Abbas, University of Glasgow.
block: 2
text: large
lectureTag: 'ENG3023 · Lecture 2'
parts: ["Fields from charges", "From motor current to voltage", "Displacement current"]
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
exportFilename: ENG3023-Lecture-2-Maxwell-Integral-Form
layout: cover
figure: figures/lecture2/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Maxwell's equations, <span>Part 1</span></h1>

<div class="cv-sub">Lecture 2: How much voltage does a motor current induce in a sensor lead?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The whole lecture answers one question: how much voltage does the motor lead induce in the sensor lead?

- 0:00 to 0:05  The problem, a vote, and the four laws. We need two of them.
- 0:05 to 0:13  Gauss's laws: field of a power line; what a grounded foil can and cannot do.
- 0:13 to 0:26  Ampère, closed-path integrals and Faraday; experiment with a falling magnet.
- 0:26 to 0:40  The voltage in the sensor lead: 2.2 V; exercise on reducing it.
- 0:40 to 0:47  Displacement current: how fields leave a circuit.
- 0:47 to 0:50  Results and the question for Lecture 3.

If time runs short, show only the result of the 400 kV derivation and leave the steps for reading. All steps are in the handout.
-->

---
glow: right
clicks: 1
class: task
---

<div class="eyebrow">The question · Two leads side by side</div>

# The motor starts, and the sensor jumps

<div class="grid grid-cols-[1.3fr_1fr] gap-9 mt-4 items-center">
<div>
<img :src="'figures/lecture2/motor-sensor-loop.svg'" class="fig" style="height: 295px" alt="The motor lead, carrying a current that changes by 20 A in 0.5 microseconds, runs parallel to the sensor lead for 1.5 m at a distance of 5 cm. The sensor lead and its return form a loop 1 cm wide. Blue crosses show the magnetic flux passing into the loop.">
</div>
<div>

The motor current changes by $20\ \text{A}$ in $0.5\ \mu\text{s}$. No component connects the two leads.

**The voltage in the sensor lead is a few**

<div class="mt-4">
<Predict :mono="false" :options="['microvolts', 'millivolts', 'volts']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:00 to 0:03 (3 min).
Recall from Lecture 1: this is path 3, magnetic coupling, and it is an immunity problem inside our own product.
Vote by hand and write the numbers on the board, but do not click. The answer comes from the calculation.
The two leads run side by side because they leave the enclosure at the same place. The sensor signal is 3.3 V.
-->

---
glow: left
---

<div class="eyebrow">The question · Maxwell's equations in integral form</div>

# Two of the four laws solve it

<div class="mt-3">

| Law | Integral form | Meaning |
|---|---|---|
| Gauss, electric | $\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}}$ | <span class="efield">$\vec{E}$</span> starts and ends on charge |
| Gauss, magnetic | $\oint_S \vec{B}\cdot d\vec{S} = 0$ | <span class="hfield">$\vec{B}$</span> lines always close |
| <span class="mark">Faraday</span> | $\oint_C \vec{E}\cdot d\vec{l} = -\dfrac{d}{dt}\int_S \vec{B}\cdot d\vec{S}$ | A changing flux induces a voltage |
| <span class="mark">Maxwell–Ampère</span> | $\oint_C \vec{H}\cdot d\vec{l} = \int_S\left(\vec{J}+\dfrac{\partial\vec{D}}{\partial t}\right)\cdot d\vec{S}$ | A current produces <span class="hfield">$\vec{H}$</span> |

</div>

<div class="mt-5 text-center" text-lg>

$\vec{D} = \varepsilon\vec{E}, \qquad \vec{B} = \mu\vec{H}, \qquad \vec{J} = \sigma\vec{E}$

</div>

<!--
Clock 0:03 to 0:05 (2 min).
Do not go through the table line by line. They met these laws in second year.
Point to the two laws that solve today's problem: the motor current makes a magnetic field (Ampère), and the changing flux makes a voltage (Faraday).
Colours are the same in every lecture: electric field red, magnetic field blue.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Fields from charges · Gauss's law</div>

# The flux counts the charge, not the shape

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-3 items-center">
<div>
  <Loop3D src="videos3d/lecture2/gauss-law.mp4" :height="325" alt="A looping 3D view of a positive point charge inside a closed surface drawn as a grey cage. Red electric flux density lines point radially outward and each crosses the surface once, marked by a dot. The surface slowly bends from a sphere into a lumpy shape and back; teal arrows show the outward surface elements dS tilting with it. The flux through it stays Q." />
</div>
<div class="math">

$$\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}}$$

The field falls as $1/r^2$ and the area grows as $r^2$. Their product is the same for **every closed surface** round the charge.

With enough symmetry, we can solve for the field.

</div>
</div>

<!--
Clock 0:05 to 0:07 (2 min).
The clip loops, so talk over it. The law is always true, whatever the shape of the surface. It helps us to find E only when the charge has enough symmetry to make |D| constant on the surface we choose.
Charges outside send as many lines in as out, so they add no net flux.
Reading: Paul et al. (3rd ed.) App. B, sections B.2.1 to B.2.3, pp. 701 to 718.
-->

---
part: 1
glow: left
clicks: 4
---

<div class="eyebrow">Fields from charges · A 400 kV line, 10 m above the ground</div>

# The field of a long line falls as 1/r

<div class="grid grid-cols-[0.9fr_1.35fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture2/line-charge.svg'" class="fig" style="height: 235px" alt="An infinite horizontal line charge rho_l at height d = 10 m above ground, surrounded by a coaxial teal Gaussian cylinder of length L and radius r with radial red E vectors.">
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\vec{E} = \hat{r}\,E_r(r)$$

</div>
<div class="dwhy">

**1. Symmetry:** the field is radial, and equal on a cylinder

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\varepsilon_0 E_r\,(2\pi r L) = \rho_l L$$

</div>
<div class="dwhy">

**2. Gauss:** only the curved wall counts, and $L$ cancels

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$E_r = \frac{\rho_l}{2\pi\varepsilon_0 r}$$

</div>
<div class="dwhy">

**3. Solve:** the unit is $\text{V/m}$

</div>
</div>
</div>
</div>

<div v-click="4" class="dcheck mt-3">

**Below the line:** with $\rho_l = 1.8\ \mu\text{C/m}$, $E = 3.2\ \text{kV/m}$. The ground doubles this value (Lecture 7).

</div>

<!--
Clock 0:07 to 0:11 (4 min).
Two habits to point out. First, L was our own choice, so it must cancel; if it does not, check the algebra. Second, we ignored the ground, and we said so. Lecture 7 adds it with an image charge and the field doubles to about 6.4 kV/m.
On the end caps E is parallel to the surface, so no flux passes through them.
For comparison, the ICNIRP reference level for the public at 50 Hz is 5 kV/m. Real lines have three phases whose fields partly cancel, so the measured field is lower than this single-phase estimate.
-->

---
part: 1
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Fields from charges · Two laws of Gauss · A vote</div>

# Which field does a grounded foil stop?

<div class="grid grid-cols-[1fr_1.75fr] gap-9 mt-4 items-center">
<div>
<Predict :mono="false" :options="['both', 'only E', 'only B']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div class="bento">
<div class="tile half">
<div class="k">Electric field</div>

$$\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}}$$

<div v-click="1" class="d">The lines end on the charge of the foil.</div>
</div>
<div class="tile half">
<div class="k">Magnetic field</div>

$$\oint_S \vec{B}\cdot d\vec{S} = 0$$

<div v-click="1" class="d">The lines have no ends. They pass through.</div>
</div>
</div>
</div>

<div v-click="1" class="say small mt-7 text-center">

A foil round our sensor lead does <span class="mark">not stop</span> the field of the motor current.

</div>

<!--
Clock 0:11 to 0:13 (2 min).
Vote by hand. The hint is in the two right-hand sides. The answer is for low frequency.
The zero on the right-hand side is the whole reason: there is no magnetic charge for a line to end on.
Example: an aluminium box blocks the electric field of a mains transformer, but its 50 Hz magnetic field passes straight through. Lecture 6 calculates this case.
What works against B: steel with a high permeability, or eddy currents at higher frequency.
A screen does help with magnetic coupling when it is connected at both ends, because then a return current can flow in it (Ott, section 2.12).
-->

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">From motor current to voltage · Ampère's law</div>

# The motor current makes a field of 80 µT

<div class="grid grid-cols-[1fr_1.2fr] gap-8 mt-2 items-center">
<div>
  <Loop3D src="videos3d/lecture2/ampere-law.mp4" :height="265" alt="A looping 3D view of a vertical copper wire carrying current I upward. Blue circles of magnetic field H surround it in two horizontal planes, anticlockwise seen from above, with arrowheads that move round more slowly further out. A dashed closed path C with teal elements dl wobbles and tilts around the wire while still linking it once." />
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\vec{H} = \hat{\phi}\,H_\phi(r)$$

</div>
<div class="dwhy">

**1. Symmetry:** circles round the wire

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\oint_C \vec{H}\cdot d\vec{l} = H_\phi\,(2\pi r) = I$$

</div>
<div class="dwhy">

**2. Ampère** on a circle of radius $r$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$H_\phi = \frac{I}{2\pi r}, \qquad B_\phi = \frac{\mu_0 I}{2\pi r}$$

</div>
<div class="dwhy">

**3. Solve:** the field falls as $1/r$

</div>
</div>
</div>
</div>

<div v-click="4" class="dcheck mt-3">

**At the sensor lead:** $20\ \text{A}$ at $5\ \text{cm}$ gives $80\ \mu\text{T}$. The field of the Earth is about $50\ \mu\text{T}$.

</div>

<!--
Clock 0:13 to 0:16 (3 min).
Same method as Gauss: choose a path on which the unknown field is parallel and constant, take it out of the integral, then check the units.
The path in the clip changes its shape and its angle, and the circulation of H stays equal to I. The next slide explains why.
-->

---
part: 2
glow: right
---

<div class="eyebrow">From motor current to voltage · Closed paths</div>

# Every path round the wire gives I

<div class="mt-1 text-center">
<img :src="'figures/lecture2/closed-paths.svg'" class="fig" style="height: 215px" alt="View along a wire that carries current I towards the viewer, with blue circular lines of the magnetic field. Three dashed closed paths. A circle round the wire: the integral of H is I. An irregular path round the wire: the integral is also I. An irregular path beside the wire that does not enclose it: the integral is zero.">
</div>

<div class="grid grid-cols-2 gap-11 mt-4">
<div>

$$\vec{H}\cdot d\vec{l} = \frac{I}{2\pi r}\,r\,d\phi = \frac{I}{2\pi}\,d\phi$$

The distance cancels. Only the **angle round the wire** counts.

</div>
<div>

**In the laboratory:** a clamp-on current probe measures the total current of a cable, wherever the cable lies in the ring.

</div>
</div>

<!--
Clock 0:16 to 0:18 (2 min).
Point to the three paths in turn. In the third one, the part of the path near the wire is short and in a strong field, the part further away is long and in a weak field, and the two contributions have opposite signs. A result of zero does not mean that H is zero on the path.
Ask: what does the integral give round a pair of wires with currents I and minus I? Zero, although H is not zero between the wires. This is why a probe round a whole cable measures only the common-mode current (Lecture 10).
A real probe is a ferrite ring with a winding.
-->

---
layout: video
part: 2
video: /videos/part2/P2-12-FaradayLaw-Blender.mp4
vtitle: Faraday's law and loop area
---

<div class="eyebrow">From motor current to voltage · Faraday's law</div>

# The voltage follows the change of the flux

::right::

$$v = -\frac{d\Phi}{dt}, \qquad \Phi = \int_S \vec{B}\cdot d\vec{S}$$

<div class="label" mt-4>What to watch</div>

When is the voltage largest: when the flux is largest, or when it **changes fastest**?

Then the loop becomes half as large.

<!--
Clock 0:18 to 0:20 (2 min).
Play once without talking, then ask the question again. The voltage peaks when the flux passes through zero, a quarter of a period later.
The minus sign is Lenz's law: the induced current opposes the change in flux.
For flux BA sin(wt) the peak voltage is wBA, so the coupling grows in proportion to frequency and to loop area.
Reading: Paul et al. App. B, section B.2; Ott (2009) sections 2.1 to 2.4.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

<div class="eyebrow">From motor current to voltage · Experiment</div>

# What if the magnet falls faster?

<div class="say small mt-4">

A magnet falls through a coil. We drop it again from <span class="mark">twice the height</span>.

</div>

<div class="grid grid-cols-[1.1fr_1fr] gap-12 mt-6 items-start">
<div>
<div class="label">The voltage pulse has</div>
<div class="mt-3">
<Predict :mono="false" :options="['same peak, same area', 'larger peak, same area', 'larger peak, larger area']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Write down two values**

peak: ______ mV, then ______ mV

area: ______ mV s, then ______ mV s

</div>
<div v-click="1" class="mt-4">

The flux changes faster, so the peak rises. The area is $\int v\,dt = N\Delta\Phi$, which is the same.

</div>
</div>
</div>

<!--
Clock 0:20 to 0:26 (6 min).
Vote first (1 min). If 30 to 70 percent are right, a minute with a neighbour and vote again. Then drop the magnet twice.
Kit: coil of a few hundred turns on a clear tube, neodymium magnet, oscilloscope on single shot with its area measurement switched on. Magnets pinch: keep them away from phones and cards.
Twice the height gives a speed about 1.4 times larger, so expect the peak to rise by roughly 40 percent.
If there is time: hold a straight pair of wires near a sealed low-voltage transformer, then a twisted pair, and watch the 50 Hz pickup fall.
-->

---
part: 2
glow: right
---

<div class="eyebrow">From motor current to voltage · The same law in our product</div>

# The pulse lasts as long as the edge

<div class="grid grid-cols-[1.35fr_1fr] gap-10 mt-3 items-center">
<PulseInduce />
<div>

A steady current of $20\ \text{A}$ induces **nothing**.

Only the change counts:

$$v = M\,\frac{dI}{dt}$$

The edge gives $dI/dt = 40\ \text{A}/\mu\text{s}$.

**What is $M$ for our two leads?**

</div>
</div>

<!--
Clock 0:26 to 0:28 (2 min).
Follow the cursor: the current rises, the voltage is there; the current is constant, the voltage is zero; the current falls, the voltage has the other sign.
The figure shows a question mark at the voltage. Its value is the result of the next slide.
Compare with the magnet: a faster change gives a larger peak.
-->

---
part: 2
glow: left
clicks: 4
transition: view-transition
---

<div class="eyebrow">From motor current to voltage · Mutual inductance</div>

# M depends on the geometry alone

<div class="grid grid-cols-[0.9fr_1.35fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture2/motor-sensor-loop.svg'" class="fig" style="height: 215px" alt="Motor-drive cable carrying 20 A parallel to a sensor loop of length 1.5 m, width 1 cm, at distance 5 cm, showing integration strip dS = l dr at radial distance r.">
<div class="muted mt-2" text-base>

The field falls as $1/r$ across the loop, so we add up thin strips.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\Phi = \int_d^{d+w} \frac{\mu_0 I}{2\pi r}\,\ell\,dr$$

</div>
<div class="dwhy">

**1. Flux** through strips of area $\ell\,dr$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\Phi = \underbrace{\frac{\mu_0 \ell}{2\pi}\ln\!\left(1 + \frac{w}{d}\right)}_{M}\,I$$

</div>
<div class="dwhy">

**2. Integrate:** only lengths and $\mu_0$ are left

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$M = (2\times 10^{-7})(1.5)\ln\tfrac{6}{5} = 54.7\ \text{nH}$$

</div>
<div class="dwhy">

**3. Our leads:** $1.5\ \text{m}$ long, $5\ \text{cm}$ apart, loop $1\ \text{cm}$ wide

</div>
</div>
</div>
</div>

<div v-click="4" class="dcheck mt-3 answers">

$v = 54.7\ \text{nH} \times 40\ \text{A}/\mu\text{s} =$ <span class="carry font-bold">2.2 V</span>

</div>

<!--
Clock 0:28 to 0:33 (5 min).
This is the main calculation of the lecture, so take it step by step.
Ask why B times A is only an approximation before showing the integral. For a narrow, distant loop the logarithm becomes w/d and we recover B(d) times the area: 60 nH, ten percent too much.
The logarithm is where the M of circuit theory comes from.
Let them calculate the last line: 54.7 times 40 is 2188 millivolts.
-->

---
layout: hero
chrome: false
clicks: 1
---

<h1 class="hero-title"><span class="hero-num carry">2.2<small>V</small></span> on a signal of 3.3 V</h1>

<div v-click="1" class="hero-sub">No circuit diagram of this product shows M.</div>

<!--
Clock 0:33 to 0:34 (1 min).
Go back to the vote: volts. One step of the calculation decides it: 40 amperes per microsecond is a very fast change.
2.2 V on a 3.3 V signal is read as a wrong value.
-->

---
part: 2
glow: right
clicks: 1
class: task
---

<div class="eyebrow">From motor current to voltage · In pairs, 3 minutes</div>

# Which change helps most?

<div class="grid grid-cols-[1fr_1.3fr] gap-10 mt-4 items-start">
<div class="try" text-lg>

$$|v| = \frac{\mu_0\ell}{2\pi}\ln\!\left(1+\frac{w}{d}\right)\frac{dI}{dt}$$

**Find the new voltage** when we

**1.** move the leads from $5$ to $20\ \text{cm}$ apart

**2.** slow the edge from $0.5$ to $2\ \mu\text{s}$

What does each change **cost**?

</div>
<div v-click="1">

| | New voltage | Cost |
|---|---|---|
| **Spacing** | ${2.2 \times \dfrac{\ln 1.05}{\ln 1.2} = 0.59\ \text{V}}$ | Space |
| **Edge** | ${2.2 \times \dfrac{0.5}{2} = 0.55\ \text{V}}$ | Heat in the driver |

<div class="mt-5">

Half a volt is still too much. **Is there a cheaper way?**

</div>
</div>
</div>

<!--
Clock 0:34 to 0:38 (4 min): 3 in pairs, 1 together.
Moving the leads four times further apart does not reduce the voltage four times, but 3.7 times, because of the logarithm.
Ask for ideas before the next slide. Somebody usually says "twist them".
-->

---
part: 2
glow: left
clicks: 1
---

<div class="eyebrow">From motor current to voltage · A twisted pair</div>

# Twisting makes the voltages cancel

<div class="grid grid-cols-[1.45fr_1fr] gap-9 mt-3 items-center">
<TwistCancel :twist="$clicks >= 1" />
<div>

Neighbouring half-turns see the flux in **opposite directions**.

<div v-click="1" class="dcheck mt-5">

**$20$ to $40\ \text{dB}$ less:** ${0.2\ \text{V}}$ or less on our lead. The cost is almost nothing.

</div>
</div>
</div>

<!--
Clock 0:38 to 0:40 (2 min).
First the straight pair: every part of the loop adds a voltage with the same sign. Then click to twist the wires.
The flux still points the same way. What changes is which wire is on top, so the sign of the voltage changes from one half-turn to the next.
Twisting also works at low frequency, where thin screens do not.
Reading: Paul et al. (3rd ed.) Ch. 9, section 9.6, pp. 529 to 549; Ott (2009) section 2.12.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="eyebrow">Displacement current · A capacitor</div>

# No charge crosses the gap, but H is there

<div class="grid grid-cols-[0.95fr_1.35fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture2/displacement.svg'" class="fig" style="height: 245px" alt="A charging parallel-plate capacitor with a blue circular contour C around the wire. A flat surface S1 is pierced by wire current I; a bulging dashed surface S2 passes through the dielectric gap crossed only by changing electric flux density D.">
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$S_1:\ \oint_C \vec{H}\cdot d\vec{l} = I \quad\ S_2:\ \oint_C \vec{H}\cdot d\vec{l} = 0\ ?$$

</div>
<div class="dwhy">

**1. A contradiction:** both surfaces have the same edge $C$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$I = \frac{dQ}{dt} = \int_{S_2} \frac{\partial\vec{D}}{\partial t}\cdot d\vec{S}$$

</div>
<div class="dwhy">

**2. Gauss on the plate:** the changing flux through $S_2$ is equal to the current

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\oint_C \vec{H}\cdot d\vec{l} = \int_S \left(\vec{J} + \frac{\partial\vec{D}}{\partial t}\right)\cdot d\vec{S}$$

</div>
<div class="dwhy">

**3. Maxwell's term:** now $S_1$ and $S_2$ agree

</div>
</div>
</div>
</div>

<!--
Clock 0:40 to 0:44 (4 min).
Why it matters to us: a cable that ends in the air still carries current at high frequency, because the displacement current completes the circuit. That is how the USB cable radiates in Lecture 10.
Units: C per square metre per second is A per square metre.
Maxwell found this term from an inconsistency in the mathematics, not from an experiment.
-->

---
layout: video
part: 3
video: /videos/part2/P2-13-DisplacementCurrent-Blender.mp4
vtitle: Displacement current
---

<div class="eyebrow">Displacement current · In 3D</div>

# The same edge, the same total current

::right::

<div class="label">What to watch</div>

On the flat disc the current $\vec{J}$ crosses the surface. In the gap $\vec{J}$ is zero, and <span class="efield">$\partial\vec{D}/\partial t$</span> takes its place.

<div class="label" mt-4>Why it matters</div>

Even in air, a changing <span class="efield">electric field</span> makes a <span class="hfield">magnetic field</span>.

<!--
Clock 0:44 to 0:46 (2 min).
Play once without talking. The ring stays still; only the surface moves.
The total current has no divergence, so every surface with the same edge carries the same total current. The circulation of H can have only one value.
-->

---
layout: hero
chrome: false
---

<HeroWave label="A wave travels to the right." />

<h1 class="hero-title">Changing fields leave the circuit</h1>

<div class="hero-sub">Each field creates the other. This wave reaches the antenna at 3 m.</div>

<!--
Clock 0:46 to 0:47 (1 min).
Faraday: a changing B creates E. Maxwell and Ampère: a changing D creates H. In static fields the two are independent and their energy stays near the source.
Without displacement current there would be no radio and no radiated emissions. Lecture 4 combines the two laws and finds the speed of the wave.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Summary · Results of the lecture</div>

# Twist the pair, and the pulse is gone

<div class="bento mt-2">
<div class="tile half"><div class="k">Straight sensor lead</div><div class="n">2.2<small>V</small></div><div class="d">from 20 A in 0.5 µs</div></div>
<div class="tile half night"><div class="k">Twisted sensor lead</div><div class="n">0.2<small>V</small></div><div class="d">or less, at almost no cost</div></div>
<div class="tile">
<div class="k">Ampère</div>

$$B = \frac{\mu_0 I}{2\pi r}$$

</div>
<div class="tile">
<div class="k">Faraday</div>

$$v = M\,\frac{dI}{dt}$$

</div>
<div class="tile"><div class="n">54.7<small>nH</small></div><div class="d">is on no circuit diagram</div></div>
</div>

<div class="mt-4 text-center" text-lg>

**You can now** calculate the voltage that one cable induces in another.

</div>

<!--
Clock 0:47 to 0:49 (2 min).
Go back to the vote at the start and ask one student to explain the answer in two steps: Ampère, then Faraday.
The last tile leads to the next lecture.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 2 · The next question</div>

<h1 class="cv-title">When does a circuit diagram <span>stop being valid</span>?</h1>

<div class="cv-sub">Lecture 3: Maxwell's equations at a point, and the limits of circuit theory</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
-->

---
part: 3
glow: right
clicks: 3
class: exam
---

<div class="eyebrow">After the lecture · Self-check · Exam practice, Section B, 10 marks</div>

# Review question: inductance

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

**Uniform-field comparison:** $M_{\text{approx}} = \dfrac{\mu_0\ell w}{2\pi d} = 50.0\ \text{nH}$, too large by **$12\%$** because $B_\phi$ weakens across the loop *(2 marks)*. Write the limits $d$ and $d+w$ in the same unit.

</div>
</div>

<div class="reading mt-3">

**Before Lecture 3:** this question. **Reading:** Paul et al. (3rd ed.) App. B §B.2, Ch. 5 §5.1.2, Ch. 9 §9.6; Ott (2009) §2.1–2.4, §2.12; Sevgi (2017) §3.2.

</div>

<!--
Not part of the 50 minutes. Part (a) repeats the main derivation with new numbers.
-->

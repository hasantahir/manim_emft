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
parts: ["Gauss's laws", "Induction between cables", "Displacement current"]
topics:
  - ["electric field of a line charge", "shielding of electric and magnetic fields"]
  - ["magnetic field of a straight wire", "Faraday's law", "mutual inductance of two parallel leads", "twisted pair"]
  - ["Ampère's law for a charging capacitor"]
board: "the magnetic field of a wire, and the mutual inductance of two leads."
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

<h1 class="cv-title">Are two unconnected cables independent?</h1>

<div class="cv-sub">Lecture 2: Maxwell's equations in integral form</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The example of this lecture is the voltage that the motor lead induces in the sensor lead.
- 0:00 to 0:05  Learning outcomes, outline and introduction.
- 0:05 to 0:12  Part 1, Gauss's laws: Electric field of a line charge; shielding of electric and magnetic fields.
- 0:12 to 0:43  Part 2, Induction between cables: Magnetic field of a straight wire; Faraday's law; mutual inductance of two parallel leads; twisted pair.
- 0:43 to 0:49  Part 3, Displacement current: Ampère's law for a charging capacitor.
- 0:49 to 0:50  Next lecture, and questions.
On the board: the magnetic field of a wire, and the mutual inductance of two leads. The sheet "Board notes" has the lines to write.
If time runs short, show only the result of the 400 kV derivation and leave the steps for reading. All steps are in the handout.
-->

---
glow: left
---

<div class="eyebrow">Introduction</div>

# Learning outcomes

After this lecture you will be able to:

<div class="outcomes">

- Use Gauss's law to calculate the electric field of a line charge
- Use Ampère's law to calculate the magnetic field of a straight wire
- Calculate the mutual inductance of two parallel leads and the induced voltage
- Explain why Ampère's law needs the displacement current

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
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Introduction · Poll</div>

# Example: voltage induced in a sensor lead

<div class="grid grid-cols-[1.3fr_1fr] gap-9 mt-4 items-center">
<div>
<img :src="'figures/lecture2/motor-sensor-loop.svg'" class="fig" style="height: 295px" alt="The motor lead, carrying a current that changes by 20 A in 0.5 microseconds, runs parallel to the sensor lead for 1.5 m at a distance of 5 cm. The sensor lead and its return form a loop 1 cm wide. Blue crosses show the magnetic flux passing into the loop.">
</div>
<div>

The motor current changes by $20\ \text{A}$ in $0.5\ \mu\text{s}$. No component connects the two leads.

**Estimate the voltage in the sensor lead: a few**

<div class="mt-4">
<Predict :mono="false" :options="['microvolts', 'millivolts', 'volts']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:01 to 0:04 (3 min).
Recall from Lecture 1: this is path 3, magnetic coupling, and it is an immunity topic inside our own product.
Poll by show of hands and write the numbers on the board. Do not click yet; the calculation on the board gives the answer.
The two leads run side by side because they leave the enclosure at the same place. The sensor signal is 3.3 V.
State the assumption: the motor current returns through the frame of the machine, far from the sensor lead, so only the lead itself counts.
-->

---
glow: left
---

<div class="eyebrow">Introduction</div>

# Maxwell's equations in integral form

<div class="mt-3">

| Law | Integral form | Meaning |
|---|---|---|
| Gauss, electric | $\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}}$ | <span class="efield">$\vec{E}$</span> starts and ends on charge |
| Gauss, magnetic | $\oint_S \vec{B}\cdot d\vec{S} = 0$ | <span class="hfield">$\vec{B}$</span> lines always close |
| Faraday | $\oint_C \vec{E}\cdot d\vec{l} = -\dfrac{d}{dt}\int_S \vec{B}\cdot d\vec{S}$ | A changing flux induces a voltage |
| Maxwell–Ampère | $\oint_C \vec{H}\cdot d\vec{l} = \int_S\left(\vec{J}+\dfrac{\partial\vec{D}}{\partial t}\right)\cdot d\vec{S}$ | A current produces <span class="hfield">$\vec{H}$</span> |

</div>

<div class="mt-5" text-lg>

**Material relations:** $\ \vec{D} = \varepsilon\vec{E}, \qquad \vec{B} = \mu\vec{H}, \qquad \vec{J} = \sigma\vec{E}$

The example uses Ampère's law and Faraday's law.

</div>

<!--
Clock 0:04 to 0:05 (1 min).
Do not go through the table line by line. They met these laws in second year.
Point to the two laws that the example needs: the motor current makes a magnetic field (Ampère), and the changing flux makes a voltage (Faraday).
Colours are the same in every lecture: electric field red, magnetic field blue.
-->

---
layout: section
part: 1
colour: green
chrome: false
---

# Gauss's laws

<!--
Section slide, a few seconds. Electric fields from charge, and what a metal sheet can shield.
-->

---
part: 1
glow: right
---

<div class="eyebrow">Gauss's laws</div>

# Gauss's law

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

<div class="eyebrow">Gauss's laws · A 400 kV line, 10 m above the ground</div>

# Example: electric field of a line charge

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
Clock 0:07 to 0:10 (3 min).
Two habits to point out. First, L was our own choice, so it must cancel; if it does not, check the algebra. Second, we ignored the ground, and we said so. Lecture 7 adds it with an image charge and the field doubles to about 6.5 kV/m.
On the end caps E is parallel to the surface, so no flux passes through them.
For comparison, the ICNIRP reference level for the public at 50 Hz is 5 kV/m. Real lines have three phases whose fields partly cancel, so the measured field is lower than this single-phase estimate.
-->

---
part: 1
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Gauss's laws · Poll</div>

# Shielding of electric and magnetic fields

<div class="mt-3">

A grounded metal foil surrounds the sensor lead. **Which low-frequency field does it stop?**

</div>

<div class="grid grid-cols-[1.15fr_1.3fr_1.3fr] gap-8 mt-6 items-start">
<div>
<Predict :mono="false" :options="['both', 'only E', 'only B']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div>

<div class="label">Electric field</div>

$$\oint_S \vec{D}\cdot d\vec{S} = Q_{\text{enc}}$$

<div v-click="1">

The field lines end on the charge of the foil.

</div>
</div>
<div>

<div class="label">Magnetic field</div>

$$\oint_S \vec{B}\cdot d\vec{S} = 0$$

<div v-click="1">

The field lines have no ends, so they pass through the foil.

</div>
</div>
</div>

<div v-click="1" class="dcheck mt-7">

A foil round the sensor lead does not stop the magnetic field of the motor current.

</div>

<!--
Clock 0:10 to 0:12 (2 min).
Poll by show of hands. The two right-hand sides give the hint. The answer is for low frequency.
The zero on the right-hand side is the whole reason: there is no magnetic charge for a line to end on.
Example: an aluminium box blocks the electric field of a mains transformer, but its 50 Hz magnetic field passes straight through. Lecture 6 calculates this case.
What works against B: steel with a high permeability, or eddy currents at higher frequency.
A screen does help with magnetic coupling when it is connected at both ends, because then a return current can flow in it (Ott, chapter 2).
-->

---
layout: section
part: 2
colour: yellow
chrome: false
---

# Induction between cables

<!--
Section slide, a few seconds. The main part: from the current in one cable to the voltage in another.
-->

---
part: 2
glow: left
clicks: 4
---

<div class="eyebrow">Induction between cables · On the board</div>

# Ampère's law: field of a straight wire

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
Clock 0:12 to 0:16 (4 min).
On the board (4 min): draw the wire end-on with a circle of radius r. Write the integral of H round the circle, H_phi times 2 pi r = I, then B = mu0 I / (2 pi r).
Put in the numbers: 20 A at 5 cm gives 80 microtesla. Leave the result on the board; the mutual inductance starts from it. Click after each line, or show all lines at the end.
Same method as Gauss: choose a path on which the unknown field is parallel and constant, take it out of the integral, then check the units.
The path in the clip changes its shape and its angle, and the circulation of H stays equal to I. The next slide explains why.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Induction between cables</div>

# Closed paths around a wire

<div class="mt-1">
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

<div class="eyebrow">Induction between cables</div>

# Faraday's law

::right::

$$v = -\frac{d\Phi}{dt}, \qquad \Phi = \int_S \vec{B}\cdot d\vec{S}$$

<div class="label" mt-4>In the video</div>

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

<div class="eyebrow">Induction between cables · Poll</div>

# Experiment: magnet falling through a coil

<div class="mt-4">

A magnet falls through a coil. We drop it again from twice the height.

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

area, first half: ____ mV s, then ____ mV s

</div>
<div v-click="1" class="mt-4">

The flux changes faster, so the peak rises. The area of the first half is $\int v\,dt = N\Phi_{\max}$, which is the same.

</div>
</div>
</div>

<!--
Clock 0:20 to 0:26 (6 min).
Poll first (1 min). If 30 to 70 percent choose B, give a minute with a neighbour and repeat the poll. Then drop the magnet twice.
Kit: coil of a few hundred turns on a clear tube, neodymium magnet, oscilloscope on single shot with its area measurement switched on. Magnets pinch: keep them away from phones and cards.
The pulse has two halves of opposite sign, because the flux rises and then falls. Over the whole pulse the two areas cancel, so set the area measurement to the first half only.
Twice the height gives a speed about 1.4 times larger, so expect the peak to rise by roughly 40 percent.
If there is time: hold a straight pair of wires near a sealed low-voltage transformer, then a twisted pair, and watch the 50 Hz pickup fall.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Induction between cables</div>

# Induced voltage from a current pulse

<div class="grid grid-cols-[1.35fr_1fr] gap-10 mt-3 items-center">
<PulseInduce />
<div>

A steady current of $20\ \text{A}$ induces no voltage. The voltage is proportional to the rate of change:

$$v = M\,\frac{dI}{dt}$$

The edge gives $dI/dt = 40\ \text{A}/\mu\text{s}$.

The next slide calculates $M$ for our two leads.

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
---

<div class="eyebrow">Induction between cables · On the board</div>

# Mutual inductance of two parallel leads

<div class="grid grid-cols-[0.9fr_1.35fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture2/motor-sensor-loop.svg'" class="fig" style="height: 215px" alt="Motor-drive cable carrying 20 A parallel to a sensor loop of length 1.5 m, width 1 cm, at distance 5 cm, showing integration strip dS = l dr at radial distance r.">
<div class="mt-3" text-base>

**Find:** the voltage $v$. The motor current returns far away. The field falls as $1/r$, so we add up thin strips.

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

<div v-click="4" class="dcheck mt-3">

$v = 54.7\ \text{nH} \times 40\ \text{A}/\mu\text{s} =$ **2.2 V**, compared with a signal of $3.3\ \text{V}$. A circuit diagram does not show $M$.

</div>

<!--
Clock 0:28 to 0:37 (9 min).
On the board (9 min). The figure stays on the screen while you write.
(1) Flux through one strip: B times l dr, with B from the wire on the board. (2) The integral from d to d + w, which gives the logarithm. (3) Read off M and put in the numbers: 54.7 nH. (4) v = M dI/dt = 2.2 V.
Give students half a minute to calculate the last line before you write it. Click after each line, or show all lines at the end.
This is the main calculation of the lecture, so take it step by step.
Ask why B times A is only an approximation before showing the integral. For a narrow, distant loop the logarithm becomes w/d and we recover B(d) times the area: 60 nH, ten percent too much.
The logarithm is where the M of circuit theory comes from.
Let them calculate the last line: 54.7 times 40 is 2188 millivolts.
Go back to the poll: the answer is volts, because 40 amperes per microsecond is a very fast change.
-->

---
part: 2
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Induction between cables · In pairs, 3 minutes</div>

# Exercise: reducing the induced voltage

<div class="grid grid-cols-[1fr_1.3fr] gap-10 mt-4 items-start">
<div class="try" text-lg>

$$|v| = \frac{\mu_0\ell}{2\pi}\ln\!\left(1+\frac{w}{d}\right)\frac{dI}{dt}$$

**Find the new voltage** when we

**1.** move the leads from $5$ to $20\ \text{cm}$ apart

**2.** slow the edge from $0.5$ to $2\ \mu\text{s}$

Name one disadvantage of each change.

</div>
<div v-click="1">

| | New voltage | Disadvantage |
|---|---|---|
| **Spacing** | ${2.2 \times \dfrac{\ln 1.05}{\ln 1.2} = 0.59\ \text{V}}$ | More space |
| **Edge** | ${2.2 \times \dfrac{0.5}{2} = 0.55\ \text{V}}$ | More heat in the driver |

<div class="mt-5">

Both voltages are still large compared with the $3.3\ \text{V}$ signal.

</div>
</div>
</div>

<!--
Clock 0:37 to 0:41 (4 min): 3 in pairs, 1 together.
Moving the leads four times further apart does not reduce the voltage four times, but 3.7 times, because of the logarithm.
Ask for ideas before the next slide. Two good answers: keep the return of the motor current next to its lead, or twist the wires.
With the motor return 1 cm behind the lead, the fields of the two currents nearly cancel and 2.2 V becomes 0.34 V. This is the first measure in practice, because it costs nothing.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="eyebrow">Induction between cables</div>

# Twisted pair

<div class="grid grid-cols-[1.45fr_1fr] gap-9 mt-3 items-center">
<TwistCancel :twist="$clicks >= 1" />
<div>

Neighbouring half-turns see the flux in **opposite directions**.

<div v-click="1" class="dcheck mt-5">

**$20$ to $40\ \text{dB}$ less:** ${0.2\ \text{V}}$ or less on our lead. The additional cost is very small.

</div>
</div>
</div>

<!--
Clock 0:41 to 0:43 (2 min).
First the straight pair: every part of the loop adds a voltage with the same sign. Then click to twist the wires.
The flux still points the same way. What changes is which wire is on top, so the sign of the voltage changes from one half-turn to the next.
Twisting also works at low frequency, where thin screens do not.
Reading: Paul et al. (3rd ed.) Ch. 9, section 9.6, pp. 529 to 549; Ott (2009) section 2.12.
-->

---
layout: section
part: 3
colour: pink
chrome: false
---

# Displacement current

<!--
Section slide, a few seconds. The term that Maxwell added, which makes waves possible.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="eyebrow">Displacement current</div>

# Displacement current in a capacitor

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

**1. Ampère's law without the new term:** two surfaces with the same edge $C$ give different results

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
Clock 0:43 to 0:47 (4 min).
Relevance to EMC: a cable that ends in the air still carries current at high frequency, because the displacement current completes the circuit. That is how the USB cable radiates in Lecture 10.
Units: C per square metre per second is A per square metre.
History: Maxwell added this term in 1861 and 1862, from a mechanical model of the medium, before any experiment showed it. The argument on the slide is the modern one. Hertz demonstrated the waves in 1887 and 1888.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Lecture 2</div>

# Summary

<div class="answer">

**Are two unconnected cables independent?** No. Their mutual inductance couples them.

</div>

<div class="recap">

| Part | Main result |
|---|---|
| Gauss's laws | At low frequency, a grounded aluminium sheet stops an electric field, but not a magnetic field. |
| Induction between cables | $B = \mu_0 I/(2\pi r)$ and $v = M\,dI/dt$. The motor lead induces $2.2\ \text{V}$ in the straight sensor lead, and $0.2\ \text{V}$ or less in a twisted one. |
| Displacement current | A changing electric flux, $\partial\vec{D}/\partial t$, acts like a current in Ampère's law. |

</div>

<!--
Clock 0:47 to 0:49 (2 min).
Return to the question in the title of the lecture and ask for the answer. Go through the three rows, then ask which learning outcome needs more practice.
Go back to the poll at the start and ask one student to explain the calculation in two steps: Ampère, then Faraday.
A circuit diagram does not show the mutual inductance. Lecture 3 continues from this point.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 2</div>

<h1 class="cv-title">Next lecture</h1>

<div class="cv-sub">Lecture 3: Is a circuit diagram always sufficient?</div>

<div class="cv-by">Maxwell's equations in point form</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
-->

---
layout: video
part: 3
video: /videos/part2/P2-13-DisplacementCurrent-Blender.mp4
vtitle: Displacement current
---

<div class="eyebrow">After the lecture</div>

# Displacement current in 3D

::right::

<div class="label">In the video</div>

On the flat disc the current $\vec{J}$ crosses the surface. In the gap $\vec{J}$ is zero, and <span class="efield">$\partial\vec{D}/\partial t$</span> takes its place.

<div class="label" mt-4>Consequence</div>

A changing <span class="efield">electric field</span> produces a <span class="hfield">magnetic field</span>, and a changing <span class="hfield">magnetic field</span> produces an <span class="efield">electric field</span>. Together they form a wave that leaves the circuit (Lecture 4).

<!--
Not part of the 50 minutes. For students to read at home, or for a lecture that ends early.
Play once without talking. The ring stays still; only the surface moves.
The total current has no divergence, so every surface with the same edge carries the same total current. The circulation of H can have only one value.
In static fields E and H are independent, and their energy stays near the source. Without displacement current there would be no radio and no radiated emissions. Lecture 4 combines the two laws and finds the speed of the wave.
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

An actuator cable switches $15\ \text{A}$ in $0.3\ \mu\text{s}$ and runs $\ell = 1.0\ \text{m}$ parallel to a sensor loop of width $w = 1\ \text{cm}$ at spacing $d = 4\ \text{cm}$. Its return current is far away. **(a)** Derive $M$ by integrating $B_\phi(r)$ across the loop. *(5 marks)* **(b)** Find $|v_{\text{ind}}|$ and state the error of the uniform-field approximation $B(d)A$. *(5 marks)*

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

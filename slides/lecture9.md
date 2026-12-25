---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 9: Antennas I, radiation'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 9: from a current to its field, near and
  far fields, radiated power, used to find how much field a circuit board radiates.
  Hasan T Abbas, University of Glasgow.
block: 6
text: large
lectureTag: 'ENG3023 · Lecture 9'
parts: ['Radiation from a current', 'Pattern and power', 'Radiation from the board']
topics:
  - ["radiation from a changing current", "fields of a Hertzian dipole", "field lines"]
  - ["orientation of a dipole", "power through a closed surface", "radiation resistance and directivity", "antennas designed by a program"]
  - ["fields of the signal and return currents", "design of a quieter trace", "antenna factor", "emission paths of the enclosure"]
board: "the far field of a short wire, and the field of two opposite currents."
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
exportFilename: ENG3023-Lecture-9-Antennas-I
layout: cover
figure: figures/lecture9/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Does every current radiate?</h1>

<div class="cv-sub">Lecture 9: Antennas I, radiation</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The example of this lecture is the field that the currents on our board produce at the test antenna.
- 0:00 to 0:06  Learning outcomes, outline and introduction.
- 0:06 to 0:15  Part 1, Radiation from a current: Radiation from a changing current; fields of a Hertzian dipole; field lines.
- 0:15 to 0:30  Part 2, Pattern and power: Orientation of a dipole; power through a closed surface; radiation resistance and directivity; antennas designed by a program.
- 0:30 to 0:49  Part 3, Radiation from the board: Fields of the signal and return currents; design of a quieter trace; antenna factor; emission paths of the enclosure.
- 0:49 to 0:50  Next lecture, and questions.
On the board: the far field of a short wire, and the field of two opposite currents. The sheet "Board notes" has the lines to write.
All currents and fields are rms values, as in the emissions limits. The one exception is marked on its slide.
The derivation of the vector potential is after the closing slide and in the handout. The near field was discussed in Lecture 4.
Two parts have no single answer: the discussion of an antenna that nobody can explain, and the design of a quieter trace. Let students speak first, and ask for the calculation behind each statement.
-->

---
glow: left
---

<div class="eyebrow">Introduction</div>

# Learning outcomes

After this lecture you will be able to:

<div class="outcomes">

- Explain how a changing current radiates
- Calculate the far field of a short wire
- Calculate the radiation resistance and the radiated power, and use them to check a design
- Calculate how much the return current reduces the field, and design a quieter trace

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

# Field of a trace at 3 m

<div class="grid grid-cols-[1.25fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture9/trace-field.svg'" class="fig" style="height: 330px" alt="A circuit board with one trace, 15 cm long, that carries 10 mA at 30 MHz. The test antenna is 3 m away. The limit there is 100 microvolts per metre. The field E is not known.">
</div>
<div text-lg>

One trace carries $10\ \text{mA}$ (rms) at $30\ \text{MHz}$. We look at this current **alone**, without its return.

**Estimate its field at $3\ \text{m}$.**

<div class="mt-4">
<Predict :mono="false" :options="['far below the limit', 'close to the limit', '100 × the limit']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:01 to 0:02 (1 min).
Poll by show of hands and write the numbers on the board. Do not click yet; the next slide gives the answer.
Most people choose the first two.
All currents and fields today are rms values, as in the emissions limits.
-->

---
glow: left
clicks: 1
class: task
---

<div class="eyebrow">Introduction · In pairs, 3 minutes</div>

# Exercise: field of a single trace

<div class="grid grid-cols-[1fr_1.1fr] gap-10 mt-5 items-start">
<div class="try" text-lg>

At right angles to a short wire in the far field:

$$E = \frac{60\pi\,I\,\Delta\ell}{\lambda\,r}$$

**1.** Find $E$ at $3\ \text{m}$ for $15\ \text{cm}$, $10\ \text{mA}$ and $30\ \text{MHz}$.

**2.** Compare it with the limit, $100\ \mu\text{V/m}$.

**3.** Which current is exactly at the limit?

</div>
<div v-click="1" text-lg>

**1.** $E = \dfrac{188.5 \times 0.010 \times 0.15}{10 \times 3} = 9.4\ \text{mV/m}$

**2.** $94$ times the limit: $79.5\ \text{dB}\mu\text{V/m}$ compared with $40$

**3.** $106\ \mu\text{A}$

This is the field without the return current. The third part adds the return current.

</div>
</div>

<!--
Clock 0:02 to 0:06 (4 min): 3 in pairs, 1 together.
Use the formula as given for now. The next slides derive it.
60 pi is 188.5. The wavelength at 30 MHz is 10 m.
Go back to the poll: about 100 times the limit.
Ask how a real board can still meet the limit, and collect two or three answers. The hint is Lecture 7: where does the return current flow?
At 100 MHz the same current gives 90 dB microvolts per metre, because E rises with frequency.
-->

---
layout: section
part: 1
colour: pink
chrome: false
---

# Radiation from a current

<!--
Section slide, a few seconds. Where the formula for the field of a trace comes from.
-->

---
part: 1
glow: left
---

<div class="eyebrow">Radiation from a current</div>

# Radiation from a changing current

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-4 items-center">
<Rings />
<div>

| Source | Field falls as |
|---|---|
| Charge at rest | $1/r^2$ |
| Short piece of steady current | $1/r^2$ |
| **Changing current** | $\mathbf{1/r}$ |

<div class="mt-5">

At a large distance only the $1/r$ field remains. This is the **radiated** field.

</div>
</div>
</div>

<!--
Clock 0:06 to 0:08 (2 min).
A long straight wire with a steady current has H proportional to 1/r (Lecture 2), but only up to distances comparable with its length, and it carries no energy away. A complete circuit with a steady current falls as 1/r cubed.
A changing current means accelerated charges. The change travels outward at the speed of light.
A field that falls as 1/r is the difference between coupling and radiation.
The delay at 3 m is 10 ns. At 30 MHz that is about a third of a period.
-->

---
part: 1
glow: left
clicks: 4
---

<div class="eyebrow">Radiation from a current · On the board</div>

# Fields of a Hertzian dipole

<div class="grid grid-cols-[0.85fr_1.35fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture9/dipole-geometry.svg'" class="fig" style="height: 200px" alt="Short current element I dl along z at the origin, with x towards the reader and y to the right. At the point P, at distance r and angle theta from z, E_theta points down and outwards, H_phi points away from the reader along a circle round z, and the Poynting vector S points radially outwards.">

**Given:** the vector potential of the wire,

$$\vec{A} = \hat{z}\,\frac{\mu_0 I\Delta\ell}{4\pi r}\,e^{-jkr}$$
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$H_\phi = \frac{jk I\Delta\ell\sin\theta}{4\pi r}\!\left(1 + \frac{1}{jkr}\right)e^{-jkr}$$

</div>
<div class="dwhy">

**1. $\vec{H} = \frac{1}{\mu_0}\nabla\times\vec{A}$:** two terms

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$E_\theta = \frac{j\eta_0 k I\Delta\ell\sin\theta}{4\pi r}\!\left(1 + \frac{1}{jkr} - \frac{1}{(kr)^2}\right)e^{-jkr}$$

</div>
<div class="dwhy">

**2. $\vec{E} = \frac{1}{j\omega\varepsilon_0}\nabla\times\vec{H}$:** three terms

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$|E_\theta| = \frac{120\pi}{4\pi}\cdot\frac{2\pi}{\lambda}\cdot\frac{I\Delta\ell}{r} = \frac{60\pi\,I\Delta\ell}{\lambda r}$$

</div>
<div class="dwhy">

**3. Far away, at $\theta = 90°$:** the formula of our estimate

</div>
</div>
</div>
</div>

<div v-click="4" class="dcheck mt-2">

**Check:** $E_\theta / H_\phi = \eta_0 = 377\ \Omega$ and both are in phase. Far away this is the plane wave of Lecture 4.

</div>

<!--
Clock 0:08 to 0:13 (5 min).
The starting point is the vector potential, a wave that travels outward from the wire. B is its curl. The derivation is in the handout; it is a calculation tool, in the same way as V in Lecture 7. A short current element with a constant current is called a Hertzian dipole.
On the board (5 min): lines 1 and 2 are on the slide. Write only the far-field part. Keep the term 1/r: H = k I dl / (4 pi r) at 90 degrees. Multiply by eta0 for E. Put in eta0 = 120 pi and k = 2 pi / lambda, and simplify to 60 pi I dl / (lambda r).
Leave this formula on the board; the third part of the lecture uses it again.
Do not differentiate every term on the board. Show where each power of 1/r comes from: every derivative of 1/r gives one more power.
The first two terms are known: 1/r cubed is the static dipole, 1/r squared is the field of a steady current, 1/r is new.
Line 3 is the important one. Let them find the numbers: eta0 is 120 pi and k is 2 pi over lambda.
The curl is taken in spherical coordinates, with A_r = A_z cos(theta) and A_theta = -A_z sin(theta). There is also a radial E, which falls as 1/r squared and faster.
-->

---
layout: video
part: 1
video: /videos3d/lecture9/dipole-fields.mp4
vtitle: Field lines of an oscillating dipole, in 3D
loop: true
---

<div class="eyebrow">Radiation from a current</div>

# Field lines of a dipole

::right::

<div class="label">In the video</div>

Near the dipole, <span class="efield">$\vec{E}$</span> lines start and end on the charges. When the charges reverse, the lines close and travel outward at speed $c$.

<div class="label" mt-4>Energy</div>

The energy in a **closed loop** does not return to the circuit.

<!--
Clock 0:13 to 0:15 (2 min).
The clip repeats, so talk over it. It is calculated from the exact fields of the previous slides.
Follow one loop from the wire to the edge of the picture. Far away, neighbouring loops are half a wavelength apart.
The H lines are circles around the wire, in phase with E far away.
-->

---
layout: section
part: 2
colour: yellow
chrome: false
---

# Pattern and power

<!--
Section slide, a few seconds. In which direction a short wire radiates, and how much power.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

<div class="eyebrow">Pattern and power · Poll</div>

# Experiment: orientation of a dipole

<div class="mt-4">

Two equal dipoles stand side by side, $1\ \text{m}$ apart. We rotate the transmitter until its axis points at the receiver.

</div>

<div class="grid grid-cols-[1fr_1.15fr] gap-12 mt-6 items-start">
<div>
<div class="label">The received signal</div>
<div class="mt-3">
<Predict :mono="false" :options="['rises', 'stays the same', 'almost disappears']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Write down the change in dB**

side by side: 0 dB

rotated by 45°: ______ dB

axis towards the receiver: ______ dB

</div>
<div v-click="1" class="mt-4" text-lg>

$\sin^2 45° = 0.5$, so $-3\ \text{dB}$. A dipole does not radiate **along its own axis**.

</div>
</div>
</div>

<!--
Clock 0:15 to 0:20 (5 min).
Poll first (1 min), then turn the transmitter in steps of 15 degrees while a student reads the numbers.
Kit: NanoVNA as a two-port, sweep 400 to 550 MHz, marker at the resonance near 475 MHz; two 30 cm wire dipoles with ferrites on their cables, about 1 m above the bench.
Expected: -3 to -4 dB at 45 degrees, -10 to -14 dB at 75 degrees, -20 dB or more end-on. Reflections from the walls fill part of the null.
Then turn the receiver by 90 degrees about the line between them: the signal falls again, because the polarisations are crossed (Lecture 4).
-->

---
part: 2
glow: left
---

<div class="eyebrow">Pattern and power</div>

# Power through a closed surface

<div class="grid grid-cols-[1.2fr_1fr] gap-9 mt-4 items-center">
<div>
<img :src="'figures/lecture9/power-cone.svg'" class="fig" style="width: 480px" alt="A small antenna and a cone of directions leaving it. The cone crosses curved patches at the distances r, 2r and 3r. Their areas are A, 4A and 9A, and the power density on them is S, S over 4 and S over 9.">
<div class="math" mt-2>

$$P_{\text{rad}} = \oint_{\text{any closed } S} \vec{S}_{\text{av}}\cdot d\vec{S}$$

</div>
</div>
<div class="math">

<div class="label">Energy is conserved</div>

The area grows as $r^2$, therefore $S$ falls as $1/r^2$ and $E$ as **$1/r$**.

<div class="label" mt-5>In the emissions test</div>

From $3\ \text{m}$ to $10\ \text{m}$ the field falls by about $10\ \text{dB}$. The limit falls with it, from $40$ to $30\ \text{dB}\mu\text{V/m}$.

</div>
</div>

<!--
Clock 0:20 to 0:21 (1 min).
The same amount of power passes through the three patches. The area is 1, 4 and 9 times A, so the density is S, S over 4 and S over 9.
Compare with Lecture 2: the flux of D through any closed surface round a charge is Q. Here the flux of S through any closed surface round an antenna is the radiated power. Air has no loss, so the divergence of S is zero outside the source.
We choose a large sphere for the calculation only because the formulas are simple there. The near-field terms carry no average power.
The limits are those of CISPR 32 Class B between 30 and 230 MHz, at 3 m and at 10 m.
-->

---
part: 2
glow: right
clicks: 4
---

<div class="eyebrow">Pattern and power</div>

# Radiation resistance and directivity

<div class="grid grid-cols-[0.9fr_1.35fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture9/pattern.svg'" class="fig" style="height: 225px" alt="Left: E-plane figure-eight sin^2(theta) pattern with 90-degree half-power beamwidth. Right: circular H-plane pattern.">
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$S_{\text{av}} = \frac{|E_\theta|^2}{2\eta_0} = \frac{\eta_0}{2}\!\left(\frac{k I\Delta\ell}{4\pi r}\right)^2 \sin^2\theta$$

</div>
<div class="dwhy">

**1. Far-field power density**, with **peak** values

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$P_{\text{rad}} = \oint S_{\text{av}}\,r^2\sin\theta\,d\theta\,d\phi = 40\pi^2 I^2\!\left(\frac{\Delta\ell}{\lambda}\right)^2$$

</div>
<div class="dwhy">

**2. Add it up** over a large sphere

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$R_r = \frac{2P_{\text{rad}}}{I^2} = 80\pi^2\!\left(\frac{\Delta\ell}{\lambda}\right)^2, \qquad D = \mathbf{1.5}\ (1.76\ \text{dBi})$$

</div>
<div class="dwhy">

**3. Radiation resistance and directivity**

</div>
</div>
</div>
</div>

<div v-click="4" class="dcheck mt-2">

**Our trace:** $\Delta\ell/\lambda = 0.015$, so $R_r = 0.18\ \Omega$. With $10\ \text{mA}$ rms, $P = I^2R_r = 18\ \mu\text{W}$. The limit corresponds to $3\ \text{nW}$.

</div>

<!--
Clock 0:21 to 0:24 (3 min).
The radiation resistance does not heat anything. It stands for the power that leaves the circuit as a wave.
In this derivation I is a peak value, as in the handout and in the textbooks. For rms values the factor 2 in line 3 disappears, and P is simply I squared R.
The integral of sin cubed from 0 to pi is 4/3, and eta0 is 120 pi.
D compares the largest power density with the same power spread over the whole sphere.
The 3 nanowatts are the result of Lecture 4: the power of a product that is exactly at the limit.
A short wire is an inefficient antenna, but without its return current it still radiates 6000 times the power that corresponds to the limit.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

<div class="eyebrow">Pattern and power · In pairs, 3 minutes</div>

# Discussion: an antenna that nobody can explain

<div class="grid grid-cols-[1fr_1.12fr] gap-11 mt-3 items-start">
<div text-lg>

A program proposes an antenna with an unusual shape for $433\ \text{MHz}$. It is $15\ \text{mm}$ long, and its report states an **efficiency of $90\,\%$**.

**1.** Treat it as a short wire with a loss resistance of $0.5\ \Omega$. Estimate $R_r$ and the efficiency $\dfrac{R_r}{R_r + R_{\text{loss}}}$.

<div v-click="1" class="ans">

$R_r = 80\pi^2\left(\dfrac{15}{693}\right)^2 = 0.37\ \Omega$

The efficiency is about $43\,\%$.

</div>
</div>
<div text-lg>

**2.** The program corrects its report. The new samples pass every measurement.

**Engineer A:** nobody can explain the shape. We do not know when it fails, so we should not use it.

**Engineer B:** a measurement is the proof. An explanation is useful, but it is not necessary.

Which statement can you support? Write your **claim**, one **test** that you require, and one **risk** that this test does not find.

</div>
</div>

<!--
Clock 0:24 to 0:28 (4 min): 3 in pairs, 1 to collect the claims.
Click after about one minute. The point of the calculation: we can reject a wrong report without understanding the shape.
Both positions occur in engineering companies today. There is no agreed answer.
For statement A: a design that we understand can be repaired and changed. For statement B: we already use field solvers and components whose details we do not know.
Students who need a start: what does a customer do with the product that the laboratory did not do?
Collect one argument for each statement before the next slide.
-->

---
part: 2
glow: right
clicks: 1
---

<div class="eyebrow">Pattern and power · Discussion</div>

# Checks for a design made by a program

<div class="rows-ten mt-3">

| Check | Question | What it cannot show |
|---|---|---|
| **Limits of physics** | Are efficiency and bandwidth possible for this size? | That the design works |
| **A second method** | Does another solver give the same result? | Errors of the model itself |
| **Small changes** | Does a small change in size give a small change in result? | Large changes, such as a hand |
| **Measurement** | Do several samples pass? | Conditions that nobody tested |

</div>

<div class="mt-4" text-lg>

**In research:** Karahan and co-workers trained a program that designs components and circuits for radio frequencies, up to the sub-terahertz range. It needs minutes instead of weeks. The shapes do not follow known patterns.

</div>
<div v-click="1" class="mt-4" text-lg>

**Open point:** the group says that people cannot really understand these shapes, and that designers are still needed to correct the program. Who can sign the test report of a product that contains such a part, and what would this person need to know?

</div>

<div class="footnote mt-3">

E. A. Karahan et al., *Nature Communications* 15 (2024), doi:10.1038/s41467-024-54178-1

</div>

<!--
Clock 0:28 to 0:30 (2 min).
Return to both statements. The four checks do not explain the shape. They limit the risk, and each one leaves something open.
The group is at Princeton University, with a partner at IIT Madras.
The two remarks in the open point are from the news article of Princeton University (6 January 2025). The leader of the group also mentions pitfalls there that need human designers.
Click for the open point. It has no agreed answer. The person who signs is responsible for the product, not the program.
A useful link to your own work: the same four checks apply to a calculation that you received from an AI tool.
-->

---
layout: section
part: 3
colour: cyan
chrome: false
---

# Radiation from the board

<!--
Section slide, a few seconds. The same trace again, now with its return current.
-->

---
part: 3
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Radiation from the board · Poll</div>

# Fields of the signal and return currents

<div class="grid grid-cols-[1.35fr_1fr] gap-10 mt-4 items-center">
<PairField :pair="$clicks >= 1" />
<div text-lg>

The return current is also $10\ \text{mA}$. It flows $1.6\ \text{mm}$ below the trace, in the **opposite** direction.

**The field at the antenna**

<div class="mt-4">
<Predict :mono="false" :options="['doubles', 'stays the same', 'nearly vanishes']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:30 to 0:32 (2 min).
This explains how a board can meet the limit. Poll, then click.
Read the figure: on the left the two currents, on the right their fields at the antenna against time. After the click the third curve is the sum, drawn to scale.
The two fields do not cancel completely, because one current is 1.6 mm further from the antenna. The next slide calculates what is left.
-->

---
part: 3
glow: left
clicks: 4
---

<div class="eyebrow">Radiation from the board · On the board</div>

# Field of the signal and return pair

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-center">
<div>
<LevelBars step :clicks="$clicks >= 3 ? 2 : 1" :items="[{ name: 'Trace alone', level: 79.5 }, { name: 'Trace with its return', level: 19.5 }]" />
<div class="muted mt-2" text-base>

Levels in $\text{dB}\mu\text{V/m}$ at $30\ \text{MHz}$ and $3\ \text{m}$

</div>
</div>
<div>

<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$E_{\text{pair}} = E - E\,e^{-jks}$$

</div>
<div class="dwhy">

**1. The return current** is opposite, and a distance $s$ further from the antenna

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$|E_{\text{pair}}| \approx ks\,|E|, \qquad ks = \frac{2\pi s}{\lambda} = 0.001$$

</div>
<div class="dwhy">

**2. Small $ks$:** only the phase difference is left

</div>
</div>
</div>

<div v-click="3" class="mt-3">

Our board is $20\ \text{dB}$ **below** the limit.

</div>
<div v-click="4" class="dcheck mt-3">

**The pair grows as $f^2$.** The same current at $100\ \text{MHz}$ gives $40\ \text{dB}\mu\text{V/m}$, which is the limit.

</div>
</div>
</div>

<!--
Clock 0:32 to 0:36 (4 min).
On the board (4 min): start from the formula of the single trace. (1) The return current has the opposite sign and its wave travels a distance s further: E minus E times e^(-j k s). (2) For small ks the magnitude of 1 - e^(-j k s) is ks. (3) Numbers: s = 1.6 mm, lambda = 10 m, ks = 0.001, which is -60 dB. Then 79.5 - 60 = 19.5.
Ask for the number before the third click: a factor 0.001 is how many decibels?
A pair of opposite currents is a small loop, and a small loop radiates little. The formula holds in the plane of the pair. In other directions the field is lower.
E grows with frequency and ks grows with frequency, so together f squared. In a real clock the current at 100 MHz is much smaller than at 30 MHz.
If a slot in the plane forces the return away from the trace, s grows from millimetres to centimetres, and the field grows with it. That is the rule of Lecture 7.
-->

---
part: 3
glow: left
class: task
---

<div class="eyebrow">Radiation from the board · Design, in pairs, 4 minutes</div>

# Design task: 20 dB less from one trace

<div class="grid grid-cols-[1.12fr_1fr] gap-11 mt-3 items-start">
<div text-lg>

A new version of the board has a clock of $100\ \text{MHz}$. The trace is still $15\ \text{cm}$ long and $1.6\ \text{mm}$ above the plane, with $10\ \text{mA}$. Its field at $3\ \text{m}$ is $40\ \text{dB}\mu\text{V/m}$, exactly at the limit. The board has many such traces.

**Lower the field of this trace by about $20\ \text{dB}$, with two different changes.**

From the last slide:

$$E_{\text{pair}} = \frac{120\pi^2\,I\,\Delta\ell\,s}{\lambda^2\,r}$$

</div>
<div class="try" text-lg>

**Write down**

**1.** the two changes, with numbers

**2.** the new field in $\text{dB}\mu\text{V/m}$

**3.** one disadvantage of each change

**4.** the assumption that you would test first

<div class="mt-6">

**Three ways to begin:** change the area $\Delta\ell\,s$, change the current, or change what the receiver sees.

</div>
</div>
</div>

<!--
Clock 0:36 to 0:41 (5 min): 1 to explain, 4 in pairs.
There is no single answer. Accept any design that has a calculation or a clear reason.
The formula is the field of the single trace times k s. All factors multiply, so their decibels add.
Halving a quantity gives 6 dB, a tenth gives 20 dB.
Walk round and look for designs that differ. Choose three for the board: one that changes the geometry, one that changes the circuit, and one that changes the signal.
If a pair is stuck: which quantity in the formula can the layout engineer change, and which one the circuit engineer?
-->

---
part: 3
glow: right
clicks: 2
---

<div class="eyebrow">Radiation from the board</div>

# Comparison of designs

<div class="rows-ten mt-3">

| | Two changes | Field, $\text{dB}\mu\text{V/m}$ | Disadvantage |
|---|---|---|---|
| **1** | Plane $0.2\ \text{mm}$ below the trace, half the current | $16$ | Four layers, slower edges |
| **2** | Trace of $3\ \text{cm}$, half the current | $20$ | The parts must be close together |
| **3** | Clock of $50\ \text{MHz}$, plane $0.8\ \text{mm}$ below the trace | $22$ | Slower processor, $2\ \text{dB}$ too high |
| **4** | Trace of $3\ \text{cm}$, clock varied by $1\,\%$ | $17$ | The energy stays the same |
| **5** | A plane below **and** above the trace, $0.2\ \text{mm}$ away | Very small | Vias and edges now decide |

</div>

<div v-click="1" class="mt-3" text-lg>

**From the formula:** the field contains $I$, the area $\Delta\ell\,s$ and $f^2$ as factors, so their decibels **add**. Design 5 is different: the two return currents cancel the field of the trace almost completely.

</div>
<div v-click="2" class="mt-2" text-lg>

**To discuss:** which of these changes also protect the board against a field from **outside**?

</div>

<!--
Clock 0:41 to 0:44 (3 min).
Start with the designs on the board, and use the table to compare them. These are examples, not the answers.
Steps: plane at 0.2 mm gives -18 dB, 3 cm gives -14 dB, half the current -6 dB, 50 MHz with the same current -12 dB, plane at 0.8 mm -6 dB.
Design 4: 1 percent of 100 MHz is 1 MHz. The receiver has 120 kHz, so 10 log(1000/120) = 9 dB. Lecture 1 discussed what this means for other receivers.
Design 5: half of the current returns above and half below. What remains is proportional to the square of k s, in theory more than 80 dB below the first design. In practice the edges of the planes and the vias decide.
To discuss: a smaller area receives less, in the same way as it radiates less. A lower current or a varied clock does not help against a field from outside.
Ask for one sentence of reflection: which part of your design came from the formula, and which part did not?
-->

---
part: 3
glow: right
clicks: 1
class: task
---

<div class="eyebrow">Radiation from the board · On your own, 1 minute</div>

# Exercise: antenna factor

<div class="grid grid-cols-[1.15fr_1fr] gap-12 mt-6 items-start">
<div>

A receiver shows a voltage. The **antenna factor** $AF = E/V$ converts it into a field. In decibels:

$$E = V + AF + L_{\text{cable}}$$

<div class="mt-5">

| Quantity | Value |
|---|---|
| Receiver reading, $V$ | $34\ \text{dB}\mu\text{V}$ |
| Antenna factor, $AF$ | $13\ \text{dB/m}$ |
| Cable loss, $L_{\text{cable}}$ | $1\ \text{dB}$ |

</div>
</div>
<div>

**Find the field at $3\ \text{m}$,** and compare it with the calculated field of the board, $19.5\ \text{dB}\mu\text{V/m}$.

<div v-click="1" class="mt-5">

$$E = 34 + 13 + 1 = 48\ \text{dB}\mu\text{V/m}$$

The measured field is $28\ \text{dB}$ higher than the field of the board. The board alone does not explain the measurement, so another part of the product also radiates.

</div>
</div>
</div>

<!--
Clock 0:44 to 0:47 (3 min): 1 alone, 1 together.
The calculation and the measurement differ by 28 dB, a factor of 27 in the field. The first step is to check the measurement.
Both numbers are correct: the calculation is for the board, and the measurement is for the whole product.
Decibels add: the receiver shows 34 dB microvolts, which is 50 microvolts. This is where the 48 of Lecture 1 comes from.
The antenna factor is in the calibration certificate of the antenna; 13 dB/m is a typical value for a biconical antenna at 30 MHz.
For an ideal antenna in a 50 ohm system: AF in dB/m is 20 log f in MHz, minus gain in dBi, minus 29.8.
In 50 ohm, dB microvolts are dBm plus 107. The receiver shows -73 dBm.
A table of the antennas in an emissions laboratory is after the closing slide.
-->

---
part: 3
glow: right
clicks: 5
---

<div class="eyebrow">Radiation from the board</div>

# Emission paths after this lecture

<Routes class="mt-4" step :clicks="$clicks" :states="['out', 'unlikely', 'out', 'open']" :notes="['Shielding of about 650 dB', 'Shielding of about 34 dB', '28 dB below the measurement', 'Lecture 10']" />

<div v-click="5" class="mt-5">

A lead or a cable is longer than the trace, and its return is not $1.6\ \text{mm}$ away. Lecture 10 calculates its field.

</div>

<!--
Clock 0:47 to 0:48 (1 min).
One click per path: ask for the result of the calculation before you show it.
Ask students to compare a cable with the trace of today: which quantities in the formula change?
-->

---
part: 3
glow: left
---

<div class="eyebrow">Lecture 9</div>

# Summary

<div class="answer">

**Does every current radiate?** No. A steady current does not. A close return current almost cancels the field of a changing one.

</div>

<div class="recap">

| Part | Main result |
|---|---|
| Radiation from a current | Far away, at right angles to a short wire, $E = 60\pi\,I\,\Delta\ell/(\lambda r)$. The field falls as $1/r$. |
| Pattern and power | The field is largest at right angles to the wire and zero along it. $R_r = 80\pi^2(\Delta\ell/\lambda)^2$. |
| Radiation from the board | At $30\ \text{MHz}$ and $3\ \text{m}$ the trace alone gives $79.5\ \text{dB}\mu\text{V/m}$. With its return $1.6\ \text{mm}$ away it gives $19.5$, which is below the limit of $40$. |

</div>

<!--
Clock 0:48 to 0:49 (1 min).
Return to the question in the title of the lecture and ask for the answer. Go through the three rows, then ask which learning outcome needs more practice.
If time allows, ask one student to explain how a board with a current of 10 mA can meet the limit.
Without a close return, 106 microamperes on this trace reach the limit.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 9</div>

<h1 class="cv-title">Next lecture</h1>

<div class="cv-sub">Lecture 10: Is the signal current the main source of cable radiation?</div>

<div class="cv-by">Antennas II, arrays and cables</div>

<!--
Clock 0:49 to 0:50 (1 min).
Leave this slide on the screen while students leave, and take questions here.
-->

---
layout: video
part: 2
video: /videos/part6/P6-55-RadiationPattern-Blender.mp4
vtitle: 3D toroidal radiation pattern of a dipole
---

<div class="eyebrow">After the lecture</div>

# Radiation pattern of a short dipole

::right::

<div class="label">In the video</div>

The power density follows **$\sin^2\theta$**: largest at right angles to the wire, **zero along it**, equal all around it.

<div class="label" mt-4>In the emissions test</div>

The direction of the strongest radiation is not known in advance, so the product rotates on a **turntable**, and the antenna moves in height.

<!--
Not part of the 50 minutes. For students to read at home, or for a lecture that ends early.
Play once without talking. Then ask where the demonstration measured on this shape: at 90, 45 and 0 degrees.
-->

---
glow: left
---

<div class="eyebrow">After the lecture</div>

# Emission paths of the enclosure

<Routes class="mt-5" :states="['out', 'unlikely', 'now', 'open']" :notes="['Shielding of about 650 dB', 'Shielding of about 34 dB', 'Signal and return, 1.6 mm apart', 'Lecture 10']" />

<!--
Not part of the 50 minutes. The state of the investigation before this lecture. Show it at the start if the class needs a reminder.
Lecture 8 was about the antenna of the radio. Today we return to the 30 MHz field of the board.
Lecture 7 found where the return current flows: directly below the trace.
Then one point that students found unclear last time, if there is one.
-->

---
glow: right
clicks: 5
---

<div class="eyebrow">After the lecture</div>

# The vector potential

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\cdot\vec{B} = 0 \;\implies\; \vec{B} = \nabla\times\vec{A}$$

</div>
<div class="dwhy">

**1. Define $\vec{A}$:** the magnetic Gauss law is then always satisfied

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\nabla\times(\vec{E} + j\omega\vec{A}) = 0 \;\implies\; \vec{E} = -\nabla\phi - j\omega\vec{A}$$

</div>
<div class="dwhy">

**2. Faraday:** a field without curl is a gradient

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\nabla^2\vec{A} + k^2\vec{A} = -\mu\vec{J}, \qquad k = \frac{\omega}{c} = \frac{2\pi}{\lambda}$$

</div>
<div class="dwhy">

**3. Maxwell–Ampère:** a wave equation. In air $k$ is the $\beta$ of Lecture 4

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\vec{A} = \hat{z}\,\frac{\mu_0 I\Delta\ell}{4\pi r}\,e^{-jkr}$$

</div>
<div class="dwhy">

**4. Short wire at the origin:** an outward wave

</div>
</div>
</div>

<div v-click="5" class="dcheck mt-2">

**$e^{-jkr}$ is a delay:** the field at $r$ shows the current at the earlier time $t - r/c$.

</div>

<!--
Not part of the 50 minutes. For students to read at home; the same steps are in the handout.
Why a potential: it is difficult to find E and H directly from a current. A needs one simple wave equation for each component, and then only derivatives. It is a calculation tool, in the same way as V in Lecture 7.
Lines 1 and 2 use the two equations without sources.
Line 3 also uses the Lorenz gauge: we may choose the divergence of A so that phi disappears from the equation. The choice does not change E or H, the fields that we can measure.
Line 4 solves the equation for a point source: a function G/r that travels outward.
A short current element with a constant current is called a Hertzian dipole. Use this name from now on.
Reading: Paul et al. Ch. 7, section 7.1.1.
-->

---
glow: left
clicks: 1
---

<div class="eyebrow">After the lecture</div>

# Exercise: near field and far field

<div class="grid grid-cols-[1.15fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture9/field-terms.svg'" class="fig" style="height: 285px" alt="Log-log plot of 1/(kr)^3 electrostatic, 1/(kr)^2 induction, and 1/(kr) radiation terms crossing at kr = 1 (r = lambda / 2 pi).">
</div>
<div>
<div class="try" text-lg>

The three terms are equal at $kr = 1$. **Find this distance** at $30\ \text{MHz}$.

</div>
<div v-click="1" class="mt-4">

$$r = \frac{\lambda}{2\pi} = 1.6\ \text{m}$$

The test antenna at $3\ \text{m}$ is just in the far field. The far-field formula is accurate to $1\ \text{dB}$.

</div>
</div>
</div>

<div class="grid grid-cols-2 gap-10 mt-3" text-base>
<div>

**Near field:** energy is stored and returns to the circuit. This is coupling.

</div>
<div>

**Far field:** energy leaves and does not return. This is radiation.

</div>
</div>

<!--
Not part of the 50 minutes. For students to do after the lecture. Lecture 4 discussed the error of the far-field formula.
At 30 MHz and 3 m, kr is 1.9. The exact formula gives 78.5 dB microvolts per metre for our trace, the far-field formula 79.5. We use the simple one.
The coupling in the near field is that of Lectures 1 and 2.
Below 30 MHz the standards measure the magnetic field or the conducted noise on cables, because 3 m is then in the near field.
-->

---
part: 3
glow: left
clicks: 3
class: exam
---

<div class="eyebrow">After the lecture · Self-check · Exam practice, Section A, 8 marks</div>

# Review question: Hertzian dipole

<div class="try mt-3" text-base>

A straight $15\ \text{cm}$ wire carries $I = 2\ \text{mA}$ at $f = 50\ \text{MHz}$ ($\lambda = 6.0\ \text{m}$). **(a)** Verify that $r = 3\ \text{m}$ is in the far field. *(2 marks)* **(b)** Compute the broadside electric field $|E_\theta|$ at $3\ \text{m}$ in $\text{dB}\mu\text{V/m}$ and compare with the $40\ \text{dB}\mu\text{V/m}$ CISPR 32 Class B limit. *(4 marks)* **(&#99;)** Find its radiation resistance $R_r$. *(2 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$r_{\text{ff}} = \frac{\lambda}{2\pi} = \frac{6.0}{2\pi} = \mathbf{0.955\ \text{m}} < 3\ \text{m}, \qquad \frac{\Delta\ell}{\lambda} = \frac{0.15}{6.0} = 0.025 \ll 1$$

</div>
<div class="dwhy">

**(a) Check both assumptions:** a short wire, and a point in the far field *(2 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$|E_\theta| = \frac{188.5(2\times 10^{-3})(0.15)}{(6.0)(3.0)} = \mathbf{3.14\ \text{mV/m}} = \mathbf{69.9\ \text{dB}\mu\text{V/m}}$$

</div>
<div class="dwhy">

**(b)** $60\pi I\Delta\ell/(\lambda r)$ is $30\ \text{dB}$ above the limit *(4 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Radiation resistance:** $R_r = 80\pi^2(\Delta\ell/\lambda)^2 = 80\pi^2(0.025)^2 = \mathbf{0.49\ \Omega}$ *(2 marks)*. Convert V/m to $\mu\text{V/m}$ before you take the logarithm.

</div>
</div>

<div class="reading mt-3">

**Before Lecture 10:** this question. **Reading:** Paul et al. (3rd ed.) Ch. 1 §1.3, Ch. 2 §2.1.6, Ch. 7 §7.1.1, §7.4.3, §7.7; Ott (2009) §12.1, §18.9; Sevgi (2017) §5.3.1, §5.6.

</div>

<!--
Not part of the 50 minutes. For students to do after the lecture.
-->

---
part: 3
glow: left
---

<div class="eyebrow">After the lecture</div>

# Antennas in an emissions laboratory

<div class="mt-6">

| Antenna | Frequency range | Measures |
|---|---|---|
| **Shielded loop** | $9\ \text{kHz}$ to $30\ \text{MHz}$ | $H$, because $3\ \text{m}$ is in the near field |
| **Biconical** | $30$ to $300\ \text{MHz}$ | $E$ |
| **Log-periodic** | $200\ \text{MHz}$ to $1\ \text{GHz}$ | $E$ |
| **Horn** | $1$ to $18\ \text{GHz}$ | $E$ |

</div>

<div class="dcheck mt-7">

An antenna for communication needs gain in one band. A test antenna needs a smooth, **known** antenna factor over a wide range.

</div>

<!--
Not part of the 50 minutes. For questions and for students at home.
Reading: Sevgi (2017) sections 5.3.1 and 5.6; Ott (2009) section 18.9; Paul et al. (3rd ed.) section 7.7.
-->

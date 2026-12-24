---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 8: The Smith chart and matching'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 8: the Smith chart and impedance matching,
  used to match a 2.4 GHz radio to its antenna.
  Hasan T Abbas, University of Glasgow.
block: 5
text: large
lectureTag: 'ENG3023 · Lecture 8'
parts: ['A map of reflection', 'Reading and moving', 'Matching the antenna']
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
exportFilename: ENG3023-Lecture-8-Smith-Chart-Matching
layout: cover
figure: figures/lecture8/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">The Smith chart and <span>matching</span></h1>

<div class="cv-sub">Lecture 8: How does the radio deliver its power to the antenna?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The whole lecture answers one question: 38 percent of the power of the radio is reflected by the antenna. How do we change that with two components?

- 0:00 to 0:05  The question: how much power comes back, and which component helps?
- 0:05 to 0:14  Where the circles come from; the chart as a map.
- 0:14 to 0:26  Reading a point; experiment with a network analyser; four moves.
- 0:26 to 0:46  Design of the matching network, two solutions, harmonics, line length.
- 0:46 to 0:50  Results and the question for Lecture 9.

Bring blank Smith charts, or ask students to bring the printed handout. Tutorial 2 continues with worked problems.
-->

---
glow: right
clicks: 1
class: task
transition: view-transition
---

<div class="eyebrow">The question · Our 2.4 GHz radio · On your own, 1 minute</div>

# How much of the power comes back?

<div class="mt-2 text-center">
<img :src="'figures/lecture8/mismatch-question.svg'" v-show="!($nav.isPrintMode || $clicks >= 1)" class="fig" style="height: 200px" alt="A 2.4 GHz radio with 50 ohm output impedance feeds an antenna of 20 plus j40 ohm through a 50 ohm cable. A part of the power is reflected and the rest is radiated. The two shares are not given.">
<img :src="'figures/lecture8/mismatch.svg'" v-show="$nav.isPrintMode || $clicks >= 1" class="fig" style="height: 200px" alt="The same radio and antenna. Of the power that arrives, 38 percent is reflected and 62 percent is radiated.">
</div>

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-4 items-center">
<div class="try">

Calculate $|\Gamma|^2$ for this antenna:

$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}$$

</div>
<div v-click="1" class="answers">

$|\Gamma| = \left|\dfrac{-30 + j40}{70 + j40}\right| = \dfrac{50}{80.6} = 0.62$

$|\Gamma|^2 =$ <span class="carry font-bold">38%</span>

</div>
</div>

<!--
Clock 0:00 to 0:02 (2 min).
The reflection coefficient has the same form as in Lecture 6, with the impedances of the cable and of the antenna.
Other names for the same mismatch: VSWR 4.3, return loss 4.1 dB.
-->

---
layout: hero
chrome: false
clicks: 1
---

<h1 class="hero-title"><span class="hero-num carry">38<small>%</small></span> of the radio's power comes back</h1>

<div v-click="1" class="hero-sub">How do we deliver all of it to the antenna?</div>

<!--
Clock 0:02 to 0:03 (1 min).
Reflected power is also an EMC problem: it can disturb the transmitter, and it drives current onto the outside of cables.
-->

---
glow: left
clicks: 1
class: task
---

<div class="eyebrow">The question · A vote</div>

# Which component removes the reflection?

<div class="grid grid-cols-[1fr_1.2fr] gap-12 mt-8 items-start">
<div>
<Predict :mono="false" :options="['a resistor', 'a longer cable', 'L and C']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div v-click="1" class="dcheck answers">

**Resistor:** no reflection, but it turns $60\%$ of the power into heat.

**Longer cable:** only the phase of the reflection changes.

**Inductor and capacitor:** they store energy, but use none.

</div>
</div>

<!--
Clock 0:03 to 0:05 (2 min).
Vote by hand, then discuss the resistor: 30 ohm in series, with a capacitor to cancel the +j40, would remove the reflection. But then 60 percent of the power heats the resistor, and only 40 percent is radiated. That is worse than now.
The question is now which L and which C. The Smith chart shows it without long calculations.
-->

---
part: 1
glow: left
clicks: 3
---

<div class="eyebrow">A map of reflection · Derivation</div>

# Straight lines become circles

<div class="mt-1">

Write $z = Z/Z_0 = r + jx$ and $\Gamma = u + jv$.

</div>

<div class="deriv mt-1">
<div v-click="1" class="dstep">
<div class="dmath">

$$r + jx = \frac{1 + \Gamma}{1 - \Gamma} = \frac{(1 + u) + jv}{(1 - u) - jv}$$

</div>
<div class="dwhy">

**1. Solve for $z$**, then multiply by the complex conjugate

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$r = \frac{1 - u^2 - v^2}{(1-u)^2 + v^2}, \qquad x = \frac{2v}{(1-u)^2 + v^2}$$

</div>
<div class="dwhy">

**2. Separate** the real and the imaginary part

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\begin{aligned}\left(u - \tfrac{r}{1+r}\right)^2 + v^2 &= \left(\tfrac{1}{1+r}\right)^2 \\[4pt] (u - 1)^2 + \left(v - \tfrac{1}{x}\right)^2 &= \left(\tfrac{1}{x}\right)^2\end{aligned}$$

</div>
<div class="dwhy">

**3. Complete the square:** one circle for each $r$, one for each $x$

</div>
</div>
</div>

<!--
Clock 0:05 to 0:10 (5 min).
The Smith chart is only a graph of the reflection coefficient, with the impedance written on it.
Do line 3 for r on the board: collect the terms in u and complete the square. Every step is in the handout, section 6.1.
Check: the circle r = 1 has its centre at 0.5 and radius 0.5, so it passes through the centre of the chart. It is the one that we use for matching.
Reading: Paul et al. Ch. 4, sections 4.4 and 4.5.
-->

---
layout: video
part: 1
video: /videos/part5/P5-42-MobiusMap.mp4
vtitle: Mapping of the z-plane to the Smith chart
---

<div class="eyebrow">A map of reflection · The mapping</div>

# Every load fits inside one circle

::right::

<div class="label">What to watch</div>

The half-plane $r \ge 0$ bends into the circle $|\Gamma| = 1$. The lines still cross at **$90°$**.

<div class="label" mt-4>Three places to know</div>

- **Left:** short circuit
- **Centre:** matched
- **Right:** open circuit

<!--
Clock 0:10 to 0:12 (2 min).
Play once without talking. The map is conformal: angles do not change, so the two sets of circles cross at right angles.
A real part r above zero absorbs power, which means that the magnitude of Gamma is below 1.
-->

---
part: 1
glow: left
---

<div class="eyebrow">A map of reflection · Regions of the chart</div>

# The distance from the centre is the reflection

<div class="grid grid-cols-[1.05fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture8/smith-chart.svg'" class="fig" style="height: 330px" alt="Smith chart showing constant resistance circles r = 0.2 to 5, constant reactance arcs +/- j0.2 to j5, short circuit at left, match at centre, open circuit at right.">
</div>
<div>

- **Upper half:** inductive
- **Lower half:** capacitive
- **Horizontal line:** a pure resistance
- **Outer circle:** all power comes back

<div class="lab mt-5">

**Lab 2:** a network analyser measures $\Gamma$ and shows it on this chart.

</div>
</div>
</div>

<!--
Clock 0:12 to 0:14 (2 min).
Give the handout out now. Ask students to mark the short circuit, the open circuit, the match, and our antenna at 0.4 + j0.8.
The network analyser calls Gamma "S11" (Sevgi, section 4.8). At radio frequencies we measure reflection and not voltage and current, because a true open or short circuit is hard to make: an open end radiates and a short has inductance.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Reading and moving · Load 60 + j30 Ω on 50 Ω</div>

# One point gives three results

<div class="grid grid-cols-[1fr_1.15fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture8/smith-read.svg'" class="fig" style="height: 310px" alt="Normalised load z = 1.2 + j0.6 plotted on the Smith chart showing radius |Gamma| = 0.28 at 56 degrees and dashed circle crossing the real axis at VSWR = 1.77.">
</div>
<div>

$z = 1.2 + j0.6$

- **Reflection:** the radius, $|\Gamma| = 0.28$
- **VSWR:** follow the circle to the right, $1.77$
- **Return loss:** $-20\log_{10}|\Gamma| = 11.1\ \text{dB}$

<div class="dcheck mt-4">

**Admittance** $y = 1/z$ is the point opposite the centre, at $-\Gamma$.

</div>
</div>
</div>

<!--
Clock 0:14 to 0:18 (4 min).
Students plot the point on their own chart first, then we read the three values together. 7.8 percent of the power is reflected.
VSWR is (1 + |Gamma|) / (1 - |Gamma|).
Then read our antenna, 0.4 + j0.8, in the same way: |Gamma| 0.62, VSWR 4.3, return loss 4.1 dB.
Replacing Gamma by minus Gamma turns the fraction (1 + Gamma)/(1 - Gamma) upside down. That is the whole proof for the admittance.
-->

---
part: 2
glow: left
clicks: 2
class: task
---

<div class="eyebrow">Reading and moving · Experiment at 10 MHz</div>

# Where does a parallel capacitor move it?

<div class="grid grid-cols-[0.78fr_1.25fr] gap-10 mt-3 items-center">
<SmithMove :start="[4, 0]" :moves="[{ k: 'b', d: 0.433, t: 'C' }, { k: 'x', d: 1.732, t: 'L' }]" :step="$clicks" name="200 Ω" label="Smith chart with a 200 ohm resistor at r = 4 on the right. A parallel capacitor moves the point down along the circle of constant conductance 0.25 to the circle r = 1. A series inductor then moves it up along r = 1 to the centre." />
<div>

The analyser shows a $200\ \Omega$ resistor. We add a <span class="mark">capacitor in parallel</span>. **The point moves**

<div class="mt-2">
<Predict :mono="false" :options="['up', 'down, constant r', 'down, constant g']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>

<div class="try mt-4" text-base>

**Write down:** &nbsp; R ______ &nbsp; R, C ______ &nbsp; R, C, L ______ Ω

</div>
<div v-click="1" class="mt-3" text-lg>

A parallel component changes only $b$ in $y = g + jb$.

</div>
</div>
</div>

<!--
Clock 0:18 to 0:24 (6 min).
Vote first (1 min). If 30 to 70 percent are right, a minute with a neighbour and vote again. Then connect the capacitor. Click once for the capacitor and once more for the inductor.
Kit: NanoVNA with NanoVNA-Saver on the projector, sweep 1 to 30 MHz, calibrated at the end of the cable; board with 200 ohm, 150 pF, and 1.2 uH plus 100 nH in series.
Expected at 10 MHz: 200 ohm; then 44 - j83 ohm with the capacitor; then 44 - j1 ohm with the inductor, a return loss of about 24 dB. The figure shows the ideal values, 138 pF and 1.38 uH.
Optional start: a 1 m open cable from 1 to 100 MHz makes one clockwise turn.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Reading and moving · Four moves</div>

# Inductors move up, capacitors move down

<div class="bento mt-4">
<div class="tile half"><div class="k">L in series</div><div class="n" style="font-size: 2.6rem">up</div><div class="d">on a circle of constant r</div></div>
<div class="tile half"><div class="k">L in parallel</div><div class="n" style="font-size: 2.6rem">up</div><div class="d">on a circle of constant g</div></div>
<div class="tile half night"><div class="k">C in series</div><div class="n" style="font-size: 2.6rem">down</div><div class="d">on a circle of constant r</div></div>
<div class="tile half night"><div class="k">C in parallel</div><div class="n" style="font-size: 2.6rem">down</div><div class="d">on a circle of constant g</div></div>
</div>

<div class="mt-5 text-center">

**Two moves reach the centre:** first onto $r = 1$ or $g = 1$, then along it.

</div>

<!--
Clock 0:24 to 0:26 (2 min).
Series components change z: plus j omega L / Z0, or minus j / (omega C Z0). Parallel components change y: plus j omega C Z0, or minus j Z0 / (omega L).
"Shunt" is another word for parallel. Tutorial 2 uses both.
-->

---
part: 3
glow: left
clicks: 3
---

<div class="eyebrow">Matching the antenna · First solution</div>

# Two components reach the centre

<div class="grid grid-cols-[0.8fr_1.3fr] gap-9 mt-2 items-center">
<SmithMove :start="[0.4, 0.8]" :moves="[{ k: 'b', d: 1.5, t: 'C' }, { k: 'x', d: 1, t: 'L' }]" :step="$clicks - 1" label="Smith chart with the antenna at 0.4 + j0.8. A parallel capacitor moves the point along the circle g = 0.5 to 1 - j1 on the circle r = 1. A series inductor then moves it along r = 1 to the centre." />
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$z_L = 0.4 + j0.8 \;\implies\; y_L = 0.5 - j1$$

</div>
<div class="dwhy">

**1. The antenna** has $g = 0.5$, below $1$: start in parallel

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\Delta b = +1.5 \;\implies\; C = \frac{1.5}{\omega Z_0} = 1.99\ \text{pF}$$

</div>
<div class="dwhy">

**2. Capacitor in parallel:** along $g = 0.5$ to $z = 1 - j1$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\Delta x = +1 \;\implies\; L = \frac{Z_0}{\omega} = 3.32\ \text{nH}$$

</div>
<div class="dwhy">

**3. Inductor in series:** along $r = 1$ to the centre

</div>
</div>
</div>
</div>

<!--
Clock 0:26 to 0:32 (6 min).
Students follow on their own chart. The point moves with each click.
omega at 2.4 GHz is 1.51e10 rad/s. The nearest standard values are 2.0 pF and 3.3 nH, both available as 0402 parts.
Where do the circles cross? On r = 1 the conductance is 1/(1 + x squared). It is 0.5 for x = 1 and for x = -1. So there are two crossings, and two solutions.
Why the parallel component is next to the antenna: the antenna is outside the circle r = 1 and its conductance is below 1, so a circle of constant g reaches r = 1.
-->

---
part: 3
glow: right
clicks: 3
class: task
---

<div class="eyebrow">Matching the antenna · In pairs, 3 minutes</div>

# Now find the second solution

<div class="grid grid-cols-[0.8fr_1.3fr] gap-9 mt-2 items-center">
<SmithMove :start="[0.4, 0.8]" :moves="[{ k: 'b', d: 0.5, t: 'C', inside: true }, { k: 'x', d: -1, t: 'C', inside: true }]" :step="$clicks - 1" label="Smith chart with the antenna at 0.4 + j0.8. A small parallel capacitor moves the point along the circle g = 0.5 to 1 + j1. A series capacitor then moves it down along r = 1 to the centre." />
<div>
<div class="try">

The circle $g = 0.5$ also meets $r = 1$ at $z = 1 + j1$, where $y = 0.5 - j0.5$.

**1.** Which $\Delta b$ brings the antenna there?

**2.** Which $\Delta x$ then leads to the centre?

**3.** Name both components.

</div>
<div v-click="1" class="mt-4 answers">

$\Delta b = +0.5$, a capacitor of $0.66\ \text{pF}$ in parallel

$\Delta x = -1$, a capacitor of $1.33\ \text{pF}$ in series

</div>
</div>
</div>

<!--
Clock 0:32 to 0:36 (4 min): 3 in pairs, 1 together.
First click: the answers. Second and third click: the two moves on the chart.
0.5 / (omega Z0) is 0.66 pF. For the series capacitor, 1 / (omega Z0) is 1.33 pF.
Both networks remove the reflection at 2.4 GHz. They differ at other frequencies, and that decides which one we choose.
-->

---
part: 3
glow: left
clicks: 1
class: task
transition: view-transition
---

<div class="eyebrow">Matching the antenna · Harmonics of the transmitter</div>

# Which network would you choose?

<div class="grid grid-cols-[1.25fr_1fr] gap-9 mt-3 items-center">
<div>
<img :src="'figures/lecture8/match-response.svg'" class="fig" style="height: 320px" alt="Power at the antenna against frequency from 1 to 8 GHz. Both networks deliver all power at 2.4 GHz. At the harmonics 4.8 and 7.2 GHz, solution 1 delivers 15 and 27 dB less, solution 2 only 5 and 11 dB less.">
</div>
<div>

The transmitter also produces $4.8$ and $7.2\ \text{GHz}$. They must **not** reach the antenna.

<div v-click="1" class="mt-4">

| At $4.8\ \text{GHz}$ | |
|---|---|
| **Solution 1**, C and L | <span class="carry font-bold">−15.5 dB</span> |
| **Solution 2**, C and C | $-5\ \text{dB}$ |

</div>
</div>
</div>

<!--
Clock 0:36 to 0:39 (3 min).
Give them a minute with the graph before the click.
Solution 1 is a low-pass filter. At 7.2 GHz it gives 27 dB, the other one 11 dB.
Both networks have a return loss better than 10 dB over more than 800 MHz, much more than the 83.5 MHz of the Wi-Fi band. The bandwidth does not decide here.
Solution 2 has one advantage: its series capacitor blocks a DC voltage.
The calculation assumes that the antenna is 20 ohm in series with 2.65 nH at every frequency. A real antenna is more complicated, so this must be measured.
Reading: Sevgi (2017) sections 4.8 and 10.7.4.
-->

---
layout: hero
chrome: false
---

<h1 class="hero-title"><span class="hero-num carry">−15.5<small>dB</small></span> at the harmonic, at no extra cost</h1>

<div class="hero-sub">The matching network is also an EMC filter.</div>

<!--
Clock 0:39 to 0:40 (1 min).
The two components are needed anyway for the match. The right choice also reduces an unwanted emission.
-->

---
part: 3
glow: right
clicks: 1
---

<div class="eyebrow">Matching the antenna · Impedance along a line</div>

# A longer line only turns the point

<div class="grid grid-cols-[1.12fr_1fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture8/line-rotation.svg'" class="fig" style="width: 470px" alt="A Smith chart with a dashed circle of constant reflection coefficient 0.62. The antenna, 20 plus j40 ohm, is at the top of the circle. Moving clockwise along the circle, towards the transmitter, the point reaches 213 ohm on the real axis after 9 mm of trace and 25 minus j50 ohm after 17 mm, a quarter wavelength.">
</div>
<div>

The wave travels to the antenna **and back**, so its phase changes by $2\beta d$. The size of the reflection stays.

- $\lambda/2$: one full turn
- $\lambda/4$: half a turn, $z \to 1/z$

<div v-click="1" class="dcheck mt-4">

The antenna looks like $213\ \Omega$ after $9\ \text{mm}$ of trace. Place the network **at the antenna**.

</div>
</div>
</div>

<!--
Clock 0:40 to 0:43 (3 min).
This answers the second option of the vote at the start: a longer cable changes the phase of the reflection, not its size.
Follow the arrow with a finger. Clockwise is towards the transmitter. The full circle is half a wavelength, 34 mm of trace here.
Numbers: the wavelength on the board is about 68 mm. The antenna is at 97 degrees on the chart. 97/720 of 68 mm is 9.2 mm, and there the point is on the real axis at 50 x 4.27 = 213 ohm.
Quarter-wave transformer: a line of impedance sqrt(Z1 Z2) matches Z1 to Z2. From 213 ohm to 50 ohm it needs 103 ohm.
Measurement: a network analyser at the end of a cable sees the turned impedance. Calibrate at the connector of the antenna.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Matching the antenna · Printed traces</div>

# A piece of trace can replace the parts

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
<div>

<div class="label">Stub matching</div>

First, a **line** turns the point until it is on the circle $g = 1$.

Then a **stub**, a short trace with an open or shorted end, moves it to the centre.

</div>
<div>

<div class="label">Bandwidth</div>

A match is exact at **one frequency** only.

A common requirement is $S_{11} < -10\ \text{dB}$ in the whole band: at least $90\%$ of the power arrives.

</div>
</div>

<div class="dcheck mt-8">

**Tutorial 2** practises both designs: two components, and a single stub.

</div>

<!--
Clock 0:43 to 0:46 (3 min).
Keep this light. Show the two moves on the chart with a finger: around the centre, then along the circle g = 1.
At several gigahertz, small inductors no longer behave as inductors (Lecture 3), and a trace costs nothing.
On FR-4 at 2.4 GHz a quarter wavelength is about 17 mm, so a stub fits on a board.
A load with a large ratio of reactance to resistance gives a narrow bandwidth.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Summary · Results of the lecture</div>

# Two parts deliver all the power

<div class="bento mt-2">
<div class="tile half"><div class="k">Without a network</div><div class="n">38<small>%</small></div><div class="d">of the power is reflected</div></div>
<div class="tile half night"><div class="k">With 2 pF and 3.3 nH</div><div class="n">0<small>%</small></div><div class="d">at 2.4 GHz, and the harmonics are lower</div></div>
<div class="tile"><div class="k">The chart</div><div class="d">is a map of the reflection coefficient</div></div>
<div class="tile"><div class="k">L and C</div><div class="d">move the point up and down</div></div>
<div class="tile"><div class="k">Position</div><div class="d">next to the antenna, not at the radio</div></div>
</div>

<div class="mt-4 text-center" text-lg>

**You can now** match any load with a resistance to a $50\ \Omega$ cable.

</div>

<!--
Clock 0:46 to 0:48 (2 min).
Ask one student to describe the design in two sentences: which circle first, which circle second?
The antenna now radiates, as it should. The board also radiates, and it should not.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 8 · The next question</div>

<h1 class="cv-title">How does a current make a field <span>3 m away</span>?</h1>

<div class="cv-sub">Tutorial 2 first, then Lecture 9: antennas and radiation</div>

<!--
Clock 0:48 to 0:50 (2 min).
Leave this slide on the screen while students leave, and take questions here.
-->

---
part: 3
glow: right
clicks: 3
class: exam
---

<div class="eyebrow">After the lecture · Self-check · Exam practice, Section B, 10 marks</div>

# Review question: matching

<div class="try mt-3" text-base>

A $Z_0 = 50\ \Omega$ coaxial feed drives a resistive load $Z_L = 100\ \Omega$ at $f = 500\ \text{MHz}$. **(a)** Compute $\Gamma_L$, VSWR, and return loss in dB. *(4 marks)* **(b)** Design a **low-pass** L-network (shunt $C_p$ at the load + series $L_s$) to match $Z_L$ to $50\ \Omega$ at $500\ \text{MHz}$. *(6 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$z_L = 2.0 \;\Rightarrow\; \Gamma_L = \frac{2-1}{2+1} = \mathbf{\frac{1}{3}}, \quad \text{VSWR} = \mathbf{2.0}, \quad \text{RL} = \mathbf{9.5\ \text{dB}}$$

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

**(b) Smith chart path:** follow $g = 0.5$ to $r = 1$ at $1 - j1$, then cancel $-j1$ with $+j1$ *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**Component values ($\omega = 2\pi\cdot 500\ \text{MHz}$):** $C_p = \dfrac{0.5}{\omega Z_0} = \mathbf{3.18\ \text{pF}}$, $L_s = \dfrac{Z_0}{\omega} = \mathbf{15.9\ \text{nH}}$ *(3 marks)*. Because $r_L = 2 > 1$, the **shunt** component is on the load side.

</div>
</div>

<div class="reading mt-3">

**Before Lecture 9:** Tutorial 2 and this question. **Reading:** Paul et al. (3rd ed.) Ch. 4 §4.4–4.5, Ch. 7 §7.4.5; Ott (2009) §5.6; Sevgi (2017) §4.8, §10.7.4.

</div>

<!--
Not part of the 50 minutes.
-->

---
part: 3
glow: bottom
---

<div class="eyebrow">Backup · Live notebook</div>

# Matching at 2.4 GHz

<Notebook name="l8_smith_match" params="R=20&X=40&f0=2.4" poster="l8_smith_match-l8" title="Smith chart matching of 20 + j40 ohm at 2.4 GHz" />

<!--
Not part of the 50 minutes.
For questions, for a lecture that ends early, or for students at home.
It opens with the antenna of this lecture, 20 + j40 ohm at 2.4 GHz, and the first network almost matched: 2 pF shunt and 3 nH series. Set the inductor to 3.3 nH to reach the centre.
Then change the second element to a series capacitor and design the other network: 0.66 pF shunt and 1.33 pF series. Compare the bandwidth of the two on the right.
Click into the notebook to use it. PageDown and PageUp still change slides, and Escape returns to the slides. Python starts one slide earlier. The first start needs the internet and takes 10 to 20 seconds. Without internet: marimo run notebooks/l8_smith_match.py on the lecture PC.
-->

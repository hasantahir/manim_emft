---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 8: The Smith chart and matching networks'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 8: the Smith chart and impedance matching,
  used to match a 2.4 GHz radio to its antenna.
  Hasan T Abbas, University of Glasgow.
block: 5
lectureTag: 'ENG3023 · Lecture 8'
parts: ['Chart construction', 'Reading the chart', 'Impedance matching']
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

- 0:00 to 0:04  The problem: a 2.4 GHz radio and an antenna that is not 50 ohm.
- 0:04 to 0:17  Where the circles come from; the parts of the chart.
- 0:17 to 0:30  Reading a point; experiment with a network analyser; four moves.
- 0:30 to 0:48  Design of a matching network; harmonics; printed stubs.
- 0:48 to 0:50  Summary and link to Lecture 9.

Bring blank Smith charts, or ask students to bring the printed handout. Tutorial 2 continues with worked problems.
-->

---
glow: right
clicks: 1
---

<div class="cues"><span class="cue ">Vote by hand</span></div>

<div class="eyebrow">Problem · Radio and antenna</div>

# Reflection at the antenna

<div class="mt-2 text-center">
<img :src="'figures/lecture8/mismatch.svg'" class="fig" style="height: 190px" alt="A 2.4 GHz radio with 50 ohm output impedance feeds an antenna of 20 plus j40 ohm through a 50 ohm cable. Of the power that arrives, 38 percent is reflected and 62 percent is radiated.">
</div>

<div class="grid grid-cols-[1.1fr_1fr] gap-10 mt-3 items-start">
<div text-lg>

The reflection coefficient has the same form as in Lecture 6:

$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}, \qquad |\Gamma| = 0.62, \qquad |\Gamma|^2 = 38\%$$

</div>
<div>
<div class="label">Which components remove the reflection?</div>
<div class="mt-2">
<Predict :mono="false" :options="['Resistor', 'Longer cable', 'LC network']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
</div>

<!--
Clock 0:00 to 0:04 (4 min).
Vote by hand. Discuss the resistor after the reveal: 30 ohm in series, with a capacitor to cancel the +j40, would remove the reflection. But then 60 percent of the power heats the resistor, and only 40 percent is radiated. That is worse than now.
A longer cable changes the phase of the reflection, not its size. A capacitor and an inductor store energy but do not use any.
Other names for the same mismatch: VSWR 4.3, return loss 4.1 dB.
Reflected power is also an EMC problem: it can disturb the transmitter, and it drives current onto the outside of cables.
-->

---
part: 1
glow: left
clicks: 4
---

<div class="eyebrow">Chart construction · Derivation</div>

# Resistance and reactance circles

<div class="muted" text-sm mt-1>

Define normalised impedance $z = Z/Z_0 = r + jx$ and complex reflection coefficient $\Gamma = \Gamma_r + j\Gamma_i = (z - 1)/(z + 1)$.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$z = r + jx = \frac{1 + \Gamma}{1 - \Gamma} = \frac{(1 + \Gamma_r) + j\Gamma_i}{(1 - \Gamma_r) - j\Gamma_i}$$

</div>
<div class="dwhy">

**1. Invert $\Gamma(z)$:** multiply top and bottom by $(1-\Gamma_r) + j\Gamma_i$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$r = \frac{1 - \Gamma_r^2 - \Gamma_i^2}{(1-\Gamma_r)^2 + \Gamma_i^2}, \qquad x = \frac{2\Gamma_i}{(1-\Gamma_r)^2 + \Gamma_i^2}$$

</div>
<div class="dwhy">

**2. Separate real and imaginary parts:** passive loads ($r \ge 0$) give $\Gamma_r^2 + \Gamma_i^2 \le 1$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\begin{aligned}\left(\Gamma_r - \frac{r}{1+r}\right)^2 + \Gamma_i^2 &= \left(\frac{1}{1+r}\right)^2 \\[3pt] (\Gamma_r - 1)^2 + \left(\Gamma_i - \frac{1}{x}\right)^2 &= \left(\frac{1}{x}\right)^2\end{aligned}$$

</div>
<div class="dwhy">

**3. Complete the square:** lines of constant $r$ and of constant $x$ become **circles** through $(1,0)$

</div>
</div>
<div v-click="4" class="dcheck">

**Check:** the circle $r = 1$ has centre $(0.5, 0)$ and radius $0.5$, so it passes through the **centre of the chart**. The upper half ($\Gamma_i > 0$) is **inductive ($x > 0$)**, the lower half ($\Gamma_i < 0$) is **capacitive ($x < 0$)**.

</div>
</div>

<!--
Clock 0:04 to 0:10 (6 min).
The Smith chart is only a graph of the reflection coefficient, with the impedance written on it.
Do line 3 for r on the board: collect the terms in Gamma_r and complete the square. The equation for x works in the same way.
The circle r = 1 through the centre is the one that we use for matching.
Reading: Paul et al. Ch. 4, sections 4.4 and 4.5.
-->

---
layout: video
part: 1
video: /videos/part5/P5-42-MobiusMap.mp4
vtitle: Mapping of the z-plane to the Smith chart
---

<div class="eyebrow">Chart construction · The mapping</div>

# Mapping impedance to reflection coefficient

::right::

<div class="label">What to watch</div>

The Möbius map $\Gamma = (z-1)/(z+1)$ brings every impedance with $r \ge 0$ inside the circle $|\Gamma| = 1$.

<div class="label" mt-3>Physical meaning</div>

The map is **conformal**: lines become circles and angles do not change. The lines of constant $r$ and $x$ cross at $90^\circ$, so the circles do too. A real part $r > 0$ absorbs power, which means $|\Gamma| < 1$.

<div class="label" mt-3>Reference points</div>

- **Left:** short circuit ($z = 0$)
- **Centre:** matched ($z = 1$, ie $Z = Z_0$)
- **Right:** open circuit ($z = \infty$)

<!--
Clock 0:10 to 0:12 (2 min).
Play once without talking. Angles between lines stay the same, so the two sets of circles still cross at right angles.
-->

---
part: 1
glow: left
---

<div class="eyebrow">Chart construction · Regions</div>

# Regions of the Smith chart

<div class="grid grid-cols-[1.05fr_1fr] gap-8 mt-3 items-center">
<div>
<img :src="'figures/lecture8/smith-chart.svg'" class="fig" style="height: 295px" alt="Smith chart showing constant resistance circles r = 0.2 to 5, constant reactance arcs +/- j0.2 to j5, short circuit at left, match at centre, open circuit at right.">
</div>
<div text-base>

- **Real axis:** purely resistive loads ($x = 0$).
- **Outer circle ($r = 0$, $|\Gamma| = 1$):** purely reactive loads, all power is reflected.
- **Along a cable** toward the source, the point turns **clockwise** at a constant $|\Gamma|$. One full turn is $\lambda/2$.

<div class="lab mt-4">

**Lab 2:** a network analyser measures $\Gamma$ directly, as $S_{11}$, and shows it on this chart *(Sevgi §4.8)*.

</div>
</div>
</div>

<!--
Clock 0:12 to 0:15 (3 min).
Give the handout out now. Ask students to mark the short circuit, the open circuit, the match, and our antenna at 0.4 + j0.8.
At radio frequencies we measure reflection and not voltage and current, because a true open or short circuit is hard to make: an open end radiates and a short has inductance.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Reading the chart · Worked example</div>

# Reading impedance, VSWR and return loss

<div class="grid grid-cols-[1.05fr_1fr] gap-8 mt-2 items-center">
<div>
<img :src="'figures/lecture8/smith-read.svg'" class="fig" style="height: 265px" alt="Normalised load z = 1.2 + j0.6 plotted on the Smith chart showing radius |Gamma| = 0.28 at 56 degrees and dashed circle crossing the real axis at VSWR = 1.77.">
</div>
<div text-base>

Example load $Z_L = 60 + j30\ \Omega$ on $Z_0 = 50\ \Omega$ $\Rightarrow$ $z_L = 1.2 + j0.6$:

- **Reflection:** the distance from the centre is $|\Gamma| = \mathbf{0.28}$ ($\angle 56^\circ$).
- **VSWR:** follow the circle to the right-hand axis, $\text{VSWR} = \dfrac{1+|\Gamma|}{1-|\Gamma|} = \mathbf{1.77}$.
- **Return loss:** $\text{RL} = -20\log_{10}|\Gamma| = \mathbf{11.1\ \text{dB}}$ ($7.8\%$ of the power is reflected).

<div class="dcheck mt-2">

**Admittance:** $y = \dfrac{1}{z} = \dfrac{1-\Gamma}{1+\Gamma}$, so $y$ lies at $-\Gamma$, on the other side of the centre at the same distance.

</div>
</div>
</div>

<!--
Clock 0:15 to 0:19 (4 min).
Students plot the point on their own chart first, then we read the three values together.
Then read our antenna, 0.4 + j0.8, in the same way: |Gamma| 0.62, VSWR 4.3, return loss 4.1 dB.
Replacing Gamma by minus Gamma turns the fraction upside down. That is the whole proof for the admittance.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · Vote</span></div>

<div class="eyebrow">Reading the chart · Experiment</div>

# Shunt capacitor on the chart

<div class="say small" mt-4>

A network analyser shows a $200\ \Omega$ resistor at $10\ \text{MHz}$: the point $r = 4$, on the right of the centre. We connect a <span class="mark">capacitor in parallel</span>.

</div>

<div class="grid grid-cols-[1fr_1.15fr] gap-12 mt-6 items-start">
<div>
<div class="label">The point moves</div>
<div class="mt-3">
<Predict :mono="false" :options="['Up, along r = 4', 'Down, along r = 4', 'Down, constant g']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Write down the impedance**

resistor alone: ______ $\Omega$

with the capacitor: ______ $\Omega$

with a series inductor too: ______ $\Omega$

</div>
<div v-click="1" class="mt-4" text-base>

A parallel component changes the admittance $y = g + jb$. The conductance stays at $g = 0.25$, so the point follows a circle of **constant $g$** until it reaches $r = 1$. A series inductor then moves it along $r = 1$ to the centre.

</div>
</div>
</div>

<!--
Clock 0:19 to 0:25 (6 min).
Vote first (1 min). If 30 to 70 percent are right, a minute with a neighbour and vote again. Then connect the capacitor.
Kit: NanoVNA with NanoVNA-Saver on the projector, sweep 1 to 30 MHz, calibrated at the end of the cable; board with 200 ohm, 150 pF, and 1.2 uH plus 100 nH in series.
Expected at 10 MHz: 200 ohm; then 44 - j83 ohm with the capacitor; then 44 - j1 ohm with the inductor, a return loss of about 24 dB.
Optional start: a 1 m open cable from 1 to 100 MHz makes one clockwise turn.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Reading the chart · Series and shunt components</div>

# Series and shunt components

<div class="compact mt-4">

| Component added | Algebra | Circle followed | Direction |
|---|---|---|---|
| **Series inductor $L$** | $z \to z + j\omega L / Z_0$ | Constant resistance **$r$** | Clockwise, **up** |
| **Series capacitor $C$** | $z \to z - j/(\omega C Z_0)$ | Constant resistance **$r$** | Anticlockwise, **down** |
| **Shunt capacitor $C$** | $y \to y + j\omega C Z_0$ | Constant conductance **$g$** | Clockwise, **down** |
| **Shunt inductor $L$** | $y \to y - jZ_0/(\omega L)$ | Constant conductance **$g$** | Anticlockwise, **up** |

</div>

<div class="say small text-center" mt-6>

The first component moves the point onto the circle $r = 1$ or $g = 1$. The second moves it along this circle <span class="mark">to the centre</span>.

</div>

<!--
Clock 0:25 to 0:28 (3 min).
An inductor always moves the point up, a capacitor always moves it down. Series components follow circles of constant r, parallel components circles of constant g.
"Shunt" means in parallel with the load.
-->

---
part: 3
glow: left
clicks: 5
---

<div class="eyebrow">Impedance matching · Design</div>

# L-section matching at 2.4 GHz

<div class="grid grid-cols-[0.98fr_1.32fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture8/smith-lmatch.svg'" class="fig" style="height: 285px" alt="Smith chart showing load z_L = 0.4 + j0.8 moving along the g = 0.5 circle to r = 1 at 1 - j1 (Solution 1, gold) or 1 + j1 (Solution 2, dashed), then into the centre.">
<div v-click="5" class="dcheck mt-2">

Both networks remove the reflection at $2.4\ \text{GHz}$. They differ at **other frequencies**.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$z_L = \frac{20+j40}{50} = 0.4 + j0.8 \;\implies\; y_L = \frac{1}{z_L} = 0.5 - j1.0$$

</div>
<div class="dwhy">

**1. Normalise and invert:** $g_L = 0.5 < 1$, so the **shunt** component is next to the load

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$g = \frac{1}{1+x^2} = 0.5 \;\implies\; x = \pm 1 \;\implies\; z_1 = 1 \mp j1,\;\; y_1 = 0.5 \pm j0.5$$

</div>
<div class="dwhy">

**2. Intersect $g = 0.5$ with $r = 1$:** two points, so two solutions

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\Delta b = +1.5 \;\Rightarrow\; C_p = \frac{1.5}{\omega Z_0} = \mathbf{1.99\ \text{pF}}, \quad \Delta x = +1 \;\Rightarrow\; L_s = \frac{Z_0}{\omega} = \mathbf{3.32\ \text{nH}}$$

</div>
<div class="dwhy">

**3. Solution 1 (gold, via $z_1 = 1 - j1$):** shunt capacitor and series inductor

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\Delta b = +0.5 \;\Rightarrow\; C_p = \mathbf{0.66\ \text{pF}}, \quad \Delta x = -1 \;\Rightarrow\; C_s = \frac{1}{\omega Z_0} = \mathbf{1.33\ \text{pF}}$$

</div>
<div class="dwhy">

**4. Solution 2 (dashed, via $z_1 = 1 + j1$):** shunt capacitor and series capacitor

</div>
</div>
</div>
</div>

<!--
Clock 0:28 to 0:35 (7 min).
Students follow on their own chart. Do solution 1 completely, then let them do solution 2.
omega at 2.4 GHz is 1.51e10 rad/s.
The nearest standard values are 2.0 pF and 3.3 nH, both available as 0402 parts.
Why the shunt component is next to the load: the load is outside the circle r = 1 and its conductance is below 1, so a circle of constant g reaches r = 1.
-->

---
layout: video
part: 3
video: /videos/part5/P5-47-LNetworkMatch.mp4
vtitle: Designing an L-network on the Smith chart
---

<div class="eyebrow">Impedance matching · Both solutions</div>

# Matching paths on the Smith chart

::right::

<div class="label">What to watch</div>

Step 1 follows the circle $g = 0.5$ until it meets $r = 1$. Step 2 follows $r = 1$ to the centre, where $\Gamma = 0$.

<div class="label" mt-4>The same load at 1 GHz</div>

The video is calculated for $1\ \text{GHz}$. The path is the same, because the chart uses $z = Z/Z_0$. The component values are $2.4$ times larger than ours.

<!--
Clock 0:35 to 0:37 (2 min).
Play once without talking. Then ask: why are the values in the video 2.4 times larger? Reactance depends on frequency times component value.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Impedance matching · Harmonics</div>

# Comparison of the two networks

<div class="grid grid-cols-[1.3fr_1fr] gap-9 mt-2 items-center">
<div>
<img :src="'figures/lecture8/match-response.svg'" class="fig" style="height: 320px" alt="Power at the antenna against frequency from 1 to 8 GHz. Both networks deliver all power at 2.4 GHz. At the harmonics 4.8 and 7.2 GHz, solution 1 delivers 15 and 27 dB less, solution 2 only 5 and 11 dB less.">
</div>
<div text-lg>

A transmitter also produces **harmonics**, at $4.8$ and $7.2\ \text{GHz}$. They must not reach the antenna.

| | $4.8\ \text{GHz}$ | $7.2\ \text{GHz}$ |
|---|---|---|
| **Solution 1** | $-15.5\ \text{dB}$ | $-27\ \text{dB}$ |
| **Solution 2** | $-5\ \text{dB}$ | $-11\ \text{dB}$ |

<div class="mt-4">

Solution 1 is a **low-pass filter**. The matching network also reduces unwanted emissions.

</div>
</div>
</div>

<div class="reading mt-3">

**Reading:** Sevgi (2017) §4.8, §10.7.4.

</div>

<!--
Clock 0:37 to 0:41 (4 min).
Ask before showing the graph: which of the two would you choose, and why? Then show it.
Both networks have a return loss better than 10 dB over more than 800 MHz, much more than the 83.5 MHz of the Wi-Fi band. The bandwidth does not decide here.
Solution 2 has one advantage: its series capacitor blocks a DC voltage.
The calculation assumes that the antenna is 20 ohm in series with 2.65 nH at every frequency. A real antenna is more complicated, so this must be measured.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Impedance matching · Line length</div>

# Impedance along a line

<div class="grid grid-cols-[1.12fr_1fr] gap-7 mt-1 items-center">
<div>
<img :src="'figures/lecture8/line-rotation.svg'" class="fig" style="width: 478px" alt="A Smith chart with a dashed circle of constant reflection coefficient 0.62. The antenna, 20 plus j40 ohm, is at the top of the circle. Moving clockwise along the circle, towards the transmitter, the point reaches 213 ohm on the real axis after 9 mm of trace and 25 minus j50 ohm after 17 mm, a quarter wavelength.">
</div>
<div text-base>

$$\Gamma(d) = \Gamma_L\,e^{-j2\beta d}, \qquad \beta = \frac{2\pi}{\lambda}$$

<div class="label" mt-2>Physical meaning</div>

The wave travels $d$ to the antenna and $d$ back, so its phase changes by $2\beta d$. A short trace absorbs almost no power, so $|\Gamma|$ and the VSWR **do not change**.

<div class="label" mt-3>Two useful lengths</div>

- $\lambda/2$: one full turn, the **same** impedance
- $\lambda/4$: half a turn, $z \to 1/z$. A line of $Z_0 = \sqrt{Z_1 Z_2}$ then matches $Z_1$ to $Z_2$

</div>
</div>

<div v-click class="dcheck mt-2">

**Design use:** on FR-4 at $2.4\ \text{GHz}$, $9\ \text{mm}$ of trace turns $20 + j40\ \Omega$ into $213\ \Omega$. Place the matching network **at the antenna**, or calculate it for the impedance at its own position.

</div>

<!--
Clock 0:41 to 0:45 (4 min).
This answers the last option of the vote at the start: a longer cable changes the phase of the reflection, not its size.
Follow the arrow with a finger. Clockwise is towards the transmitter. The full circle is half a wavelength, 34 mm of trace here.
Numbers: the wavelength on the board is about 68 mm. The antenna is at 97 degrees on the chart. 97/720 of 68 mm is 9.2 mm, and there the point is on the real axis at 50 x 4.27 = 213 ohm.
The same VSWR at every position is why a VSWR meter can sit anywhere on a good cable.
Quarter-wave transformer: from 213 ohm to 50 ohm needs a line of 103 ohm.
Measurement: a network analyser at the end of a cable sees the turned impedance. Calibrate at the connector of the antenna.
The transmission-line equations behind this are not needed. The rotation of the point is.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Impedance matching · Printed traces</div>

# Stub matching and bandwidth

<div class="grid grid-cols-2 gap-10 mt-3 items-start">
<div text-base>

<div class="label">A printed stub instead of components</div>

At several gigahertz, small inductors no longer behave as inductors (Lecture 3). Two pieces of trace can replace them:

1. A **line of length $d$** turns the point until it is on the circle $g = 1$.
2. A **stub**, a short piece of trace that ends open or shorted, moves it to the centre.

</div>
<div text-base>

<div class="label">Bandwidth</div>

- A match is exact at **one frequency** only.
- A common requirement is **$S_{11} < -10\ \text{dB}$** in the whole band: at least $90\%$ of the power is delivered.
- A load with a large $|X_L|/R_L$ gives a narrow bandwidth.

</div>
</div>

<div class="dcheck mt-3">

**Tutorial 2** practises both designs: a network of two components and a single stub.

</div>

<!--
Clock 0:45 to 0:48 (3 min).
Keep this light. Show the two moves on the chart with a finger: around the centre, then along the circle g = 1.
On FR-4 at 2.4 GHz a quarter wavelength is about 17 mm, so a stub fits on a board.
-->

---
class: tone-panel
part: 3
glow: left
---

<div class="eyebrow">Summary</div>

# Summary: antenna matching results

<div class="compact mt-4">

| Our $2.4\ \text{GHz}$ radio | Reflected power | Harmonic at $4.8\ \text{GHz}$ |
|---|---|---|
| **No network** | $38\%$ | $-4.5\ \text{dB}$ |
| **Solution 1**, $1.99\ \text{pF}$ and $3.32\ \text{nH}$ | $0$ | $-15.5\ \text{dB}$ |
| **Solution 2**, $0.66\ \text{pF}$ and $1.33\ \text{pF}$ | $0$ | $-5\ \text{dB}$ |

</div>

<div class="say small mt-7 text-center">

The antenna now radiates, as it should. The board also radiates, and it should not.<br>Next: <span class="mark">how does a current on a conductor produce a field 3 m away?</span>

</div>

<div class="reading mt-6">

**Before Lecture 9:** Tutorial 2 and the self-check on the next slide. **Reading:** Paul et al. (3rd ed.) Ch. 4 §4.4–4.5, pp. 170–210, Ch. 7 §7.4.5; Ott (2009) §5.6; Sevgi (2017) §4.8, §10.7.4.

</div>

<!--
Clock 0:48 to 0:50 (2 min).
Three results to remember: the chart is a map of the reflection coefficient; inductors move up and capacitors move down; two components without loss can match any load with a resistance.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam practice · Section B (10 marks)</span></div>

<div class="eyebrow">Self-check · VSWR and network design</div>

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

<!--
For students to do after the lecture.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 8</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Tutorial 2, then antennas and radiation</div>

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

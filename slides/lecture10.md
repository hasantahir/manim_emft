---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 10: Antennas II, Real Antennas and Cables'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 10: the half-wave dipole; directivity, gain
  and effective area; two-element arrays; differential- and common-mode radiation from cables; the
  Friis transmission equation.
  Hasan T Abbas, University of Glasgow.
lectureTag: 'ENG3023 · Lecture 10'
parts: ['Half-Wave Dipole', 'Directivity and Gain', 'Arrays', 'Antennas in EMC']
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
exportFilename: ENG3023-Lecture-10-Antennas-Cables
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Antennas II: <span>Dipoles to Cables</span></h1>

<div class="cv-sub">Lecture 10: from the textbook dipole to the cable on your desk</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes).
Part 1, the half-wave dipole, 0:02 to 0:10 (P6-57).
Part 2, directivity, gain and effective area, 0:10 to 0:18 (P6-58).
Part 3, two-element arrays, 0:18 to 0:27 (P6-59, beam-steering exercise).
Part 4, cables as antennas and the Friis equation, 0:27 to 0:47 (P6-60, cable exercise, P6-61).
Close and course wrap-up, 0:47 to 0:50.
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

**1.** How does a short dipole's radiated power scale with its length?

<div v-click="1" class="ans">

As $(d\ell/\lambda)^2$: double the length, four times the power.

</div>
</div>
<div class="try">

**2.** Where does the near field give way to the far field?

<div v-click="1" class="ans">

Around $r = \lambda/2\pi$.

</div>
</div>
</div>
<div>

<div class="label">You asked</div>

- Why do accelerated charges radiate but steady currents do not? *Only a change in velocity sends a kink out along the field lines.*
- Why is $R_{rad}$ so small for a short wire? *It scales as $(d\ell/\lambda)^2$.*

</div>
</div>

<!--
Clock: first 3 minutes. Retrieval practice: students answer both on paper with no notes (2 min), then click to reveal.
"You asked": replace these with the top two answers to last lecture's Menti question "What is still unclear?", one line of response each. The ones here are the usual sticking points.
-->

---
glow: left
---

<div class="eyebrow">Today's Problem</div>

# Passes Bare, Fails with a Cable

<div class="say" mt-8>

A product passes its radiated-emissions test with nothing plugged in, then fails by 8 dB once its 1 m USB cable is attached. **Nothing inside changed. Why?**

</div>

<p class="say small" mt-8>Keep it in mind: we solve it with today's ideas before the end of the lecture.</p>

<!--
1 minute. Solved in the exercise Which Current Fails the Test?
-->

---
glow: right
---

<div class="eyebrow">Today</div>

# From Building Block to Real Antennas

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-6 items-center">
<div>

Lecture 9 built the Hertzian dipole: a uniform current on a length $d\ell \ll \lambda$. Real antennas are longer, and their currents are not uniform.

The same method still works: treat the antenna as many short elements, each with its own current and delay, and add their fields.

Today: one real antenna, how to describe any antenna with a few numbers, what happens with two, and why the cable on your desk is the antenna that matters most in EMC.

</div>
<div>
  <p class="say small">

An antenna is anything that carries current at a frequency where its size is not small compared with $\lambda$.

</p>
  <p class="say small" mt-6>That includes <span class="mark">cables</span>.</p>
</div>
</div>

<!--
Clock 0:01 to 0:02.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Half-Wave Dipole</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Half a wavelength,<br><span text="[#E0A82E]">seventy-three ohms.</span>
</h1>

---
part: 1
glow: left
---

<div class="eyebrow">Half-Wave Dipole</div>

# The Half-Wave Dipole

<img :src="'figures/lecture10/halfwave.svg'" class="fig mt-1" style="height: 220px" alt="Left: a centre-fed dipole of total length lambda over 2 with a gold standing-wave current I = I0 cos k z, largest at the feed and zero at the ends. Right: E-plane power patterns: the half-wave dipole, red, is slightly narrower (78 degree half-power beamwidth) than the short dipole, dashed grey (90 degrees).">

<div class="grid grid-cols-2 gap-10 mt-2">
<div>

Summing short elements with $I(z) = I_0\cos kz$:

$$E_\theta = \frac{j60I_0}{r}\,\frac{\cos\left(\frac{\pi}{2}\cos\theta\right)}{\sin\theta}\,e^{-jkr}$$

</div>
<div>

- $R_{rad} \approx 73\ \Omega$; input impedance $\approx 73 + j42.5\ \Omega$.
- Shortened by a few per cent it becomes resonant ($X = 0$), close to $70\ \Omega$.
- Half-power beamwidth $78^\circ$; directivity $1.64$.

</div>
</div>

<!--
Clock 0:02 to 0:06 (4 min). 73 ohm is a good match to 75 ohm cable, and tolerable on 50 ohm (Tutorial 2, Problem 2).
-->

---
part: 1
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="45" label="predict" /></div>

<div class="eyebrow">Demo · Half-Wave Dipole · Predict</div>

# Trim the Dipole

<div class="say small" mt-4 mr-32>

A 30 cm wire dipole on the NanoVNA shows a dip in $S_{11}$ near 475 MHz. I cut 1 cm off each arm. The dip will:

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Move down', 'Move up about 7%', 'Move up about 25%', 'Stay put']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

Resonance sits near $\ell = \lambda/2$: $f \approx 0.95\,c/2\ell \approx 475$ MHz for 30 cm. $f \propto 1/\ell$, so 28 cm gives about 510 MHz.

At resonance $Z_{in} \approx 73\ \Omega$, so in 50 Ω the dip bottoms out near $-14$ dB.

</div>
</div>

<!--
Live demo, about 8 minutes, run as predict, observe, explain: vote on Menti (1 min); if 30 to 70 percent are right, two minutes with a neighbour and re-vote; run the demo; a pair who changed their mind explains; click to reveal. Kit: NanoVNA, 30 cm wire dipole on SMA with a ferrite on the cable, side cutters; sweep 300 to 700 MHz. 3 minutes. Point cut ends down. Fallback: a pre-cut 28 cm dipole.
To make room, set the video that follows as pre-lecture viewing and spend less time on it in class.
-->

---
layout: video
part: 1
video: /videos/part6/P6-57-HalfWaveDipole-Blender.mp4
vtitle: The half-wave dipole
---

<div class="eyebrow">Half-Wave Dipole</div>

# Many Short Elements, One Pattern

::right::

<div class="label">Idea</div>

A half-wave dipole carries a standing wave of current, largest at the feed and zero at the ends. Treating it as many short elements, each with its own current and path phase, and adding their fields gives a power pattern sharper than one short element: beamwidth $78^\circ$, input resistance about $73\ \Omega$.

<div class="label">Learning outcome</div>

Build the field of a real antenna by superposing Hertzian dipoles.

<!--
Clock 0:06 to 0:10 (4 min including discussion).
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Directivity and Gain</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Where does the power go,<br><span text="[#E0A82E]">and how much is lost?</span>
</h1>

---
part: 2
glow: right
---

<div class="eyebrow">Directivity and Gain</div>

# Describing Any Antenna

<div class="grid grid-cols-[1.25fr_1fr] gap-8 mt-4">
<div>

**Radiation intensity** (power per steradian): $U = r^2\langle S\rangle$

**Directivity**: the peak compared with an isotropic source of the same total power

$$D = \frac{4\pi U_{max}}{P_{rad}}$$

**Gain** includes losses: $G = e_{rad}D$, with $e_{rad} = \dfrac{R_{rad}}{R_{rad} + R_{loss}}$

**Effective area**: $A_e = \dfrac{G\lambda^2}{4\pi}$

</div>
<div class="compact">

| Antenna | $D$ | dBi | HPBW |
|---|---|---|---|
| Isotropic (reference) | $1$ | $0$ | – |
| Short dipole | $1.5$ | $1.76$ | $90^\circ$ |
| Half-wave dipole | $1.64$ | $2.15$ | $78^\circ$ |

<div class="say small mt-4">

For the short dipole, $U \propto \sin^2\theta$ and $\oint\sin^2\theta\,d\Omega = 8\pi/3$, so $D = 4\pi/(8\pi/3) = 1.5$.

</div>
</div>
</div>

<!--
Clock 0:10 to 0:14 (4 min). EIRP = Pt Gt is the figure that regulators limit.
-->

---
layout: video
part: 2
video: /videos/part6/P6-58-Directivity.mp4
vtitle: Directivity
---

<div class="eyebrow">Directivity and Gain</div>

# Peak Against Average

::right::

<div class="label">Idea</div>

The normalised power pattern of a short dipole is compared with an isotropic antenna radiating the same total power, which would sit at the average level everywhere. The ratio at the peak is the directivity: $1.5$ for the short dipole, $1.64$ for the half-wave dipole. Gain also counts losses: $G = e_{rad}D$.

<div class="label">Learning outcome</div>

Compute directivity from a pattern and distinguish it from gain.

<!--
Clock 0:14 to 0:18 (4 min).
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Arrays</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Two sources,<br><span text="[#E0A82E]">one steerable beam.</span>
</h1>

---
part: 3
glow: left
---

<div class="eyebrow">Arrays</div>

# The Two-Element Array

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

Two identical elements a distance $d$ apart, the second fed with a phase lead $\alpha$. Towards a distant point at angle $\phi$ from the array axis their contributions differ in phase by

$$\psi = kd\cos\phi + \alpha$$

and the total field is the element pattern times the **array factor**

$$|AF| = \left|2\cos\frac{\psi}{2}\right|$$

</div>
<div>

- **Pattern multiplication**: element pattern $\times$ array factor.
- Maxima where $\psi = 0$; nulls where $\psi = \pm\pi$.
- $d = \lambda/2$, $\alpha = 0$: **broadside** beams, nulls along the axis.
- $d = \lambda/2$, $\alpha = \pi$: **endfire**, beams along the axis.
- Changing $\alpha$ electronically swings the beam: a phased array.

</div>
</div>

<!--
Clock 0:18 to 0:21 (3 min).
-->

---
layout: video
part: 3
video: /videos/part6/P6-59-TwoElementArray-Blender.mp4
vtitle: Two-element array
---

<div class="eyebrow">Arrays</div>

# Adding Two Phasors

::right::

<div class="label">Idea</div>

Two equal sources half a wavelength apart, seen from a distant point at angle $\phi$. Each contributes a phasor; their phases differ by $\psi = kd\cos\phi + \alpha$. The length of the sum traces the array factor. Feeding one element with a phase shift swings the beam round.

<div class="label">Learning outcome</div>

Predict the beam and null directions of a two-element array.

<!--
Clock 0:21 to 0:23 (2 min).
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="180" label="click to start" /></div>

<div class="eyebrow">Arrays · Exercise</div>

# Steering the Beam

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

Two elements are $\lambda/2$ apart.

1. With $\alpha = 0$, where are the maxima and nulls?
2. What phase $\alpha$ points the main beam at $\phi = 60^\circ$?

</div>
<div v-click="1">

$kd = \pi$, so $\psi = \pi\cos\phi + \alpha$.

With $\alpha = 0$: maxima at $\psi = 0$, $\phi = 90^\circ$ (broadside); nulls at $\psi = \pm\pi$, $\phi = 0^\circ$ and $180^\circ$.

For a beam at $60^\circ$: $\psi = 0 \Rightarrow \alpha = -\pi\cos60^\circ = -90^\circ$, a $90^\circ$ phase lag on the second element.

</div>
</div>

<!--
Clock 0:23 to 0:27 (4 min).
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · Antennas in EMC</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Microamps on a cable<br><span text="[#E0A82E]">fail the test.</span>
</h1>

---
part: 4
glow: left
---

<div class="eyebrow">Antennas in EMC</div>

# Differential- and Common-Mode Currents

<img :src="'figures/lecture10/cm-dm.svg'" class="fig mt-1" style="height: 230px" alt="Top: a two-wire cable between a source and a load carries differential-mode current, equal and opposite on the two wires; their fields nearly cancel, and the residual grows as f squared times length times spacing. Bottom: a common-mode current flows the same way on both wires and returns through stray capacitance to ground; the fields add, growing as f times length.">

<div class="say small mt-2">

Worst-case far fields of an electrically short two-wire cable of length $L$ and spacing $s$, at distance $d$ (Paul):

</div>

<div class="grid grid-cols-2 gap-10">
<div>

$$|E_D| = 1.32\times10^{-14}\,\frac{|I_D|f^2Ls}{d}$$

</div>
<div>

$$|E_C| = 1.26\times10^{-6}\,\frac{|I_C|fL}{d}$$

</div>
</div>

<!--
Clock 0:27 to 0:31 (4 min). These follow from two Hertzian dipoles with the currents opposite (DM, the image idea of Lecture 7) or in phase (CM).
-->

---
part: 4
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Vote by hand</span><Countdown :seconds="30" label="commit" /></div>

<div class="eyebrow">Antennas in EMC</div>

# Predict: Halving the Wire Spacing

<div class="say small" mt-6>

You move the two conductors of a cable **twice as close together** (halving $s$), without changing $I_D$ or $I_C$. Which radiated field drops by 6 dB?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Differential mode only', 'Common mode only', 'Both modes equally', 'Neither mode']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

Only **differential mode** ($|E_D| \propto s$). Common-mode current flows the same way on both wires, so $|E_C| \propto I_C f L/d$ does **not** depend on $s$—tighter spacing or twisting alone will not cure common-mode radiation.

</div>
</div>

<!--
Clock 0:31 to 0:33 (2 min). Drives home why a ferrite choke or chassis bond is needed for common-mode failures.
-->

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">Demo · Common Mode · Predict</div>

# Clip On a Ferrite

<div class="say small" mt-4 mr-32>

A spectrum analyser 30 cm from a 1 m USB cable powering a noisy board. I clip a ferrite onto the cable. The emission peak falls by about:

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['1 dB', '10 dB', '40 dB']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

Typically 5 to 15 dB from 30 to 300 MHz. The ferrite adds series impedance to the **common-mode** current only; the differential signal current passes untouched.

Common-mode current flows the same way on both wires, so its fields add: microamps on a 1 m cable can fail a test.

</div>
</div>

<!--
Live demo, about 8 minutes, run as predict, observe, explain: vote on Menti (1 min); if 30 to 70 percent are right, two minutes with a neighbour and re-vote; run the demo; a pair who changed their mind explains; click to reveal. Kit: tinySA with a small whip or near-field loop, 1 m USB cable to a DC-DC converter board or a microcontroller with a fast clock, clip-on ferrites. Try the ferrite near the noisy end, then mid-cable.
To make room, set the video that follows as pre-lecture viewing and spend less time on it in class.
-->

---
layout: video
part: 4
video: /videos/part6/P6-60-CommonModeRadiation-Blender.mp4
vtitle: Differential- and common-mode radiation from cables
---

<div class="eyebrow">Antennas in EMC</div>

# Why Common Mode Dominates

::right::

<div class="label">Idea</div>

A cable pair carries the signal as differential-mode current: their far fields almost cancel. A small common-mode current flows the same way on both wires, so their fields add. To just reach a typical limit at 30 MHz (1 m cable, 3 m away) takes about 20 mA of differential-mode current but only about 8 $\mu$A of common-mode current.

<div class="label">Learning outcome</div>

Explain why common-mode currents usually set a product's radiated emissions.

<!--
Clock 0:31 to 0:33 (2 min).
-->

---
part: 4
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="300" label="click to start" /></div>

<div class="eyebrow">Antennas in EMC · Exercise</div>

# Which Current Fails the Test?

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

A 1 m ribbon cable ($s = 1.27$ mm) carries a 30 MHz clock harmonic: $I_D = 20$ mA and a stray $I_C = 20\ \mu$A. The limit is $40$ dB$\mu$V/m at 3 m.

1. Find $|E_D|$ and $|E_C|$ in dB$\mu$V/m.
2. Which dominates?
3. Suggest two fixes.

</div>
<div v-click="1">

$|E_D| = 101\ \mu$V/m $= 40$ dB$\mu$V/m

$|E_C| = 252\ \mu$V/m $= 48$ dB$\mu$V/m

The common-mode current, a thousand times smaller, fails by 8 dB.

Fixes: a ferrite choke on the cable (raises the common-mode impedance), better bonding of the cable screen or ground to the chassis, filtering at the connector, or a shorter cable.

</div>
</div>

<!--
Clock 0:33 to 0:39 (6 min). E_D = 1.32e-14 (0.02)(9e14)(1)(1.27e-3)/3 = 1.01e-4 V/m; E_C = 1.26e-6 (2e-5)(3e7)(1)/3 = 2.52e-4 V/m. At 30 MHz, 3 m is beyond lambda/2pi = 1.6 m, and a 1 m cable is short compared with lambda = 10 m, so the formulas apply.
-->

---
part: 4
glow: left
---

<div class="eyebrow">Antennas in EMC</div>

# The Friis Transmission Equation

<img :src="'figures/lecture10/friis.svg'" class="fig mt-1" style="height: 190px" alt="A transmitting dipole with power P t and gain G t sends out spherical wavefronts; at distance r the power density is P t G t over 4 pi r squared. A receiving dipole with gain G r collects the power falling on its effective area A e = G r lambda squared over 4 pi.">

<div class="grid grid-cols-2 gap-10 mt-2">
<div>

Power density times effective area, in the far field:

$$\frac{P_r}{P_t} = G_tG_r\left(\frac{\lambda}{4\pi r}\right)^2$$

The factor $(4\pi r/\lambda)^2$ is the free-space path loss.

</div>
<div>

**Example**: 1 W at 1 GHz between two half-wave dipoles 10 m apart:

$$P_r = (1.64)^2\left(\frac{0.3}{40\pi}\right)^2\text{W} = 15.3\ \mu\text{W}$$

or $-18.1$ dBm.

</div>
</div>

<!--
Clock 0:39 to 0:43 (4 min). The same equation estimates radiated coupling from an unintended antenna, such as a cable, into a receptor.
-->

---
layout: video
part: 4
video: /videos/part6/P6-61-FriisLink.mp4
vtitle: Friis link budget
---

<div class="eyebrow">Antennas in EMC</div>

# A Link Budget

::right::

<div class="label">Idea</div>

A transmitter spreads its power over an expanding sphere, concentrated by its gain: $S = P_tG_t/4\pi r^2$. A receiving antenna collects the power falling on its effective area $A_e$. Multiplying them gives the Friis equation, then a worked link budget.

<div class="label">Learning outcome</div>

Compute received power, and use the same steps for radiated coupling between equipment.

<!--
Clock 0:43 to 0:47 (4 min including discussion).
-->

---
glow: right
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# Plan a Pre-Compliance Test

<div class="say small" mt-3>Let AI draft a pre-compliance test plan and link budget for an IoT sensor node.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Draft a radiated-emissions pre-compliance test plan for a battery IoT node with a USB cable, using a near-field probe and a tinySA. Then compute a Friis link budget at 868 MHz for 1 km with 14 dBm transmit power.”

</div>
<div class="verify">

**Then verify it**

- Free-space path loss by hand: about 91 dB
- Are the cable and ferrite steps in the plan?
- Compare with the RSSI measurement from class

</div>
</div>

<div class="ai-foot">Copilot is free with your UofG account. Note the tool and the prompt that worked, and add good prompts to the class library.</div>

<!--
2 minutes in class; the task itself is after the lecture. This is close to what a graduate EMC engineer would be asked to draft in week one.
-->

---
glow: right
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

The half-wave dipole: $R_{rad} \approx 73\ \Omega$, $D = 1.64$ (2.15 dBi), beamwidth $78^\circ$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

$D = 4\pi U_{max}/P_{rad}$, $G = e_{rad}D$, $A_e = G\lambda^2/4\pi$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

Arrays: pattern = element $\times$ array factor; the phase $\alpha$ steers the beam.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

Cables radiate mostly through common-mode current; microamps matter. Friis links source to receptor.

</div></div>
</div>

<div class="skills"><b>Skills you used today:</b> diagnosing emissions with a spectrum analyser; trading off a link budget; applying emission limits (FCC, CISPR).</div>

<!--
Clock 0:47 to 0:49.
-->

---
glow: left
---

<div class="eyebrow">The Course in One Slide</div>

# Source, Path, Receptor: Revisited

<div class="grid grid-cols-3 gap-8 mt-8">
<div>

<div class="label">Source</div>

Changing currents: fast edges and harmonics (Lecture 1), radiating as dipoles and through common-mode currents (Lectures 9 and 10).

</div>
<div>

<div class="label">Path</div>

Maxwell's equations (2 and 3), waves in lossless and lossy media (4 and 5), reflection and shielding (6), boundaries (7), matching (8).

</div>
<div>

<div class="label">Receptor</div>

An antenna, intended or not, collecting power over its effective area; reduce the coupling at the source, the path or the receptor.

</div>
</div>

<!--
Clock 0:49 to 0:50.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 10</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Good luck with the labs and the exam</div>

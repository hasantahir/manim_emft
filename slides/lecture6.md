---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 6: Reflection and Shielding'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 6: reflection and transmission of plane waves
  at a boundary; shielding effectiveness as reflection, absorption and re-reflection losses;
  near-field sources and apertures.
  Hasan T Abbas, University of Glasgow.
block: 3
lectureTag: 'ENG3023 · Lecture 6'
parts: ['Reflection', 'Reflection Loss', 'Absorption', 'Real Shields']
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
exportFilename: ENG3023-Lecture-6-Reflection-Shielding
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 · Electromagnetic Compatibility</div>

<h1 class="cv-title">Reflection and <span>Shielding</span></h1>

<div class="cv-sub">Lecture 6: how a sheet of metal stops a wave, and when it does not</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes).
Part 1, reflection at a boundary, 0:02 to 0:14 (P3-28, Predict).
Part 2, shielding effectiveness and reflection loss, 0:14 to 0:24 (P3-29).
Part 3, absorption loss, 0:24 to 0:34 (P3-30, copper exercise).
Part 4, near-field sources and apertures, 0:34 to 0:48 (P3-31, P3-32).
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

**1.** Skin depth of copper at 1 MHz?

<div v-click="1" class="ans">

$\delta = 1/\sqrt{\pi f\mu_0\sigma} \approx 66\ \mu$m.

</div>
</div>
<div class="try">

**2.** How many decibels is one neper?

<div v-click="1" class="ans">

1 Np $= 8.686$ dB.

</div>
</div>
</div>
<div>

<div class="label">Common questions</div>

- Why does loss make $\eta$ complex? *$\vec{E}$ and $\vec{H}$ fall out of phase when conduction current flows.*
- Good conductor or full expressions? *Compute $\sigma/\omega\varepsilon$ first: much greater than 1, good conductor.*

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

# Why Shield?

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-start">
<div>

A shield is a conducting barrier inserted into the **radiated** coupling path—both to contain emissions and to protect susceptible circuits:

$$SE = 20\log_{10}\frac{|E_i|}{|E_t|}\ \text{dB}$$

Every $20\ \text{dB}$ is a factor of ten reduction in field strength.

</div>
<div>
<div class="try" text-base>

**Today's problem:** A laptop enclosure is $1\ \text{mm}$ aluminium—which theoretically provides well over $100\ \text{dB}$ of attenuation at $1\ \text{GHz}$—yet the unit fails radiated-emissions testing. **Where is the field escaping?**

</div>
<div class="say small" mt-5>

Today we build $SE$ from <span class="mark">impedance mismatch</span> and <span class="mark">skin depth</span>—and see why apertures dominate.

</div>
</div>
</div>

<!--
Clock 0:03 to 0:05 (2 min). Link back to Lecture 1 (source, path, receptor) and introduce the enclosure-seam problem.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Reflection</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
A change of impedance<br><span text="[#E0A82E]">sends a wave back.</span>
</h1>

---
part: 1
glow: left
---

<div class="eyebrow">Reflection</div>

# Normal Incidence at a Boundary

<img :src="'figures/lecture6/reflection.svg'" class="fig mt-2" style="height: 235px" alt="A plane wave in medium 1 with impedance eta 1 meets the boundary z = 0 with medium 2 of impedance eta 2. The incident wave, grey, travels right; a reflected wave, gold, travels back with amplitude Gamma E_i0; a transmitted wave, teal, continues with amplitude tau E_i0. Each wave carries a red E arrow and a blue H arrow.">

<div class="grid grid-cols-2 gap-10 mt-2">
<div>

Tangential $\vec{E}$ and $\vec{H}$ are continuous at $z = 0$:

$$E_{i0} + E_{r0} = E_{t0},\qquad \frac{E_{i0} - E_{r0}}{\eta_1} = \frac{E_{t0}}{\eta_2}$$

</div>
<div>

$$\Gamma = \frac{E_{r0}}{E_{i0}} = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}$$

$$\tau = \frac{E_{t0}}{E_{i0}} = \frac{2\eta_2}{\eta_2 + \eta_1} = 1 + \Gamma$$

</div>
</div>

<!--
Clock 0:02 to 0:06 (4 min). The reflected H reverses relative to E so that the reflected power flows back.
-->

---
layout: video
part: 1
video: /videos/part3/P3-28-ReflectionBoundary.mp4
vtitle: Reflection at a boundary
---

<div class="eyebrow">Reflection</div>

# Incident Plus Reflected

::right::

<div class="label">Idea</div>

A wave in air ($\eta_1 = 377\ \Omega$) meets, in turn, a matched medium, a dielectric with $\varepsilon_r = 4$ and a perfect conductor. The sum of incident and reflected waves develops a standing-wave envelope that grows with $|\Gamma|$.

<div class="label">Learning outcome</div>

Predict $\Gamma$ and $\tau$ from the two impedances, and recognise the same algebra as $\Gamma = (Z_L - Z_0)/(Z_L + Z_0)$ in the labs.

<!--
Clock 0:06 to 0:08 (2 min).
-->

---
part: 1
glow: right
---

<div class="eyebrow">Reflection</div>

# Special Cases

<div class="compact mt-4">

| Case | Impedances | $\Gamma$ | What happens |
|---|---|---|---|
| Matched media | $\eta_2 = \eta_1$ | $0$ | No reflection; all power transmitted |
| Lower impedance | $\eta_2 < \eta_1$ | negative | Partial reflection with phase reversal |
| Higher impedance | $\eta_2 > \eta_1$ | positive | Partial reflection, in phase |
| Perfect conductor | $\eta_2 = 0$ | $-1$ | Total reflection; pure standing wave |

</div>

<div class="grid grid-cols-2 gap-10 mt-4">
<div class="say small">

Reflected power fraction: $|\Gamma|^2$. Transmitted fraction: $1 - |\Gamma|^2$.

</div>
<div class="say small">

A metal has $|\eta| \ll 377\ \Omega$, so it sits very close to the last row.

</div>
</div>

<div class="lab">

<b>Labs 2 &amp; 3 connection (Transmission line &amp; step response):</b> replace $\eta_1, \eta_2$ by $Z_0, Z_L$ to get the line reflection coefficient $\Gamma = (Z_L - Z_0)/(Z_L + Z_0)$ that sets VNA $S_{11}$ and step reflections.

</div>

<!--
Clock 0:08 to 0:11 (3 min).
-->

---
part: 1
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Vote by hand</span><Countdown :seconds="45" label="commit" /></div>

<div class="eyebrow">Reflection</div>

# Predict: Air onto Glass

<div class="say small" mt-6>

A plane wave in air hits a lossless dielectric with $\varepsilon_r = 4$, $\mu_r = 1$, at normal incidence. What fraction of the incident power is reflected?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :options="['1/3', '1/9', '4/9', '2/3']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

$\eta_2 = 377/\sqrt{4} = 188.5\ \Omega$

$\Gamma = \dfrac{188.5 - 377}{188.5 + 377} = -\dfrac{1}{3}$, $\tau = \dfrac{2}{3}$

Reflected power $|\Gamma|^2 = 1/9 \approx 11\%$; the other $89\%$ enters the glass.

</div>
</div>

<!--
Clock 0:11 to 0:14 (3 min). The usual slip is to answer 1/3: Gamma is a field ratio.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Reflection Loss</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Three hundred ohms<br><span text="[#E0A82E]">against milliohms.</span>
</h1>

---
part: 2
glow: right
---

<div class="eyebrow">Reflection Loss</div>

# Shielding Effectiveness

<div class="grid grid-cols-[1.15fr_1fr] gap-8 mt-2 items-center">
  <img :src="'figures/lecture6/shield.svg'" class="fig" style="height: 250px" alt="A metal shield of thickness t and impedance eta s in air. The incident wave is mostly reflected at the first face (R). The part that enters decays as e to the minus z over delta across the thickness (A). Inside, the wave bounces between the two faces (B). A small transmitted wave leaves the far side.">
  <div>

For a solid shield of thickness $t$:

$$SE = R + A + B\ \ \text{dB}$$

- $R$: **reflection loss** at the two faces,
- $A$: **absorption loss** inside the metal,
- $B$: correction for **re-reflections** inside (negative; matters only when the shield is thin).

</div>
</div>

<!--
Clock 0:14 to 0:16 (2 min).
-->

---
part: 2
glow: left
---

<div class="eyebrow">Reflection Loss</div>

# Two Faces, Two Mismatches

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

Air to metal, then metal to air, with $|\eta_s| \ll \eta_0$:

$$\tau_1 = \frac{2\eta_s}{\eta_0 + \eta_s} \approx \frac{2\eta_s}{\eta_0},\qquad \tau_2 = \frac{2\eta_0}{\eta_0 + \eta_s} \approx 2$$

Together the faces pass $\tau_1\tau_2 \approx 4\eta_s/\eta_0$:

$$R = 20\log_{10}\frac{\eta_0}{4|\eta_s|}\ \text{dB}$$

</div>
<div>

For copper at 1 MHz (Lecture 5):

$$|\eta_s| = \sqrt{\frac{\omega\mu}{\sigma}} = 0.37\ \text{m}\Omega$$

$$R = 20\log_{10}\frac{377}{4(3.69\times10^{-4})} \approx 108\ \text{dB}$$

<p class="say small" mt-4>

Since $|\eta_s| \propto \sqrt{f}$, $R$ falls by $10$ dB per decade of frequency.

</p>

</div>
</div>

<!--
Clock 0:16 to 0:21 (5 min).
-->

---
layout: video
part: 2
video: /videos/part3/P3-29-ReflectionLoss.mp4
vtitle: Reflection loss
---

<div class="eyebrow">Reflection Loss</div>

# Normal Incidence on a Copper Sheet

::right::

<div class="label">Idea</div>

At the first face $\Gamma \approx -1$: nearly everything reflects and only $\tau_1 \approx 2\eta_s/\eta_0$ of the field enters. At the second face the field doubles. Together the faces pass $4\eta_s/\eta_0$, the reflection loss $R$.

<div class="label">Learning outcome</div>

Explain why a thin metal sheet still reflects a plane wave strongly, and compute $R$.

<!--
Clock 0:21 to 0:24 (3 min).
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Absorption</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Each skin depth<br><span text="[#E0A82E]">costs 8.7 dB.</span>
</h1>

---
part: 3
glow: right
---

<div class="eyebrow">Absorption</div>

# Absorption and Re-reflection Losses

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

The field that enters decays as $e^{-z/\delta}$ across the thickness $t$:

$$A = 20\log_{10}e^{t/\delta} = 8.686\,\frac{t}{\delta}\ \text{dB}$$

- grows linearly with thickness,
- grows as $\sqrt{f}$ through $\delta$,
- independent of the wave impedance of the source.

</div>
<div>

The wave inside bounces between the faces:

$$B = 20\log_{10}\left|1 - q^2 e^{-2\gamma t}\right|,\qquad q = \frac{\eta_0 - \eta_s}{\eta_0 + \eta_s}$$

- $B \le 0$: the re-reflections leak extra energy out,
- negligible once $A \gtrsim 10$ dB ($t$ above about one skin depth),
- important for thin shields at low frequency.

</div>
</div>

<!--
Clock 0:24 to 0:27 (3 min).
-->

---
layout: video
part: 3
video: /videos/part3/P3-30-AbsorptionLoss.mp4
vtitle: Absorption loss
---

<div class="eyebrow">Absorption</div>

# A Straight Line in Decibels

::right::

<div class="label">Idea</div>

The field crossing a metal sheet decays as $e^{-z/\delta}$; plotted in decibels this is a straight line falling $8.7$ dB per skin depth. The example is copper at 1 MHz, $t = 0.5$ mm.

<div class="label">Learning outcome</div>

Compute $A$ from the thickness in skin depths.

<!--
Clock 0:27 to 0:29 (2 min).
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">Absorption · Exercise</div>

# A 0.5 mm Copper Shield at 1 MHz

<div class="grid grid-cols-2 gap-12 mt-4">
<div>

A plane wave meets a copper sheet, $t = 0.5$ mm, $\sigma = 5.8\times10^7$ S/m, at 1 MHz. Find

1. $\delta$ and $t/\delta$,
2. $A$,
3. $R$,
4. $SE$.

</div>
<div v-click="1">

$\delta = 1/\sqrt{\pi f\mu_0\sigma} = 66\ \mu$m, so $t = 7.6\,\delta$

$A = 8.686 \times 7.6 \approx 66$ dB

$R \approx 108$ dB (previous slide); $B \approx 0$ since $A \gg 10$ dB

$SE \approx 108 + 66 = 174$ dB

</div>
</div>

<!--
Clock 0:29 to 0:34 (5 min). 174 dB is a theoretical figure for a seamless sheet: real enclosures reach nowhere near it, which motivates Part 4.
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · Real Shields</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Near fields and holes<br><span text="[#E0A82E]">set the limit.</span>
</h1>

---
part: 4
glow: right
---

<div class="eyebrow">Real Shields</div>

# Wave Impedance Near a Source

<div class="grid grid-cols-[1.15fr_1fr] gap-8 mt-2 items-center">
  <img :src="'figures/lecture6/wave-impedance.svg'" class="fig" style="height: 290px" alt="Log-log plot of wave impedance magnitude against distance r over lambda. For an electric source, red, the impedance falls from about 6000 ohms at r = 0.01 lambda to 377 ohms at r = lambda over 2 pi; for a magnetic source, blue, it rises from about 24 ohms to 377 ohms. Beyond lambda over 2 pi both equal 377 ohms: the far field is a plane wave.">
  <div>

Close to a source ($r < \lambda/2\pi$) the ratio $|E|/|H|$ is not $377\ \Omega$. Replace $\eta_0$ by the wave impedance $Z_w$:

$$R = 20\log_{10}\frac{|Z_w|}{4|\eta_s|}$$

- **electric** source (high $Z_w$): $R$ is larger,
- **magnetic** source, e.g. a transformer or loop: $Z_w \approx \omega\mu_0 r$ is small, so $R$ collapses.

</div>
</div>

<!--
Clock 0:34 to 0:37 (3 min). Antennas lecture returns to near and far fields.
-->

---
layout: video
part: 4
video: /videos/part3/P3-31-ShieldingEffectiveness.mp4
vtitle: Shielding effectiveness against frequency
---

<div class="eyebrow">Real Shields</div>

# $SE = R + A + B$ Across Frequency

::right::

<div class="label">Idea</div>

Stacked $R$, $A$ and $B$ for 0.5 mm copper from 100 Hz to 1 MHz, first for a plane wave, then for a magnetic source 10 cm away. For the plane wave $R$ carries the shield everywhere; near a magnetic source it collapses at low frequency.

<div class="label">Learning outcome</div>

Identify which loss term dominates for a given source and frequency.

<!--
Clock 0:37 to 0:39 (2 min).
-->

---
part: 4
glow: left
---

<div class="eyebrow">Real Shields</div>

# Magnetic Sources at Low Frequency

<img :src="'figures/lecture6/se-plot.svg'" class="fig mt-2" style="height: 230px" alt="Shielding effectiveness of 0.5 mm copper from 100 Hz to 1 MHz. The plane-wave reflection loss falls from 148 to 108 dB; the magnetic-source reflection loss rises from 15 to 55 dB; absorption rises from under 1 dB to 66 dB. Plane-wave SE stays about 135 dB then climbs to 174 dB; magnetic-source SE rises from 6 dB at 100 Hz to 120 dB at 1 MHz.">

<div class="grid grid-cols-2 gap-10 mt-2">
<div class="say small">

At 100 Hz, 10 cm from a magnetic source, this sheet gives only about $6$ dB: $R$ is small and $A$ is tiny because $\delta \approx 6.6$ mm $> t$.

</div>
<div class="say small">

The remedy is to raise $A$: thicker metal, or high-permeability material (steel, mu-metal) that shrinks $\delta$ through $\mu$.

</div>
</div>

<!--
Clock 0:39 to 0:42 (3 min).
-->

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">Demo · Apertures · Predict</div>

# Short Slot or Long Slot?

<div class="say small" mt-4 mr-32>

A 2.4 GHz Bluetooth beacon sits inside a metallic enclosure while a receiver outside reads its signal strength. Which aperture in the lid leaks more?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['A 1 cm slot', 'A 6 cm slot', 'The same: both are only 3 mm wide']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

A slot behaves as a slot antenna, resonant near $\ell = \lambda/2$ ($\lambda = 12.5$ cm):

1 cm: $SE \approx 20\log_{10}(12.5/2) \approx 16$ dB

6 cm: $SE \approx 0.4$ dB, no shield at all.

Length, not area, sets the leakage.

</div>
</div>

<!--
Live demo, about 8 minutes, run as predict, observe, explain: vote on Menti (1 min); if 30 to 70 percent are right, two minutes with a neighbour and re-vote; run the demo; a pair who changed their mind explains; click to reveal. Kit: metal tin with a 6 cm x 3 mm slot in the lid covered with conductive copper tape; battery ESP32 advertising over BLE inside; phone with a BLE scanner app (for example nRF Connect) on the visualiser. Peel the tape to open 1 cm, then 6 cm. File the cut edges.
To make room, set the video that follows as pre-lecture viewing and spend less time on it in class.
-->

---
layout: video
part: 4
video: /videos/part3/P3-32-SlotLeakage-Blender.mp4
vtitle: Slot leakage
---

<div class="eyebrow">Real Shields</div>

# A Slot Acts as an Antenna

::right::

<div class="label">Idea</div>

Currents induced on the shield must flow around a slot of length $l$, and the slot re-radiates on the far side. As $l$ approaches $\lambda/2$ the leakage rises sharply and the shielding vanishes.

<div class="label">Learning outcome</div>

Estimate aperture leakage with $SE \approx 20\log_{10}(\lambda/2l)$.

<!--
Clock 0:42 to 0:44 (2 min).
-->

---
part: 4
glow: right
clicks: 1
---

<div class="eyebrow">Real Shields</div>

# Apertures Limit Real Enclosures

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

For a slot of longest dimension $l < \lambda/2$:

$$SE \approx 20\log_{10}\frac{\lambda}{2l}\ \text{dB}$$

- At 1 GHz ($\lambda = 30$ cm) a 15 cm slot gives $0$ dB.
- $l = \lambda/20$ keeps $20$ dB.
- Seams, ventilation holes, displays and cable entries are all apertures; the **longest** dimension sets the leakage, not the area.
- A cable passing through a hole carries currents straight through the shield.

</div>
<div>

<div class="label">Quick check</div>

A product must keep 20 dB of shielding up to 3 GHz. What is the longest allowed seam?

<div v-click="1" class="say small mt-4">

$\lambda = c/f = 10$ cm, so $l \le \lambda/20 = 5$ mm. Hence many small holes instead of one long slot, conductive gaskets along seams, and filtered or bonded cable entries.

</div>
</div>
</div>

<!--
Clock 0:44 to 0:48 (4 min).
-->

---
part: 4
glow: right
---

<div class="eyebrow">Back to the Problem</div>

# The Seams, Not the Metal

<div class="mt-6" text-lg>

A 10 cm ventilation slot or seam at 1 GHz ($\lambda = 30$ cm):

$SE \approx 20\log_{10}\dfrac{\lambda}{2\ell} = 20\log_{10}\dfrac{30}{20} \approx 3.5$ dB

The weakest opening sets the shielding. Keep every opening below $\lambda/20 = 1.5$ cm, or use many small holes, gaskets and conductive tape.

</div>

<!--
2 minutes. Ties to the slot-leakage video.
-->

---
part: 4
glow: bottom
---

<div class="eyebrow">Explore · Live notebook</div>

# Build a Shielding Budget

<Notebook name="l6_shielding_budget" title="Shielding effectiveness R + A + B with a slot" />

<!--
3 to 5 minutes. Aluminium 0.5 mm, plane wave: A overtakes R near 4 MHz. Switch to a magnetic source at 10 cm: R collapses at low frequency; switch to steel to show mu doing the work through A. Then add a 50 mm slot and move the readout to 1 GHz and 2.4 GHz: the slot sets the shielding.
Click into the notebook to use it; PageDown/PageUp still change slides, Escape returns focus to the deck. Python starts one slide ahead; the first load needs internet (about 10 s). Offline fallback: marimo run notebooks/l6_shielding_budget.py on the lecture PC.
-->

---
part: 4
glow: right
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# Draft a Shielding Budget

<div class="say small" mt-3>Let AI draft a shielding budget for a laptop case with ventilation slots.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Draft a shielding effectiveness budget at 2.4 GHz for a 1 mm aluminium laptop enclosure with a 30 mm ventilation slot. Show absorption, reflection and the slot leakage separately, with assumptions listed.”

</div>
<div class="verify">

**Then verify it**

- Check R and A by hand with the formulas from today
- Is the slot a half wavelength? (6.25 cm at 2.4 GHz)
- Which term dominates, and is that plausible?

</div>
</div>

<div class="ai-foot">Copilot is available with your UofG account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
2 minutes in class; the task itself is after the lecture. Expect the AI to over-rate the metal and under-rate the slot; the slot usually decides it.
-->

---
part: 4
glow: left
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

$\Gamma = (\eta_2 - \eta_1)/(\eta_2 + \eta_1)$ and $\tau = 1 + \Gamma$; reflected power is $|\Gamma|^2$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

$SE = R + A + B$, with $R = 20\log_{10}(|Z_w|/4|\eta_s|)$ and $A = 8.686\,t/\delta$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

Plane waves and electric fields are easy to shield; low-frequency magnetic fields need thick or high-$\mu$ material.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

Apertures, not the metal, usually limit a real enclosure: keep $l < \lambda/20$.

</div></div>
</div>

<p class="say small" mt-6>Next: a tutorial on plane waves, losses and shielding.</p>

<div class="skills"><b>Skills you used today:</b> building an estimate from parts (R + A + B); finding the weakest link in a design; checking shielding estimates by order of magnitude.</div>

<!--
Clock 0:48 to 0:50.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 6</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Tutorial 1, plane waves and shielding</div>

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

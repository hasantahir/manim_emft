---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Tutorial 1: Plane Waves, Losses and Shielding'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Tutorial 1: worked problems on plane waves in
  lossless and lossy media, skin depth, reflection and shielding effectiveness.
  Hasan T Abbas, University of Glasgow.
block: 3
lectureTag: 'ENG3023 · Tutorial 1'
parts: ['Lossless Media', 'Lossy Media', 'Reflection', 'Shielding']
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
exportFilename: ENG3023-Tutorial-1-Plane-Waves-Shielding
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 · Electromagnetic Compatibility</div>

<h1 class="cv-title">Tutorial 1: <span>Waves and Shields</span></h1>

<div class="cv-sub">Worked problems for Lectures 4 to 6</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes). Students work in pairs; each problem has a timer, then the answer is revealed with a click.
Part 1, lossless media, 0:02 to 0:14 (Problems 1 to 3).
Part 2, lossy media, 0:14 to 0:27 (Problems 4 to 6).
Part 3, reflection, 0:27 to 0:35 (Problem 7).
Part 4, shielding, 0:35 to 0:48 (Problems 8 and 9).
Close, 0:48 to 0:50.
-->

---
glow: right
---

<div class="eyebrow">Toolkit</div>

# The Results You Need

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

**Lossless** ($\sigma = 0$)

$$\beta = \omega\sqrt{\mu\varepsilon},\quad u_p = \frac{\omega}{\beta},\quad \lambda = \frac{2\pi}{\beta},\quad \eta = \sqrt{\frac{\mu}{\varepsilon}} = \frac{120\pi}{\sqrt{\varepsilon_r}}\ \Omega$$

**Good conductor** ($\sigma/\omega\varepsilon \gg 1$)

$$\alpha = \beta = \frac{1}{\delta} = \sqrt{\pi f\mu\sigma},\qquad \eta = \sqrt{\frac{\omega\mu}{\sigma}}\angle45^\circ$$

</div>
<div>

**Boundary** (normal incidence)

$$\Gamma = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1},\qquad \tau = 1 + \Gamma$$

**Shielding**

$$SE = R + A + B,\quad R = 20\log_{10}\frac{|Z_w|}{4|\eta_s|},\quad A = 8.686\,\frac{t}{\delta}$$

$$SE_{\text{slot}} \approx 20\log_{10}\frac{\lambda}{2l}$$

</div>
</div>

<!--
Clock 0:01 to 0:02. Use c = 3e8 m/s and 120 pi ohm throughout.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Lossless Media</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Impedance, speed<br><span text="[#E0A82E]">and wavelength.</span>
</h1>

---
part: 1
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">Lossless Media · Problem 1</div>

# Board and Chip Materials at 1 GHz

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

Find $\eta$, $\beta$, $u_p$ and $\lambda$ for a uniform plane wave at 1 GHz in

1. glass-epoxy ($\varepsilon_r = 4.7$, $\mu_r = 1$), used for printed circuit boards,
2. silicon ($\varepsilon_r = 12$, $\mu_r = 1$), used for integrated circuits.

</div>
<div v-click="1" class="compact mt-8">

| | $\eta$ ($\Omega$) | $\beta$ (rad/m) | $u_p$ (m/s) | $\lambda$ |
|---|---|---|---|---|
| Glass-epoxy | 173.9 | 45.41 | $1.38\times10^8$ | 13.8 cm |
| Silicon | 109 | 72.55 | $8.66\times10^7$ | 8.66 cm |

<div class="say small mt-4">

Each quantity scales with $\sqrt{\varepsilon_r}$: $\eta$ and $u_p$ divide by it, $\beta$ multiplies by it. A 1 GHz signal on a board has a wavelength of only 14 cm.

</div>
</div>
</div>

<!--
Clock 0:02 to 0:06.
-->

---
part: 1
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="180" label="click to start" /></div>

<div class="eyebrow">Lossless Media · Problem 2</div>

# Phasor and Time-Domain Forms

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

Write the phasor and time-domain forms of <span class="efield">$\vec{E}$</span> and <span class="hfield">$\vec{H}$</span> for a 1 GHz uniform plane wave travelling in the $+z$ direction in a large block of silicon, with $\vec{E}$ along $x$ and amplitude $E_m^+$.

</div>
<div v-click="1">

$$\tilde{E}_x = E_m^+\,e^{-j72.55z}\ \text{V/m},\qquad \tilde{H}_y = \frac{E_m^+}{109}\,e^{-j72.55z}\ \text{A/m}$$

$$E_x = E_m^+\cos(6.28\times10^9\,t - 72.55z)\ \text{V/m}$$

$$H_y = \frac{E_m^+}{109}\cos(6.28\times10^9\,t - 72.55z)\ \text{A/m}$$

<div class="say small">

$\vec{E}\times\vec{H}$ is along $\hat{x}\times\hat{y} = \hat{z}$, the direction of travel.

</div>
</div>
</div>

<!--
Clock 0:06 to 0:09.
-->

---
part: 1
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">Lossless Media · Problem 3</div>

# A Backward Wave in Teflon

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

A 500 kHz uniform plane wave travels in Teflon ($\varepsilon_r = 2.1$, $\mu_r = 1$). <span class="efield">$\vec{E}$</span> is along $x$, but the wave travels in the **$-z$** direction.

Find $\eta$, $\beta$, $u_p$ and $\lambda$, and write $E_x$ and $H_y$ in the time domain.

</div>
<div v-click="1">

$\eta = 260\ \Omega$, $\beta = 1.52\times10^{-2}$ rad/m, $u_p = 2.07\times10^8$ m/s, $\lambda = 414$ m

$$E_x = E_m^-\cos(3.14\times10^6\,t + 1.52\times10^{-2}z)\ \text{V/m}$$

$$H_y = -\frac{E_m^-}{260}\cos(3.14\times10^6\,t + 1.52\times10^{-2}z)\ \text{A/m}$$

<div class="say small">

The minus sign on $H_y$ makes $\vec{E}\times\vec{H}$ point along $-z$.

</div>
</div>
</div>

<!--
Clock 0:09 to 0:14. The sign of H is the most common error in this problem.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Lossy Media</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Classify first,<br><span text="[#E0A82E]">then approximate.</span>
</h1>

---
part: 2
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="300" label="click to start" /></div>

<div class="eyebrow">Lossy Media · Problem 4</div>

# Copper and Seawater at 1 MHz

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

Find the intrinsic impedance, the velocity of propagation and the wavelength at 1 MHz in

1. copper ($\sigma = 5.8\times10^7$ S/m, $\varepsilon_r = 1$, $\mu_r = 1$),
2. seawater ($\sigma = 4$ S/m, $\varepsilon_r = 81$, $\mu_r = 1$).

Check the class of each medium first.

</div>
<div v-click="1">

Copper: $\sigma/\omega\varepsilon \approx 10^{12}$, a good conductor.

$\eta = 3.69\times10^{-4}\angle45^\circ\ \Omega$, $u_p = 416$ m/s, $\lambda = 4.16\times10^{-4}$ m

Seawater: $\sigma/\omega\varepsilon \approx 890$, also a good conductor.

$\eta = 1.4\angle45^\circ\ \Omega$, $u_p = 1.58\times10^6$ m/s, $\lambda = 1.58$ m

<div class="say small">

Compare $3\times10^8$ m/s in air: inside a conductor the wave crawls.

</div>
</div>
</div>

<!--
Clock 0:14 to 0:19.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">Lossy Media · Problem 5</div>

# Is 1 mm of Aluminium Thick?

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

An enclosure wall is 1 mm of aluminium ($\sigma = 3.82\times10^7$ S/m, $\mu_r = 1$). Find the skin depth and the absorption loss $A$ at

1. 50 Hz,
2. 1 kHz,
3. 1 MHz.

</div>
<div v-click="1" class="compact mt-8">

| $f$ | $\delta$ | $t/\delta$ | $A$ (dB) |
|---|---|---|---|
| 50 Hz | 11.5 mm | 0.087 | 0.75 |
| 1 kHz | 2.58 mm | 0.39 | 3.4 |
| 1 MHz | 81.5 $\mu$m | 12.3 | 107 |

<div class="say small mt-4">

The same wall is transparent to mains-frequency fields and nearly opaque at 1 MHz. "Thick" only means something in skin depths.

</div>
</div>
</div>

<!--
Clock 0:19 to 0:23.
-->

---
part: 2
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">Lossy Media · Problem 6</div>

# Water at 3 GHz

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

Distilled water at 3 GHz has $\varepsilon_r = 76.7$ and $\tan\theta = 0.157$.

1. Which class of medium is it?
2. Estimate $\alpha$ using $\alpha \approx \tfrac{1}{2}\beta\tan\theta$.
3. Over what distance does the field fall to $1/e$? How many dB per centimetre is that?

</div>
<div v-click="1">

$0.01 < 0.157 < 100$: a lossy medium, though still dielectric-like.

$\beta = \omega\sqrt{\mu_0\varepsilon} = 551$ rad/m, so $\alpha \approx \tfrac{1}{2}(551)(0.157) = 43$ Np/m

The exact formula gives $43.1$ Np/m: the estimate is within $0.5\%$.

$1/\alpha = 2.3$ cm, and $8.686\,\alpha = 3.7$ dB/cm

<div class="say small">

This is why microwave ovens, at a nearby 2.45 GHz, heat the outer few centimetres of food.

</div>
</div>
</div>

<!--
Clock 0:23 to 0:27. Data from the standard table of dielectric constants and loss tangents (distilled water, 3 GHz).
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Reflection</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Mismatch<br><span text="[#E0A82E]">is the shield.</span>
</h1>

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">Reflection · Problem 7</div>

# 1 MHz Wave on Seawater

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

A 1 MHz plane wave in air strikes a calm sea at normal incidence. Using $\eta_{\text{sea}} = 1.4\angle45^\circ\ \Omega$ from Problem 4, find

1. $\Gamma$ and $\tau$,
2. the fraction of the incident power that enters the sea.

</div>
<div v-click="1">

$$\Gamma = \frac{1.4\angle45^\circ - 377}{1.4\angle45^\circ + 377} = 0.995\angle179.7^\circ$$

$\tau = 1 + \Gamma \approx 7.4\times10^{-3}\angle45^\circ$

Power entering: $1 - |\Gamma|^2 \approx 1\%$

<div class="lab">

<b>Labs 2 &amp; 3 connection:</b> the exact same algebra $\Gamma = (Z_L - Z_0)/(Z_L + Z_0)$ governs a near short circuit on a transmission line: total reflection with a $180^\circ$ phase reversal.

</div>
</div>
</div>

<!--
Clock 0:27 to 0:35. Combine with the 80 dB depth table from Lecture 5: about 1 percent of the power enters, and then decays within a few metres.
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · Shielding</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Solid metal attenuates strongly;<br><span text="[#E0A82E]">apertures set the limit.</span>
</h1>

---
part: 4
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="300" label="click to start" /></div>

<div class="eyebrow">Shielding · Problem 8</div>

# An Aluminium Enclosure

<div class="grid grid-cols-[1fr_1.1fr] gap-8 mt-2">
<div>

<img :src="'figures/tutorial1/enclosure.svg'" class="fig" style="height: 160px" alt="A box of 1 mm aluminium with a 10 cm slot in its front face, illuminated by a plane wave between 1 MHz and 1 GHz.">

For the 1 mm aluminium wall of Problem 5, at 1 MHz and with a plane wave, find

1. $|\eta_s|$ and $R$,
2. $SE$ of the solid wall.

</div>
<div v-click="1">

$|\eta_s| = \sqrt{\omega\mu_0/\sigma} = 4.55\times10^{-4}\ \Omega$

$R = 20\log_{10}\dfrac{377}{4(4.55\times10^{-4})} = 106$ dB

$A = 107$ dB (Problem 5), $B \approx 0$

$SE \approx 213$ dB

<div class="say small">

Far beyond any instrument's range: on paper the wall is perfect.

</div>
</div>
</div>

<!--
Clock 0:35 to 0:40.
-->

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">Shielding · Problem 9</div>

# Now Add the Slot

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

The enclosure has a 10 cm ventilation slot.

1. Estimate the $SE$ of the slot at 1 GHz.
2. How long may the slot be for 20 dB at 1 GHz?
3. Suggest how to keep the airflow.

</div>
<div v-click="1">

$\lambda = 30$ cm: $SE \approx 20\log_{10}\dfrac{30}{2(10)} = 3.5$ dB

For 20 dB: $\lambda/2l = 10$, so $l = 1.5$ cm

Replace the slot with an array of small holes, each under 1.5 cm across; many holes reduce the $SE$ somewhat, but far less than one long slot.

<div class="say small">

From 213 dB on paper to 3.5 dB in practice: the aperture sets the shielding.

</div>
</div>
</div>

<!--
Clock 0:40 to 0:48.
-->

---
part: 4
glow: bottom
---

<div class="eyebrow">Explore · Live notebook</div>

# Check It in the Notebook

<Notebook name="l6_shielding_budget" params="t=1000&slot=100&f=1e9" poster="l6_shielding_budget-t1" title="Shielding budget for the aluminium enclosure" />

<!--
Preset to Problems 5 and 6: 1 mm aluminium, 10 cm slot, readout at 1 GHz. Students check their hand answers: about 213 dB for the solid wall at 1 MHz, about 3.5 dB with the slot at 1 GHz. Then find the slot length for 20 dB.
Click into the notebook to use it; PageDown/PageUp still change slides, Escape returns focus to the deck. Python starts one slide ahead; the first load needs internet (about 10 s). Offline fallback: marimo run notebooks/l6_shielding_budget.py on the lecture PC.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Summary</div>

# Problem-Solving Checklist

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

Classify the medium with $\sigma/\omega\varepsilon$ before choosing a formula.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

Check directions: $\vec{E}\times\vec{H}$ must point along the direction of travel.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

$\Gamma$ is a field ratio; power goes as $|\Gamma|^2$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

Measure thickness in skin depths and apertures in wavelengths.

</div></div>
</div>

<div class="skills"><b>Skills you used today:</b> structured problem solving; checking an answer by a second method; explaining your reasoning to a peer.</div>

<!--
Clock 0:48 to 0:50.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Tutorial 1</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: boundary value problems</div>

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

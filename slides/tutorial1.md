---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Tutorial 1: Plane waves, losses and shielding'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Tutorial 1: worked problems on plane waves in
  lossless and lossy media, skin depth, reflection and shielding effectiveness.
  Hasan T Abbas, University of Glasgow.
block: 3
parts: ['Lossless media', 'Lossy media', 'Reflection', 'Shielding']
topics:
  - ["Problem 1: board and chip materials at 1 GHz", "Problem 2: phasor and time-domain forms", "Problem 3: a backward wave in Teflon"]
  - ["Problem 4: copper and seawater at 1 MHz", "Problem 5: aluminium wall at three frequencies", "Problem 6: water at 3 GHz"]
  - ["Problem 7: 1 MHz wave on seawater"]
  - ["Problem 8: an aluminium enclosure", "Problem 9: enclosure with a ventilation slot"]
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
exportFilename: ENG3023-Tutorial-1-Plane-Waves-Shielding
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Tutorial 1: Plane waves and shielding</h1>

<div class="cv-sub">Worked problems for Lectures 4 to 6</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering, University of Glasgow</div>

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

# Equations for this tutorial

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
part: 1
colour: yellow
chrome: false
---

# Lossless media

<!--
Section slide, a few seconds.
-->

---
part: 1
glow: left
clicks: 1
class: task
---

<div class="task-note">Problem 1 · In pairs, about 4 minutes</div>

# Board and chip materials at 1 GHz

<div class="grid grid-cols-[460px_1fr] gap-8 mt-2 items-start">
<LiveT1 name="materials" :step="$clicks" :height="350" alt="A 1 GHz wave in air, with a wavelength of 30 centimetres. After the click the same wave runs through a block of glass-epoxy, where its wavelength is 13.8 centimetres, and through a block of silicon, where it is 8.7 centimetres." />
<div>

Find $\eta$, $\beta$, $u_p$ and $\lambda$ for a uniform plane wave at 1 GHz in

1. glass-epoxy ($\varepsilon_r = 4.7$, $\mu_r = 1$), used for printed circuit boards,
2. silicon ($\varepsilon_r = 12$, $\mu_r = 1$), used for integrated circuits.

<div v-click="1" class="compact mt-4">

| | Glass-epoxy | Silicon |
|---|---|---|
| $\eta$ | $173.9\ \Omega$ | $109\ \Omega$ |
| $\beta$ | $45.41$ rad/m | $72.55$ rad/m |
| $u_p$ | $1.38\times10^8$ m/s | $8.66\times10^7$ m/s |
| $\lambda$ | $13.8$ cm | $8.66$ cm |

<div class="say small mt-3">

$\eta$, $u_p$ and $\lambda$ divide by $\sqrt{\varepsilon_r}$, and $\beta$ multiplies by it.

</div>
</div>
</div>
</div>

<!--
Clock 0:02 to 0:06.
The figure: before the click only the wave in air runs. Ask in which block the wave will be shorter, and by how much. The click sends the same frequency through both blocks. All three lanes have the same scale, 30 cm from end to end.
With the slider: at 2.5 GHz the wavelength in silicon is 3.5 cm, the size of a large chip package.
A 1 GHz signal on a board has a wavelength of only 14 cm.
-->

---
part: 1
glow: right
clicks: 1
class: task
---

<div class="task-note">Problem 2 · In pairs, about 3 minutes</div>

# Phasor and time-domain forms

<div class="grid grid-cols-[480px_1fr] gap-8 mt-2 items-start">
<LiveT1 name="forward" :step="$clicks" :height="335" alt="A wave travels along z in silicon, with red arrows of E along x. After the click blue arrows of H along y appear, in phase with E, and two larger arrows compare the field at z = 0 with the field at a distance z. At a quarter of a wavelength, 2.2 centimetres, it is 90 degrees behind." />
<div>

A 1 GHz uniform plane wave travels in the $+z$ direction in a large block of silicon, with <span class="efield">$\vec{E}$</span> along $x$ and amplitude $E_m^+$.

Write the phasor and time-domain forms of <span class="efield">$\vec{E}$</span> and <span class="hfield">$\vec{H}$</span>.

<div v-click="1" class="mt-3 text-[15px]">

$$\tilde{E}_x = E_m^+\,e^{-j72.55z},\qquad \tilde{H}_y = \frac{E_m^+}{109}\,e^{-j72.55z}$$

$$E_x = E_m^+\cos(6.28\times10^9\,t - 72.55z)$$

$$H_y = \frac{E_m^+}{109}\cos(6.28\times10^9\,t - 72.55z)$$

<div class="say small">

$\vec{E}\times\vec{H}$ is along $\hat{x}\times\hat{y} = \hat{z}$, the direction of travel. Units: V/m and A/m.

</div>
</div>
</div>
</div>

<!--
Clock 0:06 to 0:09.
Before the click, ask for the direction of H: let every student hold up the right hand, turn the fingers from E to H, and point the thumb along z.
After the click the two large arrows compare E at z = 0 and at the distance z of the slider. Move it: the phase is 72.55 z, a quarter period after 2.2 cm. This is what e^(-j72.55z) says.
-->

---
part: 1
glow: left
clicks: 1
class: task
---

<div class="task-note">Problem 3 · In pairs, about 4 minutes</div>

# A backward wave in Teflon

<div class="grid grid-cols-[480px_1fr] gap-8 mt-2 items-start">
<LiveT1 name="backward" :step="$clicks" :height="335" alt="A wave travels along minus z, with red arrows of E along x. After the click blue arrows of H appear. They point along minus y when E points along plus x, so that E cross H points along minus z. At 104 metres the field is 90 degrees ahead of the field at z = 0." />
<div>

A 500 kHz uniform plane wave travels in Teflon ($\varepsilon_r = 2.1$, $\mu_r = 1$). <span class="efield">$\vec{E}$</span> is along $x$, but the wave travels in the **$-z$** direction.

Find $\eta$, $\beta$, $u_p$ and $\lambda$, and write $E_x$ and $H_y$ in the time domain.

<div v-click="1" class="mt-3 text-[15px]">

$\eta = 260\ \Omega$, $\ \beta = 0.0152$ rad/m,<br>$u_p = 2.07\times10^8$ m/s, $\ \lambda = 414$ m

$$E_x = E_m^-\cos(3.14\times10^6\,t + 0.0152z)$$

$$H_y = -\frac{E_m^-}{260}\cos(3.14\times10^6\,t + 0.0152z)$$

<div class="say small">

The minus sign on $H_y$ makes $\vec{E}\times\vec{H}$ point along $-z$.

</div>
</div>
</div>
</div>

<!--
Clock 0:09 to 0:14. Check the sign of H with the right hand, before the click.
Compare with the last slide: E is the same, the direction of travel is reversed, so H is reversed. With the slider, the field at z is now ahead of the field at z = 0, hence the plus sign in cos(wt + beta z). The wave arrives at z first.
-->

---
layout: section
part: 2
colour: pink
chrome: false
---

# Lossy media

<!--
Section slide, a few seconds.
-->

---
part: 2
glow: right
clicks: 2
class: task
---

<div class="task-note">Problem 4 · In pairs, about 5 minutes</div>

# Copper and seawater at 1 MHz

<div class="grid grid-cols-[480px_1fr] gap-8 mt-2 items-start">
<LiveT1 name="conductor" :step="$clicks" :height="335" alt="A wave enters a good conductor. E and H become smaller so fast that almost nothing is left after half a wavelength, and H is 45 degrees behind E. A marker shows the skin depth. After the first click the wavelength for copper is shown, 0.42 millimetres. After the second click it is 1.58 metres for seawater, and the picture has not changed." />
<div>

Find $\eta$, $u_p$ and $\lambda$ at 1 MHz in

1. copper ($\sigma = 5.8\times10^7$ S/m, $\varepsilon_r = 1$),
2. seawater ($\sigma = 4$ S/m, $\varepsilon_r = 81$).

Both have $\mu_r = 1$. First calculate the loss tangent.

<div v-click="1" class="mt-3">

**Copper:** $\sigma/\omega\varepsilon \approx 10^{12}$, a good conductor.<br>$\eta = 3.69\times10^{-4}\angle45^\circ\ \Omega$, $u_p = 415$ m/s, <span class="whitespace-nowrap">$\lambda = 0.415$ mm</span>

</div>
<div v-click="2" class="mt-3">

**Seawater:** $\sigma/\omega\varepsilon \approx 890$, a good conductor too.<br>$\eta = 1.4\angle45^\circ\ \Omega$, $u_p = 1.58\times10^6$ m/s, <span class="whitespace-nowrap">$\lambda = 1.58$ m</span>

<div class="say small mt-2">

Measured in skin depths, both waves are the same.

</div>
</div>
</div>
</div>

<!--
Clock 0:14 to 0:19.
The figure: the first click gives the values for copper, the second those for seawater. The length of the wave changes by a factor of 3800 and the picture stays the same, because in every good conductor gamma = (1 + j)/delta: lambda = 2 pi delta, and H is 45 degrees behind E.
Ask before the second click: what will change in the picture? Only the scale.
-->

---
part: 2
glow: left
clicks: 3
class: task
---

<div class="task-note">Problem 5 · In pairs, about 4 minutes</div>

# Aluminium wall at three frequencies

<div class="grid grid-cols-[500px_1fr] gap-8 mt-2 items-start">
<LiveT1 name="wall" :step="$clicks" :print="3" :height="335" alt="A block of 1 millimetre of aluminium. After each click gold arrows show the current in it: at 50 Hz it fills the whole thickness, at 1 kHz it falls to two thirds at the back, and at 1 MHz it flows only in a thin layer at the front." />
<div>

An enclosure wall is 1 mm of aluminium, with $\sigma = 3.82\times10^7$ S/m and $\mu_r = 1$. Find the skin depth and the absorption loss $A$ at three frequencies.

<div class="compact mt-6">

| $f$ | $\delta$ | $t/\delta$ | $A$ (dB) |
|---|---|---|---|
| 50 Hz | <span v-click="1">11.5 mm</span> | <span v-click="1">0.087</span> | <span v-click="1">0.75</span> |
| 1 kHz | <span v-click="2">2.58 mm</span> | <span v-click="2">0.39</span> | <span v-click="2">3.4</span> |
| 1 MHz | <span v-click="3">81.5 $\mu$m</span> | <span v-click="3">12.3</span> | <span v-click="3">107</span> |

</div>
<div v-click="3" class="say small mt-4">

The same wall has almost no effect on a field at 50 Hz, and it attenuates a field at 1 MHz by more than 100 dB. Compare the thickness of a wall with its skin depth.

</div>
</div>
</div>

<!--
Clock 0:19 to 0:23.
One click for each frequency. Ask for a sketch of the current in the wall before each click. This is the figure of Lecture 5, with the conductivity of this tutorial.
-->

---
part: 2
glow: right
clicks: 1
class: task
---

<div class="task-note">Problem 6 · In pairs, about 4 minutes</div>

# Water at 3 GHz

<div class="grid grid-cols-[480px_1fr] gap-8 mt-2 items-start">
<LiveT1 name="water" :step="$clicks" :height="335" alt="A wave at 3 GHz enters water and becomes smaller with depth. A gold frame stands where 37 percent of the field is left. After the click its depth is given: 2.3 centimetres, a loss of 1 neper or 9 decibels." />
<div>

Distilled water at 3 GHz has $\varepsilon_r = 76.7$ and $\tan\theta = 0.157$.

1. Is it a dielectric, a conductor or a general lossy medium?
2. Estimate $\alpha$ using $\alpha \approx \tfrac{1}{2}\beta\tan\theta$.
3. Over what distance does the field fall to $1/e$? How many dB per centimetre is that?

<div v-click="1" class="mt-3">

**1.** $0.01 < 0.157 < 100$: a lossy medium.

**2.** $\beta = 551$ rad/m, so $\alpha \approx \tfrac{1}{2}(551)(0.157) = 43$ Np/m, within $0.5\%$ of the exact value

**3.** $1/\alpha = 2.3$ cm, and $8.686\,\alpha = 3.7$ dB/cm

<div class="say small mt-2">

A microwave oven, at 2.45 GHz, heats the outer few centimetres of food.

</div>
</div>
</div>
</div>

<!--
Clock 0:23 to 0:27. The gold frame stands where 37 percent of the field is left; its depth is the answer to question 3. After the click, move it with the slider: every further 2.3 cm multiplies the field by 0.37 again, and each centimetre costs 3.7 dB. The exact formula gives 43.1 Np/m. Data from the standard table of dielectric constants and loss tangents (distilled water, 3 GHz).
-->

---
layout: section
part: 3
colour: cyan
chrome: false
---

# Reflection

<!--
Section slide, a few seconds.
-->

---
part: 3
glow: left
clicks: 1
class: task
---

<div class="task-note">Problem 7 · In pairs, about 4 minutes</div>

# 1 MHz wave on seawater

<div class="grid grid-cols-[470px_1fr] gap-8 mt-2 items-start">
<LiveT1 name="sea" :step="$clicks" :height="350" alt="A wave in air travels down to the surface of the sea. After the click the reflected wave is shown, as large as the incident one, with the opposite sign at the surface: 99 percent of the power. One percent enters the sea, where the field is so small that it is drawn 100 times larger. It falls to 1/e in 25 centimetres." />
<div>

A 1 MHz plane wave in air arrives at a calm sea at normal incidence. Using $\eta_{\text{sea}} = 1.4\angle45^\circ\ \Omega$ from Problem 4, find

1. $\Gamma$ and $\tau$,
2. the fraction of the incident power that enters the sea.

<div v-click="1" class="mt-2">

$$\Gamma = \frac{1.4\angle45^\circ - 377}{1.4\angle45^\circ + 377} = 0.995\angle179.7^\circ$$

$\tau = 1 + \Gamma \approx 7.4\times10^{-3}\angle45^\circ$

Power entering: $1 - |\Gamma|^2 \approx 1\%$

<div class="say small mt-2">

**Labs 2 and 3:** the same equation, $\Gamma = (Z_L - Z_0)/(Z_L + Z_0)$, describes a line with a very small load impedance.

</div>
</div>
</div>
</div>

<!--
Clock 0:27 to 0:35. Combine with the 80 dB depth table from Lecture 5: about 1 percent of the power enters, and then decays within a few metres.
The figure: above the surface the arrows are to scale with each other; the wavelength is not (300 m in air). Below it the depth is to scale, 1 m is a little less than half of the drawn water, and E is drawn 100 times larger. At the surface the incident and the reflected E cancel almost completely.
With the slider, ask what a submarine should use. At 10 kHz only 0.1 percent enters, but the skin depth is 2.5 m; at 100 MHz 10 percent enters and is gone after a few centimetres. Low frequencies are used, because the loss in the water counts for every metre and the loss at the surface only once.
-->

---
layout: section
part: 4
colour: green
chrome: false
---

# Shielding

<!--
Section slide, a few seconds.
-->

---
part: 4
glow: right
clicks: 1
class: task
---

<div class="task-note">Problem 8 · In pairs, about 5 minutes</div>

# An aluminium enclosure

<div class="grid grid-cols-[490px_1fr] gap-8 mt-2 items-start">
<LiveT1 name="solid" :step="$clicks" :height="335" alt="A closed box of 1 millimetre of aluminium. A wave with red arrows of E meets its front wall. After the click the level inside is given: 213 decibels below the level outside." />
<div>

For the 1 mm aluminium wall of Problem 5, at 1 MHz and with a plane wave, find

1. $|\eta_s|$ and $R$,
2. $SE$ of the solid wall.

<div v-click="1" class="mt-4">

$|\eta_s| = \sqrt{\omega\mu_0/\sigma} = 4.55\times10^{-4}\ \Omega$

$R = 20\log_{10}\dfrac{377}{4(4.55\times10^{-4})} = 106$ dB

$A = 107$ dB (Problem 5), $B \approx 0$

$SE \approx 213$ dB

<div class="say small mt-3">

This value is beyond the range of any instrument. It assumes a wall without openings.

</div>
</div>
</div>
</div>

<!--
Clock 0:35 to 0:40.
Before the click, let them guess the order of magnitude: 20, 100 or 200 dB? With the slider: R falls and A grows with the frequency; both are about 107 dB at 1 MHz.
-->

---
part: 4
glow: left
clicks: 2
class: task
---

<div class="task-note">Problem 9 · In pairs, about 4 minutes</div>

# Enclosure with a ventilation slot

<div class="grid grid-cols-[490px_1fr] gap-8 mt-2 items-start">
<LiveT1 name="slot" :step="$clicks" :height="335" alt="The same box with a horizontal slot of 10 centimetres in its front wall, and a wave at 1 GHz. After the first click a wave with 67 percent of the field continues inside the box. After the second click the slot is 1.5 centimetres long and 10 percent of the field is left inside." />
<div>

The enclosure has a 10 cm ventilation slot.

1. Estimate the $SE$ of the slot at 1 GHz.
2. How long may the slot be for 20 dB at 1 GHz?
3. Suggest how to keep the airflow.

<div v-click="1" class="mt-3">

**1.** $SE \approx 20\log_{10}\dfrac{30\ \text{cm}}{2(10\ \text{cm})} = 3.5$ dB

</div>
<div v-click="2" class="mt-3">

**2.** For 20 dB: $\lambda/2l = 10$, so $l = 1.5$ cm

**3.** Many small holes, each under 1.5 cm across. They reduce the $SE$ far less than one long slot.

<div class="say small mt-2">

The solid wall gives over 213 dB. The opening determines the shielding of the enclosure.

</div>
</div>
</div>
</div>

<!--
Clock 0:40 to 0:48.
The box and the wave have the same scale: a wavelength of 30 cm and a slot of 10 cm. E is vertical and the slot horizontal, the worst case. First click: 3.5 dB means that 67 percent of the field is inside. Second click: the slot of question 2. The slider shows every length between 0.5 and 15 cm. At 15 cm, half a wavelength, the wall gives no shielding (Lecture 6).
The wave inside is drawn without the reflections from the other walls. With them the box has resonances (Lecture 7 and Tutorial 3).
-->

---
part: 4
glow: bottom
glowOpacity: 0
---

# Shielding of a sheet with a slot

<Notebook name="l6_shielding_budget" params="t=1000&slot=100&f=1e9" poster="l6_shielding_budget-t1" title="Shielding budget for the aluminium enclosure" />

<!--
Preset to Problems 5 and 6: 1 mm aluminium, 10 cm slot, readout at 1 GHz. Students check their hand answers: about 213 dB for the solid wall at 1 MHz, about 3.5 dB with the slot at 1 GHz. Then find the slot length for 20 dB.
Click into the notebook to use it; PageDown/PageUp still change slides, Escape returns focus to the deck. Python starts one slide ahead; the first load needs internet (about 10 s). Offline fallback: marimo run notebooks/l6_shielding_budget.py on the lecture PC.
-->

---
part: 4
glow: right
---

# Problem-solving checklist

<div class="steps mt-4">

1. Calculate $\sigma/\omega\varepsilon$ before you choose a formula.
2. Check directions: $\vec{E}\times\vec{H}$ must point along the direction of travel.
3. $\Gamma$ is a ratio of fields. The reflected fraction of the power is $|\Gamma|^2$.
4. Compare the thickness of a wall with the skin depth, and the length of an opening with the wavelength.

</div>

<div class="skills"><b>Skills in this tutorial:</b> structured problem solving; checking an answer by a second method; explaining your reasoning to a peer.</div>

<!--
Clock 0:48 to 0:50.
-->

---
layout: end
chrome: false
---

<h1 class="cv-title">End of Tutorial 1</h1>

<div class="cv-sub">Next: boundary value problems</div>

<div class="cv-by cv-contact">hasan.abbas@glasgow.ac.uk</div>

---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 5: Lossy Media and Skin Depth'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 5: plane waves in lossy media; the complex
  propagation constant, loss tangent, good conductors and skin depth, decibels and nepers.
  Hasan T Abbas, University of Glasgow.
block: 3
lectureTag: 'ENG3023 · Lecture 5'
parts: ['Lossy Media', 'Loss Tangent', 'Skin Depth', 'Decibels and Nepers']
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
exportFilename: ENG3023-Lecture-5-Lossy-Media-Skin-Depth
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 · Electromagnetic Compatibility</div>

<h1 class="cv-title">Lossy Media and <span>Skin Depth</span></h1>

<div class="cv-sub">Lecture 5: where the wave's energy goes</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes).
Part 1, lossy media, 0:02 to 0:16 (P3-25 propagation spiral).
Part 2, loss tangent and classes of media, 0:16 to 0:27 (P3-26, Predict).
Part 3, good conductors and skin depth, 0:27 to 0:40 (P3-27, Exercise L5.2).
Part 4, decibels and nepers, seawater exercise (L5.3), 0:40 to 0:48.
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

**1.** What is $\eta$ for a lossless medium with $\varepsilon_r = 4$, $\mu_r = 1$?

<div v-click="1" class="ans">

$\eta = 377/\sqrt{4} \approx 188\ \Omega$.

</div>
</div>
<div class="try">

**2.** $\vec{E}$ points along $\hat{x}$ and $\vec{H}$ along $\hat{y}$. Which way does power flow?

<div v-click="1" class="ans">

Along $\vec{E}\times\vec{H}$, that is $+\hat{z}$.

</div>
</div>
</div>
<div>

<div class="label">Common questions</div>

- Why is $\eta$ a resistance if nothing is dissipated? *It is the ratio $E/H$ in a travelling wave, like $Z_0$ of a line.*
- Peak or RMS in the Poynting vector? *With peak phasors, $S_{av} = \tfrac{1}{2}\mathrm{Re}(\vec{E}\times\vec{H}^*)$.*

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

# Real Materials Conduct

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-start">
<div>

Lecture 4 assumed $\sigma = 0$. In a real medium an electric field drives a conduction current $\vec{J}_c = \sigma\vec{E}$, so Maxwell–Ampère in phasor form becomes

$$\nabla\times\vec{H} = \sigma\vec{E} + j\omega\varepsilon\vec{E} = (\sigma + j\omega\varepsilon)\,\vec{E}$$

Conduction current dissipates field energy as heat, **attenuating** the wave.

</div>
<div>
<div class="try" text-base>

**Today's problem:** Aluminium foil ($16\ \mu\text{m}$) blocks a mobile-phone signal ($\sim 2\ \text{GHz}$) yet allows a $50\ \text{Hz}$ transformer magnetic field to pass almost unchanged. **Why does the same sheet behave so differently?**

</div>
<div class="say small" mt-5>

The balance of $\sigma$ and $\omega\varepsilon$ determines whether a medium <span class="mark">transmits</span> a wave or <span class="mark">attenuates</span> it.

</div>
</div>
</div>

<!--
Clock 0:03 to 0:05 (2 min). Introduce the aluminium-foil problem and transition from lossless to lossy media.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · Lossy Media</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
The wave turns,<br><span text="[#E0A82E]">and shrinks.</span>
</h1>

---
part: 1
glow: left
---

<div class="eyebrow">Lossy Media</div>

# The Complex Propagation Constant

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-2">
<div>

Repeating last lecture's steps with $\sigma \ne 0$ gives the Helmholtz equation

$$\nabla^2\tilde{\vec{E}} - \gamma^2\tilde{\vec{E}} = 0,\qquad \gamma^2 = j\omega\mu(\sigma + j\omega\varepsilon)$$

with the complex propagation constant

$$\gamma = \alpha + j\beta$$

- $\alpha$: attenuation constant (Np/m)
- $\beta$: phase constant (rad/m)

</div>
<div>

Solving for the real and imaginary parts:

$$\alpha = \omega\sqrt{\frac{\mu\varepsilon}{2}}\left[\sqrt{1 + \left(\frac{\sigma}{\omega\varepsilon}\right)^2} - 1\right]^{1/2}$$

$$\beta = \omega\sqrt{\frac{\mu\varepsilon}{2}}\left[\sqrt{1 + \left(\frac{\sigma}{\omega\varepsilon}\right)^2} + 1\right]^{1/2}$$

<p class="say small" mt-2>

With $\sigma = 0$: $\alpha = 0$ and $\beta = \omega\sqrt{\mu\varepsilon}$, as before.

</p>

</div>
</div>

<!--
Clock 0:02 to 0:07 (5 min). Do not derive the alpha and beta expressions on the board; show that they collapse to the lossless case.
-->

---
layout: video
part: 1
video: /videos/part3/P3-25-PropagationSpiral-Blender.mp4
vtitle: The propagation factor as a shrinking helix
---

<div class="eyebrow">Lossy Media</div>

# $e^{-\gamma z}$ as a Helix

::right::

<div class="label">Idea</div>

The phasor $e^{-\gamma z} = e^{-\alpha z}e^{-j\beta z}$ traced along $z$: $\beta$ turns it around the axis, $\alpha$ pulls it in towards the axis. Its shadow on the real plane is the attenuated cosine.

<div class="label">Learning outcome</div>

Read $\alpha$ and $\beta$ as two separate effects of one complex number.

<!--
Clock 0:07 to 0:09 (2 min).
-->

---
part: 1
glow: right
---

<div class="eyebrow">Lossy Media</div>

# A Plane Wave in a Lossy Medium

<img :src="'figures3d/lecture5/lossy-wave-3d.webp'" class="fig mt-2" style="height: 230px" alt="A 3D view of a plane wave entering a lossy medium (loss tangent 0.3) through a framed entry face, over two wavelengths. Red electric field arrows and blue magnetic field arrows shrink with depth between grey envelope curves plus and minus E_0 e to the minus alpha z; the magnetic field lags the electric field slightly. A black marker on the pale floor shows the depth z = delta.">

<div class="grid grid-cols-2 gap-10 mt-2">
<div>

$$\vec{E}(z,t) = \hat{x}\,E_0\,e^{-\alpha z}\cos(\omega t - \beta z)$$

$$\vec{H}(z,t) = \hat{y}\,\frac{E_0}{|\eta|}\,e^{-\alpha z}\cos(\omega t - \beta z - \theta_\eta)$$

</div>
<div>

- Amplitude falls by $1/e$ every $1/\alpha$ metres.
- <span class="hfield">$\vec{H}$</span> lags <span class="efield">$\vec{E}$</span> by $\theta_\eta$.
- Average power falls as $e^{-2\alpha z}$.

</div>
</div>

<!--
Clock 0:09 to 0:12 (3 min). The power density goes as the square of the field, hence 2 alpha.
-->

---
part: 1
glow: left
---

<div class="eyebrow">Lossy Media</div>

# Intrinsic Impedance of a Lossy Medium

<div class="grid grid-cols-[1.1fr_1fr] gap-10 mt-4">
<div>

$$\eta = \sqrt{\frac{j\omega\mu}{\sigma + j\omega\varepsilon}} = |\eta|\,\angle\theta_\eta$$

$$|\eta| = \frac{\sqrt{\mu/\varepsilon}}{\left[1 + \left(\sigma/\omega\varepsilon\right)^2\right]^{1/4}},\qquad \tan 2\theta_\eta = \frac{\sigma}{\omega\varepsilon}$$

</div>
<div>

- $\eta$ is now **complex**: <span class="efield">$\vec{E}$</span> and <span class="hfield">$\vec{H}$</span> are out of phase.
- $0 \le \theta_\eta \le 45^\circ$: $0$ for a perfect dielectric, $45^\circ$ for a good conductor.
- $|\eta|$ is smaller than $\sqrt{\mu/\varepsilon}$: a lossy medium carries relatively more current, less voltage.

</div>
</div>

<div class="say small mt-8">

The time-average Poynting vector becomes $\langle S\rangle = \dfrac{E_0^2}{2|\eta|}\,e^{-2\alpha z}\cos\theta_\eta$.

</div>

<!--
Clock 0:12 to 0:16 (4 min).
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · Loss Tangent</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Conductor or dielectric?<br><span text="[#E0A82E]">Ask the frequency.</span>
</h1>

---
part: 2
glow: right
---

<div class="eyebrow">Loss Tangent</div>

# Two Currents at Right Angles

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-2 items-center">
<div>

The total current density has a conduction part and a displacement part, $90^\circ$ apart:

$$\vec{J} = \underbrace{\sigma\vec{E}}_{\vec{J}_c} + \underbrace{j\omega\varepsilon\vec{E}}_{\vec{J}_d}$$

Their ratio is the **loss tangent**

$$\tan\theta = \frac{|\vec{J}_c|}{|\vec{J}_d|} = \frac{\sigma}{\omega\varepsilon}$$

</div>
<div>

- It depends on frequency: one material can be a conductor at 1 kHz and a dielectric at 10 GHz.
- Note $\theta = 2\theta_\eta$.
- Datasheets quote $\tan\delta$ for laminates, e.g. FR4 $\approx 0.02$ at 1 GHz.

</div>
</div>

<img :src="'figures/lecture5/media-classes.svg'" class="fig mt-4" style="height: 120px" alt="A horizontal axis of sigma over omega epsilon with three bands: good dielectric below 0.01 (alpha much less than beta, E and H nearly in phase; air, Teflon, FR4 at RF), lossy medium between 0.01 and 100 (both currents matter; seawater near 1 GHz), and good conductor above 100 (alpha about equal to beta, small eta at 45 degrees; metals, seawater at kHz).">

<!--
Clock 0:16 to 0:19 (3 min). Textbooks use both tan theta and tan delta; avoid confusing the loss angle delta with the skin depth delta.
-->

---
layout: video
part: 2
video: /videos/part3/P3-26-LossTangent.mp4
vtitle: Loss tangent and frequency
---

<div class="eyebrow">Loss Tangent</div>

# Seawater Changes Class

::right::

<div class="label">Idea</div>

Seawater ($\sigma = 4$ S/m, $\varepsilon_r = 80$) as the frequency sweeps up: the displacement current $j\omega\varepsilon\vec{E}$ grows until it rivals $\sigma\vec{E}$, and the medium moves from good conductor, through lossy, towards good dielectric.

<div class="label">Learning outcome</div>

Classify a medium from $\sigma/\omega\varepsilon$ at the frequency of interest.

<!--
Clock 0:19 to 0:21 (2 min).
-->

---
part: 2
glow: left
---

<div class="eyebrow">Loss Tangent</div>

# Approximations for Each Class

<div class="compact mt-4">

| | Good dielectric, $\sigma/\omega\varepsilon \ll 1$ | Good conductor, $\sigma/\omega\varepsilon \gg 1$ |
|---|---|---|
| $\alpha$ | $\dfrac{\sigma}{2}\sqrt{\dfrac{\mu}{\varepsilon}}$ | $\sqrt{\pi f\mu\sigma}$ |
| $\beta$ | $\omega\sqrt{\mu\varepsilon}$ | $\sqrt{\pi f\mu\sigma}$ |
| $\eta$ | $\sqrt{\mu/\varepsilon}\ \angle 0^\circ$ | $\sqrt{\omega\mu/\sigma}\ \angle 45^\circ$ |
| $u_p$ | $1/\sqrt{\mu\varepsilon}$ | $\sqrt{4\pi f/\mu\sigma}$ (very slow) |
| Examples | air, Teflon, glass-epoxy at RF | copper, aluminium, seawater at kHz |

</div>

<div class="say small mt-6">

A rule of thumb: below $0.01$ treat the medium as a good dielectric, above $100$ as a good conductor, and in between use the full expressions.

</div>

<!--
Clock 0:21 to 0:24 (3 min).
-->

---
part: 2
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Vote by hand</span><Countdown :seconds="45" label="commit" /></div>

<div class="eyebrow">Loss Tangent · Exercise L5.1</div>

# Predict: Seawater at 100 MHz

<div class="say small" mt-6>

Seawater has $\sigma = 4$ S/m and $\varepsilon_r = 81$. At 100 MHz, which approximation should you use?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :options="['Good dielectric', 'Full lossy expressions', 'Good conductor']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

$\dfrac{\sigma}{\omega\varepsilon} = \dfrac{4}{2\pi(10^8)(81)(8.854\times10^{-12})} \approx 8.9$

Between $0.01$ and $100$: neither limit holds. The good-conductor formula gives $\alpha = 39.7$ Np/m; the exact value is $37.6$ Np/m.

</div>
</div>

<!--
Clock 0:24 to 0:27 (3 min).
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Skin Depth</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Fields stay<br><span text="[#E0A82E]">near the surface.</span>
</h1>

---
part: 3
glow: left
---

<div class="eyebrow">Skin Depth</div>

# Skin Depth in a Good Conductor

<img :src="'figures3d/lecture5/skin-depth-wires.webp'" class="fig" style="height: 140px" alt="Four stubs of 2 mm diameter copper wire, cut in half along the axis. The top of each is a relief of the current density across the wire: flat at 1 kHz, slightly dished at 10 kHz, and a deep crater with thin walls at 100 kHz and 1 MHz, where the current flows only in a thin skin near the surface. A black ring marks the depth delta below the surface.">

<div class="grid grid-cols-4 text-center text-sm skin-labels" style="width: 560px; margin: -0.6rem auto 0; color: var(--ink-muted); line-height: 1.25">
<div>

1 kHz<br>$\delta = 2.1$ mm

</div>
<div>

10 kHz<br>$\delta = 0.65$ mm

</div>
<div>

100 kHz<br>$\delta = 0.21$ mm

</div>
<div>

1 MHz<br>$\delta = 65\ \mu$m

</div>
</div>

<div class="grid grid-cols-2 gap-10 -mt-2 items-center">
<div>

The **skin depth** $\delta$ is the distance over which the amplitude falls to $1/e$ ($37\%$):

$$\delta = \frac{1}{\alpha} = \frac{1}{\sqrt{\pi f\mu\sigma}}$$

</div>
<div>

In a good conductor $\alpha = \beta = 1/\delta$, so

$$\eta = \frac{1 + j}{\sigma\delta},\qquad \lambda = 2\pi\delta$$

</div>
</div>

<div class="say small mt-2">

Higher frequency, conductivity or permeability: thinner skin. Fields and currents in a conductor live within a few $\delta$ of its surface.

</div>

<!--
Clock 0:27 to 0:31 (4 min).
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">Demo · Eddy Currents · Predict</div>

# Eddy-Current Damping

<div class="say small" mt-4 mr-32>

An identical neodymium magnet is dropped down 1 m tubes of copper, aluminium, and plastic. Rank the fall times from longest to shortest.

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Copper slowest, plastic fastest', 'Aluminium slowest, plastic fastest', 'All the same', 'Plastic slowest']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

The moving magnet induces quasi-static eddy currents that oppose its motion (Faraday–Lenz). Higher conductivity $\sigma$ produces stronger opposing currents: copper ($5.8\times10^7$ S/m), then aluminium ($3.5\times10^7$ S/m), then plastic (free fall, $\approx 0.45$ s).

At RF, those same induced opposing currents confine fields to a thin surface layer of depth $\delta = 1/\sqrt{\pi f \mu \sigma}$.

</div>
</div>

<!--
Live demo, about 8 minutes, run as predict, observe, explain: vote on Menti (1 min); if 30 to 70 percent are right, two minutes with a neighbour and re-vote; run the demo; a pair who changed their mind explains; click to reveal. Kit: 1 m copper, aluminium and plastic pipes of the same bore (about 15 mm), N52 cylinder magnet, a non-magnetic slug of the same size. Catch the magnet at the bottom. Part 2: phone in several layers of foil; if it still rings, the seams leak, which leads into next lecture.
To make room, set the video that follows as pre-lecture viewing and spend less time on it in class.
-->

---
layout: video
part: 3
video: /videos/part3/P3-27-SkinDepth.mp4
vtitle: Skin depth in copper
---

<div class="eyebrow">Skin Depth</div>

# A Wave Entering Copper

::right::

<div class="label">Idea</div>

A wave enters copper ($\sigma = 5.8\times10^7$ S/m) and decays as $E_0\,e^{-z/\delta}\cos(\omega t - z/\delta)$. The skin depth shrinks as $1/\sqrt{f}$: a 1 mm sheet is about $0.1\,\delta$ thick at 50 Hz but $15\,\delta$ at 1 MHz.

<div class="label">Learning outcome</div>

Estimate $\delta$ and judge whether a sheet is electrically thick.

<!--
Clock 0:31 to 0:33 (2 min).
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">Skin Depth · Exercise L5.2</div>

# Copper at 1 MHz

<div class="grid grid-cols-2 gap-12 mt-4">
<div>

Copper: $\sigma = 5.8\times10^7$ S/m, $\mu = \mu_0$, $f = 1$ MHz.

1. Check it is a good conductor.
2. Find $\gamma$ and $\delta$.
3. Find $\eta$.
4. Find $u_p$ and $\lambda$ inside the copper.

</div>
<div v-click="1">

$\sigma/\omega\varepsilon_0 \approx 10^{12} \gg 100$

$\alpha = \beta = \sqrt{\pi f\mu\sigma} = 1.51\times10^4$ m⁻¹, so $\gamma = 1.51\times10^4(1 + j)$ m⁻¹ and $\delta = 66\ \mu$m

$\eta = \sqrt{\omega\mu/\sigma}\,\angle45^\circ = 3.69\times10^{-4}\angle45^\circ\ \Omega$

$u_p = \omega/\beta = 415$ m/s, $\lambda = 2\pi\delta = 0.42$ mm

</div>
</div>

<!--
Clock 0:33 to 0:37 (4 min). Point out how tiny eta is compared with 377 ohm: that mismatch is the reflection loss of next lecture.
-->

---
part: 3
glow: bottom
---

<div class="eyebrow">Explore · Live notebook</div>

# Explore a Lossy Medium

<Notebook name="l5_lossy_wave" title="Plane wave in a lossy medium" />

<!--
3 to 5 minutes. Start on seawater at 100 MHz (quasi-conductor). Drag the frequency down to 1 kHz: the loss tangent rises past 100 and the angle of eta goes to 45 degrees. Switch to copper and read 66 um at 1 MHz, matching the previous slide. Drag omega t to show H lagging E. Ask: at what frequency does seawater stop being a conductor?
Click into the notebook to use it; PageDown/PageUp still change slides, Escape returns focus to the deck. Python starts one slide ahead; the first load needs internet (about 10 s). Offline fallback: marimo run notebooks/l5_lossy_wave.py on the lecture PC.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Skin Depth</div>

# Skin Depth and EMC

<div class="grid grid-cols-[1fr_1.1fr] gap-10 mt-4">
<div class="compact">

Skin depth at 10 GHz

| Metal | $\sigma$ (S/m) | $\delta$ ($\mu$m) |
|---|---|---|
| Silver | $6.17\times10^7$ | 0.64 |
| Copper | $5.80\times10^7$ | 0.66 |
| Gold | $4.10\times10^7$ | 0.79 |
| Aluminium | $3.82\times10^7$ | 0.81 |

</div>
<div>

- A shield several skin depths thick strongly attenuates the field that enters it: **absorption**.
- At 50 Hz copper has $\delta \approx 9$ mm, so thin sheets do little against low-frequency magnetic fields; use high-$\mu$ steel or mu-metal.
- At high frequency the current crowds into the surface, so conductor resistance rises as $\sqrt{f}$; plating and surface roughness matter.
- Reflection at the shield surface adds to the absorption: next lecture.

</div>
</div>

<!--
Clock 0:37 to 0:40 (3 min).
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · Decibels and Nepers</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Counting attenuation<br><span text="[#E0A82E]">two ways.</span>
</h1>

---
part: 4
glow: right
---

<div class="eyebrow">Decibels and Nepers</div>

# Nepers and Decibels

<div class="grid grid-cols-2 gap-10 mt-6">
<div>

Over a distance $z$ the field falls by the ratio $E(0)/E(z) = e^{\alpha z}$ in a lossy medium.

**Nepers** use the natural log:

$$\ln\frac{E(0)}{E(z)} = \alpha z\ \text{Np}$$

**Decibels** use $20\log_{10}$:

$$20\log_{10}e^{\alpha z} = 8.686\,\alpha z\ \text{dB}$$

</div>
<div>

$$1\ \text{Np} = 8.686\ \text{dB}$$

- One skin depth of travel costs $1$ Np, or $8.7$ dB.
- Power ratios use $10\log_{10}$ but fall as $e^{-2\alpha z}$, so the same $8.686\,\alpha z$ dB results.
- A factor of $10\,000$ in field is $80$ dB, or $9.21$ Np.

</div>
</div>

<!--
Clock 0:40 to 0:42 (2 min).
-->

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="300" label="click to start" /></div>

<div class="eyebrow">Decibels and Nepers · Exercise L5.3</div>

# Submarine Radio Depth

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-2">
<div>

Seawater: $\sigma = 4$ S/m, $\varepsilon_r = 81$. A receiver can tolerate 80 dB of attenuation ($1/10\,000$ of the surface field).

At what depth $z$ is that reached at each frequency? Is seawater a good conductor at all of them?

<div v-click="1" class="say small mt-4">

Since $80$ dB $= 9.21$ Np, the depth is $z = 9.21/\alpha = 9.21\,\delta$ in each case. This is why submarines use VLF and ELF.

</div>
</div>
<div v-click="1" class="compact mt-6">

| Frequency | $\alpha$ (Np/m) | Depth $z$ |
|---|---|---|
| 1 kHz | 0.126 | 73.3 m |
| 10 kHz | 0.397 | 23.2 m |
| 100 kHz | 1.26 | 7.33 m |
| 1 MHz | 3.97 | 2.32 m |
| 10 MHz | 12.6 | 0.733 m |
| 100 MHz* | 39.7 | 0.232 m |

<div class="footnote mt-2">

*Good-conductor estimate; as in Exercise L5.1, $\tan\theta \approx 8.9$ at 100 MHz, so exact $\alpha = 37.6$ Np/m and $z = 0.245$ m.

</div>

</div>
</div>

<!--
Clock 0:42 to 0:47 (5 min). Values use the good-conductor formula. At 100 MHz tan theta is about 9, so the exact alpha is 37.6 Np/m and the depth 0.245 m (link back to the Predict slide).
-->

---
part: 4
glow: right
---

<div class="eyebrow">Summary</div>

# Lossless and Lossy Media

<div class="compact mt-4">

| Property | Lossless ($\sigma = 0$) | Lossy ($\sigma \ne 0$) |
|---|---|---|
| Propagation constant | $\gamma = j\beta$ | $\gamma = \alpha + j\beta$ |
| Attenuation constant | $\alpha = 0$ | $\alpha > 0$ |
| Phase constant | $\beta = \omega\sqrt{\mu\varepsilon}$ | larger than $\omega\sqrt{\mu\varepsilon}$ |
| Intrinsic impedance | $\eta = \sqrt{\mu/\varepsilon}$, real | $\eta = \lvert\eta\rvert\angle\theta_\eta$, complex |
| Field amplitude | constant | falls as $e^{-\alpha z}$ |
| Power density | constant | falls as $e^{-2\alpha z}$ |
| Typical media | air, vacuum, ideal dielectrics | conductors, seawater, soil, real dielectrics |

</div>

<!--
Clock 0:47 to 0:48.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Back to the Problem</div>

# Skin Depth Decides

<div class="mt-6" text-lg>

$\delta = 1/\sqrt{\pi f \mu \sigma}$ for aluminium ($\sigma = 3.5\times10^7$ S/m):

At 900 MHz, $\delta \approx 2.8\ \mu$m: the foil is about 6 skin depths, roughly 50 dB of absorption alone.

At 50 Hz, $\delta \approx 12$ mm: the foil is a thousand times too thin.

Low-frequency magnetic shielding needs thick or high-$\mu$ material (next lecture).

</div>

<!--
2 minutes. A = 8.686 t / delta = 8.686 x 16 / 2.8 = 50 dB.
-->

---
part: 4
glow: right
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# Computing Skin Depth Across Materials

<div class="say small" mt-3>Build a tool that compares skin depth for any metal from 50 Hz to 10 GHz.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Write a Python tool that plots skin depth against frequency, on log-log axes, for copper, aluminium, steel (μr = 200) and stainless steel, and tells me the thickness needed for 5 skin depths at a frequency I choose.”

</div>
<div class="verify">

**Then verify it**

- Copper at 1 MHz: about 66 μm
- Slope of −1/2 on log-log axes
- Steel is thinner than copper despite lower σ: explain why

</div>
</div>

<div class="ai-foot">Copilot is available with your UofG account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
2 minutes in class; the task itself is after the lecture. The steel result surprises students; it is μr doing the work.
-->

---
part: 4
glow: left
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

Loss makes $\gamma = \alpha + j\beta$ complex: $\beta$ turns the wave, $\alpha$ shrinks it.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

The loss tangent $\sigma/\omega\varepsilon$ classifies a medium at a given frequency.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

In a good conductor $\delta = 1/\sqrt{\pi f\mu\sigma}$ and $\eta = (1+j)/\sigma\delta$, tiny next to $377\ \Omega$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

$1$ Np $= 8.686$ dB; each skin depth costs $8.7$ dB.

</div></div>
</div>

<p class="say small" mt-6>Next lecture: what happens when a wave <span class="mark">meets</span> a shield.</p>

<div class="skills"><b>Skills you used today:</b> choosing an approximation from a ratio (σ/ωε); working in dB and nepers; connecting material data to a design decision.</div>

<!--
Clock 0:48 to 0:50.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 5</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: reflection and shielding</div>

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

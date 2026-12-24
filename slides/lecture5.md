---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 5: Lossy media and skin depth'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 5: plane waves in lossy media, the loss
  tangent and skin depth, used to find how far a field enters the wall of an enclosure.
  Hasan T Abbas, University of Glasgow.
block: 3
lectureTag: 'ENG3023 · Lecture 5'
parts: ['Complex propagation', 'Loss tangent', 'Skin depth']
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
exportFilename: ENG3023-Lecture-5-Lossy-Media-Skin-Depth
layout: cover
figure: figures/lecture5/cover.svg
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Lossy media and <span>skin depth</span></h1>

<div class="cv-sub">Lecture 5: How far does a field penetrate 1 mm of aluminium?</div>

<div class="cv-by"><b>Hasan T Abbas</b><br>James Watt School of Engineering<br>hasan.abbas@glasgow.ac.uk</div>

<!--
OUTLINE (50 minutes). The whole lecture answers one question: does the field pass through the wall of our enclosure?

- 0:00 to 0:05  The problem: students sketch the field inside the wall at three frequencies.
- 0:05 to 0:17  Complex propagation constant; attenuation in decibels.
- 0:17 to 0:25  Loss tangent; how far a 2.4 GHz wave travels in the human body.
- 0:25 to 0:48  Skin depth: experiment, derivation, the aluminium wall, common conductors, AC resistance.
- 0:48 to 0:50  Summary and link to Lecture 6.

If time runs short, skip the last two rows of the hardware table.
-->

---
glow: right
---

<div class="cues"><span class="cue calm">On your own · 3 min</span></div>

<div class="eyebrow">Problem · The enclosure wall</div>

# Attenuation in aluminium

<div class="mt-2 text-center">
<img :src="'figures/lecture5/al-wall-sketch.svg'" class="fig" style="height: 235px" alt="Three empty graphs of field amplitude against depth in 1 mm of aluminium, at 50 Hz, 100 kHz and 30 MHz. The amplitude at the front surface is 1. Students draw the curves.">
</div>

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-5 items-start">
<div text-lg>

The enclosure of our product is $1\ \text{mm}$ thick. Inside it there is a mains supply at $50\ \text{Hz}$, a motor driver that switches at $100\ \text{kHz}$, and a clock with a harmonic at $30\ \text{MHz}$.

</div>
<div class="try" text-lg>

**Sketch the field amplitude** inside the wall at each frequency. What fraction remains after $1\ \text{mm}$?

</div>
</div>

<!--
Clock 0:00 to 0:05 (5 min): 2 to explain, 3 to sketch and compare with a neighbour.
The amplitude is set to 1 just inside the front surface. How much of the field enters the metal at all is a question of reflection, and that is Lecture 6.
Do not give the answer now. The same three graphs come back with the calculated curves in the third part.
-->

---
part: 1
glow: left
clicks: 5
---

<div class="eyebrow">Complex propagation · Derivation</div>

# The complex propagation constant

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times\tilde{\vec{E}} = -j\omega\mu\tilde{\vec{H}}, \qquad \nabla\times\tilde{\vec{H}} = (\sigma + j\omega\varepsilon)\tilde{\vec{E}}$$

</div>
<div class="dwhy">

**1. Lossy curl pair:** conduction current $\sigma\tilde{\vec{E}}$ is added to the displacement current $j\omega\varepsilon\tilde{\vec{E}}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{d^2\tilde{E}_x}{dz^2} - \gamma^2\tilde{E}_x = 0, \qquad \gamma \equiv \sqrt{j\omega\mu(\sigma + j\omega\varepsilon)} = \alpha + j\beta$$

</div>
<div class="dwhy">

**2. Eliminate $\tilde{H}_y$ as in Lecture 4:** every $j\omega\varepsilon$ becomes $\sigma + j\omega\varepsilon$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\tilde{E}_x(z) = E_0 e^{-\gamma z} = E_0 e^{-\alpha z} e^{-j\beta z}$$

</div>
<div class="dwhy">

**3. Forward wave:** $\alpha\ [\text{Np/m}]$ reduces the amplitude; $\beta\ [\text{rad/m}]$ changes the phase

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\eta_c = \frac{\tilde{E}_x}{\tilde{H}_y} = \sqrt{\frac{j\omega\mu}{\sigma + j\omega\varepsilon}} = |\eta_c|\,e^{j\theta_\eta}$$

</div>
<div class="dwhy">

**4. Complex intrinsic impedance:** $\vec{H}$ now lags $\vec{E}$ by angle $\theta_\eta \in [0^\circ, 45^\circ]$

</div>
</div>
<div v-click="5" class="dcheck">

**Check with $\sigma = 0$:** $\gamma = \sqrt{(j\omega)^2\mu\varepsilon} = j\omega\sqrt{\mu\varepsilon}$ ($\alpha = 0$), and $\eta_c = \sqrt{\mu/\varepsilon}$ ($\theta_\eta = 0^\circ$), the results of Lecture 4.

</div>
</div>

<!--
Clock 0:05 to 0:12 (7 min).
There is one new idea: a conducting medium adds sigma to j omega epsilon. Every result of Lecture 4 stays valid with this replacement.
Take the square root with the positive real part, because the wave must become smaller in the direction of travel.
Reading: Paul et al. App. B, section B.6.2, pp. 734 to 737.
-->

---
layout: video
part: 1
video: /videos/part3/P3-25-PropagationSpiral-Blender.mp4
vtitle: Complex propagation constant as a helix
---

<div class="eyebrow">Complex propagation · Two factors</div>

# Attenuation and phase of a lossy wave

::right::

<div class="label">What to watch</div>

The factor $e^{-j\beta z}$ rotates the phasor by $2\pi$ in each wavelength, $\lambda = 2\pi/\beta$. The factor $e^{-\alpha z}$ reduces its amplitude.

<div class="label" mt-4>What we measure</div>

$$E_x(z,t) = E_0\,e^{-\alpha z}\cos(\omega t - \beta z)$$

<div class="label" mt-4>Physical meaning</div>

One complex number $\gamma = \alpha + j\beta$ describes two effects: $\alpha$ is the attenuation, energy converted to heat, and $\beta$ is the phase delay.

<!--
Clock 0:12 to 0:14 (2 min).
Play once without talking. The projection of the helix on the vertical axis is the field that we measure.
-->

---
part: 1
glow: left
---

<div class="eyebrow">Complex propagation · A lossy medium</div>

# Attenuation in nepers and decibels

<div class="mt-0 text-center">
<img :src="'figures3d/lecture5/lossy-wave-3d.webp'" class="fig" style="height: 205px" alt="A 3D view of a plane wave entering a lossy medium through a framed entry face, over two wavelengths. Red electric field arrows and blue magnetic field arrows become shorter with depth between grey envelope curves. The magnetic field lags the electric field slightly. A black marker shows the depth where the amplitude has fallen to 1/e.">
</div>

<div class="grid grid-cols-[1fr_1.05fr_1.1fr] gap-7 mt-1" text-base>
<div>

<div class="label">Nepers: natural logarithm</div>

$$\ln\frac{|E(0)|}{|E(z)|} = \alpha z\ \text{ Np}$$

$1\ \text{Np}$: the amplitude falls to $e^{-1} = 37\%$.

</div>
<div>

<div class="label">Decibels</div>

$$20\log_{10}\!\left(e^{\alpha z}\right) = 8.69\,\alpha z\ \text{ dB}$$

So $1\ \text{Np} = 8.69\ \text{dB}$.

</div>
<div>

<div class="label">Physical meaning</div>

$\alpha$ is the number of nepers per metre. **Every** distance $1/\alpha$ costs the same $1\ \text{Np}$, however weak the wave already is. <span class="hfield">$\vec{H}$</span> lags behind <span class="efield">$\vec{E}$</span> by the angle $\theta_\eta$.

</div>
</div>

<!--
Clock 0:14 to 0:17 (3 min).
Read the picture: the grey lines are the envelope, the black marker is at the depth 1 over alpha, so the loss up to the marker is 1 Np.
The neper comes from the solution of the wave equation, because the solution is an exponential. The decibel comes from measurement, because receivers show it. Calculate in nepers, then multiply by 8.69.
8.69 is 20 log10(e). It is worth deriving once, because the whole shielding calculation of Lecture 6 uses it.
Losses in dB or in nepers add when a wave passes through several layers. The amplitude ratios multiply.
Quick check: a field that falls by a factor of 10 000 has lost 80 dB, or 9.2 Np.
The picture is drawn for a loss tangent of 0.3.
-->

---
part: 2
glow: right
---

<div class="eyebrow">Loss tangent · Three classes</div>

# Loss tangent and media classes

<div class="muted" text-base mt-1>

Energy is lost when free charges move, and when molecules align with a changing field. The **loss tangent** $\tan\delta_\ell = \dfrac{\sigma}{\omega\varepsilon}$ combines both in one effective $\sigma$.

</div>

<img :src="'figures/lecture5/media-classes.svg'" class="fig mt-2" style="height: 92px" alt="Number line of sigma over omega epsilon showing three regimes: good dielectric below 0.01, general lossy medium between 0.01 and 100, and good conductor above 100.">

<div class="compact mt-2" style="font-size: 0.85rem">

| Regime | Criterion | $\alpha$ and $\beta$ | Intrinsic impedance $\eta_c$ | Examples |
|---|---|---|---|---|
| **Good dielectric** | $\sigma/\omega\varepsilon \ll 1$ | $\alpha \approx \sigma\eta/2$, $\;\beta \approx \omega\sqrt{\mu\varepsilon}$ | $\eta_c \approx \sqrt{\mu/\varepsilon}$ ($\theta_\eta \approx 0^\circ$) | Air, PTFE, FR-4 |
| **General lossy** | $0.01 < \sigma/\omega\varepsilon < 100$ | Exact $\gamma = \sqrt{j\omega\mu(\sigma+j\omega\varepsilon)}$ | Complex ($0^\circ < \theta_\eta < 45^\circ$) | Seawater, body tissue |
| **Good conductor** | $\sigma/\omega\varepsilon \gg 1$ | $\alpha \approx \beta \approx \sqrt{\pi f\mu\sigma}$ | $\eta_c \approx (1+j)\sqrt{\pi f\mu/\sigma}$ ($45^\circ$) | Copper, Al, VLF seawater |

</div>

<!--
Clock 0:17 to 0:21 (4 min).
This is the ratio of conduction to displacement current from Lecture 3 under a new name. Calculate it first; it tells you which formulas are allowed.
The limits 0.01 and 100 are conventions. The error of the simple formulas is about one percent there.
Reading: Paul et al. App. B, sections B.6.4 and B.6.5.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue calm">Work in pairs · 3 min</span></div>

<div class="eyebrow">Loss tangent · Exercise</div>

# Attenuation in muscle tissue

<div class="grid grid-cols-[1fr_1.25fr] gap-10 mt-5 items-start">
<div class="try" text-lg>

A person stands between our product and the Wi-Fi router. Muscle at $2.4\ \text{GHz}$ has $\varepsilon_r = 53$ and $\sigma = 1.7\ \text{S/m}$.

**1.** Find the loss tangent. Which class is it?

**2.** Use $\alpha \approx \sigma\eta/2$ to estimate the depth where the field has fallen to $37\%$.

**3.** What is the attenuation of $10\ \text{cm}$ of muscle?

</div>
<div v-click="1" text-lg>

**1.** $\dfrac{\sigma}{\omega\varepsilon} = \dfrac{1.7}{7.1} = 0.24$: a general lossy medium.

**2.** $\eta = \dfrac{377}{\sqrt{53}} = 52\ \Omega$, so $\alpha = 44\ \text{Np/m}$ and $1/\alpha = \mathbf{2.3\ \text{cm}}$.

**3.** $8.69 \times 44 \times 0.10 = 38\ \text{dB}$.

<div class="muted mt-4" text-base>

The exact formula gives the same depth to within $1\%$. The approximation is good even at $0.24$.

</div>
</div>
</div>

<div class="say small mt-6 text-center">

The signal reaches the receiver <span class="mark">round the body</span>, by reflection and diffraction.

</div>

<!--
Clock 0:21 to 0:25 (4 min): 3 in pairs, 1 together.
The same calculation is used for implants, such as the pacemaker of Lecture 1, and for the limits on heating of the body by a phone.
omega epsilon at 2.4 GHz for a relative permittivity of 53 is 7.1 S/m. Give this number if the class is slow.
Tissue values: Gabriel database (IFAC, Florence): muscle at 2.45 GHz, relative permittivity 52.7, conductivity 1.74 S/m.
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · Vote</span></div>

<div class="eyebrow">Skin depth · Experiment</div>

# Eddy currents in a copper tube

<div class="say small" mt-4>

We drop the same magnet through a plastic tube and through a copper tube. Both are $1\ \text{m}$ long, and copper is <span class="mark">not magnetic</span>.

</div>

<div class="grid grid-cols-[1.15fr_1fr] gap-12 mt-6 items-start">
<div>
<div class="label">What happens in the copper tube?</div>
<div class="mt-3">
<Predict :mono="false" :options="['It takes the same time', 'Slower: the magnet sticks', 'Slower: currents flow']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
</div>
<div text-lg>
<div class="try">

**Write down the fall time**

plastic: ______ s

copper: ______ s

</div>
<div v-click="1" class="mt-4" text-base>

The moving magnet induces **eddy currents** in the copper, and their field opposes the change (Faraday and Lenz).

A wave that enters metal induces the same kind of current. Its field opposes the incident field, so the total field decreases with depth and only a thin layer at the surface carries current.

</div>
</div>
</div>

<!--
Clock 0:25 to 0:31 (6 min).
Vote first (1 min). If 30 to 70 percent are right, a minute with a neighbour and vote again. Then drop a non-magnetic slug and the magnet through both tubes.
Kit: 1 m copper and acrylic tubes, a taped stack of six 12 x 3 mm N42 discs, a non-magnetic slug of the same size, a towel to catch them. An aluminium tube from the workshop makes a good third case: faster than copper, because its conductivity is lower.
Expect about 0.45 s in plastic and several seconds in copper; time both in rehearsal. Keep magnets away from phones and cards.
Optional: a phone rings inside one layer of foil with an open seam, and stops when every seam is folded twice. That is the question of Lecture 6.
-->

---
part: 3
glow: left
clicks: 5
---

<div class="eyebrow">Skin depth · Derivation</div>

# Skin depth

<div class="grid grid-cols-[0.95fr_1.35fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture5/skin-depth.svg'" class="fig" style="height: 220px" alt="Field magnitude inside a conductor decaying exponentially as E_0 e to the minus z over delta, reaching 37% at delta, 14% at 2 delta, and 5% at 3 delta.">
<div v-click="5" class="dcheck mt-2.5">

**Copper ($\sigma = 5.8\times 10^7\ \text{S/m}$):**
$$\delta_{\text{Cu}} \approx \frac{66.1\ \text{mm}}{\sqrt{f/\text{Hz}}}$$
At $1\ \text{MHz}$, $\delta = 66\ \mu\text{m}$ and $|\eta_c| = \mathbf{0.37\ \text{m}\Omega}$, compared with $377\ \Omega$ in air.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\gamma = \sqrt{j\omega\mu(\sigma + j\omega\varepsilon)} \approx \sqrt{j\omega\mu\sigma}$$

</div>
<div class="dwhy">

**1. Good-conductor limit ($\sigma \gg \omega\varepsilon$):** drop $j\omega\varepsilon$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\sqrt{j} = e^{j\pi/4} = \frac{1+j}{\sqrt{2}} \;\implies\; \gamma \approx (1+j)\sqrt{\pi f\mu\sigma}$$

</div>
<div class="dwhy">

**2. Evaluate $\sqrt{j} = (1+j)/\sqrt{2}$, a rotation by $45^\circ$:** $\alpha = \beta = \sqrt{\pi f\mu\sigma}$. In one wavelength the field falls to $e^{-2\pi} = 0.2\%$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\delta \equiv \frac{1}{\alpha} = \frac{1}{\sqrt{\pi f\mu\sigma}} \qquad\left(e^{-z/\delta} = e^{-1} \approx 37\%\text{ at }z=\delta\right)$$

</div>
<div class="dwhy">

**3. Define skin depth $\delta$:** a frequency $100\times$ higher makes $\delta$ $10\times$ smaller

</div>
</div>
<div v-click="4" class="dstep">
<div class="dmath">

$$\eta_c \approx \sqrt{\frac{j\omega\mu}{\sigma}} = (1+j)\sqrt{\frac{\pi f\mu}{\sigma}} = \frac{1+j}{\sigma\delta}$$

</div>
<div class="dwhy">

**4. Conductor impedance:** very small, with a phase of $45^\circ$

</div>
</div>
</div>
</div>

<!--
Clock 0:31 to 0:37 (6 min).
Line 3 is the result to remember. Line 4 is the result that Lecture 6 needs: the impedance of a metal is a few milliohms or less, and this mismatch reflects the wave.
The wavelength inside the metal is 2 pi delta. The wave has lost 55 dB after one wavelength, so there is hardly a wave at all.
Reading: Ott (2009) section 6.4; Paul et al. Ch. 5, section 5.1.1.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Skin depth · Worked example</div>

# The field in the enclosure wall

<div class="mt-1 text-center">
<img :src="'figures/lecture5/al-wall.svg'" class="fig" style="height: 250px" alt="Calculated field amplitude in 1 mm of aluminium. At 50 Hz 92 percent remains after 1 mm, at 100 kHz 2.4 percent, and at 30 MHz the field falls to nothing in the first few hundredths of a millimetre.">
</div>

<div class="compact mt-2">

| | $50\ \text{Hz}$ | $100\ \text{kHz}$ | $30\ \text{MHz}$ |
|---|---|---|---|
| **Skin depth in aluminium** | $12\ \text{mm}$ | $0.27\ \text{mm}$ | $15.5\ \mu\text{m}$ |
| **Wall thickness** | $0.08\,\delta$ | $3.7\,\delta$ | $64\,\delta$ |
| **Attenuation, $8.69\,t/\delta$** | $0.7\ \text{dB}$ | $32\ \text{dB}$ | $560\ \text{dB}$ |

</div>

<!--
Clock 0:37 to 0:41 (4 min).
Ask them to compare with their sketch from the start of the lecture. Most people draw the 50 Hz curve far too steep.
Work through one column together: at 30 MHz delta is 15.5 micrometres, so 1 mm is 64 skin depths, and 64 times 8.69 is 560 dB.
560 dB cannot be measured. It says only that nothing passes through the metal itself. Our product still fails the test at 30 MHz.
At 50 Hz this simple formula ignores reflections inside the thin wall. The conclusion is correct: 1 mm of aluminium does not stop a mains magnetic field.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Skin depth · Numbers for design</div>

# Skin depth of common conductors

<div class="compact mt-4">

| Frequency | $\delta$ in copper | $35\ \mu\text{m}$ board copper | $16\ \mu\text{m}$ kitchen foil | $1\ \text{mm}$ aluminium |
|---|---|---|---|---|
| **$50\ \text{Hz}$** | $9.3\ \text{mm}$ | $0.004\,\delta$ | $0.001\,\delta$ | $0.08\,\delta$ |
| **$100\ \text{kHz}$** | $0.21\ \text{mm}$ | $0.17\,\delta$ | $0.06\,\delta$ | $3.7\,\delta$ |
| **$30\ \text{MHz}$** | $12\ \mu\text{m}$ | $2.9\,\delta$ | $1.0\,\delta$ | $64\,\delta$ |
| **$900\ \text{MHz}$** | $2.2\ \mu\text{m}$ | $16\,\delta$ | $5.6\,\delta$ | $350\,\delta$ |

</div>

<div class="grid grid-cols-2 gap-10 mt-6" text-lg>
<div>

**At radio frequencies**, thin foil is enough. A plastic case with a metal coating can work as a shield.

</div>
<div>

**At $50\ \text{Hz}$**, only a large $\mu_r$ helps. Mild steel ($\mu_r \approx 500$) has $\delta \approx 1\ \text{mm}$ and also guides the flux around the circuit.

</div>
</div>

<div class="reading mt-5">

**Reading:** Ott (2009) §6.4, §6.8 (magnetic materials); Sevgi (2017) §3.3.

</div>

<!--
Clock 0:41 to 0:45 (4 min).
Read the table down one column. The same piece of metal is transparent at the top and opaque at the bottom.
Foil at 100 kHz still reflects an electric field well; the table shows only what happens inside the metal.
Mu-metal reaches a relative permeability of about 30 000 at 50 Hz. The value falls above a few kilohertz, in strong fields, and after a mechanical shock.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Skin depth · Current in a wire</div>

# AC resistance of a round wire

<div class="mt-1 text-center">
<img :src="'figures/lecture5/skin-wires.svg'" class="fig" style="height: 286px" alt="Four copper wires of 2 mm diameter with a quarter cut away. The colour of the cut faces is the current density relative to the surface. At 1 kHz the colour is uniform. At 10 kHz the centre carries 77 percent of the surface value. At 100 kHz the current is in an outer layer, with 5 percent at the centre. At 1 MHz it is in a very thin layer at the surface. Below each wire a graph shows the current density against radius, with the skin depth and the ratio of AC to DC resistance: 1.00, 1.10, 2.66 and 7.82.">
</div>

<div class="grid grid-cols-2 gap-10 mt-2">
<div text-base>

Colour and graphs: current density in a copper wire of $2\ \text{mm}$ diameter, $|J(r)/J(a)| = |J_0(kr)/J_0(ka)|$ with $k = (1-j)/\delta$.

</div>
<div text-base>

For $a \gg \delta$ the current flows in a layer about $\delta$ thick, so $R_{\text{AC}}/R_{\text{DC}} \approx a/(2\delta)$. **Litz wire** uses many insulated strands, each thinner than $\delta$.

</div>
</div>

<!--
Clock 0:45 to 0:48 (3 min).
Read the picture: the colour on the cut faces is the current density compared with the surface value, on one scale for all four wires. The graph below each wire shows the same numbers along a radius.
J0 is the Bessel function of order zero, the solution of the skin effect equation in a round wire. Students do not need it for the examination. At 1 kHz the current is uniform, because the radius of 1 mm is half a skin depth.
A thicker wire does not help much at high frequency, because the resistance falls only with the circumference and not with the area.
At 1 MHz, a / 2 delta is 1000 / 132 = 7.6; with the correction for a round wire it is 7.8.
Reading: Ott (2009) section 5.5.3.
-->

---
class: tone-panel
part: 3
glow: left
---

<div class="eyebrow">Summary</div>

# Summary: penetration depth

<div class="compact mt-4">

| Medium | Property | Field falls to 37% after |
|---|---|---|
| **Aluminium**, $50\ \text{Hz}$ | Good conductor | $12\ \text{mm}$ |
| **Aluminium**, $30\ \text{MHz}$ | Good conductor | $15.5\ \mu\text{m}$ |
| **Muscle**, $2.4\ \text{GHz}$ | $\sigma/\omega\varepsilon = 0.24$ | $2.3\ \text{cm}$ |

</div>

<div class="say small mt-7 text-center">

At $30\ \text{MHz}$ our wall is 64 skin depths thick, so no field passes through the metal.<br>Next: <span class="mark">the product fails at 30 MHz, so by which path does the field leave the enclosure?</span>

</div>

<div class="reading mt-6">

**Before Lecture 6:** the self-check on the next slide. **Reading:** Paul et al. (3rd ed.) App. B §B.6.2, §B.6.4–B.6.5, pp. 734–741, Ch. 5 §5.1.1, §5.2, §5.7; Ott (2009) §5.5, §6.4, §6.8; Sevgi (2017) §3.3, §4.2.1.

</div>

<!--
Clock 0:48 to 0:50 (2 min).
Three results to remember: check sigma over omega epsilon first; delta is 1 over the square root of pi f mu sigma; each skin depth is 8.69 dB.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam practice · Section A (8 marks)</span></div>

<div class="eyebrow">Self-check · Skin depth and impedance</div>

# Review question: shielding wall

<div class="try mt-3" text-base>

An avionics bay wall is $t = 0.5\ \text{mm}$ aluminium ($\sigma = 3.5\times 10^7\ \text{S/m}$, $\mu_r = 1$). At $f = 4\ \text{MHz}$, **(a)** justify the good-conductor approximation and find the skin depth $\delta$ *(3 marks)*, **(b)** compute the absorption loss $A$ in dB *(3 marks)*, and **(&#99;)** find the complex surface impedance $\eta_c$ *(2 marks)*.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\frac{\sigma}{\omega\varepsilon_0} = 1.6\times 10^{11} \gg 100 \;\implies\; \delta = \frac{1}{\sqrt{\pi f\mu_0\sigma}} = \mathbf{42.5\ \mu\text{m}}$$

</div>
<div class="dwhy">

**(a) Check regime first**, then evaluate $\delta$ *(3 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$A = 8.686\,\frac{t}{\delta} = 8.686\,\frac{500\ \mu\text{m}}{42.5\ \mu\text{m}} = \mathbf{102\ \text{dB}}$$

</div>
<div class="dwhy">

**(b) Absorption loss:** wall is $11.8$ skin depths thick *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Complex impedance:** $\eta_c = \dfrac{1+j}{\sigma\delta} = (1+j)\,0.67\ \text{m}\Omega \;\Rightarrow\; |\eta_c| = \mathbf{0.95\ \text{m}\Omega}\,\angle 45^\circ$ *(2 marks)*. The form $(1+j)/(\sigma\delta)$ uses the $\delta$ from part (a).

</div>
</div>

<!--
For students to do after the lecture.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 5</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Reflection and shielding</div>

---
part: 3
glow: bottom
---

<div class="eyebrow">Backup · Live notebook</div>

# Plane wave in a lossy medium

<Notebook name="l5_lossy_wave" title="Plane wave in a lossy medium" />

<!--
Not part of the 50 minutes.
For questions, for a lecture that ends early, or for students at home.
Start with seawater at 100 MHz. Lower the frequency to 1 kHz: the loss tangent rises above 100 and the angle of eta goes to 45 degrees. Change to copper at 1 MHz and read a skin depth of 66 um. Move omega t to show H lagging behind E.
The notebook uses 3.82e7 S/m for aluminium. The lecture uses 3.5e7 S/m, so the skin depths differ by about 4 percent.
Click into the notebook to use it. PageDown and PageUp still change slides, and Escape returns to the slides. Python starts one slide earlier. The first start needs the internet and takes 10 to 20 seconds. Without internet: marimo run notebooks/l5_lossy_wave.py on the lecture PC.
-->

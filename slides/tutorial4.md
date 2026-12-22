---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Tutorial 4: USB 3.0 Meets Wi-Fi'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Tutorial 4: a case study. The data on a USB 3.0
  lane fills DC to 5 GHz, across the 2.4 GHz radio band. Noise inside the receiver's own band
  cannot be filtered out, so it must be stopped at the source or along the path. Based on
  Intel document 327216, "USB 3.0 Radio Frequency Interference Impact on 2.4 GHz Wireless Devices".
  Hasan T Abbas, University of Glasgow.
block: 6
lectureTag: 'ENG3023 · Tutorial 4'
parts: ['The Source', 'The Noise Floor', 'The Path', 'The Range']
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
exportFilename: ENG3023-Tutorial-4-USB3-WiFi
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 · Electromagnetic Compatibility</div>

<h1 class="cv-title">Tutorial 4:<br><span>USB 3.0 Meets Wi-Fi</span></h1>

<div class="cv-sub">A case study for Lectures 1, 6 and 10</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes). Students work in pairs; each problem has a timer, then the answer is revealed with a click.
Today's problem and toolkit, 0:00 to 0:05.
Part 1, the source, 0:05 to 0:12 (video T4-1, Problem 1).
Part 2, the noise floor, the core concept, 0:12 to 0:22 (predict, video T4-2, Problem 2).
Part 3, the path, 0:22 to 0:29 (video T4-3, Problem 3).
Part 4, the range, 0:29 to 0:47 (video T4-4, Problems 4 and 5, live demo, does the fix last?).
Close, 0:47 to 0:50.
Source: Intel, "USB 3.0 Radio Frequency Interference Impact on 2.4 GHz Wireless Devices", document 327216, April 2012, https://www.usb.org/sites/default/files/327216.pdf
-->

---
glow: right
---

<div class="eyebrow">Today · Motivating Problem</div>

# A Disk Drive That Stops a Mouse

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-start">
<div>

In 2012 Intel published measurements of a problem many users had met. An external **USB 3.0** drive was plugged into a notebook, next to the receiver of a 2.4 GHz wireless mouse.

- Without the drive, the mouse worked at 2, 3 and 5 feet.
- With the drive connected, it worked at 2 feet and lagged at 3 and 5 feet.
- Near the drive, the noise in the 2.4 GHz band rose by **nearly 20 dB**.

</div>
<div>
<div class="try" text-base>

**Today's problem:** a USB cable is not a radio. **How does it disturb one, and why can the radio not simply filter it out?**

</div>
<p class="say small" mt-5>The core idea: <span class="mark">noise inside the receiver's own band cannot be filtered out; it must be stopped before it gets there.</span></p>
</div>
</div>

<!--
Clock 0:00 to 0:03. Source, coupling path, receptor from Lecture 1. Ask who has had Bluetooth audio or a mouse misbehave near a USB hub or dock.
Intel, Section 3 and Table 3-1: external hard drive on a 3-foot cable, mouse receiver in the adjacent port.
-->

---
glow: left
---

<div class="eyebrow">Toolkit</div>

# The Results You Need

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

**Spectrum of random data**, bit time $T_b$, power $P$

$$S(f) = 2PT_b\left(\frac{\sin \pi fT_b}{\pi fT_b}\right)^2\ \text{W/Hz}$$

**Receiver noise floor** (bandwidth $B$ in Hz, noise figure $F$)

$$N = -174 + 10\log_{10}B + F\ \text{dBm}$$

</div>
<div>

**Leakage** (Lectures 5 and 6)

$$A = 8.7\,\frac{t}{\delta}\ \text{dB},\qquad SE \approx 20\log_{10}\frac{\lambda}{2l}\ \text{dB}$$

**Range and data rate** (Friis, Lecture 10; Shannon)

$$P_r \propto \frac{1}{d^2},\qquad C = B\log_2\left(1+\frac{S}{N}\right)$$

</div>
</div>

<!--
Clock 0:03 to 0:05. The random-data spectrum is the continuous version of the Lecture 1 envelope: a random stream has no single repetition rate, so the harmonics merge into a smooth curve. In Shannon's formula S/N is a power ratio, not dB.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · The Source</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Fast data is<br><span text="[#E0A82E]">a wideband signal.</span>
</h1>

---
layout: video
part: 1
video: /videos/tutorial4/T4-1-DataSpectrum-Blender.mp4
vtitle: Spectrum of USB 3.0 data across the 2.4 GHz band
---

<div class="eyebrow">The Source</div>

# Data From DC to 5 GHz

::right::

<div class="label">Idea</div>

USB 3.0 scrambles its data, so the bits look random and their power spreads smoothly up to the first null at $1/T_b = 5$ GHz. The 2.4 GHz band lies inside the main lobe, only 3.7 dB below the peak. At the USB 2.0 rate it does not; at 10 Gbit/s the main lobe covers 5 GHz Wi-Fi as well.

<div class="label">Learning outcome</div>

Predict from the data rate which radio bands a digital link can disturb.

<!--
Clock 0:05 to 0:07 (2 min). The surface shows the spectrum at every data rate from 480 Mbit/s (front) to 10 Gbit/s (back), all for the same voltage swing and square edges. Real USB 3.0 also uses 8b/10b coding, which removes the content near DC but leaves the 2.4 GHz region much as shown.
-->

---
part: 1
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">The Source · Problem 1</div>

# How Much Lands in the Band?

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

A USB 3.0 lane sends 5 Gbit/s.

1. Find the level of its spectrum at 2.45 GHz, in dB relative to the low-frequency level.
2. Repeat at 5.5 GHz, in the middle of the 5 GHz Wi-Fi band.
3. Where is the first corner $1/\pi T_b$ of the Lecture 1 envelope, and what does that envelope give at 2.45 GHz?

</div>
<div v-click="1" class="mt-5">

$$fT_b = 0.49:\quad 20\log_{10}\frac{\sin 0.49\pi}{0.49\pi} = -3.7\ \text{dB}$$

$$fT_b = 1.1:\quad 20\log_{10}\left|\frac{\sin 1.1\pi}{1.1\pi}\right| = -21\ \text{dB}$$

$$\frac{1}{\pi T_b} = 1.59\ \text{GHz},\qquad 20\log_{10}\frac{1.59}{2.45} = -3.7\ \text{dB}$$

<div class="say small">

The data rate alone puts strong noise at 2.4 GHz. At 5.5 GHz it is 17 dB weaker, so changing Wi-Fi band helps.

</div>
</div>
</div>

<!--
Clock 0:07 to 0:12. The edges matter little here: with 60 ps edges the second corner 1/(pi tau_r) is 5.3 GHz, above the band. Slowing the edges enough to help at 2.4 GHz would destroy the data.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · The Noise Floor</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
A radio hears a ratio,<br><span text="[#E0A82E]">not a signal.</span>
</h1>

---
part: 2
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">The Noise Floor · Predict</div>

# Which Fix Works?

<div class="say small" mt-4 mr-32>

A USB 3.0 drive has raised the noise at a Wi-Fi receiver by 20 dB. Which change restores the link?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['A sharper filter in the receiver', 'More gain in the receiver', 'Moving the drive further away']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

**Move the drive.** The noise covers the same frequencies as the Wi-Fi channel, so a filter that passes the signal also passes the noise, and gain raises both equally.

Only a change before the antenna improves the ratio.

</div>
</div>

<!--
Clock 0:12 to 0:15. Vote first; if 30 to 70 percent are right, a minute with a neighbour and re-vote. Many students pick the filter. Reveal after the video if you prefer.
-->

---
layout: video
part: 2
video: /videos/tutorial4/T4-2-NoiseFloor-Blender.mp4
vtitle: In-band noise passes the channel filter with the signal
---

<div class="eyebrow">The Noise Floor · Core Concept</div>

# In-Band Noise Cannot Be Filtered

::right::

<div class="label">Idea</div>

The receiver needs its signal to stand far enough above the noise. The USB noise lifts the floor and leaves the signal alone. A channel filter removes the noise outside the channel, but the ratio inside is unchanged.

$$\text{SNR} = P_r - N\ \ (\text{in dB})$$

<div class="label">Learning outcome</div>

Explain why in-band interference must be stopped at the source or on the path.

<!--
Clock 0:15 to 0:17. The front face of the block is the spectrum now; older spectra move away from you. The signal strength shown on a laptop or phone does not fall, which is why this fault is hard to diagnose: full bars and a poor connection.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="300" label="click to start" /></div>

<div class="eyebrow">The Noise Floor · Problem 2</div>

# How Small a Leak Is Enough?

<img :src="'figures/tutorial4/noise-chain.svg'" class="fig mt-1" style="height: 135px" alt="Three boxes in a chain. Source: a USB 3.0 lane, 2.5 milliwatts in total at 5 gigabits per second. Path: connector and cable, coupling unknown. Receptor: Wi-Fi antenna, whose noise floor of minus 95 dBm is lifted by 20 dB.">

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-2">
<div>

1. Find the lane's power density at 2.45 GHz.
2. How much power falls in a 20 MHz channel?
3. What coupling lifts a $-95$ dBm floor to $-75$ dBm?

</div>
<div v-click="1">

$$S = 2(2.5\,\text{mW})(0.2\,\text{ns})\times 0.42 = 4.2\times10^{-13}\ \text{W/Hz}$$

$$S B = 8.4\ \mu\text{W} = -21\ \text{dBm}$$

$$-75 - (-21) = -54\ \text{dB}$$

<div class="say small">

A leak of four millionths of the power is enough.

</div>
</div>
</div>

<!--
Clock 0:17 to 0:22. 2.5 mW is a swing of plus or minus 0.5 V across 100 ohms. The floor is -174 + 73 + 6 = -95 dBm for a 6 dB noise figure. The factor 0.42 is the -3.7 dB of Problem 1. Independent check: Huang et al. (Missouri S&T and Google) measured about 15 dB more noise at a Wi-Fi antenna 12 cm from a USB Type-C connector when a USB 3.0 flash drive was active.
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · The Path</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
The metal is fine.<br><span text="[#E0A82E]">The joint leaks.</span>
</h1>

---
layout: video
part: 3
video: /videos/tutorial4/T4-3-ConnectorLeak-Blender.mp4
vtitle: A poor connector bond drives the cable shield as an antenna
---

<div class="eyebrow">The Path</div>

# The Connector Drives the Cable

::right::

<div class="label">Idea</div>

If the connector shell is joined to the chassis at one point, noise current through that bond's inductance leaves a voltage across the gap. It drives the cable shield as an antenna: <span class="efield">$\vec{E}$</span> runs from the panel to the cable, <span class="hfield">$\vec{H}$</span> circles the cable, and both spread to the receiver.

$$V = j\omega L I$$

<div class="label">Learning outcome</div>

Explain why the bonding of a shield matters more than its metal.

<!--
Clock 0:22 to 0:24. This is the common-mode radiation of Lecture 10. The field shown is the exact 3D field of a thin straight cable driven at a flat metal wall: the electric field lines are arcs from the wall to the cable, the magnetic field lines are circles around the cable, and the two are in phase and at right angles. Ask students to curl the fingers of the right hand from E to H: the thumb points the way the wave travels, away from the port. The number of lines falls with the field, to a quarter. Four bonds give a quarter of the inductance only if they are well separated; close bonds share flux and help less. The 1/4 also assumes the noise current stays the same.
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">The Path · Problem 3</div>

# Metal or Seam?

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-3">
<div>

<img :src="'figures/tutorial4/shell-seam.svg'" class="fig" style="height: 200px" alt="Top: a connector shell meets the chassis along a 12 millimetre seam, bonded only at its two ends. Bottom: the same seam with a contact every 3 millimetres.">

At 2.45 GHz a connector shell is 0.1 mm of copper ($\delta = 1.33\ \mu$m). Find

1. the absorption loss through the metal,
2. the shielding with a 12 mm open seam,
3. the shielding with contacts every 3 mm.

</div>
<div v-click="1" class="mt-8">

$$A = 8.7\times\frac{100}{1.33} \approx 650\ \text{dB}$$

$$\lambda = 122\ \text{mm}:\quad SE_{12} = 20\log_{10}\frac{122}{24} = 14\ \text{dB}$$

$$SE_{3} = 20\log_{10}\frac{122}{6} = 26\ \text{dB}$$

<div class="say small">

Nothing passes through the metal. Three extra contacts gain 12 dB. Intel measured at least 10 dB from better chassis contact and a back shield.

</div>
</div>
</div>

<!--
Clock 0:24 to 0:29. The seam formula treats the longest opening only, as in Lecture 6. The match with Intel's figure (Section 4.2) shows the right order of magnitude; their connector geometry was different.
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · The Range</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Decibels of noise<br><span text="[#E0A82E]">are metres of range.</span>
</h1>

---
layout: video
part: 4
video: /videos/tutorial4/T4-4-RangeLoss-Blender.mp4
vtitle: A higher noise floor shortens the range
---

<div class="eyebrow">The Range</div>

# 20 dB Costs a Factor of Ten

::right::

<div class="label">Idea</div>

The received signal falls by 20 dB for each factor of ten in distance. The link stops where the signal meets the level needed above the noise, so a floor $\Delta N$ dB higher shortens the range by

$$\frac{d_2}{d_1} = 10^{-\Delta N/20}$$

<div class="label">Learning outcome</div>

Convert a change in noise level into a change in range.

<!--
Clock 0:29 to 0:31. Height is received power, so the hill is the Friis equation around the laptop and the orange layer is the noise floor. The green part stands at least 15 dB above the noise. The example link has -60 dBm at 1 m, a floor of -95 dBm and needs 15 dB. The ratio does not depend on those numbers, only on free-space spreading; indoors the exponent differs.
-->

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="180" label="click to start" /></div>

<div class="eyebrow">The Range · Problem 4</div>

# Full Bars, Slow Wi-Fi

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

A laptop receives $-60$ dBm in a 20 MHz channel over a $-95$ dBm noise floor. A USB 3.0 drive raises the floor by 20 dB.

1. Find the signal-to-noise ratio before and after.
2. Find the maximum data rate before and after.
3. What does the signal-strength icon show?

</div>
<div v-click="1" class="mt-5">

$$\text{SNR}:\quad 35\ \text{dB} \rightarrow 15\ \text{dB}\qquad (3160 \rightarrow 31.6)$$

$$C_1 = 20\log_2(3161) = 233\ \text{Mbit/s}$$

$$C_2 = 20\log_2(32.6) = 101\ \text{Mbit/s}$$

<div class="say small">

The icon does not change, because the signal has not changed. More than half the capacity is gone.

</div>
</div>
</div>

<!--
Clock 0:31 to 0:34. Shannon's limit is for one spatial stream; real Wi-Fi rates are lower, but the drop is similar.
-->

---
part: 4
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">The Range · Problem 5</div>

# Predicting Intel's Measurement

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

Intel tested a mouse with its receiver directly above a USB 3.0 flash drive. With a **shielded drive** alone, the mouse worked at 2 feet and lagged at 3 feet.

An **improved notebook connector** removes at least 10 dB more noise.

1. By what factor should the range grow?
2. Between which distances should the mouse now stop working?

</div>
<div v-click="1" class="compact mt-5">

$$10^{10/20} = 3.2:\quad \text{limit from 6.3 to 9.5 feet, or more}$$

| Fixes | 2 ft | 3 ft | 6 ft | 8 ft |
|---|---|---|---|---|
| None | no | no | no | no |
| Shielded drive | yes | lag | no | no |
| Better connector | yes | some lag | lag | no |
| Both | yes | yes | yes | yes |

<div class="say small mt-3">

The mouse worked at every distance tested, up to 8 feet: consistent with the prediction. Neither fix was enough alone.

</div>
</div>
</div>

<!--
Clock 0:34 to 0:39. Data: Intel 327216, Table 5-1; yes = normal response, lag = delayed, no = no response. Two open paths add up: closing one leaves the other, as with the weakest opening in Lecture 6.
-->

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">Demo · Noise Floor · Predict</div>

# Copy a File, Watch Wi-Fi

<div class="say small" mt-4 mr-32>

A laptop is on 2.4 GHz Wi-Fi and reports its received signal and noise in dBm. We plug in a USB 3.0 drive and copy a large file. What changes?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['The signal falls', 'The noise rises', 'Both change together']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

The **noise** rises and the signal stays. Then try the fixes: a longer cable to move the drive away, and the 5 GHz band.

A well-shielded laptop and drive may show little change, which is the result a good design should give.

</div>
</div>

<!--
Clock 0:39 to 0:44, about 5 minutes: vote, demo, explain, reveal. NOT YET REHEARSED: try it on your own laptop and drive first, as the size of the effect varies between models.
Kit: a Mac on a 2.4 GHz network (hold Option and click the Wi-Fi icon: it lists RSSI and Noise), a USB 3.0 drive on a short cable, an extension cable. An older or cheaper unshielded drive should show more.
Backup without a Mac: put a 2.4 GHz mouse receiver in the port beside the USB 3.0 drive and walk the mouse away until it lags, with and without the drive. This repeats Intel's Table 3-1.
-->

---
part: 4
glow: right
clicks: 1
---

<div class="eyebrow">Think, Pair, Share</div>

# Will the Fix Last?

<div class="grid grid-cols-2 gap-10 mt-5">
<div>

A common piece of advice is: **“Use 5 GHz Wi-Fi instead.”** Beside a 5 Gbit/s port, Problem 1 found 17 dB less noise at 5.5 GHz than at 2.45 GHz.

<div class="try mt-4" text-base>

Newer USB ports run at **10 Gbit/s**. How much of that 17 dB is left?

</div>

</div>
<div v-click="1">

Now $T_b = 0.1$ ns, so $fT_b = 0.245$ and $0.55$:

$$20\log_{10}\frac{\sin 0.245\pi}{0.245\pi} = -0.9\ \text{dB}$$

$$20\log_{10}\frac{\sin 0.55\pi}{0.55\pi} = -4.9\ \text{dB}$$

**Only 4 dB is left.** The null has moved to 10 GHz, and both Wi-Fi bands lie inside the main lobe.

<div class="say small">

Choosing a quieter frequency lasts only until the data rate changes. A well-bonded connector helps at every rate.

</div>
</div>
</div>

<!--
Clock 0:44 to 0:47. The first video showed the main lobe spreading over both bands; this puts a number on it. For the same voltage swing the peak density at 10 Gbit/s is 3 dB lower, because the power spreads over twice the band; the level at 5.5 GHz is still about 13 dB higher than from a 5 Gbit/s lane.
-->

---
part: 4
glow: left
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# Check Any Link Against Any Radio

<div class="say small" mt-3>Have AI write a short script that shows which radio bands a digital link can disturb.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Write a Python script that plots the power spectral density of random binary data at a given bit rate and swing into 100 ohms, in dBm in a 20 MHz bandwidth. Shade the 2.4 GHz, 5 GHz and 6 GHz Wi-Fi bands. Compare 480 Mbit/s, 5 Gbit/s and 10 Gbit/s.”

</div>
<div class="verify">

**Then verify it**

- 5 Gbit/s at 2.45 GHz gives $-21$ dBm for $\pm0.5$ V
- The first null falls at the bit rate
- The total power over all frequencies is 2.5 mW

</div>
</div>

<div class="ai-foot">Copilot is available with your UofG account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
The task itself is after the tutorial. Extension: add HDMI or PCI Express lanes and GPS at 1.575 GHz.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

Random data at bit rate $1/T_b$ fills the spectrum up to $1/T_b$; check every radio band below it.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

Noise inside the receiver's own band **cannot be filtered out**. Stop it at the source or along the path.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

Seams and bonds, not the metal, decide how well a connector is shielded.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

In free space, 20 dB more noise means one tenth of the range.

</div></div>
</div>

<div class="skills"><b>Skills you used today:</b> reading an industry white paper; building a noise budget; predicting a published measurement; testing whether a fix will last.</div>

<!--
Clock 0:47 to 0:50. Back to the problem: the drive's data occupies the mouse's band, leaks out at the connector and cable, and raises the noise floor. No filter can remove it, so the fixes are bonding, shielding and distance.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Tutorial 4</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Reading: Intel document 327216, USB 3.0 Radio Frequency Interference Impact on 2.4 GHz Wireless Devices</div>

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Tutorial 4: Interference from USB 3.0 to Wi-Fi'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Tutorial 4: a case study. The spectrum of the data on a USB 3.0
  line extends from DC to 5 GHz and includes the 2.4 GHz radio band. A filter cannot remove noise inside the
  channel of the receiver, so it must be reduced at the source or along the path. Based on
  Intel document 327216, "USB 3.0 Radio Frequency Interference Impact on 2.4 GHz Wireless Devices".
  Hasan T Abbas, University of Glasgow.
block: 6
parts: ['The source', 'The noise floor', 'The path', 'The range']
topics:
  - ["spectrum of USB 3.0 data", "Problem 1: data power in the Wi-Fi bands"]
  - ["options for improving the link", "Problem 2: coupling that raises the noise floor by 20 dB"]
  - ["bonding of the connector to the chassis", "Problem 3: shielding of the connector"]
  - ["Problem 4: noise floor and data rate", "Problem 5: comparison with Intel's measurement"]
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
exportFilename: ENG3023-Tutorial-4-USB3-WiFi
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Tutorial 4: Interference from USB 3.0 to Wi-Fi</h1>

<div class="cv-sub">A case study for Lectures 1, 6 and 10</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering, University of Glasgow</div>

<!--
THE PLAN (50 minutes). Students work in pairs; each problem has a timer, then the answer is revealed with a click.
Today's problem and the equations, 0:00 to 0:05.
Part 1, the source, 0:05 to 0:12 (video T4-1, Problem 1).
Part 2, the noise floor, the main concept, 0:12 to 0:22 (predict, video T4-2, Problem 2).
Part 3, the path, 0:22 to 0:29 (video T4-3, Problem 3).
Part 4, the range, 0:29 to 0:47 (video T4-4, Problems 4 and 5, live demo, a higher data rate).
Close, 0:47 to 0:50.
Source: Intel, "USB 3.0 Radio Frequency Interference Impact on 2.4 GHz Wireless Devices", document 327216, April 2012, https://www.usb.org/sites/default/files/327216.pdf
-->

---
glow: right
---

# Published measurement: USB 3.0 drive and wireless mouse

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-start">
<div>

In 2012 Intel published measurements of interference that many users had noticed. An external **USB 3.0** drive was plugged into a notebook, next to the receiver of a 2.4 GHz wireless mouse.

- Without the drive, the mouse worked at 2, 3 and 5 feet.
- With the drive connected, it worked at 2 feet and responded late at 3 and 5 feet.
- Near the drive, the noise in the 2.4 GHz band rose by **nearly 20 dB**.

</div>
<div>
<div class="try" text-base>

**Problem:** a USB cable is not designed as a transmitter. **How does its signal reach the radio receiver, and which changes reduce it?**

</div>
<p class="say small" mt-5>Main result: <b>a filter cannot remove noise inside the channel of the receiver. The noise must be reduced before it reaches the antenna.</b></p>
<p class="say small" mt-5>Bluetooth and wireless mice still use 2.4 GHz. <span class="whitespace-nowrap">Wi-Fi 6</span>, <span class="whitespace-nowrap">Wi-Fi 7</span> and the draft of <span class="whitespace-nowrap">Wi-Fi 8</span> use it too, together with higher bands at 5 and 6 GHz. Part 4 compares the noise in the three bands.</p>
</div>
</div>

<!--
Clock 0:00 to 0:03. Source, coupling path, receptor from Lecture 1. Ask who has had Bluetooth audio or a mouse misbehave near a USB hub or dock.
Intel, Section 3 and Table 3-1: external hard drive on a 3-foot cable, mouse receiver in the adjacent port.
If a student says that new Wi-Fi has left 2.4 GHz: it has not. Wi-Fi 5 (802.11ac) is for 5 GHz only. Wi-Fi 6 (802.11ax) is for 2.4 and 5 GHz, Wi-Fi 6E adds 6 GHz, Wi-Fi 7 (802.11be) has all three bands, and so does the draft of Wi-Fi 8 (802.11bn), expected in about 2028. A new router and a new phone use the higher bands when the signal is strong enough; 2.4 GHz remains for range, for simple devices, and for mice and Bluetooth. Table of the bands: https://www.hpe.com/us/en/what-is/wi-fi-8.html
-->

---
glow: left
---

# Equations for this tutorial

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

**Spectrum of random data**, bit time $T_b$, power $P$

$$S(f) = 2PT_b\left(\frac{\sin \pi fT_b}{\pi fT_b}\right)^2\ \text{W/Hz}$$

**Receiver noise floor** (bandwidth $B$ in Hz, noise figure $F$)

$$N = -174 + 10\log_{10}B + F\ \text{dBm}$$

</div>
<div>

**Absorption, and shielding of a slot** (Lectures 5 and 6)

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
part: 1
colour: green
chrome: false
---

# The source

<!--
Section slide, a few seconds.
-->

---
layout: video
part: 1
video: /videos/tutorial4/T4-1-DataSpectrum-Blender.mp4
vtitle: Spectrum of USB 3.0 data across the 2.4 GHz band
---

# Spectrum of USB 3.0 data

::right::

<div class="label">Idea</div>

The bits of USB 3.0 are scrambled, so they are like random data. Their power extends from low frequencies to the first zero of the spectrum, at $1/T_b = 5$ GHz. At 2.4 GHz the level is 3.7 dB below the maximum. USB 2.0 is slower and has much less power there. At 10 Gbit/s the power also reaches the 5 GHz Wi-Fi band.

<div class="label">Learning outcome</div>

Use the data rate of a digital link to predict which radio bands it can disturb.

<!--
Clock 0:05 to 0:07 (2 min). The surface shows the spectrum at every data rate from 480 Mbit/s (front) to 10 Gbit/s (back), all for the same voltage swing and square edges. Real USB 3.0 also uses 8b/10b coding, which removes the content near DC but leaves the 2.4 GHz region much as shown.
-->

---
part: 1
glow: right
clicks: 1
class: task
---

<div class="task-note">Problem 1 · In pairs, about 4 minutes</div>

# Data power in the Wi-Fi bands

<div class="grid grid-cols-[520px_minmax(0,1fr)] gap-8 mt-2 items-start">
<LiveT4 name="spectrum" :step="$clicks" :height="350" alt="The spectrum of random data as a surface, over frequency from 0 to 7 gigahertz and over the data rate. A bold line marks 5 gigabits per second. Two transparent slabs mark the Wi-Fi bands at 2.4 and 5 gigahertz. After the click the levels are given: minus 3.7 decibels at 2.45 gigahertz and minus 21 decibels at 5.5 gigahertz." />
<div>

A USB 3.0 data line (a lane) sends 5 Gbit/s.

1. Find the level of its spectrum at 2.45 GHz, in dB relative to low frequencies.
2. Repeat at 5.5 GHz.
3. Where is the first corner $1/\pi T_b$ of the Lecture 1 envelope? Which level does the envelope give at 2.45 GHz?

<div v-click="1" class="mt-3 text-[15px]">

**1.** $20\log_{10}\dfrac{\sin 0.49\pi}{0.49\pi} = -3.7$ dB

**2.** $20\log_{10}\left|\dfrac{\sin 1.1\pi}{1.1\pi}\right| = -21$ dB

**3.** $1.59$ GHz; $20\log_{10}\dfrac{1.59}{2.45} = -3.7$ dB

At 5.5 GHz the noise is 17 dB lower.

</div>
</div>
</div>

<!--
Clock 0:07 to 0:12. Step 0: the bold line is the spectrum of this lane; both bands cut it. Ask which band has more of the power before anyone calculates.
Click: the levels. With the slider: at 480 Mbit/s (USB 2.0) both bands are far down the side lobes. Leave 10 Gbit/s for the discussion near the end.
The scale ends at -30 dB; the nulls go lower. The edges matter little here: with 60 ps edges the second corner 1/(pi tau_r) is 5.3 GHz, above the band. Slowing the edges enough to help at 2.4 GHz would destroy the data.
-->

---
layout: section
part: 2
colour: cyan
chrome: false
---

# The noise floor

<!--
Section slide, a few seconds.
-->

---
part: 2
glow: right
clicks: 3
class: task
---

# Options for improving the link

<div class="grid grid-cols-[500px_minmax(0,1fr)] gap-9 mt-2 items-start">
<LiveT4 name="options" :step="$clicks" :height="385" alt="The channel of a Wi-Fi receiver. The signal is a transparent block over a moving surface of noise, 15 decibels above it. The first click adds a sharper filter: the noise beside the channel goes, and the distance stays 15 decibels. The second click adds gain: both rise, and the distance stays 15 decibels. The third click moves the drive away: only the noise falls, and the distance grows to 35 decibels." />
<div>

A USB 3.0 drive has raised the noise at a Wi-Fi receiver by 20 dB. Which change improves the link?

<div class="mt-4">
<Predict :mono="false" :options="['Sharper receiver filter', 'More receiver gain', 'More distance']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 3" />
</div>
<div v-click="3" class="mt-5">

**Move the drive.** A filter that passes the signal also passes the noise in the same channel. Gain increases the signal and the noise by the same factor.

The ratio improves only if less noise reaches the antenna.

</div>
</div>
</div>

<!--
Clock 0:12 to 0:15. Poll first; if 30 to 70 percent choose C, give a minute with a neighbour and repeat the poll. Then test the three options in this order, one click each: the filter, the gain, the distance. Before each click ask what happens to the arrow between signal and noise. The answer is marked with the third click.
The numbers are those of Problem 4: a signal of -60 dBm over noise of -75 dBm; without the drive the noise is at -95 dBm.
-->

---
layout: video
part: 2
video: /videos/tutorial4/T4-2-NoiseFloor-Blender.mp4
vtitle: In-band noise passes the channel filter with the signal
---

# Signal-to-noise ratio inside the channel

::right::

<div class="label">Idea</div>

A receiver needs a signal that is some decibels above the noise. The USB drive increases the noise and does not change the signal. A filter removes the noise outside the channel, but the ratio inside the channel stays the same.

$$\text{SNR} = P_r - N\ \ (\text{in dB})$$

<div class="label">Learning outcome</div>

Explain why interference inside the channel must be reduced at the source or along the path.

<!--
Clock 0:15 to 0:17. The front face of the block is the spectrum now; older spectra move away from you. The signal strength shown on a laptop or phone does not fall, which is why this fault is hard to diagnose: full bars and a poor connection.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

<div class="task-note">Problem 2 · In pairs, about 5 minutes</div>

# Coupling that raises the noise floor by 20 dB

<img :src="'figures/tutorial4/noise-chain.svg'" class="fig mt-1" style="height: 135px" alt="Three boxes in a chain. Source: a USB 3.0 lane, 2.5 milliwatts in total at 5 gigabits per second. Path: connector and cable, coupling unknown. Receptor: Wi-Fi antenna, whose noise floor of minus 95 dBm is lifted by 20 dB.">

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-2">
<div>

1. Find the power density of the USB data at 2.45 GHz.
2. How much power falls in a 20 MHz channel?
3. Which coupling raises the noise floor from $-95$ to $-75$ dBm?

</div>
<div v-click="1">

$$S = 2(2.5\,\text{mW})(0.2\,\text{ns})\times 0.42 = 4.2\times10^{-13}\ \text{W/Hz}$$

$$S B = 8.4\ \mu\text{W} = -21\ \text{dBm}$$

$$-75 - (-21) = -54\ \text{dB}$$

<div class="say small">

Four millionths of the power are enough to raise the noise by 20 dB.

</div>
</div>
</div>

<!--
Clock 0:17 to 0:22. 2.5 mW is a swing of plus or minus 0.5 V across 100 ohms. The floor is -174 + 73 + 6 = -95 dBm for a 6 dB noise figure. The factor 0.42 is the -3.7 dB of Problem 1. Independent check: Huang et al. (Missouri S&T and Google) measured about 15 dB more noise at a Wi-Fi antenna 12 cm from a USB Type-C connector when a USB 3.0 flash drive was active.
-->

---
layout: section
part: 3
colour: yellow
chrome: false
---

# The path

<!--
Section slide, a few seconds.
-->

---
layout: video
part: 3
video: /videos/tutorial4/T4-3-ConnectorLeak-Blender.mp4
vtitle: A poor connector bond drives the cable shield as an antenna
---

# Bonding of the connector to the chassis

::right::

<div class="label">Idea</div>

The shell of the connector touches the chassis at one point only. This contact has an inductance, so the noise current produces a voltage between chassis and shell. The voltage drives a current on the outside of the cable shield, and the cable radiates.

$$V = j\omega L I$$

<div class="label">Learning outcome</div>

Explain why a cable shield needs several contacts to the chassis.

<!--
Clock 0:22 to 0:24. This is the common-mode radiation of Lecture 10. The field shown is the exact 3D field of a thin straight cable driven at a flat metal wall: the electric field lines are arcs from the wall to the cable, the magnetic field lines are circles around the cable, and the two are in phase and at right angles. Ask students to curl the fingers of the right hand from E to H: the thumb points the way the wave travels, away from the port. The number of lines falls with the field, to a quarter. Four bonds give a quarter of the inductance only if they are well separated; close bonds share flux and help less. The 1/4 also assumes the noise current stays the same.
-->

---
part: 3
glow: right
clicks: 2
class: task
---

<div class="task-note">Problem 3 · In pairs, about 4 minutes</div>

# Shielding of the connector

<div class="grid grid-cols-[500px_minmax(0,1fr)] gap-9 mt-2 items-start">
<LiveT4 name="seam" :step="$clicks" :height="350" alt="A copper connector shell above the chassis, with a seam of 12 millimetres between them. Red arcs of E bulge out of the seam. After the second click three contacts divide the seam into four openings of 3 millimetres, and the arcs are four times smaller. The shielding rises from 14 to 26 decibels." />
<div>

At 2.45 GHz a connector shell is 0.1 mm of copper ($\delta = 1.33\ \mu$m). Find

1. the absorption loss through the metal,
2. the shielding with a 12 mm open seam,
3. the shielding with contacts every 3 mm.

<div v-click="1" class="mt-3">

**1.** $A = 8.7\times 100/1.33 \approx 650$ dB

**2.** $\lambda = 122$ mm: $20\log_{10}\dfrac{122}{24} = 14$ dB

</div>
<div v-click="2" class="mt-3">

**3.** $20\log_{10}\dfrac{122}{6} = 26$ dB

The contacts improve the shielding by 12 dB. Intel measured at least 10 dB.

</div>
</div>
</div>

<!--
Clock 0:24 to 0:29. The figure shows the field that leaves the seam. In an opening E is largest in the middle and zero at the contacts, where the metal short-circuits it. Before the second click, ask what three contacts do. With the slider: twice as many openings of half the length give 6 dB more.
Intel's 10 dB came from better chassis contact and a back shield. The reach of the arcs is drawn in proportion to the length of the opening. The seam formula treats the longest opening only, as in Lecture 6. The match with Intel's figure (Section 4.2) shows the right order of magnitude; their connector geometry was different.
-->

---
layout: section
part: 4
colour: pink
chrome: false
---

# The range

<!--
Section slide, a few seconds.
-->

---
layout: video
part: 4
video: /videos/tutorial4/T4-4-RangeLoss-Blender.mp4
vtitle: A higher noise floor shortens the range
---

# Noise floor and range

::right::

<div class="label">Idea</div>

The received signal falls by 20 dB for each factor of ten in distance. The receiver needs a fixed ratio of signal to noise. If the noise floor rises by $\Delta N$ dB, the range changes from $d_1$ to $d_2$:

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
class: task
---

<div class="task-note">Problem 4 · In pairs, about 3 minutes</div>

# Noise floor and data rate

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

A laptop receives $-60$ dBm in a 20 MHz channel over a $-95$ dBm noise floor. A USB 3.0 drive raises the floor by 20 dB.

1. Find the signal-to-noise ratio before and after.
2. Find the maximum data rate before and after.
3. Does the symbol for the signal strength change?

</div>
<div v-click="1" class="mt-5">

$$\text{SNR}:\quad 35\ \text{dB} \rightarrow 15\ \text{dB}\qquad (3160 \rightarrow 31.6)$$

$$C_1 = 20\log_2(3161) = 233\ \text{Mbit/s}$$

$$C_2 = 20\log_2(32.6) = 101\ \text{Mbit/s}$$

<div class="say small">

The symbol does not change, because the signal is the same. The maximum data rate falls to less than half.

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
class: task
---

<div class="task-note">Problem 5 · In pairs, about 4 minutes</div>

# Comparison with Intel's measurement

<div class="grid grid-cols-[500px_minmax(0,1fr)] gap-9 mt-2 items-start">
<LiveT4 name="range" :step="$clicks" :height="340" alt="The signal of a mouse as a hill over the floor, highest at the receiver, with marks at 2, 3, 6 and 8 feet. A horizontal layer shows the level that the receiver needs; it cuts the hill between 2 and 3 feet. After the click the noise is 10 decibels lower, the layer sinks, and it cuts the hill between 6.3 and 9.5 feet." />
<div>

Intel tested a mouse with its receiver above a USB 3.0 flash drive. With a **shielded drive** alone, it worked at 2 feet and responded late at 3 feet.

An **improved notebook connector** removes at least 10 dB more noise.

1. By what factor should the range grow?
2. Between which distances should the mouse now stop working?

<div v-click="1" class="compact mt-3 text-[14.5px]">

$$10^{10/20} = 3.2:\quad \text{from 6.3 to 9.5 feet, or more}$$

| Changes | 2 ft | 3 ft | 6 ft | 8 ft |
|---|---|---|---|---|
| Shielded drive | yes | late | no | no |
| Both | yes | yes | yes | yes |

</div>
</div>
</div>

<!--
Clock 0:34 to 0:39. The hill is the signal of the mouse, which nothing changes. The layer is the level that the receiver needs: the noise plus a fixed margin. It is thick because the test gives only 2 feet (works) and 3 feet (lags). Less noise lowers the layer, and it cuts the hill further out.
Result: with both changes the mouse worked at every distance tested, up to 8 feet, which agrees with the prediction. With neither change it did not work at any of these distances. Both changes were needed: the better connector alone gave some lag at 3 feet, a lag at 6 feet and no response at 8 feet.
Data: Intel 327216, Table 5-1; yes = normal response, late = delayed ("lag" in the table of Intel), no = no response. Two open paths add up: closing one leaves the other, as with the weakest opening in Lecture 6.
-->

---
part: 4
glow: left
clicks: 1
class: task
---

# Noise at a Wi-Fi receiver during a file copy

<div class="say small" mt-4 mr-32>

A laptop is on 2.4 GHz Wi-Fi and reports its received signal and noise in dBm. We plug in a USB 3.0 drive and copy a large file. What changes?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['The signal falls', 'The noise rises', 'Both change together']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

The **noise** rises and the signal stays the same. Two changes to test: a longer cable, so that the drive is further away, and the 5 GHz band.

With a well-shielded laptop and drive the change can be small.

</div>
</div>

<!--
Clock 0:39 to 0:44, about 5 minutes: poll, demo, explain, reveal. NOT YET REHEARSED: try it on your own laptop and drive first, as the size of the effect varies between models.
Kit: a Mac on a 2.4 GHz network (hold Option and click the Wi-Fi icon: it lists RSSI and Noise), a USB 3.0 drive on a short cable, an extension cable. An older or cheaper unshielded drive should show more.
Backup without a Mac: put a 2.4 GHz mouse receiver in the port beside the USB 3.0 drive and walk the mouse away until it lags, with and without the drive. This repeats Intel's Table 3-1.
-->

---
part: 4
glow: right
clicks: 1
---

<div class="task-note">Discussion in pairs</div>

# Effect of a higher data rate

<div class="grid grid-cols-[520px_minmax(0,1fr)] gap-8 mt-2 items-start">
<LiveT4 name="rate" :step="$clicks" :height="350" alt="The spectrum of random data over frequency and data rate, with three Wi-Fi bands. At 5 gigabits per second the levels are minus 3.7 decibels at 2.45 gigahertz, minus 21 decibels at 5.5 gigahertz and minus 15 decibels at 6.2 gigahertz. After the click the line moves to 10 gigabits per second, and the levels are minus 0.9, minus 4.9 and minus 6.4 decibels." />
<div>

Recent Wi-Fi also uses 5&nbsp;GHz, and <span class="whitespace-nowrap">Wi-Fi 6E</span> and 7 add 6&nbsp;GHz. Near a 5&nbsp;Gbit/s port, the noise at 5.5 GHz is 17&nbsp;dB lower than at 2.45 GHz.

<div class="try mt-3" text-base>

Newer USB ports run at **10 Gbit/s**. How much of that 17 dB is left?

</div>
<div v-click="1" class="compact mt-3 text-[14.5px]">

| Level at the source | 5 Gbit/s | 10 Gbit/s |
|---|---|---|
| 2.45 GHz | −3.7 dB | −0.9 dB |
| 5.5 GHz | −21 dB | −4.9 dB |
| 6.2 GHz | −15 dB | −6.4 dB |

**Only 4 dB is left.** The first zero of the spectrum is now at 10 GHz, above all three bands. A connector with several contacts reduces the noise at every data rate.

</div>
</div>
</div>

<!--
Clock 0:44 to 0:47. The same figure as in Problem 1, with the 6 GHz band added (5.925 to 6.425 GHz in the UK and Europe, up to 7.125 GHz in the USA). The click moves the line from 5 to 10 Gbit/s; follow the null, which goes from 5 GHz out of the picture. Calculation: f T_b is 0.245, 0.55 and 0.62, and 20 log(sin(0.245 pi) / 0.245 pi) = -0.9 dB, 20 log(sin(0.55 pi) / 0.55 pi) = -4.9 dB, 20 log(sin(0.62 pi) / 0.62 pi) = -6.4 dB. For the same voltage swing the peak density at 10 Gbit/s is 3 dB lower, because the power spreads over twice the band; the level at 5.5 GHz is still about 13 dB higher than from a 5 Gbit/s lane.
At 5 Gbit/s the 6 GHz band is worse than the 5 GHz band, because 5 GHz is beside the null and 6 GHz is near the top of the first side lobe.
These are levels at the source. What reaches the antenna also depends on the path, so a real device can differ: with a 40 Gbit/s link (20 Gbit/s in each lane), Murata measured about 3 dB less Wi-Fi sensitivity at 2.4 GHz and found no loss at 5 GHz. https://www.murata.com/products/emc/emifil/library/pickup/usb4
-->

---
part: 4
glow: left
---

<!-- genai -->

# Script for the spectrum of a digital link

<div class="say small" mt-3>Have AI write a short script that shows which radio bands a digital link can disturb.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Write a Python script that plots the power spectral density of random binary data at a given bit rate and swing into 100 ohms, in dBm in a 20 MHz bandwidth. Shade the 2.4 GHz, 5 GHz and 6 GHz Wi-Fi bands. Compare 480 Mbit/s, 5 Gbit/s and 10 Gbit/s.”

</div>
<div class="verify">

**Then verify it**

- 5 Gbit/s at 2.45 GHz gives $-21$ dBm for $\pm0.5$ V
- The first zero of the spectrum is at the bit rate
- The total power over all frequencies is 2.5 mW

</div>
</div>

<div class="ai-foot">Copilot is available with your University account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
The task itself is after the tutorial. Extension: add HDMI or PCI Express lanes and GPS at 1.575 GHz.
-->

---
part: 4
glow: right
---

# Summary

<div class="steps mt-4">

1. The spectrum of random data at the bit rate $1/T_b$ extends to $1/T_b$. Check every radio band below this frequency.
2. A filter **cannot remove** noise inside the channel of the receiver. Reduce it at the source or along the path.
3. The longest opening in the connector limits the shielding. The copper itself has 650 dB.
4. In free space, 20 dB more noise reduces the range to one tenth.

</div>

<div class="skills"><b>Skills in this tutorial:</b> reading a technical report, and predicting a published measurement by calculation.</div>

<!--
Clock 0:47 to 0:50. Back to the problem: the drive's data occupies the mouse's band, leaks out at the connector and cable, and raises the noise floor. No filter can remove it, so the fixes are bonding, shielding and distance.
-->

---
layout: end
chrome: false
---

<h1 class="cv-title">End of Tutorial 4</h1>

<div class="cv-sub">Reading: Intel document 327216, USB 3.0 Radio Frequency Interference Impact on 2.4 GHz Wireless Devices</div>

<div class="cv-by cv-contact">hasan.abbas@glasgow.ac.uk</div>

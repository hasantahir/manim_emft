---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Tutorial 6: Satellites and radio astronomy'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Tutorial 6: a case study. The electronics on board
  communication satellites radiate at other frequencies than their transmitters, also in a band that is
  protected for radio astronomy. An emission limit protects only the receptor that it was written for.
  Based on Di Vruno et al. (A&A 676, A75, 2023) and Bassa et al. (A&A, 2024).
  Hasan T Abbas, University of Glasgow.
block: 6
parts: ['The source', 'The distance', 'The sum', 'The rules']
topics:
  - ["unintended radiation from satellites", "Problem 1: clock frequency from the harmonics", "a cable as an antenna"]
  - ["Problem 2: field of one satellite at the telescope"]
  - ["satellites above the horizon", "Problem 3: limit for each satellite", "effect on the data and the image"]
  - ["emission rules and their purpose", "changes at the source, path and receptor", "satellites in optical images"]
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
exportFilename: ENG3023-Tutorial-6-Satellites-Radio-Astronomy
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Tutorial 6: Satellites and radio astronomy</h1>

<div class="cv-sub">A case study for Lectures 1, 9 and 10</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering, University of Glasgow</div>

<!--
THE PLAN (50 minutes). Students work in pairs; each problem has a time in the line above its title, then the answer is revealed with a click.
Today's problem, the receptor and the rules for decibels, 0:00 to 0:06.
Part 1, the source, 0:06 to 0:13 (observed spectrum, Problem 1, video).
Part 2, the distance, 0:13 to 0:18 (Problem 2).
Part 3, the sum, 0:18 to 0:33 (poll, videos, visible satellites, Problem 3, what is left of the data).
Part 4, the rules, 0:33 to 0:45 (who is protected, possible changes, visible light, AI).
Close, 0:45 to 0:50.
All calculations use decibels: subtract for distance, add for number. The unit used by astronomers, the jansky, appears only in these notes.
Sources: Di Vruno et al. 2023, https://arxiv.org/abs/2307.02316; Bassa et al. 2024, https://arxiv.org/abs/2409.11767; Grigg et al. 2025, https://arxiv.org/abs/2506.02831; Indermuehle and Lourenco 2026, https://arxiv.org/abs/2608.12999. The numbers on the slides are reproduced by eng3023/satellites/constellation.py.
-->

---
glow: right
---

# Published observation: satellites in a protected band

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-start">
<div>

The SKA-Low radio telescope is being built in a remote part of Western Australia, where there are almost no transmitters. In 2025, astronomers published [29 days of images](https://arxiv.org/abs/2506.02831) from a prototype station there.

- They identified **1,806 different Starlink satellites**.
- **703** of them were seen between 150.05 and 153 MHz, a band reserved for radio astronomy.
- The satellites transmit to their users at 10.7 to 12.7 GHz, about **70 times higher** in frequency.

</div>
<div>
<div class="try" text-base>

**Problem:** why does a satellite radiate at 150 MHz, and **are the emission limits for household electronics low enough to protect the telescope?**

</div>
<p class="say small" mt-5>Main result: <b>an emission limit protects only the receptor that it was written for.</b></p>
</div>
</div>

<!--
Clock 0:00 to 0:02. Source, path and receptor from Lecture 1: the source is in orbit, the path is empty space, and the receptor is the most sensitive radio receiver on Earth. Starlink is the example because it is the largest constellation and the best measured; about 9,300 of its satellites were in service in December 2026. Emissions have also been measured from other operators.
Grigg et al. 2025: 76 million images, 112,534 detections. In the worst datasets about 30% of the images contained a detectable Starlink satellite.
-->

---
glow: left
---

# Radio astronomy at 150 MHz

<img :src="'figures/tutorial6/hydrogen.svg'" class="fig mt-1" style="height: 150px" alt="A wave whose wavelength grows from left to right. Emitted: 21 centimetres, 1420 megahertz. After 13 billion years of expansion it is received at 2 metres, 151 megahertz.">

<div class="grid grid-cols-2 gap-10 mt-3">
<div>

Hydrogen gas emits radio waves at 1420 MHz. The Universe expands, and the wavelength of the waves increases with it. Waves from the time of the first galaxies now arrive near **150 MHz**.

The part of the spectrum from 150.05 to 153 MHz is reserved for radio astronomy.

</div>
<div>

These signals are extremely weak. The International Telecommunication Union (ITU) recommends that interference in this band is lower than about

$$0.8\ \text{nV/m} = -62\ \text{dB}\mu\text{V/m}$$

The limit for household electronics, 10 m away, is **+30 dBµV/m**.

</div>
</div>

<!--
Clock 0:02 to 0:04. ITU stands for International Telecommunication Union. The recommendation is ITU-R RA.769-2, Table 1: -259 dB(W/m^2/Hz) for the 150.05 to 153 MHz band, for interference from the side of the telescope averaged over 2000 s. We state it as a field in the 120 kHz bandwidth used by the household limit, so that the two can be compared directly: E = sqrt(377 x 1.26e-26 x 120e3) = 0.75 nV/m, or -62.4 dB(uV/m). Astronomers use another unit, the jansky (1 Jy = 1e-26 W/m^2/Hz); the threshold is 1.26 Jy.
The wave is drawn with the true stretch of 9.4 times (redshift 8.4, about 600 million years after the Big Bang).
-->

---
glow: right
---

# Rules for levels in decibels

<div class="grid grid-cols-3 gap-8 mt-6">
<div>

**1. Distance**

Far from a source the field falls as $1/d$:

$$20\log_{10}\frac{d_2}{d_1}\ \text{dB less}$$

Ten times further away: 20 dB less.

</div>
<div>

**2. Many equal sources**

Their powers add:

$$10\log_{10} N\ \text{dB more}$$

Ten sources instead of one: 10 dB more.

</div>
<div>

**3. Clock harmonics**

A clock at $f_0$ also radiates at

$$f_n = nf_0$$

A 10 MHz clock: 20, 30, 40 MHz and so on.

</div>
</div>

<div class="try mt-6" text-base>

**Reading a level:** dBµV/m compares a field with 1 µV/m. So 0 dBµV/m is 1 µV/m, 20 dBµV/m is 10 µV/m, and $-20$ dBµV/m is 0.1 µV/m.

</div>

<!--
Clock 0:04 to 0:06. From Lectures 1, 4, 9 and 10. The second rule holds when the sources are not synchronised, as here: their powers add, not their fields. That is why it has a 10 and not a 20.
-->

---
layout: section
part: 1
colour: cyan
chrome: false
---

# The source

<!--
Section slide, a few seconds.
-->

---
part: 1
glow: left
---

# Unintended radiation from satellites

<img :src="'figures/tutorial6/observed-lines.svg'" class="fig mt-1" style="height: 185px" alt="Frequency axis from 110 to 190 megahertz. Narrow lines were seen at 125, 135, 143.05, 150 and 175 megahertz, over broadband emission from 110 to 188 megahertz. The band from 150.05 to 153 megahertz is protected for radio astronomy.">

<div class="grid grid-cols-2 gap-10 mt-3">
<div>

In 2023 the LOFAR telescope [observed 68 Starlink satellites](https://arxiv.org/abs/2307.02316) and found this radiation from 47 of them. The figure shows frequencies only, not levels.

</div>
<div>

This is **unintended radiation**. Power supplies and clocks drive currents on cables, which then act as antennas, as in Lecture 10.

</div>
</div>

<!--
Clock 0:06 to 0:08. Three terms to separate. Intended emission: the internet downlink. Unwanted emission: by-products of the transmitter, such as its harmonics. Unintended radiation: anything from the rest of the electronics. The third kind is today's topic.
Not every satellite showed every line. The broadband level was 0.1 to 10 Jy, and some narrow lines reached about 500 Jy. The exact circuits responsible have not been published.
-->

---
part: 1
glow: right
clicks: 1
class: task
---

<div class="task-note">Problem 1 · In pairs, about 3 minutes</div>

# Clock frequency from the harmonics

<div class="grid grid-cols-[510px_minmax(0,1fr)] gap-9 mt-2 items-start">
<LiveT6 name="comb" :step="$clicks" :height="345" alt="A frequency axis from 0 to 200 megahertz with three transparent walls at 125, 150 and 175 megahertz. A row of bars shows the harmonics of a clock at 40 megahertz; none of them stands on a wall. After the click the clock is at 25 megahertz, and its harmonics 5, 6 and 7 stand on the three walls." />
<div>

Three of the narrow lines were seen at **125, 150 and 175 MHz**.

1. They could all be harmonics of one clock. What is its highest possible frequency?
2. Which harmonic is the 150 MHz line?
3. What would you measure next, to test your answer?

<div v-click="1" class="mt-4">

**1.** The lines are 25 MHz apart, and each is a multiple of 25: a **25 MHz clock** fits.

**2.** $150 = 6\times 25$: the **6th harmonic**

**3.** Look for the other harmonics, such as 50, 75 and 100 MHz.

</div>
</div>
</div>

<!--
Clock 0:08 to 0:11. The bars are the harmonics of one clock, and the lines on the floor show where each harmonic goes when the clock changes. Let a student move the slider until all three walls are hit. Clocks at 12.5 MHz and other fractions of 25 MHz hit them too, so the question asks for the highest one. The heights of the bars have no meaning.
The 2023 paper proposes the 25 MHz clock. It is still a hypothesis: in 2024 nothing was found at 50 or 75 MHz above 10 Jy, and 25 MHz itself could not be tested because of interference on the ground. The sixth harmonic is even, so the waveform would not be an exact square wave.
If asked about the other two lines: 143.05 MHz is a French radar reflected by the satellites, and 135 MHz is unexplained.
-->

---
layout: video
part: 1
video: /videos/tutorial6/T6-1-SatelliteCable-Blender.mp4
vtitle: A cable on a satellite radiates at 150 MHz
---

# Radiation from a half-wavelength cable

::right::

<div class="label">Idea</div>

The switching circuits of the satellite drive a noise current on its cables. At 150 MHz a cable of 1 m is half a wavelength long and radiates well. Near it $\vec{E}$ is parallel to the cable, and the lines of $\vec{H}$ are circles round it.

<div class="label">Learning outcome</div>

Use the length of a cable to predict the frequency at which it radiates most, and sketch $\vec{E}$ and $\vec{H}$ round it.

<!--
Clock 0:11 to 0:13. The field lines are the exact solution for a half-wave wire carrying a sinusoidal current; the satellite's own metal is left out of the calculation. The satellite is a simplified model, not a copy of a real one, and the 1 m cable is an example: the circuits responsible have not been published.
-->

---
layout: section
part: 2
colour: yellow
chrome: false
---

# The distance

<!--
Section slide, a few seconds.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

<div class="task-note">Problem 2 · In pairs, about 4 minutes</div>

# Field of one satellite at the telescope

<div class="grid grid-cols-[510px_minmax(0,1fr)] gap-9 mt-2 items-start">
<LiveT6 name="distance" :step="$clicks" :height="345" alt="A ramp that falls by 20 decibels for each factor of ten in distance. A satellite stands at its upper end, 10 metres and 30 decibel microvolts per metre. After the click it has moved down to 550 kilometres and minus 65, just below a horizontal plane at minus 62, the limit of the telescope." />
<div>

A satellite is exactly at the household limit: 30 dBµV/m at 10 m.

1. Its orbit is 550 km above the ground. By how many dB is its field at the telescope lower than at 10 m?
2. What is its field at the telescope?
3. Is this below the telescope's limit of $-62$ dBµV/m?

<div v-click="1" class="mt-3">

**1.** $20\log_{10}\dfrac{550\,000}{10} = 95$ dB

**2.** $30 - 95 = -65$ dB$\mu$V/m

**3.** Yes, by about 2 dB. One satellite at the household limit does not disturb the telescope.

</div>
</div>
</div>

<!--
Clock 0:13 to 0:18. The ramp: each factor of ten in distance is one step of 20 dB. From 10 m to 100 km there are four such steps, 80 dB; the last part, from 100 to 550 km, adds 15 dB. The satellite passes below the plane at about 420 km.
Unrounded: 94.8 dB, -64.8 dB(uV/m), and 2.4 dB below the threshold of -62.4. Assumptions: the satellite radiates equally in all directions and its emission is steady. In the astronomers' unit it gives 0.73 Jy against 1.26 Jy.
Extension for a fast pair: the same product 10 m from the telescope would be 30 + 62 = 92 dB too strong. In free space it would have to be about 400 km away. On the ground, hills and the curve of the Earth block the path long before that; a satellite always has a clear path from above. Near the SKA-Low antennas some equipment must radiate over 100 dB less than commercial limits allow (Bassa et al. 2024).
-->

---
layout: section
part: 3
colour: pink
chrome: false
---

# The sum

<!--
Section slide, a few seconds.
-->

---
part: 3
glow: left
clicks: 1
class: task
---

# Total level of 4,408 satellites

<div class="grid grid-cols-[450px_minmax(0,1fr)] gap-10 mt-2 items-start">
<LiveT6 name="sky" :step="$clicks" :height="400" alt="The Earth with 4,408 satellites round it and a telescope at the top. After the click a small disc shows the horizon of the telescope, and only the satellites above it, about 175, are gold." />
<div>

A constellation has 4,408 satellites. Each one, when overhead, is about 2 dB **below** the telescope's limit. Where is the total?

<div class="mt-4">
<Predict :mono="false" :options="['Below the limit', 'About 11 dB above', 'About 34 dB above']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div v-click="1" class="mt-5">

**About 11 dB above.** The powers add, but not 4,408 times: most satellites are below the horizon, and those near the horizon are far away.

The test of a single satellite cannot show this.

</div>
</div>
</div>

<!--
Clock 0:18 to 0:20. The Earth and the orbits are to scale; the satellites are enlarged and move 95 times faster than in reality. After the click the number above the horizon is counted live. It changes by about 13 up and down; the mean is 175.
The third option is 10 log10(4408) = 36 dB, less the 2.4 dB margin: it assumes every satellite is overhead at once. The next two slides find the answer. 4,408 is the size of the first phase of Starlink, the case simulated in the 2023 paper.
-->

---
layout: video
part: 3
video: /videos/tutorial6/T6-2-ConstellationSum-Blender.mp4
vtitle: Total noise of 4,408 satellites at a telescope
---

# Sum over the satellites in view

::right::

<div class="label">Idea</div>

The field of one satellite is below the telescope's limit. About 175 of the 4,408 satellites are above the horizon at any time. Their total power is about 14 times the limit.

<div class="label">Learning outcome</div>

Explain why a constellation can exceed a limit that each of its satellites meets.

<!--
Clock 0:20 to 0:21. The Earth, the orbits and the horizon are to scale; the satellites and the telescope are enlarged, and time runs 25 times faster. The total on the scale is the sum over exactly the satellites shown, so it moves a little as they move. Orbit planes are random, as in the calculation on the next slide.
-->

---
part: 3
glow: right
---

# Satellites above the horizon

<div class="grid grid-cols-[600px_minmax(0,1fr)] gap-9 mt-2 items-start">
<LiveT6 name="cap" :step="0" :height="385" alt="The sky over the telescope, to scale. Satellites move 550 kilometres above the curved ground. Thin lines join the telescope to every satellite above its horizon, which is 2,700 kilometres away. The slider sets the number of satellites; for 4,408 there are 175 in view, which give the same power as 24 overhead, 11 decibels above the limit." />
<div>

**Most are below the horizon.** Only about 4% are in view at any time: **175 of 4,408**.

**Most of those are far away.** Near the horizon a satellite is 2,700 km away, not 550 km. Together, the 175 give the same power as **24 directly overhead**.

<div class="try mt-5" text-base>

**Move the slider:** for which number of satellites does the total reach the limit?

</div>
</div>
</div>

<!--
Clock 0:21 to 0:23. The figure is to scale; only the satellites are enlarged, and the near ones are drawn larger because they give more power. The label compares the mean total with the limit. Answer to the question: about 320 satellites. Ten times more satellites always add 10 dB. For those who want the calculation: the fraction in view is the area of a spherical cap divided by the area of the sphere, h/(2(R+h)) = 4%. Weighting each satellite by 1/d^2 gives N h^2 ln[((R+h)^2 - R^2)/h^2] / (4R(R+h)) = 24.1.
Real orbits are not spread evenly. An inclination of 53 degrees crowds the satellites near 53 degrees latitude, close to Glasgow (56 N); for a telescope there the total is 2 dB higher.
-->

---
part: 3
glow: left
clicks: 1
class: task
---

<div class="task-note">Problem 3 · In pairs, about 4 minutes</div>

# Limit for each satellite

<div class="grid grid-cols-[1fr_1.1fr] gap-10 mt-3">
<div>

The constellation counts as 24 satellites overhead. Each gives $-65$ dBµV/m at the telescope.

1. By how many dB do 24 equal sources raise the level?
2. How far is the total above $-62$ dBµV/m?
3. What limit at 10 m should each satellite meet instead of 30 dBµV/m?

<img v-click="1" :src="'figures/tutorial6/level-ladder.svg'" class="fig mt-3" style="height: 150px" alt="A scale of the field of one satellite at 10 metres, in decibel microvolts per metre. Needed: 11.7. Household limit: 30. Measured: 21 to 39.">

</div>
<div v-click="1" class="mt-3">

**1.** Rule 2: $\;10\log_{10} 24 = 14$ dB

**2.** Total: $\;-65 + 14 = -51$ dBµV/m, which is **11 dB above the limit**

**3.** Each must be 11 dB lower:

$$30 - 11 = 19\ \text{dB}\mu\text{V/m}$$

A [detailed simulation](https://arxiv.org/abs/2307.02316) with real orbits gives a lower limit: **11.7 dBµV/m**.

<div class="say small">

Satellites in orbit were measured at 21 to 39 dBµV/m. All of them are above this limit.

</div>
</div>
</div>

<!--
Clock 0:23 to 0:28. Unrounded: 13.8 dB, a total of -51.0 dB(uV/m), 11.4 dB over, and 18.6 dB(uV/m) for each satellite.
The simulation is stricter for two reasons: orbits crowd near 53 degrees latitude, and the ITU criterion must hold for 98% of the time and not only on average. Measured values and the 11.7 dB(uV/m) limit are restated in Bassa et al. 2024, Section 4. In the protected band the newer satellites are 7 to 15 dB stronger on average than the first generation.
If asked about a higher orbit: at 1100 km each satellite is 6 dB weaker, but 325 are in view instead of 175, so the total falls by only 1.3 dB.
-->

---
layout: video
part: 3
video: /videos/tutorial6/T6-3-BeamCrossing-Blender.mp4
vtitle: Satellites cross the main beam of a radio telescope
---

# Satellites in the main beam

::right::

<div class="label">Idea</div>

A radio telescope is an antenna with a gain of about 30 dB. From the direction of its main beam it receives 1000 times more power than an isotropic antenna. Measurements with a satellite in the beam must be deleted.

<div class="label">Learning outcome</div>

Use an antenna pattern to describe the received power of a source that moves across the beam.

<!--
Clock 0:28 to 0:30. The green surface is the gain of a 25 m dish at 151 MHz, in dBi; its angles are true. The gain follows from Lecture 10: G = 0.7 (pi D / lambda)^2 = 1100, or 30 dB. The beam is about 1.2 lambda/D = 5.4 degrees wide, and a satellite overhead moves 0.8 degrees per second, so it takes about 7 s to cross. Satellites are drawn at an arbitrary distance and four times faster than in reality. Several arrive close together to show what a dense constellation does.
A bright satellite (100 Jy) that crosses once, averaged over the ITU's 2000 s, still leaves 350 mJy, over 300 times too much for a source in the main beam.
-->

---
layout: video
part: 3
video: /videos/tutorial6/T6-4-DataLoss-Blender.mp4
vtitle: Effect of satellites on the data of a telescope
---

# Effect on the averaged data

::right::

<div class="label">Idea</div>

The signal is weak and becomes visible only in the average of many measurements. If the disturbed measurements are deleted, fewer remain, and the average has more noise. Very weak interference is not detected, so it stays in the average.

<div class="label">Learning outcome</div>

Explain why deleting data does not remove all interference.

<!--
Clock 0:30 to 0:32. Simulated data, not a measurement. The noise of an average falls as 1/sqrt(N). 61% of the records are deleted here, so the noise of the average rises by 1/sqrt(0.39) = 1.6, and 2.6 times the observing time would be needed to recover it. The number of passes was chosen to make the effect visible. The last step is the serious one for early-Universe experiments, which average for hundreds of hours. Colours: green is the astronomical signal, amber is interference.
-->

---
part: 3
glow: right
---

# Effect on a radio image

<img :src="'figures/tutorial6/after-radio.webp'" class="fig mt-1" style="height: 285px" alt="Three simulated radio images of the same field, 8 degrees wide. First: sharp points, each a distant galaxy. Second: three satellites leave bright streaks and a pattern of fine stripes over the whole image, and the faint points are lost. Third: with the spoiled seconds deleted the stripes are gone, but the background is grainier and the faintest points are hard to see.">

<div class="grid grid-cols-3 gap-8 mt-3">
<div class="text-[15px] leading-snug">

**A simulated radio image** of the sky, one minute long. Each point is a distant galaxy.

</div>
<div class="text-[15px] leading-snug">

Three satellites pass. Their stripes cover the whole image, and the faint galaxies are lost.

</div>
<div class="text-[15px] leading-snug">

The disturbed seconds are deleted. Only a third of the data is left, so the image has more noise.

</div>
</div>

<!--
Clock 0:32 to 0:33. The telescope is an array of 60 antennas spread over 1.4 km, at 151 MHz, and the satellites are bright ones (100 Jy). With a third of the data the noise is 1/sqrt(0.33) = 1.7 times higher.
If asked why the stripes reach places no satellite crossed: an array builds its image from the phase differences between pairs of antennas, and each pair responds to a moving source with a fringe pattern over the whole field. Computed in eng3023/satellites/after_effects.py from the exact distance between each satellite and each antenna. The sky is invented.
-->

---
layout: section
part: 4
colour: green
chrome: false
---

# The rules

<!--
Section slide, a few seconds.
-->

---
part: 4
glow: left
---

# Emission rules and their purpose

<div class="compact mt-5">

| Rule | Written to protect | Does it limit a satellite's electronics? |
|---|---|---|
| Household limit (CISPR 32) | Radios and televisions near the product | No, only products on the ground |
| Spacecraft EMC standards | The satellite from its own equipment | Yes, but not to protect astronomy |
| ITU Radio Regulations | Radio users from each other's transmitters | No, only transmitters have specific limits |
| ITU level for telescopes (RA.769) | Radio telescopes | No, it is a recommendation |

</div>

<div class="grid grid-cols-[1.3fr_1fr] gap-10 mt-5">
<div class="say small">

No rule limits the total field of the electronics of thousands of satellites at a radio telescope.

</div>
<div class="say small">

Governments meet in 2027 to review how radio astronomy is protected from satellite constellations.

</div>
</div>

<!--
Clock 0:33 to 0:36. Di Vruno et al. 2023, Section 2: no international agency or space law requires a spacecraft to meet a particular EMC standard. The Radio Regulations address radiation from equipment other than transmitters only in general terms (Article 15.12); see Indermuehle and Lourenco 2026, Section 2.
The 2027 meeting is the World Radiocommunication Conference, WRC-27, agenda item 1.16, under Resolution 681 of WRC-23. It deals with emissions from the satellites' transmitters and with radio quiet zones; whether unintended radiation will be included is not settled.
-->

---
part: 4
glow: left
clicks: 1
class: task
---

<div class="task-note">Discussion in pairs, about 5 minutes</div>

# Changes at the source, path and receptor

<div class="grid grid-cols-[1fr_1.6fr] gap-10 mt-4">
<div>

You advise a satellite company. At which point would you spend the money, and why?

<div class="try mt-4" text-base>

Consider the source, the path and the receptor. Which change reduces the effect of **unintended** radiation?

</div>

</div>
<div v-click="1" class="compact">

| Place | Change | Does it work here? |
|---|---|---|
| Source | Slower edges, filters, shielded cables | **Yes**, but only before launch |
| Path | Higher orbit | Hardly, because nothing blocks the path |
| Receptor | Turn the transmitter away from the telescope | Only for the transmitter, not for the electronics |
| Receptor | Delete the disturbed data | Yes, if enough data without satellites remain |

<div class="say small mt-3">

SpaceX now measures its satellites in a test chamber before launch. Some radiation still [appears only in orbit](https://arxiv.org/abs/2608.12999), with the solar panels open.

</div>
</div>
</div>

<!--
Clock 0:36 to 0:41. Take answers before the click. Pointing the downlink away was demonstrated by SpaceX and the Green Bank Telescope: https://arxiv.org/abs/2407.21675.
Give a balanced account: these satellites bring internet access to remote places, and the 2026 paper calls SpaceX's cooperation with astronomers exemplary. The engineering point is that a limit agreed before the design costs little, while a repair after launch is impossible.
-->

---
part: 4
glow: right
---

# Satellites in optical images

<img :src="'figures/tutorial6/after-optical.webp'" class="fig mt-1" style="height: 262px" alt="Three simulated telescope images of stars and galaxies, 3.5 degrees wide. First: no satellites. Second: four bright straight trails cross the image. Third: the trails and the pixels beside them are masked, and 86 percent of the image is left.">

<div class="grid grid-cols-[1fr_1.25fr] gap-10 mt-3">
<div class="text-[15px] leading-snug">

**Simulated 30 s exposure.** Satellites reflect sunlight. After dusk and before dawn they are lit while the ground is dark, and each leaves a trail. The masked pixels are lost.

</div>
<div class="text-[15px] leading-snug">

If about 560,000 planned satellites are launched, trails would cross **40%** of Hubble's images and **over 90%** of those of three other space telescopes ([Nature, 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12675296)). The reflected light can be reduced only at the satellite, with darker surfaces or a different orientation.

</div>
</div>

<!--
Clock 0:41 to 0:43. Borlaff, Marcum and Howell, Nature 648, 51 to 57 (2025): 39.6% for Hubble, and 99.4%, 92% and 97.8% for SPHEREx, ARRAKIHS and Xuntian. The images are simulated (eng3023/satellites/after_effects.py): the sky and the brightness of the trails are invented, and the four trails are placed by hand. A satellite overhead crosses this 3.5 degree field in 4.4 s. The figure of 560,000 comes from plans filed by operators; not all will be launched.
-->

---
part: 4
glow: left
---

<!-- genai -->

# Script for the level of a constellation

<div class="say small" mt-3>Have AI write a script that calculates the total level of a constellation, then compare it with the results of this tutorial.</div>

<div grid grid-cols-2 gap-8 mt-5>
<div class="prompt">

**Start from a prompt like**

“Write a Python script that places 4,408 satellites at random on a sphere 550 km above the Earth. For a telescope on the ground, count those above the horizon. Each gives 30 dBµV/m at 10 m, and the field falls as 1/distance. Add the powers and report the total in dBµV/m.”

</div>
<div class="verify">

**Then verify it**

- One satellite overhead gives $-65$ dBµV/m
- About 175 satellites are in view
- The total is about $-51$ dBµV/m, 11 dB above the telescope's limit

</div>
</div>

<div class="ai-foot">Copilot is available with your University account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
Clock 0:43 to 0:45. The task itself is after the tutorial. Extension: incline the orbits at 53 degrees and move the telescope from the equator to Glasgow. Our version is eng3023/satellites/constellation.py.
-->

---
part: 4
glow: right
---

# Summary

<div class="steps mt-4">

1. The clocks and power supplies of a satellite drive currents on its cables, and these radiate far below the frequency of the transmitter.
2. An emission limit protects **the receptor that it was written for**. For another receptor, calculate the field again.
3. The powers of many sources add. Each satellite can be below the limit when the total is 11 dB above it.
4. Nothing blocks the path from a satellite, so the emission must be reduced at the source, before the launch.

</div>

<div class="skills"><b>Skills in this tutorial:</b> calculating a level in decibels, and checking if a limit protects a given receptor.</div>

<!--
Clock 0:45 to 0:50. Back to the problem: the satellites' electronics radiate at 150 MHz; the household limit would be enough for one satellite but about 11 dB too weak for the constellation, and it does not apply in orbit anyway.
-->

---
layout: end
chrome: false
---

<h1 class="cv-title">End of Tutorial 6</h1>

<div class="cv-sub">Reading: Di Vruno et al., Unintended electromagnetic radiation from Starlink satellites detected with LOFAR, Astronomy & Astrophysics 676, A75, 2023</div>

<div class="cv-by cv-contact">hasan.abbas@glasgow.ac.uk</div>

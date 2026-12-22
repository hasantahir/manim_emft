---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Tutorial 6: Satellites and Radio Astronomy'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Tutorial 6: a case study. The electronics on board
  communication satellites radiate at frequencies the satellites were never meant to use, including a
  band protected for radio astronomy. An emission limit protects only the receptor it was written for.
  Based on Di Vruno et al. (A&A 676, A75, 2023) and Bassa et al. (A&A, 2024).
  Hasan T Abbas, University of Glasgow.
block: 6
lectureTag: 'ENG3023 · Tutorial 6'
parts: ['The Source', 'The Distance', 'The Sum', 'The Rules']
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
exportFilename: ENG3023-Tutorial-6-Satellites-Radio-Astronomy
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 · Electromagnetic Compatibility</div>

<h1 class="cv-title">Tutorial 6:<br><span>Satellites and Radio Astronomy</span></h1>

<div class="cv-sub">A case study for Lectures 1, 9 and 10</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes). Students work in pairs; each problem has a timer, then the answer is revealed with a click.
Today's problem, the receptor and the toolkit, 0:00 to 0:06.
Part 1, the source, 0:06 to 0:13 (observed spectrum, Problem 1).
Part 2, the distance, 0:13 to 0:23 (Problems 2 and 3).
Part 3, the sum, 0:23 to 0:36 (vote, visible satellites, Problem 4, crossing the beam).
Part 4, the rules, 0:36 to 0:47 (who is protected, Problem 5, remedies, visible light).
Close, 0:47 to 0:50.
Sources: Di Vruno et al. 2023, https://arxiv.org/abs/2307.02316; Bassa et al. 2024, https://arxiv.org/abs/2409.11767; Grigg et al. 2025, https://arxiv.org/abs/2506.02831; Indermuehle and Lourenco 2026, https://arxiv.org/abs/2608.12999. The numbers on the slides are reproduced by eng3023/satellites/constellation.py.
-->

---
glow: right
---

<div class="eyebrow">Today · Motivating Problem</div>

# A Quiet Site Under a Busy Sky

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-start">
<div>

The SKA-Low radio telescope is being built in a remote part of Western Australia, chosen because there are almost no transmitters nearby. In 2025, astronomers published [29 days of images](https://arxiv.org/abs/2506.02831) from a prototype station there.

- They identified **1,806 different Starlink satellites**.
- **703** of them were seen between 150.05 and 153 MHz, a band reserved for radio astronomy.
- The satellites send broadband internet at 10.7 to 12.7 GHz, about **70 times higher** in frequency.

</div>
<div>
<div class="try" text-base>

**Today's problem:** why does a satellite radiate at 150 MHz at all, and **would the emission limits used for household electronics be strict enough to protect the telescope?**

</div>
<p class="say small" mt-5>The core idea: <span class="mark">an emission limit protects only the receptor it was written for.</span></p>
</div>
</div>

<!--
Clock 0:00 to 0:02. Source, path and receptor from Lecture 1: the source is in orbit, the path is empty space, and the receptor is the most sensitive radio receiver on Earth. Starlink is the example because it is the largest constellation and the best measured; about 9,300 of its satellites were in service in December 2026. Emissions have also been measured from other operators.
Grigg et al. 2025: 76 million images, 112,534 detections. In the worst datasets about 30% of the images contained a detectable Starlink satellite.
-->

---
glow: left
---

<div class="eyebrow">The Receptor</div>

# Why Listen at 150 MHz?

<img :src="'figures/tutorial6/hydrogen.svg'" class="fig mt-1" style="height: 150px" alt="A wave whose wavelength grows from left to right. Emitted: 21 centimetres, 1420 megahertz. After 13 billion years of expansion it is received at 2 metres, 151 megahertz.">

<div class="grid grid-cols-2 gap-10 mt-3">
<div>

Hydrogen emits at 1420 MHz. The expansion of the Universe has stretched the oldest of this radiation, so hydrogen from about 600 million years after the Big Bang now arrives near 150 MHz:

$$f = \frac{1420}{1+z} = 151\ \text{MHz}\quad\text{for } z = 8.4$$

</div>
<div>

The signals are so weak that they have their own unit, the **jansky**:

$$1\ \text{Jy} = 10^{-26}\ \text{W/m}^2\text{/Hz}$$

The ITU's [interference threshold](https://www.itu.int/dms_pubrec/itu-r/rec/ra/R-REC-RA.769-2-200305-I!!PDF-E.pdf) for this band is

$$-259\ \text{dB(W/m}^2\text{/Hz)} = 1.26\ \text{Jy}$$

</div>
</div>

<!--
Clock 0:02 to 0:04. The threshold is from Recommendation ITU-R RA.769-2, Table 1, for the 150.05 to 153 MHz band. It assumes interference arriving through a side lobe with a gain of 0 dBi, averaged over 2000 s, and allows it to add 10% to the noise. The early-Universe signal itself is far below the threshold and is found by averaging for hundreds of hours. The wave is drawn with the true stretch of 9.4 times.
-->

---
glow: right
---

<div class="eyebrow">Toolkit</div>

# The Results You Need

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

**Power density of a wave** (Lecture 4)

$$S = \frac{E_{\text{rms}}^2}{\eta_0},\qquad \eta_0 = 377\ \Omega$$

**Spreading, far field** (Lectures 9, 10)

$$S \propto \frac{1}{d^2},\qquad E \propto \frac{1}{d}$$

</div>
<div>

**Clock harmonics** (Lecture 1)

$$f_n = nf_0$$

**Many independent sources:** powers add

$$S_{\text{total}} = \sum_i S_i$$

**Limit for household electronics** (CISPR 32, Class B): 30 dB$\mu$V/m at 10 m, measured in a 120 kHz bandwidth

</div>
</div>

<!--
Clock 0:04 to 0:06. Emission limits are quoted as rms values, so there is no factor of one half here, unlike the peak phasors of Lecture 4. The limit applies from 30 to 230 MHz. Lecture 9 used the American limit, 43.5 dB(uV/m) at 3 m, which is 33 dB(uV/m) at 10 m. The satellites are not synchronised, so their fields have random phases and the powers add, not the fields.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · The Source</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Every circuit<br><span text="[#E0A82E]">radiates a little.</span>
</h1>

---
part: 1
glow: left
---

<div class="eyebrow">The Source</div>

# Not the Transmitter

<img :src="'figures/tutorial6/observed-lines.svg'" class="fig mt-1" style="height: 185px" alt="Frequency axis from 110 to 190 megahertz. Narrow lines were seen at 125, 135, 143.05, 150 and 175 megahertz, over broadband emission from 110 to 188 megahertz. The band from 150.05 to 153 megahertz is protected for radio astronomy.">

<div class="grid grid-cols-2 gap-10 mt-3">
<div>

In 2023 the LOFAR telescope [observed 68 Starlink satellites](https://arxiv.org/abs/2307.02316) and found this radiation from 47 of them. The figure shows frequencies only, not levels.

</div>
<div>

This is **unintended radiation**: power supplies, clocks and data lines drive currents on cables and on the structure, which then act as antennas, as in Lecture 10.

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
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">The Source · Problem 1</div>

# Which Lines Share a Clock?

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-4">
<div>

Narrow lines were seen at 125, 135, 143.05, 150 and 175 MHz.

1. Which of them could be harmonics of one clock, and at what frequency?
2. What would you measure next to test this?
3. The second generation of satellites is brightest near 61 MHz. How long is a half-wave conductor there?

</div>
<div v-click="1" class="mt-4">

$$125 = 5\times 25,\quad 150 = 6\times 25,\quad 175 = 7\times 25$$

A **25 MHz clock** fits three lines. The others need another cause: 143.05 MHz is a French radar, reflected by the satellites.

**Test:** look for 25, 50 and 75 MHz. In 2024 nothing was found at 50 or 75 MHz above 10 Jy, so the clock is still a hypothesis.

$$\frac{\lambda}{2} = \frac{300/61}{2} = 2.5\ \text{m}$$

<div class="say small">

A satellite with solar panels has conductors of this size.

</div>
</div>
</div>

<!--
Clock 0:08 to 0:13. The 2023 paper proposes the 25 MHz clock and leaves 135 MHz unexplained. The sixth harmonic is even, so the waveform would not be an exact square wave: a 50% duty cycle has odd harmonics only. The 2024 paper (Bassa et al.) could not test 25 MHz itself because of interference on the ground.
Part 3 of this answer is a size estimate, not a published cause.
The 150 MHz line sits just below the protected band. The Doppler shift of a satellite at 7.6 km/s is at most 4 kHz, too small to move it to 150.05 MHz. The broadband emission is what fills the protected band.
-->

---
layout: video
part: 1
video: /videos/tutorial6/T6-1-SatelliteCable-Blender.mp4
vtitle: A cable on a satellite radiates at 150 MHz
---

<div class="eyebrow">The Source</div>

# A Cable Becomes an Antenna

::right::

<div class="label">Idea</div>

Switching inside the satellite drives noise current on its cables. At 150 MHz a 1 m cable is half a wavelength long, so it radiates well. $\vec{E}$ runs along the cable, $\vec{H}$ circles it, and both travel outwards.

<div class="label">Learning outcome</div>

Predict from its length the frequency at which a cable radiates best, and sketch $\vec{E}$ and $\vec{H}$ around it.

<!--
Clock 0:13 to 0:15. The field lines are the exact solution for a half-wave wire carrying a sinusoidal current; the satellite's own metal is left out of the calculation. The satellite is a simplified model, not a copy of a real one, and the 1 m cable is an example: the circuits responsible have not been published.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · The Distance</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
From ten metres<br><span text="[#E0A82E]">to orbit.</span>
</h1>

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">The Distance · Problem 2</div>

# A Household Limit in Orbit

<div class="grid grid-cols-[1.1fr_1fr] gap-8 mt-3">
<div>

<img :src="'figures/tutorial6/two-distances.svg'" class="fig" style="height: 165px" alt="Left: an emissions test, with an antenna 10 metres from a product and a limit of 30 decibel microvolts per metre in 120 kilohertz. Right: the same emission from a satellite 550 kilometres above a radio telescope, 55,000 times further away.">

Suppose a satellite at 550 km just meets the limit for household electronics, spread evenly over the 120 kHz bandwidth.

1. Convert the limit at 10 m to W/m²/Hz.
2. Find its level at the telescope, in Jy.
3. Compare it with the 1.26 Jy threshold.

</div>
<div v-click="1" class="mt-6">

$$E = 10^{30/20} = 31.6\ \mu\text{V/m}$$

$$S_{10} = \frac{E^2}{377\,(120\ \text{kHz})} = 2.2\times10^{-17}\ \text{W/m}^2\text{/Hz}$$

$$S = S_{10}\left(\frac{10}{550\,000}\right)^2 = 0.73\ \text{Jy}$$

<div class="say small">

This is 2.4 dB below the threshold. One satellite that met the household limit would be acceptable.

</div>
</div>
</div>

<!--
Clock 0:15 to 0:20. E squared over 377 is 2.65e-12 W/m^2 in the 120 kHz bandwidth. Assumptions: the satellite radiates equally in all directions and its emission is steady. This is the same conversion the 2023 paper makes: 30 dB(uV/m) at 10 m is -45.6 dBm/MHz. The CISPR limit uses a quasi-peak detector; the paper, like us, treats it as an average.
-->

---
part: 2
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">The Distance · Problem 3</div>

# The Same Product on the Ground

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-4">
<div>

A computer that just meets the household limit is placed 10 m from a telescope antenna.

1. By how many dB does it exceed the 1.26 Jy threshold?
2. In free space, how far away would it have to be?
3. Why does a remote site solve this for the computer, but not for a satellite?

</div>
<div v-click="1" class="mt-4">

$$10\log_{10}\frac{2.2\times10^{-17}}{1.26\times10^{-26}} = 92\ \text{dB}$$

$$d = 10\times10^{92/20} \approx 400\ \text{km}$$

On the ground, hills and the curve of the Earth block the path long before 400 km. A satellite always has a clear path from above.

<div class="say small">

This is why some equipment near the SKA-Low antennas must radiate [over 100 dB less](https://arxiv.org/abs/2409.11767) than commercial limits allow.

</div>
</div>
</div>

<!--
Set this as self-study in a 50-minute class; it takes 4 to 5 minutes. With unrounded values the distance is 420 km. The 100 dB requirement is quoted by Bassa et al. 2024 for the power and signal distribution boxes close to the SKA-Low antennas; the computers are in a shielded building. Compare Lecture 6: 100 dB of shielding is possible only if every opening and cable is treated.
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · The Sum</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
One is acceptable.<br><span text="[#E0A82E]">Thousands are not.</span>
</h1>

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">The Sum · Predict</div>

# Does the Constellation Pass?

<div class="say small" mt-4 mr-32>

A constellation has 4,408 satellites at 550 km. Each one, when overhead, is 2.4 dB **below** the threshold. Where is the total?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Below it: every satellite passes', 'About 11 dB above it', 'About 34 dB above it']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

**About 11 dB above.** The powers add, but not 4,408 times: most satellites are below the horizon, and those near the horizon are far away.

A test on one product cannot show this.

</div>
</div>

<!--
Clock 0:20 to 0:22. The third option is 10 log10(4408) = 36 dB, less the 2.4 dB margin: it assumes every satellite is overhead at once. The next two slides find the answer. 4,408 is the size of the first phase of Starlink, the case simulated in the 2023 paper.
-->

---
layout: video
part: 3
video: /videos/tutorial6/T6-2-ConstellationSum-Blender.mp4
vtitle: The noise of 4,408 satellites adds up at a telescope
---

<div class="eyebrow">The Sum</div>

# Adding Up the Sky

::right::

<div class="label">Idea</div>

One satellite overhead gives 0.73 Jy, below the 1.26 Jy threshold. Of 4,408 satellites about 175 are above the horizon at any time, and their powers add to about 17 Jy.

<div class="label">Learning outcome</div>

Explain why a constellation can exceed a threshold that each of its satellites meets.

<!--
Clock 0:22 to 0:24. The Earth, the orbits and the horizon are to scale; the satellites and the telescope are enlarged, and time runs 25 times faster. The total on the scale is the sum over exactly the satellites shown, so it moves a little as they move. Orbit planes are random, as in the calculation on the next slide.
-->

---
part: 3
glow: right
---

<div class="eyebrow">The Sum</div>

# How Many Are in View?

<img :src="'figures/tutorial6/visible-cap.svg'" class="fig mt-1" style="height: 175px" alt="Drawn to scale: the curved Earth with a telescope at the top and satellites in orbit 550 kilometres above it. The overhead satellite is 550 kilometres away and those on the horizon are 2,700 kilometres away. Others are below the horizon.">

<div class="grid grid-cols-2 gap-10 mt-3">
<div>

For orbits at height $h$ spread evenly around the Earth, of radius $R = 6371$ km, the fraction above the horizon is

$$\frac{h}{2(R+h)} = \frac{550}{2(6921)} = 4\%$$

</div>
<div>

That is 175 of 4,408 satellites. Weighting each by $1/d^2$, they give the same total as

$$24\ \text{satellites directly overhead.}$$

</div>
</div>

<!--
Clock 0:24 to 0:26. The figure is to scale. The fraction is the area of a spherical cap divided by the area of the sphere. The weighted sum is N h^2 ln[((R+h)^2 - R^2)/h^2] / (4R(R+h)) = 24.1; it can be set as an exercise in integration.
Real orbits are not spread evenly. An inclination of 53 degrees crowds the satellites near 53 degrees latitude, close to LOFAR and to Glasgow (56 N). For a telescope at 53 N the script gives 215 in view and an equivalent of 39 overhead, 2 dB more.
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">The Sum · Problem 4</div>

# What Must Each One Meet?

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-3">
<div>

The constellation is equivalent to 24 satellites overhead, each giving 0.73 Jy if it meets the household limit.

1. Find the total, and compare it with 1.26 Jy.
2. What limit, in dB$\mu$V/m at 10 m, must each satellite meet?

<img v-click="1" :src="'figures/tutorial6/level-ladder.svg'" class="fig mt-3" style="height: 165px" alt="A scale of the field of one satellite at 10 metres, in decibel microvolts per metre. Needed: 11.7. Household limit: 30. Measured: 21 to 39.">

</div>
<div v-click="1" class="mt-3">

$$S_{\text{total}} = 24(0.73) = 17.5\ \text{Jy}$$

$$10\log_{10}\frac{17.5}{1.26} = 11.4\ \text{dB over}$$

$$30 - 11.4 = 18.6\ \text{dB}\mu\text{V/m}$$

The [published simulation](https://arxiv.org/abs/2307.02316) uses real orbits and antenna patterns, and requires **11.7 dB$\mu$V/m**.

<div class="say small">

First-generation satellites measured 21 to 39 dB$\mu$V/m: 9 to 27 dB above what is needed. The second generation is 7 to 15 dB stronger on average.

</div>
</div>
</div>

<!--
Clock 0:26 to 0:31. Our estimate is less strict than the simulation for two reasons: orbits crowd near 53 degrees latitude, and the ITU criterion must hold for 98% of the time and not only on average.
Measured values and the 11.7 dB(uV/m) limit are restated in Bassa et al. 2024, Section 4. In the protected band, v2-Mini satellites are on average 15 dB brighter and the Direct to Cell version 7 dB brighter than the first generation, at the same distance. 15 dB is the factor of 32 quoted in the abstract.
-->

---
layout: video
part: 3
video: /videos/tutorial6/T6-3-BeamCrossing-Blender.mp4
vtitle: Satellites cross the main beam of a radio telescope
---

<div class="eyebrow">The Sum</div>

# Through the Main Beam

::right::

<div class="label">Idea</div>

A telescope receives a little from every direction, but 1000 times more in its main beam. A satellite raises the reading from 0.1 to 100 Jy as it crosses. Those readings are deleted.

<div class="label">Learning outcome</div>

Read an antenna pattern, and say what it does to a source that moves across it.

<!--
Clock 0:31 to 0:33. The green surface is the gain in dBi of a tapered 25 m aperture at 151 MHz, with a floor of 0 dBi for the far side; its angles are true. Satellites are drawn at an arbitrary distance and move four times faster than in reality. Several arrive close together to show what a dense constellation does. A reading of 100 Jy assumes the brighter second-generation satellites.
-->

---
part: 3
glow: right
---

<div class="eyebrow">The Sum</div>

# When One Crosses the Beam

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

The threshold assumes interference arriving from the side, with a gain of 0 dBi. In its main beam a telescope has far more gain. For a 25 m dish at 151 MHz ($\lambda = 1.98$ m, 70% efficient):

$$G = 0.7\left(\frac{\pi D}{\lambda}\right)^2 = 1100 = 30\ \text{dB}$$

In the main beam, the acceptable level is therefore 1000 times lower, near **1 mJy**.

</div>
<div>

A satellite overhead moves at about 0.8° per second, so it takes about **7 seconds** to cross this dish's 5.4° beam.

A 100 Jy satellite, averaged over the standard 2000 s, still leaves

$$100\times\frac{7}{2000} = 0.35\ \text{Jy} = 350\ \text{mJy}$$

<div class="say small">

That is over 300 times too much, so astronomers delete the affected data. With enough satellites, one is always in the way.

</div>
</div>
</div>

<!--
Clock 0:33 to 0:35. The gain formula is Lecture 10's effective area turned round: G = 4 pi A / lambda^2. Angular speed overhead: 7.6 km/s over 550 km is 0.79 degrees per second. The beamwidth is roughly 1.2 lambda/D = 0.095 rad = 5.4 degrees. An array such as LOFAR forms much narrower beams, 0.4 degrees, which a satellite crosses in half a second, but it watches many of them at once.
100 Jy is the top of the range measured from second-generation satellites near 120 and 161 MHz.
-->

---
layout: video
part: 3
video: /videos/tutorial6/T6-4-DataLoss-Blender.mp4
vtitle: What satellites leave in a telescope's data
---

<div class="eyebrow">The Consequences</div>

# What Is Left of the Data

::right::

<div class="label">Idea</div>

The signal appears only after averaging many records. Deleting the spoiled ones leaves fewer, so the average is noisier: the noise grows as $1/\sqrt{N}$. Interference weaker than the noise of one record is never found, and stays in the average.

<div class="label">Learning outcome</div>

Explain why deleting data does not remove all interference.

<!--
Clock 0:35 to 0:37. Simulated data, not a measurement. 61% of the records are deleted here, so the noise of the average rises by 1/sqrt(0.39) = 1.6, and 2.6 times the observing time would be needed to recover it. The number of passes was chosen to make the effect visible. The last step is the serious one for early-Universe experiments, which average for hundreds of hours. Colours: green is the astronomical signal, amber is interference.
-->

---
part: 3
glow: right
---

<div class="eyebrow">The Consequences</div>

# What Is Left of the Image

<img :src="'figures/tutorial6/after-radio.webp'" class="fig mt-1" style="height: 285px" alt="Three simulated radio images of the same field, 8 degrees wide. First: sharp points, each a distant galaxy. Second: three satellites leave bright streaks and a pattern of fine stripes over the whole image, and the faint points are lost. Third: with the spoiled seconds deleted the stripes are gone, but the background is grainier and the faintest points are hard to see.">

<div class="grid grid-cols-3 gap-8 mt-3">
<div class="text-[15px] leading-snug">

**Simulated:** one minute at 151 MHz with 60 antennas spread over 1.4 km. Each point is a radio galaxy.

</div>
<div class="text-[15px] leading-snug">

Three 100 Jy satellites cross the field. The stripes cover the whole image, not only the tracks.

</div>
<div class="text-[15px] leading-snug">

A third of the minute is left, so the noise is $1/\sqrt{0.33} = 1.7$ times higher.

</div>
</div>

<!--
Clock 0:37 to 0:38. Ask why the stripes reach places no satellite crossed: an array builds its image from the phase differences between pairs of antennas, and each pair responds to a moving source with a fringe pattern over the whole field. Computed in eng3023/satellites/after_effects.py from the exact distance between each satellite and each antenna. The sky is invented.
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · The Rules</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Which receptor<br><span text="[#E0A82E]">does a limit protect?</span>
</h1>

---
part: 4
glow: left
---

<div class="eyebrow">The Rules</div>

# Four Rules and a Gap

<div class="compact mt-5">

| Rule | Written to protect | Limits a satellite's electronics? |
|---|---|---|
| CISPR 32 and similar | Radio reception near equipment on the ground | No, it covers products on the ground |
| Spacecraft EMC standards (ECSS, MIL-STD-461) | The satellite and its launcher from their own equipment | Yes, but by choice, and not for astronomy |
| ITU Radio Regulations | Radio services from each other's transmitters | No specific limit |
| ITU-R RA.769 | Radio telescopes | A threshold for the receptor, not a limit on the source |

</div>

<div class="grid grid-cols-[1.3fr_1fr] gap-10 mt-5">
<div class="say small">

Each rule does its own job. None sets a limit for unintended radiation from thousands of satellites into a radio telescope.

</div>
<div class="say small">

Governments meet in 2027 to review how radio astronomy is protected from satellite constellations.

</div>
</div>

<!--
Clock 0:38 to 0:40. Di Vruno et al. 2023, Section 2: no international agency or space law requires a spacecraft to meet a particular EMC standard. The Radio Regulations address radiation from equipment other than transmitters only in general terms (Article 15.12); see Indermuehle and Lourenco 2026, Section 2.
The 2027 meeting is the World Radiocommunication Conference, WRC-27, agenda item 1.16, under Resolution 681 of WRC-23. It deals with emissions from the satellites' transmitters and with radio quiet zones; whether unintended radiation will be included is not settled.
-->

---
part: 4
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="180" label="click to start" /></div>

<div class="eyebrow">The Rules · Problem 5</div>

# Would a Higher Orbit Help?

<div class="grid grid-cols-[1fr_1.1fr] gap-10 mt-4">
<div>

Someone proposes moving all 4,408 satellites from 550 km to 1100 km, twice as far from the telescope.

1. How does the level of one satellite overhead change?
2. At 1100 km the constellation is equivalent to 71 satellites overhead, not 24. Find the new total.
3. Is this a good solution?

</div>
<div v-click="1" class="mt-4">

$$S_1 = \frac{0.73}{4} = 0.18\ \text{Jy}\quad(-6\ \text{dB})$$

$$S_{\text{total}} = 71(0.18) = 13\ \text{Jy}$$

$$10\log_{10}\frac{13}{17.5} = -1.3\ \text{dB}$$

<div class="say small">

Each satellite is weaker, but more of them are above the horizon: 325 instead of 175. Distance, the usual remedy, gains almost nothing here.

</div>
</div>
</div>

<!--
Clock 0:40 to 0:43. Compare Tutorial 4, where moving one source away was the best fix. For a shell of sources the 1/d^2 loss is nearly cancelled by the number in view. In the limit of a very low shell the cancellation is only broken by the logarithm in the sum. Higher orbits also leave debris in space for much longer.
-->

---
part: 4
glow: left
clicks: 1
---

<div class="eyebrow">Think, Pair, Share</div>

# Source, Path or Receptor?

<div class="grid grid-cols-[1fr_1.6fr] gap-10 mt-4">
<div>

You advise a satellite company. At which point would you spend the money, and why?

<div class="try mt-4" text-base>

Consider the source, the path and the receptor in turn. Which remedy works for **unintended** radiation?

</div>

</div>
<div v-click="1" class="compact">

| Point | Remedy | Does it work here? |
|---|---|---|
| Source | Slower edges, filtering, bonding, shielded cables | **Yes**, but only before launch |
| Path | Radio quiet zone, higher orbit | Hardly: the path is open |
| Receptor | Turn the downlink away as it crosses the beam | Works for the transmitter, not for the electronics |
| Receptor | Delete the affected data | Until a satellite is always in view |

<div class="say small mt-3">

SpaceX now measures its satellites in a test chamber before launch. Some radiation still [appears only in orbit](https://arxiv.org/abs/2608.12999), with the solar panels open.

</div>
</div>
</div>

<!--
Clock 0:43 to 0:46. Take answers before the click. Pointing the downlink away was demonstrated by SpaceX and the Green Bank Telescope: https://arxiv.org/abs/2407.21675.
Give a balanced account: these satellites bring internet access to remote places, and the 2026 paper calls SpaceX's cooperation with astronomers exemplary. The engineering point is that a limit agreed before the design costs little, while a repair after launch is impossible.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Beyond Radio</div>

# The Same Satellites in Visible Light

<img :src="'figures/tutorial6/after-optical.webp'" class="fig mt-1" style="height: 262px" alt="Three simulated telescope images of stars and galaxies, 3.5 degrees wide. First: no satellites. Second: four bright straight trails cross the image. Third: the trails and the pixels beside them are masked, and 86 percent of the image is left.">

<div class="grid grid-cols-[1fr_1.25fr] gap-10 mt-3">
<div class="text-[15px] leading-snug">

**Simulated 30 s exposure.** Satellites reflect sunlight. After dusk and before dawn they are lit while the ground is dark, and each leaves a trail. The masked pixels are lost.

</div>
<div class="text-[15px] leading-snug">

If about 560,000 planned satellites are launched, trails would cross **40%** of Hubble's images and **over 90%** of those of three other space telescopes ([Nature, 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12675296)). The remedies are again at the source: darker surfaces and a different orientation.

</div>
</div>

<!--
Clock 0:46 to 0:47. Borlaff, Marcum and Howell, Nature 648, 51 to 57 (2025): 39.6% for Hubble, and 99.4%, 92% and 97.8% for SPHEREx, ARRAKIHS and Xuntian. The images are simulated (eng3023/satellites/after_effects.py): the sky and the brightness of the trails are invented, and the four trails are placed by hand. A satellite overhead crosses this 3.5 degree field in 4.4 s. The figure of 560,000 comes from plans filed by operators; not all will be launched.
-->

---
part: 4
glow: left
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# Simulate a Constellation

<div class="say small" mt-3>Have AI write a script that adds up the noise from a whole constellation, then check it against today's results.</div>

<div grid grid-cols-2 gap-8 mt-5>
<div class="prompt">

**Start from a prompt like**

“Write a Python script that places N satellites at random on a sphere at height h above the Earth. For a telescope on the ground, count those above the horizon and add their flux densities, falling as 1/d². Each gives 30 dBµV/m at 10 m in 120 kHz. Report the total in jansky.”

</div>
<div class="verify">

**Then verify it**

- One satellite at 550 km gives 0.73 Jy
- 4,408 satellites at 550 km: about 175 in view and 17.6 Jy
- At 1100 km: about 325 in view and 13 Jy

</div>
</div>

<div class="ai-foot">Copilot is available with your UofG account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
Clock 0:47 to 0:48. The task itself is after the tutorial. Extension: incline the orbits at 53 degrees and move the telescope from the equator to Glasgow. Our version is eng3023/satellites/constellation.py.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

Clocks, power supplies and cables radiate, even on a satellite that transmits at a quite different frequency.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

An emission limit protects **the receptor it was written for**. Check it against the receptor you have.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

Powers from many sources add. A product that passes alone can fail as part of a constellation.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

When the path is open, only the source is left, and it must be right before launch.

</div></div>
</div>

<div class="skills"><b>Skills you used today:</b> converting an emission limit to a flux density; reading a measured spectrum; adding many sources; judging whether a standard fits the problem.</div>

<!--
Clock 0:48 to 0:50. Back to the problem: the satellites' electronics radiate at 150 MHz; the household limit would be enough for one satellite but about 11 dB too weak for the constellation, and it does not apply in orbit anyway.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Tutorial 6</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Reading: Di Vruno et al., Unintended electromagnetic radiation from Starlink satellites detected with LOFAR, Astronomy & Astrophysics 676, A75, 2023</div>

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

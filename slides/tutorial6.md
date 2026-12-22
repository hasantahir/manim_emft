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
Part 1, the source, 0:06 to 0:13 (observed spectrum, Problem 1, video).
Part 2, the distance, 0:13 to 0:18 (Problem 2).
Part 3, the sum, 0:18 to 0:33 (vote, videos, visible satellites, Problem 3, what is left of the data).
Part 4, the rules, 0:33 to 0:45 (who is protected, remedies, visible light, AI).
Close, 0:45 to 0:50.
All calculations use decibels: subtract for distance, add for number. The unit used by astronomers, the jansky, appears only in these notes.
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

Hydrogen gas emits radio waves at 1420 MHz. On their way to us through an expanding Universe the waves were stretched. Those from the time of the first galaxies now arrive near **150 MHz**.

The part of the spectrum from 150.05 to 153 MHz is reserved for radio astronomy.

</div>
<div>

These signals are extremely weak. To protect telescopes, the ITU recommends that interference in this band stays below about

$$0.8\ \text{nV/m} = -62\ \text{dB}\mu\text{V/m}$$

The limit for household electronics, 10 m away, is **+30 dB$\mu$V/m**.

</div>
</div>

<!--
Clock 0:02 to 0:04. ITU stands for International Telecommunication Union. The recommendation is ITU-R RA.769-2, Table 1: -259 dB(W/m^2/Hz) for the 150.05 to 153 MHz band, for interference from the side of the telescope averaged over 2000 s. We state it as a field in the 120 kHz bandwidth used by the household limit, so that the two can be compared directly: E = sqrt(377 x 1.26e-26 x 120e3) = 0.75 nV/m, or -62.4 dB(uV/m). Astronomers use another unit, the jansky (1 Jy = 1e-26 W/m^2/Hz); the threshold is 1.26 Jy.
The wave is drawn with the true stretch of 9.4 times (redshift 8.4, about 600 million years after the Big Bang).
-->

---
glow: right
---

<div class="eyebrow">Toolkit</div>

# Three Rules in Decibels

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

**Reading a level:** dB$\mu$V/m compares a field with 1 $\mu$V/m. So 0 dB$\mu$V/m is 1 $\mu$V/m, 20 dB$\mu$V/m is 10 $\mu$V/m, and $-20$ dB$\mu$V/m is 0.1 $\mu$V/m.

</div>

<!--
Clock 0:04 to 0:06. From Lectures 1, 4, 9 and 10. The second rule holds when the sources are not synchronised, as here: their powers add, not their fields. That is why it has a 10 and not a 20.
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
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="180" label="click to start" /></div>

<div class="eyebrow">The Source · Problem 1</div>

# Which Lines Share a Clock?

<div class="grid grid-cols-2 gap-10 mt-6">
<div>

Three of the narrow lines were seen at **125, 150 and 175 MHz**.

1. They could all be harmonics of one clock. What is its highest possible frequency?
2. Which harmonic is the 150 MHz line?
3. What would you measure next, to test your answer?

</div>
<div v-click="1">

The lines are 25 MHz apart:

$$125 = 5\times 25,\quad 150 = 6\times 25,\quad 175 = 7\times 25$$

A **25 MHz clock** fits, and 150 MHz is its **6th harmonic**.

**Test:** look for the other harmonics, such as 50, 75 and 100 MHz.

</div>
</div>

<!--
Clock 0:08 to 0:11. The 2023 paper proposes the 25 MHz clock. It is still a hypothesis: in 2024 nothing was found at 50 or 75 MHz above 10 Jy, and 25 MHz itself could not be tested because of interference on the ground. The sixth harmonic is even, so the waveform would not be an exact square wave.
If asked about the other two lines: 143.05 MHz is a French radar reflected by the satellites, and 135 MHz is unexplained.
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
Clock 0:11 to 0:13. The field lines are the exact solution for a half-wave wire carrying a sinusoidal current; the satellite's own metal is left out of the calculation. The satellite is a simplified model, not a copy of a real one, and the 1 m cable is an example: the circuits responsible have not been published.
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

Suppose a satellite just meets the household limit: 30 dB$\mu$V/m at 10 m.

1. It orbits 550 km up. By how many dB is its field weaker at the telescope than at 10 m?
2. What is its field at the telescope, in dB$\mu$V/m?
3. Is that below the telescope's $-62$ dB$\mu$V/m?

</div>
<div v-click="1" class="mt-6">

**1.** Rule 1, for 10 m to 550 000 m:

$$20\log_{10}\frac{550\,000}{10} = 95\ \text{dB}$$

**2.** Subtract:

$$30 - 95 = -65\ \text{dB}\mu\text{V/m}$$

**3.** Yes, by about 2 dB.

<div class="say small">

One satellite that meets the household limit does no harm.

</div>
</div>
</div>

<!--
Clock 0:13 to 0:18. Unrounded: 94.8 dB, -64.8 dB(uV/m), and 2.4 dB below the threshold of -62.4. Assumptions: the satellite radiates equally in all directions and its emission is steady. In the astronomers' unit it gives 0.73 Jy against 1.26 Jy.
Extension for a fast pair: the same product 10 m from the telescope would be 30 + 62 = 92 dB too strong. In free space it would have to be about 400 km away. On the ground, hills and the curve of the Earth block the path long before that; a satellite always has a clear path from above. Near the SKA-Low antennas some equipment must radiate over 100 dB less than commercial limits allow (Bassa et al. 2024).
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

A constellation has 4,408 satellites. Each one, when overhead, is about 2 dB **below** the telescope's limit. Where is the total?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Below it: every satellite passes', 'About 11 dB above it', 'About 34 dB above it']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

**About 11 dB above.** The powers add, but not 4,408 times: most satellites are below the horizon, and those near the horizon are far away.

A test on one product cannot show this.

</div>
</div>

<!--
Clock 0:18 to 0:20. The third option is 10 log10(4408) = 36 dB, less the 2.4 dB margin: it assumes every satellite is overhead at once. The next two slides find the answer. 4,408 is the size of the first phase of Starlink, the case simulated in the 2023 paper.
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

One satellite stays below the telescope's limit. Of 4,408, about 175 are above the horizon at any time, and their powers add to about 14 times the limit.

<div class="label">Learning outcome</div>

Explain why a constellation can exceed a limit that each of its satellites meets.

<!--
Clock 0:20 to 0:21. The Earth, the orbits and the horizon are to scale; the satellites and the telescope are enlarged, and time runs 25 times faster. The total on the scale is the sum over exactly the satellites shown, so it moves a little as they move. Orbit planes are random, as in the calculation on the next slide.
-->

---
part: 3
glow: right
---

<div class="eyebrow">The Sum</div>

# How Many Are in View?

<img :src="'figures/tutorial6/visible-cap.svg'" class="fig mt-1" style="height: 175px" alt="Drawn to scale: the curved Earth with a telescope at the top and satellites in orbit 550 kilometres above it. The overhead satellite is 550 kilometres away and those on the horizon are 2,700 kilometres away. Others are below the horizon.">

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

**Most are below the horizon.** Only about 4% are in view at any time: **175 of 4,408**.

</div>
<div>

**Most of those are far away.** Near the horizon a satellite is 2,700 km away, not 550 km. Together, the 175 give the same power as **24 directly overhead**.

</div>
</div>

<!--
Clock 0:21 to 0:23. The figure is to scale. For those who want the calculation: the fraction in view is the area of a spherical cap divided by the area of the sphere, h/(2(R+h)) = 4%. Weighting each satellite by 1/d^2 gives N h^2 ln[((R+h)^2 - R^2)/h^2] / (4R(R+h)) = 24.1.
Real orbits are not spread evenly. An inclination of 53 degrees crowds the satellites near 53 degrees latitude, close to Glasgow (56 N); for a telescope there the total is 2 dB higher.
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">The Sum · Problem 3</div>

# What Must Each One Meet?

<div class="grid grid-cols-[1fr_1.1fr] gap-10 mt-3">
<div>

The constellation counts as 24 satellites overhead. Each gives $-65$ dB$\mu$V/m at the telescope.

1. By how many dB do 24 equal sources raise the level?
2. How far is the total above $-62$ dB$\mu$V/m?
3. What limit at 10 m should each satellite meet instead of 30 dB$\mu$V/m?

<img v-click="1" :src="'figures/tutorial6/level-ladder.svg'" class="fig mt-3" style="height: 150px" alt="A scale of the field of one satellite at 10 metres, in decibel microvolts per metre. Needed: 11.7. Household limit: 30. Measured: 21 to 39.">

</div>
<div v-click="1" class="mt-3">

**1.** Rule 2: $\;10\log_{10} 24 = 14$ dB

**2.** Total: $\;-65 + 14 = -51$ dB$\mu$V/m, which is **11 dB too high**

**3.** Each must be 11 dB lower:

$$30 - 11 = 19\ \text{dB}\mu\text{V/m}$$

A [detailed simulation](https://arxiv.org/abs/2307.02316) with real orbits asks for even less: **11.7 dB$\mu$V/m**.

<div class="say small">

Satellites in orbit were measured at 21 to 39 dB$\mu$V/m, so all of them are above what is needed.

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

<div class="eyebrow">The Sum</div>

# Through the Main Beam

::right::

<div class="label">Idea</div>

A telescope is a very directional antenna. It receives 1000 times more power (30 dB) from its main beam than from the side. Readings taken while a satellite is in the beam have to be deleted.

<div class="label">Learning outcome</div>

Read an antenna pattern, and say what it does to a source that moves across it.

<!--
Clock 0:28 to 0:30. The green surface is the gain of a 25 m dish at 151 MHz, in dBi; its angles are true. The gain follows from Lecture 10: G = 0.7 (pi D / lambda)^2 = 1100, or 30 dB. The beam is about 1.2 lambda/D = 5.4 degrees wide, and a satellite overhead moves 0.8 degrees per second, so it takes about 7 s to cross. Satellites are drawn at an arbitrary distance and four times faster than in reality. Several arrive close together to show what a dense constellation does.
A bright satellite (100 Jy) that crosses once, averaged over the ITU's 2000 s, still leaves 350 mJy, over 300 times too much for a source in the main beam.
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

The signal is so weak that it appears only when many readings are averaged. Deleting the spoiled readings leaves fewer, so the average is noisier. Interference too weak to notice is not deleted, and it stays in the average.

<div class="label">Learning outcome</div>

Explain why deleting data does not remove all interference.

<!--
Clock 0:30 to 0:32. Simulated data, not a measurement. The noise of an average falls as 1/sqrt(N). 61% of the records are deleted here, so the noise of the average rises by 1/sqrt(0.39) = 1.6, and 2.6 times the observing time would be needed to recover it. The number of passes was chosen to make the effect visible. The last step is the serious one for early-Universe experiments, which average for hundreds of hours. Colours: green is the astronomical signal, amber is interference.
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

**A simulated radio image** of the sky, one minute long. Each point is a distant galaxy.

</div>
<div class="text-[15px] leading-snug">

Three satellites pass. Their stripes cover the whole image, and the faint galaxies are lost.

</div>
<div class="text-[15px] leading-snug">

The spoiled seconds are deleted. Only a third of the data is left, so the image is noisier.

</div>
</div>

<!--
Clock 0:32 to 0:33. The telescope is an array of 60 antennas spread over 1.4 km, at 151 MHz, and the satellites are bright ones (100 Jy). With a third of the data the noise is 1/sqrt(0.33) = 1.7 times higher.
If asked why the stripes reach places no satellite crossed: an array builds its image from the phase differences between pairs of antennas, and each pair responds to a moving source with a fringe pattern over the whole field. Computed in eng3023/satellites/after_effects.py from the exact distance between each satellite and each antenna. The sky is invented.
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

| Rule | Written to protect | Does it limit a satellite's electronics? |
|---|---|---|
| Household limit (CISPR 32) | Radios and TVs near the product | No, only products on the ground |
| Spacecraft EMC standards | The satellite from its own equipment | Yes, but not to protect astronomy |
| ITU Radio Regulations | Radio users from each other's transmitters | No, only transmitters have specific limits |
| ITU level for telescopes (RA.769) | Radio telescopes | No, it only says how much is too much |

</div>

<div class="grid grid-cols-[1.3fr_1fr] gap-10 mt-5">
<div class="say small">

Each rule does its own job. None limits what the electronics of thousands of satellites send into a radio telescope.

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
Clock 0:36 to 0:41. Take answers before the click. Pointing the downlink away was demonstrated by SpaceX and the Green Bank Telescope: https://arxiv.org/abs/2407.21675.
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
Clock 0:41 to 0:43. Borlaff, Marcum and Howell, Nature 648, 51 to 57 (2025): 39.6% for Hubble, and 99.4%, 92% and 97.8% for SPHEREx, ARRAKIHS and Xuntian. The images are simulated (eng3023/satellites/after_effects.py): the sky and the brightness of the trails are invented, and the four trails are placed by hand. A satellite overhead crosses this 3.5 degree field in 4.4 s. The figure of 560,000 comes from plans filed by operators; not all will be launched.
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

“Write a Python script that places 4,408 satellites at random on a sphere 550 km above the Earth. For a telescope on the ground, count those above the horizon. Each gives 30 dBµV/m at 10 m, and the field falls as 1/distance. Add the powers and report the total in dBµV/m.”

</div>
<div class="verify">

**Then verify it**

- One satellite overhead gives $-65$ dBµV/m
- About 175 satellites are in view
- The total is about $-51$ dBµV/m, 11 dB above the telescope's limit

</div>
</div>

<div class="ai-foot">Copilot is available with your UofG account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
Clock 0:43 to 0:45. The task itself is after the tutorial. Extension: incline the orbits at 53 degrees and move the telescope from the equator to Glasgow. Our version is eng3023/satellites/constellation.py.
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

<div class="skills"><b>Skills you used today:</b> working out a level at a distance in decibels; finding a clock from its harmonics; adding many sources; judging whether a standard fits the problem.</div>

<!--
Clock 0:45 to 0:50. Back to the problem: the satellites' electronics radiate at 150 MHz; the household limit would be enough for one satellite but about 11 dB too weak for the constellation, and it does not apply in orbit anyway.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Tutorial 6</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Reading: Di Vruno et al., Unintended electromagnetic radiation from Starlink satellites detected with LOFAR, Astronomy & Astrophysics 676, A75, 2023</div>

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

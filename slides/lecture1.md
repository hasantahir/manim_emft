---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 1: Introduction to EMC'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 1: what EMC is, the three elements
  of every interference problem, the four coupling paths, and why fast edges radiate.
  Hasan T Abbas, University of Glasgow.
lectureTag: 'ENG3023 · Lecture 1'
parts: ['The Course', 'What Is EMC?', 'Coupling Paths', 'Spectra and Cures']
highlighter: shiki
colorSchema: light
transition: fade-out
lineNumbers: false
drawings:
  persist: false
mdc: true
routerMode: hash
fonts:
  provider: none
exportFilename: ENG3023-Lecture-1-Introduction-to-EMC
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Introduction to <span>EMC</span></h1>

<div class="cv-sub">Lecture 1: sources, coupling paths and receptors</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Thirty seconds. Welcome. This first lecture is an overview: what EMC means, why it is a legal requirement, the three elements of every interference problem, the four ways energy couples from a source to a receptor, and why fast digital edges are the main source of trouble.

THE PLAN (50 minutes). Each slide's notes start with its clock window.
Opening, 0:00 to 0:03: three questions for today.
Part 1, the course, 0:03 to 0:10.
Part 2, what is EMC, 0:10 to 0:22.
Part 3, coupling paths, 0:22 to 0:36, four short videos.
Part 4, spectra and cures, 0:36 to 0:47, two short videos.
Close, 0:47 to 0:50.

VIDEOS. Every video is about 30 seconds with no sound. Play it once without talking, then say the learning outcome in one sentence. If time is short, skip the radiated-coupling video (it returns in the antennas lectures).

Revised from the earlier ENG3023 Lecture 1 deck. The course arrangement follows this year's lineup (no transmission-line block).
-->

---
glow: right
clicks: 3
---

<div class="eyebrow">Today</div>

# Three Questions for Today

<div class="flex flex-col gap-6 mt-6">
  <div v-click="1" class="numrow"><span class="big-number text-gradient" text-4xl>1</span><span><b class="say small">Why can a TV booster disturb an aircraft?</b> <span text-lg>Every interference problem has a source, a path and a receptor.</span></span></div>
  <div v-click="2" class="numrow"><span class="big-number text-gradient" text-4xl>2</span><span><b class="say small">How does energy get from one circuit to another?</b> <span text-lg>Four coupling paths: shared impedance, electric field, magnetic field, radiation.</span></span></div>
  <div v-click="3" class="numrow"><span class="big-number text-gradient" text-4xl>3</span><span><b class="say small">Why do fast digital edges cause trouble?</b> <span text-lg>Their spectrum reaches high frequencies, where wires radiate.</span></span></div>
</div>

<p class="say small" mt-8>By the end you should be able to <span class="mark">name the source, path and receptor</span> of any interference problem.</p>

<!--
Clock 0:01 to 0:03 (2 min).

One question per click. These three questions are the spine of the whole course: question 2 is answered by Maxwell's equations (Lectures 2 and 3), question 3 by plane waves, shielding and antennas.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · The Course</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
What we cover,<br><span text="[#E0A82E]">and how it is assessed.</span>
</h1>

---
part: 1
glow: left
---

<div class="eyebrow">The Course</div>

# Course Information

<div class="grid grid-cols-[1fr_1.15fr] gap-12 mt-8 items-start">
<div>
  <div class="label">Assessment</div>
  <div class="flex gap-10 items-end mt-3">
    <div><div class="big-number text-gradient" text-6xl>85%</div><div text-lg mt-2>examination</div></div>
    <div><div class="big-number text-warm" text-6xl>15%</div><div text-lg mt-2>lab reports and attendance</div></div>
  </div>
</div>
<div>
  <div class="label">The examination</div>
  <ul>
    <li>Same format as last year: two sections.</li>
    <li><b>Section A</b>: attempt all questions (50 marks).</li>
    <li><b>Section B</b>: answer two of three questions (50 marks).</li>
  </ul>
  <p class="footnote" mt-6>Full specification: Course Catalogue, <a href="https://www.gla.ac.uk/coursecatalogue/course/?code=ENG3023">gla.ac.uk/coursecatalogue/course/?code=ENG3023</a>. The assessment split above differs from the catalogue entry.</p>
</div>
</div>

<!--
Clock 0:03 to 0:05 (2 min).

Carried over from last year's deck: 85% exam, 15% labs. CHECK before the lecture that the split and exam format are still right for this session.
-->

---
part: 1
glow: right
---

<div class="eyebrow">The Course</div>

# Course Arrangement

<table mt-4 class="compact">
  <thead><tr><th style="width:8%">Block</th><th style="width:47%">Topic</th><th>What you will be able to do</th></tr></thead>
  <tbody>
    <tr><td><b>1</b></td><td>Introduction to EMC</td><td>Name the source, path and receptor; spot the coupling path</td></tr>
    <tr><td><b>2</b></td><td>Maxwell's equations and their links to EMC</td><td>Read each law as a coupling mechanism</td></tr>
    <tr><td><b>3</b></td><td>Plane waves: free space, lossy media, skin depth, shielding</td><td>Calculate the shielding effectiveness of a metal enclosure</td></tr>
    <tr><td><b>4</b></td><td>Boundary value problems</td><td>Apply boundary conditions; method of images; Laplace's equation</td></tr>
    <tr><td><b>5</b></td><td>The Smith chart and matching networks</td><td>Design an L-network or a stub match on the chart</td></tr>
    <tr><td><b>6</b></td><td>Antennas: from current source to radiation</td><td>Estimate the radiation from a wire and from common-mode currents</td></tr>
  </tbody>
</table>

<p class="say small" mt-6>Plus <span class="mark">tutorials</span> with feedback, and <span class="mark">three laboratories</span> (15%).</p>

<!--
Clock 0:05 to 0:07 (2 min).

This year's lineup: introduction (1 lecture), Maxwell and EMC (2), plane waves and shielding (3 to 4, with a tutorial and examples that refer to the labs), boundary value problems (more depth than the previous course), Smith chart matching (1 lecture and 1 tutorial), antennas (2).

Every block has short animations, like the ones you will see today. They are there to make the mathematics visible.
-->

---
part: 1
glow: left
---

<div class="eyebrow">The Course</div>

# Laboratories

<div class="flex flex-col gap-5 mt-8">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><span><b class="say small">Crosstalk</b> <span text-lg>coupling between neighbouring conductors (Part 3 today)</span></span></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><span><b class="say small">Electromagnetic transmission line</b> <span text-lg>waves on a guided structure</span></span></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><span><b class="say small">Step response of a transmission line</b> <span text-lg>fast edges, reflections and ringing</span></span></div>
</div>

<ul mt-8>
  <li>Timetabled practical sessions; all three labs run concurrently.</li>
  <li>Each lab report answers 10 to 20 questions (shown in <b><i>bold italic</i></b> in the lab sheet).</li>
</ul>

<!--
Clock 0:07 to 0:08 (1 min).

Lab titles carried over from last year. CHECK the timetable and groups on Moodle.
-->

---
part: 1
glow: right
---

<div class="eyebrow">The Course</div>

# Reading and Resources

<div class="cols grid-cols-2 mt-8">
<div>
  <div class="label">Books</div>
  <ul>
    <li>F. T. Ulaby, <i>Fundamentals of Applied Electromagnetics</i></li>
    <li>C. R. Paul, <i>Introduction to Electromagnetic Compatibility</i> (e-book in the library)</li>
    <li>D. M. Pozar, <i>Microwave Engineering</i>, Wiley</li>
  </ul>
</div>
<div>
  <div class="label">Online</div>
  <ul>
    <li><a href="https://learnemc.com/">learnemc.com</a>: tutorials and calculators</li>
    <li><a href="https://www.emcstandards.co.uk/">emcstandards.co.uk</a>: EMC standards and design guides</li>
    <li><a href="https://www.signalintegrityjournal.com/">signalintegrityjournal.com</a></li>
    <li><i>IEEE Transactions on Electromagnetic Compatibility</i></li>
  </ul>
</div>
</div>

<!--
Clock 0:08 to 0:09 (1 min).

Paul is the closest to this course; Ulaby for the field theory; Pozar for the Smith chart and matching.
-->

---
part: 1
glow: left
---

<div class="eyebrow">The Course</div>

# How to Study This Course

<div class="grid grid-cols-[1fr_1.5fr] gap-10 mt-4 items-center">
<div>
  <div class="flex flex-col gap-4">
    <div class="numrow"><span class="big-number text-gradient" text-3xl>1</span><span><b>Understand the physics</b>: Maxwell's equations, waves, antennas</span></div>
    <div class="numrow"><span class="big-number text-gradient" text-3xl>2</span><span><b>Model</b>: circuits first, then numerical field solvers</span></div>
    <div class="numrow"><span class="big-number text-gradient" text-3xl>3</span><span><b>Measure</b>: instruments and test setups</span></div>
  </div>
  <p class="say small" mt-8>Practise problems every week. EMC is learnt by <span class="mark">doing</span>.</p>
</div>
<div class="flex flex-col gap-3">
  <div><img src="/figures/lecture1/anechoic.svg" class="fig" style="height: 165px" alt="Schematic of a semi-anechoic chamber: a shielded room lined with RF-absorbing cones. The equipment under test sits on a turntable and radiates; an antenna on a mast scans in height and feeds an EMI receiver outside the room."><div class="footnote text-center">Anechoic chamber: measures radiated emissions</div></div>
  <div><img src="/figures/lecture1/vna.svg" class="fig" style="height: 140px" alt="Schematic of a vector network analyser with two ports connected by cables to a device under test. Arrows show the incident wave, the reflected wave S11 and the transmitted wave S21."><div class="footnote text-center">Vector network analyser: measures reflection and transmission</div></div>
</div>
</div>

<!--
Clock 0:09 to 0:10 (1 min).

Two instruments that appear again and again. The anechoic chamber absorbs reflections so that an antenna sees only what the equipment under test (EUT) radiates; the turntable and the height scan find the worst-case direction. The VNA measures how much of a wave is reflected (S11) and transmitted (S21); we use it in the labs and in the Smith chart block.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · What Is EMC?</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Every device is a transmitter,<br><span text="[#E0A82E]">and a receiver.</span>
</h1>

---
part: 2
glow: right
---

<div class="cues"><span class="cue">Think, pair</span><Countdown :seconds="60" label="click to start" /></div>

<div class="eyebrow">What Is EMC?</div>

# Why Switch Off Devices for Take-Off?

<div class="grid grid-cols-[1.35fr_1fr] gap-10 mt-6 items-center">
  <Youtube id="maBdtd_OAqA" width="100%" height="300" />
  <div>
    <p class="say small">Why were passengers asked to switch off electronic devices during take-off and landing?</p>
    <p text-lg mt-6 class="muted">Write down one way a phone could affect the aircraft. Which part of the aircraft would it reach, and how?</p>
  </div>
</div>

<!--
Clock 0:10 to 0:13 (3 min).

Play the clip (needs the internet; youtube.com/watch?v=maBdtd_OAqA). Then one minute in pairs.

Good answers: a phone transmits (up to about 2 W on older networks) and its harmonics or the transmitted carrier can reach the navigation and communication receivers through the air (radiated) or through the cabin wiring (conducted then radiated). Take-off and landing are the phases where the aircraft relies most on its radio aids and where there is least time to recover.
-->

---
part: 2
glow: left
---

<div class="eyebrow">What Is EMC?</div>

# A Real Case: a TV Booster and an Aircraft

<div class="grid grid-cols-[1.5fr_1fr] gap-10 mt-6 items-center">
  <Video src="/videos/external/emi-story-550.mp4" title="EMI story 550: a boy's TV booster interfered with aircraft" />
  <div>
    <p class="say small">A faulty TV antenna booster in a house near an airport <span class="mark">radiated</span> on frequencies used by aircraft.</p>
    <p text-lg mt-6>Nothing was connected to the aircraft. The interference travelled <b>through the air</b>.</p>
  </div>
</div>

<!--
Clock 0:13 to 0:15 (2 min).

The cartoon video "EMI Story No 550" from last year's deck. It is not in the public repository (third-party content): copy it to slides/public/videos/external/emi-story-550.mp4 on the lecture machine and the placeholder becomes the video.
-->

---
part: 2
glow: right
---

<div class="eyebrow">What Is EMC?</div>

# So What Is It About?

<img src="/figures/lecture1/emi-scenario.svg" class="fig mt-6" style="height: 300px" alt="A house with a roof aerial and a TV booster on the wall radiates electric-field wavefronts, drawn in red, towards a climbing aircraft. Labels underneath: source (emission), path (air, by radiation), receptor (immunity).">

<p class="say small text-center" mt-6>Emission at the <span class="mark">source</span>, a <span class="mark">path</span> through the air, and a <span class="mark">receptor</span> without enough immunity.</p>

<!--
Clock 0:15 to 0:16 (1 min).

Map the story onto three words. Emission is what the source puts out; immunity is how much a receptor can tolerate. Every EMC standard sets limits on one or the other.
-->

---
part: 2
glow: left
---

<div class="eyebrow">What Is EMC?</div>

# The Three Elements of Every EMC Problem

<img src="/figures/lecture1/three-elements.svg" class="fig mt-4" style="height: 320px" alt="Block diagram: source, then a broad arrow labelled coupling path (by conduction or radiation), then receptor. Examples of sources: lightning, RF transmitter, high-speed data trace, electric motor, switch-mode supply, arc welder. Examples of paths: cables and wires, antennas, shared ground return, power lines, parasitic capacitance, mutual inductance. Examples of receptors: integrated circuit, RF receiver, high-speed data trace, mobile phone, medical implant, avionics.">

<p class="say small text-center" mt-4>Remove or weaken <span class="mark">any one</span> of the three, and the problem goes away.</p>

<!--
Clock 0:16 to 0:18 (2 min).

All three must be present, though they are not always easy to identify. EMC problems are usually solved by identifying at least two of the elements and eliminating or attenuating one of them.

Note that a high-speed data trace appears in both columns: the same circuit can be a source and a receptor. Sources include radio transmitters, power lines, electronic circuits, lightning, lamp dimmers, motors, arc welders, solar flares: anything that uses or creates electromagnetic energy.
-->

---
part: 2
glow: right
clicks: 1
---

<div class="eyebrow">What Is EMC?</div>

# The Definition

<div class="say" mt-8>Electromagnetic compatibility is the ability of equipment to work in its <span class="mark">electromagnetic environment</span> without disturbing anything else in it.</div>

<div class="label" mt-8>A system is electromagnetically compatible if</div>

<div class="flex flex-col gap-3 mt-2">
  <div class="numrow"><span class="big-number text-gradient" text-3xl>1</span><span text-lg>it does not cause interference with other systems,</span></div>
  <div class="numrow"><span class="big-number text-gradient" text-3xl>2</span><span text-lg>it is not susceptible to emissions from other systems,</span></div>
  <div class="numrow"><span class="big-number text-gradient" text-3xl>3</span><span text-lg>it does not cause interference with itself.</span></div>
</div>

<p v-click="1" class="say small text-bad" mt-8>And it is required by law: in the UK by the Electromagnetic Compatibility Regulations 2016.</p>

<!--
Clock 0:18 to 0:19 (1 min).

Criterion 3 is the one students forget: a board can fail its own signal integrity long before it fails an emissions test.

[click] No product can be placed on the UK market without meeting the essential requirements (UKCA marking; the EU equivalent is Directive 2014/30/EU and the CE mark).
-->

---
part: 2
glow: left
---

<div class="eyebrow">What Is EMC?</div>

# Electromagnetic Interference (EMI)

<div class="grid grid-cols-[1.1fr_1fr] gap-10 mt-6 items-start">
<div>
  <p class="say small">EMI: the degradation in the performance of a device, equipment or system caused by an electromagnetic disturbance.</p>
  <p text-lg mt-4 class="muted">Also called radio-frequency interference (RFI).</p>
  <div class="label" mt-8>Where EMI comes from</div>
  <ul>
    <li><b>Nonlinearities</b>: harmonics of a clock or carrier</li>
    <li><b>Reactive coupling</b>: <span class="efield">capacitive (electric field)</span> and <span class="hfield">inductive (magnetic field)</span></li>
    <li><b>Radiation</b>: wires and slots acting as antennas</li>
  </ul>
</div>
<div>
  <img src="/figures/lecture1/inductive-coupling.svg" class="fig" style="height: 290px" alt="Two circuits side by side. The source circuit has a voltage source V1, resistor R1 and inductor L1 carrying current I1. The receptor circuit has inductor L2 and resistor R2 with current I2. Blue magnetic field loops link both inductors, with mutual inductance M. The induced voltage is V2 = j omega M I1.">
</div>
</div>

<!--
Clock 0:19 to 0:22 (3 min).

The three origins line up with the rest of the course: nonlinearity gives the harmonics of Part 4 today, reactive coupling is Part 3 today and the near-field terms of Maxwell's equations, and radiation is the antennas block.

The figure is the classic inductive pair: current I1 in the source loop makes a magnetic flux (blue) that links the receptor loop, inducing V2 = j omega M I1. The induced voltage grows with frequency.
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Coupling Paths</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Four ways energy<br><span text="[#E0A82E]">leaves a circuit.</span>
</h1>

---
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">Demo · Coupling Paths · Predict</div>

# Which One Is Loudest?

<div class="say small" mt-4 mr-32>

A cheap AM radio, tuned between stations, meets three everyday devices at 10 cm. Which will it hear loudest?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Laptop charger', 'LED driver', 'Microcontroller board', 'None of them']" :answer="-1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

There is no single right answer: it depends on the device. For the loudest one, name the **source** (switching node), the **path** (radiated, or conducted along the cable) and the **receptor** (the radio's ferrite rod).

</div>
</div>

<!--
Live demo, about 8 minutes, run as predict, observe, explain: vote on Menti (1 min); if 30 to 70 percent are right, two minutes with a neighbour and re-vote; run the demo; a pair who changed their mind explains; click to reveal. Kit: AM radio, laptop charger, LED lamp or driver, microcontroller board toggling a pin. No reveal: the discussion is the point. Use only sealed commercial chargers.
To make room, set the video that follows as pre-lecture viewing and spend less time on it in class.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Coupling Paths</div>

# Four Coupling Paths

<img src="/figures/lecture1/coupling-mechanisms.svg" class="fig mt-2" style="height: 360px" alt="Four small diagrams. 1, common impedance: a source circuit and a receptor circuit share one return conductor Z_c to ground. 2, electric field: red field arrows from a source wire carrying v(t) to a receptor wire; i = C12 dv/dt. 3, magnetic field: blue field loops from a loop carrying i(t) link a receptor loop; v = M di/dt. 4, radiated: red wavefronts from an emitter reach a distant receptor; E is perpendicular to H at distances much larger than lambda over 2 pi.">

<p class="say small text-center" mt-2>Conducted: <span class="mark">1</span>. Near field: <span class="mark">2</span> and <span class="mark">3</span>. Far field: <span class="mark">4</span>.</p>

<!--
Clock 0:22 to 0:24 (2 min).

The map for this part. Path 1 needs a wire in common. Paths 2 and 3 are near-field: the receptor is close compared with lambda/(2 pi), and one field dominates. Electric coupling grows with dv/dt, magnetic with di/dt. Path 4 is the far field: E and H travel together as a wave. Each path now gets a 30-second video.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Coupling Paths · 1</div>

# Common-Impedance Coupling

<div class="grid grid-cols-[1.6fr_1fr] gap-8 mt-4 items-center">
  <Video src="/videos/lecture1/L1-1-CommonImpedanceCoupling.mp4" poster="/videos/lecture1/posters/L1-1-CommonImpedanceCoupling.jpg" title="Common-impedance coupling" />
  <div>
    <div class="label">Idea</div>
    <div text-lg>

Two circuits share a return conductor. The source current through its impedance $Z_c$ makes a voltage that the receptor sees as its own signal.

</div>
    <div class="label" mt-5>Learning outcome</div>
    <p text-lg>Explain why separate return paths (or a low-impedance ground plane) remove this coupling.</p>
    <div class="eq" mt-4>

$$v_{\text{noise}} = I_S\, Z_c$$

</div>
  </div>
</div>

<!--
Clock 0:24 to 0:26 (2 min).

Play the video once without talking. Then: the shared conductor is not a perfect zero-volt reference; it has resistance and, at high frequency, inductance. Any current of the source circuit through it appears in the receptor loop. Cure: separate returns, or a solid ground plane so that Z_c is tiny.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Coupling Paths · 2</div>

# Electric-Field (Capacitive) Coupling

<div class="grid grid-cols-[1.6fr_1fr] gap-8 mt-4 items-center">
  <Video src="/videos/lecture1/L1-2-ElectricFieldCoupling.mp4" poster="/videos/lecture1/posters/L1-2-ElectricFieldCoupling.jpg" title="Electric-field coupling" />
  <div>
    <div class="label">Idea</div>
    <div text-lg>

Electric field lines from the source conductor end on the receptor conductor: a <span class="efield">mutual capacitance</span> $C_m$ (the $C_{12}$ of the circuit model).

</div>
    <div class="label" mt-5>Learning outcome</div>
    <div text-lg>

Predict how the coupled current changes with $dv/dt$ and with the spacing.

</div>
    <div class="eq" mt-4>

$$i_2 = C_m\,\frac{dv_1}{dt}$$

</div>
  </div>
</div>

<!--
Clock 0:26 to 0:28 (2 min).

The red lines are the electric field. Only the lines that end on conductor 2 couple; moving it away or putting a grounded conductor between them steals those lines. This is the crosstalk of Lab 1.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Coupling Paths · 2</div>

# The Circuit Model of Crosstalk

<img src="/figures/lecture1/capacitive-coupling.svg" class="fig mt-6" style="height: 280px" alt="Circuit model of two wires above a ground plane. Line 1 is driven by source V_S through R_S and loaded by R_L1, with capacitance C1 to ground. A mutual capacitance C12, drawn in red, joins line 1 to line 2. Line 2 has capacitance C2 to ground and is terminated by R_S2 and R_L2.">

<div class="say small text-center" mt-6>

$C_{12}$ and $C_2$ form a <span class="mark">divider</span>: the receptor sees a fraction of the source voltage that grows with frequency.

</div>

<!--
Clock 0:28 to 0:29 (1 min).

The dashed box is the two wires above a ground plane. At low frequency, with high-impedance terminations, V2/V1 is about C12/(C12 + C2); with low-impedance terminations the coupled voltage rises as j omega R C12. Lab 1 measures this.
-->

---
part: 3
glow: right
---

<div class="eyebrow">Coupling Paths · 3</div>

# Magnetic-Field (Inductive) Coupling

<div class="grid grid-cols-[1.6fr_1fr] gap-8 mt-4 items-center">
  <Video src="/videos/lecture1/L1-3-MagneticFieldCoupling.mp4" poster="/videos/lecture1/posters/L1-3-MagneticFieldCoupling.jpg" title="Magnetic-field coupling" />
  <div>
    <div class="label">Idea</div>
    <div text-lg>

The <span class="hfield">magnetic flux</span> of the source current links the loop formed by the receptor circuit: a mutual inductance $M$.

</div>
    <div class="label" mt-5>Learning outcome</div>
    <p text-lg>Explain why a smaller receptor loop area picks up less voltage.</p>
    <div class="eq" mt-4>

$$v_2 = M\,\frac{di_1}{dt}$$

</div>
  </div>
</div>

<!--
Clock 0:29 to 0:31 (2 min).

Blue is always the magnetic field. The induced voltage is the rate of change of the flux through the receptor loop (Faraday's law, Lecture 2). Halve the loop area, halve the coupling: route signals close to their return.
-->

---
part: 3
glow: left
---

<div class="eyebrow">Coupling Paths · 4</div>

# Radiated Coupling

<div class="grid grid-cols-[1.6fr_1fr] gap-8 mt-4 items-center">
  <Video src="/videos/lecture1/L1-4-RadiatedCoupling.mp4" poster="/videos/lecture1/posters/L1-4-RadiatedCoupling.jpg" title="Radiated coupling" />
  <div>
    <div class="label">Idea</div>
    <div text-lg>

Far from a source, <span class="efield">$\vec{E}$</span> and <span class="hfield">$\vec{H}$</span> travel together as a wave and reach receptors with no wire in common.

</div>
    <div class="label" mt-5>Learning outcome</div>
    <div text-lg>

Tell near-field from far-field coupling using the distance $r$ against $\lambda/2\pi$.

</div>
    <div class="eq" mt-4>

$$\frac{|\vec{E}|}{|\vec{H}|} = \eta_0 \approx 377\ \Omega$$

</div>
  </div>
</div>

<!--
Clock 0:31 to 0:33 (2 min). Skip if late: it returns in the antennas block.

In the far field the ratio E/H is fixed by the medium: the intrinsic impedance, 377 ohms in free space (Lecture 3). Closer than about lambda/(2 pi) the field is mostly electric or mostly magnetic, which is Parts 2 and 3.
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Vote by hand</span><Countdown :seconds="30" label="commit" /></div>

<div class="eyebrow">Coupling Paths</div>

# Predict: Which Path?

<div class="say small" mt-6>A motor drive and a sensor amplifier on one board share a thin ground track. When the motor starts, the sensor reading jumps. Which path?</div>

<div class="grid grid-cols-[1fr_1fr] gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['Common impedance', 'Electric field', 'Magnetic field', 'Radiated']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

The motor current flows through the <b>shared</b> ground track. Its voltage drop $I\,Z_c$ adds to the sensor signal. Cure: give the motor its own return.

</div>
</div>

<!--
Clock 0:33 to 0:36 (3 min).

Hands up for A, B, C, D after the timer. Then click to reveal. If students say magnetic: good instinct, a large di/dt is also present, but the clue is the shared track.
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · Spectra and Cures</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Fast edges carry<br><span text="[#E0A82E]">high frequencies.</span>
</h1>

---
part: 4
glow: left
---

<div class="eyebrow">Spectra</div>

# A Square Wave Is a Sum of Sines

<img src="/figures/lecture1/square-spectrum.svg" class="fig mt-2" style="height: 270px" alt="Left: a 100 Hz square wave of amplitude 1 V over 20 ms, with its fundamental sine in grey and the sum of odd harmonics 1 to 15 in teal, which nearly matches the square wave and overshoots at the edges. Right: the spectrum, lines at 100, 300, 500 Hz and so on, with heights 4 over n pi falling as 1 over f.">

<div class="eq text-center" mt-2>

$$v(t) = \frac{4A}{\pi}\sum_{n\ \text{odd}} \frac{1}{n}\sin(2\pi n f_0 t)$$

</div>

<p class="say small text-center">Sharp edges need <span class="mark">many harmonics</span>. Each harmonic is a frequency that a wire can radiate.</p>

<!--
Clock 0:36 to 0:38 (2 min).

A 100 Hz square wave has odd harmonics only, falling as 1/n. The teal curve adds harmonics 1 to 15: the edges are already sharp, with the Gibbs overshoot. A digital clock at 100 MHz has harmonics at 300 MHz, 500 MHz, ... right where cables and PCB traces become efficient antennas.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Spectra</div>

# The Trapezoid and Its Spectral Bound

<div class="grid grid-cols-[1.6fr_1fr] gap-8 mt-4 items-center">
  <Video src="/videos/lecture1/L1-5-TrapezoidSpectrum.mp4" poster="/videos/lecture1/posters/L1-5-TrapezoidSpectrum.jpg" title="Trapezoid spectrum" />
  <div>
    <div class="label">Idea</div>
    <div text-lg>

A real clock is a trapezoid. Its harmonics stay under a bound that is flat, then falls at $-20$ dB/decade after $1/\pi\tau$, then $-40$ dB/decade after $1/\pi\tau_r$.

</div>
    <div class="label" mt-5>Learning outcome</div>
    <div text-lg>

Sketch the bound from $A$, $\tau$, $\tau_r$ and $T$, and read off the level of any harmonic.

</div>
  </div>
</div>

<!--
Clock 0:38 to 0:40 (2 min).

The video shows a 100 MHz trapezoidal clock, its odd harmonics and the envelope. Two corner frequencies: 1/(pi tau) set by the pulse width, 1/(pi tau_r) set by the rise time.
-->

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">Demo · Spectra · Predict</div>

# Double the Rise Time

<div class="say small" mt-4 mr-32>

A square wave from a microcontroller on the scope's FFT. I switch in an RC filter that doubles the rise time. Well above $1/\pi t_r$, the harmonics change by about:

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['0 dB', '-3 dB', '-6 dB', '-20 dB']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

Above $f_2 = 1/\pi t_r$ the envelope falls at $-40$ dB/decade and scales as $1/t_r$. Doubling $t_r$ halves the amplitude there: $20\log_{10}(1/2) \approx -6$ dB.

</div>
</div>

<!--
Live demo, about 8 minutes, run as predict, observe, explain: vote on Menti (1 min); if 30 to 70 percent are right, two minutes with a neighbour and re-vote; run the demo; a pair who changed their mind explains; click to reveal. Kit: microcontroller or signal generator, scope with FFT or tinySA, switchable RC low-pass (1 kOhm with 100 pF or 1 nF).
To make room, set the video that follows as pre-lecture viewing and spend less time on it in class.
-->

---
part: 4
glow: left
---

<div class="eyebrow">Spectra</div>

# Slower Edges, Quieter Spectrum

<img src="/figures/lecture1/trapezoid-bound.svg" class="fig mt-2" style="height: 300px" alt="Left: one period T of a trapezoidal pulse of amplitude A and width tau measured at half height, drawn with a fast rise time of 10 ns (solid navy) and a slow one of 50 ns (dashed teal). Right: the bound on its spectrum in dB against log frequency: flat at 2 A tau over T, falling at minus 20 dB per decade above 1 over pi tau, and at minus 40 dB per decade above 1 over pi tau_r. The slow edge turns down earlier, so its high-frequency content is lower.">

<div class="say small text-center" mt-4>

Edges five times slower: the second corner moves five times lower, and every harmonic above $1/\pi\tau_r$ drops by $20\log_{10}5 \approx$ <span class="mark">14 dB</span>.

</div>

<!--
Clock 0:40 to 0:42 (2 min).

Worked number: tau_r from 10 ns to 50 ns moves 1/(pi tau_r) from 31.8 MHz to 6.4 MHz. Between the two corners the slow edge already falls at -40 dB/dec while the fast one falls at -20, so the gap grows to 20 log10(5) = 14 dB at 31.8 MHz. Above both corners the two bounds fall in parallel, 14 dB apart. Same pulse width, same low-frequency content: only the high harmonics change.

-->

---
part: 4
glow: right
---

<div class="eyebrow">Spectra</div>

# Effect of the Rise Time

<div class="grid grid-cols-[1.6fr_1fr] gap-8 mt-4 items-center">
  <Video src="/videos/lecture1/L1-6-RiseTimeEffect.mp4" poster="/videos/lecture1/posters/L1-6-RiseTimeEffect.jpg" title="Effect of the rise time" />
  <div>
    <div class="label">Idea</div>
    <div text-lg>

Slowing the edges moves the second corner $1/\pi\tau_r$ down, and the harmonics above it sink. The pulse width, and so the low harmonics, do not change.

</div>
    <div class="label" mt-5>Learning outcome</div>
    <div text-lg>

Choose the slowest rise time the timing budget allows, and estimate the reduction in dB.

</div>
  </div>
</div>

<!--
Clock 0:42 to 0:43 (1 min).

Play the video: the edges slow down and the stems above f2 sink. This is lever 1 on the next slide, suppressing the emission at its source.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Cures</div>

# Three Ways to Prevent Interference

<img src="/figures/lecture1/prevention.svg" class="fig mt-6" style="height: 290px" alt="Source, coupling path and receptor, with a shield drawn across the path. Three numbered levers: 1, suppress the emission at the source, for example slow the rise and fall times of digital edges; 2, make the path inefficient, for example enclose the receptor in a metal shield; 3, make the receptor less susceptible, for example filtering or error-correcting codes.">

<p class="say small text-center" mt-4>One lever for each element. Lecture 3 puts numbers on lever <span class="mark">2</span>: shielding effectiveness.</p>

<!--
Clock 0:43 to 0:45 (2 min).

Lever 1 is what we just saw: slower edges (within the timing budget) cut the high-frequency content. Lever 2: shielding, filtering of cables, layout. Lever 3: filtering at the input, error-correcting codes in a digital receiver. Cheapest first: fix it at the source during design.
-->

---
part: 4
glow: left
---

<div class="eyebrow">Self-Compatibility</div>

# Signal Integrity

<img src="/figures/lecture1/signal-integrity.svg" class="fig mt-2" style="height: 240px" alt="Left: two rising edges crossing the undefined region between V_IL and V_IH; the slower edge crosses later, giving a timing uncertainty. Right: a step that overshoots its final value and rings before it settles, caused by reflections.">

<div class="grid grid-cols-3 gap-8 mt-4">
  <div><div class="label">Reflection noise</div><p text-base>Impedance mismatch, stubs, vias and other discontinuities.</p></div>
  <div><div class="label">Crosstalk noise</div><p text-base>Electromagnetic coupling between neighbouring traces and vias.</p></div>
  <div><div class="label">Power and ground noise</div><p text-base>Simultaneous switching (ground bounce). Not covered in this course.</p></div>
</div>

<!--
Clock 0:45 to 0:46 (1 min).

Signal integrity is criterion 3 of the definition: a system must not interfere with itself. It is about the timing and quality of the signal. Timing depends on the delay along the interconnect and on the waveform shape when it crosses the threshold; overshoot and ringing come from reflections.
-->

---
part: 4
glow: right
---

<div class="eyebrow">This Course</div>

# The EMC Problems in This Course

<table mt-6>
  <thead><tr><th style="width:44%">Problem</th><th style="width:14%">Covered</th><th>Where</th></tr></thead>
  <tbody>
    <tr><td>Conducted and radiated emissions</td><td class="text-good"><b>yes</b></td><td>Maxwell's equations; antennas and common-mode radiation</td></tr>
    <tr><td>Conducted and radiated susceptibility</td><td class="text-good"><b>yes</b></td><td>Plane waves and shielding; boundary value problems</td></tr>
    <tr><td>Matching and reflections</td><td class="text-good"><b>yes</b></td><td>The Smith chart and matching networks; labs 2 and 3</td></tr>
    <tr><td>Crosstalk</td><td class="text-good"><b>yes</b></td><td>Today; lab 1</td></tr>
    <tr><td>Electrostatic discharge (ESD)</td><td class="text-bad"><b>no</b></td><td></td></tr>
    <tr><td>Bulk current injection</td><td class="text-bad"><b>no</b></td><td></td></tr>
  </tbody>
</table>

<!--
Clock 0:46 to 0:47 (1 min).

Revised for this year's lineup (no transmission-line block): transient immunity is now met only through the step-response lab.
-->

---
part: 4
glow: left
---

<div class="eyebrow">Why It Matters</div>

# Wherever There Is an Electronic Device

<div class="grid grid-cols-[1fr_1.6fr] gap-10 mt-6 items-center">
<div>
  <ul text-lg>
    <li>Automobiles and electric vehicles</li>
    <li>Telecommunications</li>
    <li>Defence and security</li>
    <li>Medical diagnosis and treatment</li>
    <li>Aerospace</li>
  </ul>
  <p class="say small" mt-6>The spectrum is <span class="mark">valuable</span>: the UK 4G auction (2013) raised £2.34 billion.</p>
</div>
<div>
  <img src="/figures/lecture1/band-plan.svg" class="fig" style="height: 230px" alt="The UK 2018 spectrum award. The 3.4 GHz band from 3410 to 3600 MHz is split between Vodafone (3410 to 3460), Three (3460 to 3480), UK Broadband (3480 to 3500), Telefonica (3500 to 3540), EE (3540 to 3580) and UK Broadband (3580 to 3600). The 2.3 GHz band, 2350 to 2390 MHz, went to Telefonica. 190 MHz in total sold for about 1.37 billion pounds.">
  <p class="footnote text-center" mt-2>Ofcom's 2018 award of the 2.3 and 3.4 GHz bands (for 4G and 5G)</p>
</div>
</div>

<!--
Clock (spare, if time).

Every operator pays for a slice of spectrum and expects nobody else to pollute it. Ofcom's UK frequency allocation table runs to well over a hundred pages. Emissions limits protect these investments.
-->

---
part: 4
glow: right
---

<div class="eyebrow">History</div>

# A Glance at the History of EMC

<img src="/figures/lecture1/timeline.svg" class="fig mt-8" style="height: 260px" alt="Timeline: 1865, Maxwell's equations predict electromagnetic waves; 1887, Hertz makes and detects radio waves; 1901, Marconi crosses the Atlantic; 1920s, broadcast radio and interference as noise; 1940s, radar in wartime and radiated susceptibility; 1960s and 70s, integrated circuits bring ESD, EMP and power-line transients; 1996, the EU EMC Directive comes into force, now the UK EMC Regulations 2016; today, phones, IoT, medical devices and electric vehicles, with simulation tools in every design.">

<!--
Clock (spare, if time).

EMC began with Hertz and Marconi; radio broadcasting turned interference into "noise"; radar in the two world wars made radiated susceptibility a military problem; integrated circuits brought ESD, EMP and power-line transients; modelling tools over the last twenty years changed how EMC is designed in. Next: portable and medical electronics, IoT and robotics, low-power, high-density electronics.
-->

---
part: 4
glow: left
---

<div class="eyebrow">Hall of Fame</div>

# James Clerk Maxwell (1831 to 1879)

<div class="grid grid-cols-[1fr_1.6fr] gap-12 mt-6 items-center">
  <img src="/assets/maxwell.jpg" class="mx-auto" style="height: 340px; border-radius: 6px" alt="Photograph of James Clerk Maxwell in later life, with a full white beard.">
  <div>
    <p class="say small">A Scot who unified electricity, magnetism and light, and predicted electromagnetic waves.</p>
    <ul mt-6>
      <li>First paper at 14; professor at 25.</li>
      <li><i>A Dynamical Theory of the Electromagnetic Field</i>, 1865.</li>
      <li>Every coupling path today is one of his equations. That is Lecture 2.</li>
    </ul>
  </div>
</div>

<!--
Clock 0:47 to 0:48 (1 min).

Born in Edinburgh, studied at Edinburgh and Cambridge, professor at Marischal College, Aberdeen at 25 (Lord Kelvin became professor at Glasgow at 22). His 1865 paper turned Faraday's "lines of force" into fields. Died at 48. Videos: youtube.com/watch?v=DlMufPAtf4M (Kathy Loves Physics) and youtube.com/watch?v=v40OcJ7rfSE (Gresham College).
-->

---
glow: right
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# Your Own Spectrum Plotter

<div class="say small" mt-3>Build a tool that shows how rise time shapes the spectrum of any clock.</div>

<div grid grid-cols-2 gap-8 mt-6>
<div class="prompt">

**Start from a prompt like**

“Write a Python script that plots the spectrum envelope of a trapezoidal clock with frequency f, duty cycle 50% and rise time tr, on log-log axes, with both corner frequencies marked. Let me change tr with a slider.”

</div>
<div class="verify">

**Then verify it**

- Corners at 1/(πτ) and 1/(πtr), slopes −20 and −40 dB/decade
- Halve tr: the second corner moves up by 2×
- Compare with the tinySA trace from today's demo

</div>
</div>

<div class="ai-foot">Copilot is free with your UofG account. Note the tool and the prompt that worked, and add good prompts to the class library.</div>

<!--
2 minutes in class; the task itself is after the lecture. Point out that the script would take an hour by hand and five minutes with AI; the learning is in the checks.
-->

---
glow: right
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-5 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><span text-lg>Every EMC problem has a <b>source</b>, a <b>coupling path</b> and a <b>receptor</b>. Weaken one and the problem goes.</span></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

Four paths: <b>common impedance</b>, <b class="efield">electric field</b> ($C\,dv/dt$), <b class="hfield">magnetic field</b> ($M\,di/dt$), <b>radiation</b>.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

A trapezoidal signal's spectrum falls at $-20$ then $-40$ dB/decade; the rise time sets the second corner, $1/\pi\tau_r$.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><span text-lg>EMC is a <b>legal requirement</b>: a product must neither disturb nor be disturbed.</span></div>
</div>

<p class="say small" mt-8>Next lecture: <span class="mark">Maxwell's equations</span>, read as coupling mechanisms.</p>

<div class="skills"><b>Skills you used today:</b> diagnosing a problem as source, path and receptor; reading a spectrum; explaining a technical risk to a non-specialist.</div>

<!--
Clock 0:48 to 0:50 (2 min).
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 1</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Maxwell's equations and their links to EMC</div>

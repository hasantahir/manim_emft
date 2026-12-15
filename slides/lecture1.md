---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 1: Introduction to EMC'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 1: course guide, real-world
  interference, the source–path–receptor model, coupling paths, and why fast edges matter.
  Hasan T Abbas, University of Glasgow.
block: 1
lectureTag: 'ENG3023 · Lecture 1'
parts: ['The Course', 'What Is EMC?', 'Coupling Paths', 'Spectra & Design']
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
exportFilename: ENG3023-Lecture-1-Introduction-to-EMC
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Introduction to <span>EMC</span></h1>

<div class="cv-sub">Lecture 1: course overview, real-world interference, and coupling paths</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Clock 0:00 to 0:01 (1 min).
Warm, unhurried welcome to ENG3023. Set the tone for the semester: today is our big-picture orientation — what EMC is, why it is a legal and safety requirement across aerospace, robotics, and electronics, how the course and labs work, and the four physical ways interference travels. Starting in Lecture 2 we turn up the analytical volume with Maxwell's equations.
-->

---
glow: right
clicks: 3
---

<div class="eyebrow">Today · Everyday Engineering Puzzles</div>

# Three Questions for Today

<div class="flex flex-col gap-2.5 mt-3">
  <div v-click="1" class="numrow"><span class="big-number text-gradient" text-3xl>1</span><div text-base>

<b>Have you ever wondered why phones must be placed in airplane mode during take-off and landing?</b> Radiated signals can couple into sensitive avionics and navigation receivers during critical flight phases.

</div></div>
  <div v-click="2" class="numrow"><span class="big-number text-gradient" text-3xl>2</span><div text-base>

<b>Why are mobile phones restricted on petrol-station forecourts whilst refuelling?</b> RF energy, switching currents, or electrostatic discharge can pose an ignition or metering-interference risk around flammable vapour.

</div></div>
  <div v-click="3" class="numrow"><span class="big-number text-gradient" text-3xl>3</span><div text-base>

<b>Why must wireless devices be kept away from pacemakers and sensitive hospital equipment?</b> Unintended electromagnetic fields can disrupt life-critical medical sensors and implanted electronics.

</div></div>
</div>

<p class="say small" mt-4>All three are <span class="mark">electromagnetic compatibility</span> problems: a source, a coupling path, and a susceptible receptor.</p>

<!--
Clock 0:01 to 0:03 (2 min).
Reveal one question per click. Pause briefly after each question to invite the room into the subject before giving the headline link.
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

<div class="eyebrow">The Course · Assessment &amp; Support</div>

# Course Information

<div class="grid grid-cols-[1fr_1.2fr] gap-12 mt-6 items-start">
<div>
  <div class="label">Assessment</div>
  <div class="flex gap-10 items-end mt-3">
    <div><div class="big-number text-gradient" text-6xl>85%</div><div text-lg mt-2>examination</div></div>
    <div><div class="big-number text-warm" text-6xl>15%</div><div text-lg mt-2>lab reports &amp; attendance</div></div>
  </div>
  <div class="lab mt-6">
    <b>Support built in:</b> dedicated tutorial sessions, end-of-lecture exam practice from Lecture 2 onward, and two final revision sessions (worked problems + full mock exam walkthrough).
  </div>
</div>
<div>
  <div class="label">The Examination (100 marks)</div>
  <ul class="mt-3 space-y-2" text-lg>
    <li><b>Section A (50 marks):</b> attempt all short analytical &amp; conceptual questions.</li>
    <li><b>Section B (50 marks):</b> choose two of three structured design &amp; calculation questions (25 marks each).</li>
  </ul>
  <p class="footnote" mt-6>Full specification: Course Catalogue, <a href="https://www.gla.ac.uk/coursecatalogue/course/?code=ENG3023">gla.ac.uk/coursecatalogue/course/?code=ENG3023</a>.</p>
</div>
</div>

<!--
Clock 0:03 to 0:06 (3 min).
Reassure students early about how the course is structured and supported: clear exam format, regular worked examples starting next lecture, scheduled tutorials, and two dedicated revision sessions at the end of term.
-->

---
part: 1
glow: right
---

<div class="eyebrow">The Course · Six Blocks</div>

# Course Roadmap

<div class="compact mt-3">

| Block | Topic | What you will be able to do |
|---|---|---|
| **1** | Introduction to EMC *(1 lecture)* | Name the source, path and receptor; spot the coupling path |
| **2** | Maxwell's equations &amp; EMC *(2 lectures)* | Turn each field law into a quantitative coupling &amp; KVL-limit tool |
| **3** | Plane waves, skin depth &amp; shielding *(3 lectures + Tutorial 1)* | Calculate shielding effectiveness $SE = R + A + B$ and aperture leaks |
| **4** | Boundary value problems *(1 lecture)* | Solve Laplace's equation, method of images, and PCB return paths |
| **5** | Smith chart &amp; matching networks *(1 lecture + Tutorial 2)* | Design lumped L-networks and stub matches graphically &amp; analytically |
| **6** | Antennas &amp; radiation *(2 lectures)* | Predict wire &amp; cable emissions against CISPR limits and RF link budgets |

</div>

<p class="say small" mt-4>Building on your Year-2 Electromagnetics — plus <span class="mark">two revision sessions</span> (worked problems + mock exam) and <span class="mark">three laboratories</span> (15%).</p>

<!--
Clock 0:06 to 0:08 (2 min).
Highlight the natural progression: today is conceptual orientation; from Block 2 onward we build the mathematical tools step by step and apply them to real aerospace, robotics, and electronics problems.
-->

---
part: 1
glow: left
---

<div class="eyebrow">The Course · Practicals &amp; Textbook</div>

# Laboratories &amp; Essential Reading

<div class="grid grid-cols-[1.08fr_1fr] gap-10 mt-5 items-start">
<div>
  <div class="label">Three Laboratories (15%)</div>
  <div class="flex flex-col gap-3.5 mt-3">
    <div class="numrow"><span class="big-number text-gradient" text-3xl>1</span><div text-base><b>Crosstalk:</b> coupling between neighbouring PCB traces</div></div>
    <div class="numrow"><span class="big-number text-gradient" text-3xl>2</span><div text-base><b>EM transmission line:</b> waves &amp; reflections on guided structures</div></div>
    <div class="numrow"><span class="big-number text-gradient" text-3xl>3</span><div text-base><b>Step response:</b> fast edges, impedance mismatch &amp; ringing</div></div>
  </div>
  <p class="footnote mt-4">All three labs run concurrently; each report answers the <b><i>bold italic</i></b> questions (see Paul 3rd ed. App. D.2 for LTspice lab checks).</p>
</div>
<div>
  <div class="label">Core Textbook &amp; Companions</div>
  <ul class="mt-3 space-y-1.5" text-sm>
    <li><b>C. R. Paul, R. C. Scully &amp; M. A. Steffka</b>, <i>Introduction to EMC</i> (<b>3rd ed., Wiley, 2023</b>) — <b>core textbook</b>; exact page readings on every summary slide.</li>
    <li><b>H. W. Ott</b>, <i>Electromagnetic Compatibility Engineering</i> (Wiley, 2009) — practical grounding, shielding, passives &amp; PCB layout.</li>
    <li><b>L. Sevgi</b>, <i>A Practical Guide to EMC Engineering</i> (Artech House, 2017) — compliance testing, antennas &amp; systems design.</li>
    <li><b>F. T. Ulaby</b> (fields &amp; BVPs) · <b>D. M. Pozar</b> (Smith chart &amp; RF) · <a href="https://learnemc.com/">learnemc.com</a>.</li>
  </ul>
</div>
</div>

<!--
Clock 0:08 to 0:10 (2 min).
Point out that Paul, Scully & Steffka (3rd ed., Wiley, 2023) is the core course textbook (with Ott 2009 and Sevgi 2017 as practical companions), and that every lecture's summary slide plus the Reading & Lab Guide PDF lists exact sections and page numbers.
-->

---
part: 1
glow: right
---

<div class="eyebrow">The Course · Instruments You Will Meet</div>

# How EMC Is Measured in Practice

<div class="grid grid-cols-[1.22fr_1fr] gap-8 mt-4 items-center">
  <div>
    <img :src="'figures/lecture1/anechoic.svg'" class="fig" style="height: 290px" alt="Schematic of a semi-anechoic chamber: a shielded room lined with RF-absorbing cones. The equipment under test sits on a turntable and radiates toward a mast-mounted receiving antenna connected to an external EMI receiver.">
    <p class="footnote text-center mt-2"><b>Anechoic chamber:</b> measures radiated emissions free from room reflections</p>
  </div>
  <div>
    <img :src="'figures/lecture1/vna.svg'" class="fig" style="height: 290px" alt="Schematic of a two-port vector network analyser connected by coaxial cables to a device under test, showing incident, reflected S11, and transmitted S21 waves.">
    <p class="footnote text-center mt-2"><b>Vector network analyser (VNA):</b> measures reflection (<i>S</i><sub>11</sub>) &amp; transmission (<i>S</i><sub>21</sub>)</p>
  </div>
</div>

<!--
Clock 0:10 to 0:12 (2 min).
Give both instruments generous visual breathing room so every label reads cleanly from the back row. Students will use VNAs directly in the labs and see anechoic compliance measurements throughout the course.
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
glow: left
---

<div class="eyebrow">What Is EMC? · Real-World Case Study</div>

# 5G Masts and Aircraft Radio Altimeters

<img :src="'figures/lecture1/emi-scenario.svg'" class="fig mt-3" style="height: 315px" alt="A modern 5G C-band cellular tower (3.7 to 3.98 GHz) radiates red electric-field wavefronts across an airport approach corridor toward a landing commercial aircraft using its 4.2 to 4.4 GHz radio altimeter. Underneath: Source (emission), Path (air, radiation), Receptor (immunity).">

<p class="say small text-center" mt-3>When 5G C-band rolled out near airports (2022–23), <span class="mark">adjacent-band emissions</span> threatened aircraft <span class="mark">radio altimeters</span> — fixed with RF filters, antenna tilt limits, and stricter immunity.</p>

<!--
Clock 0:12 to 0:15 (3 min).
Full-width modern real-world case study every student immediately recognises: the global 5G C-band (3.7–3.98 GHz) vs. aircraft radio altimeter (4.2–4.4 GHz) EMC clash. Highlights that EMC involves BOTH emission control at the source AND front-end receiver immunity at the receptor!
-->

---
part: 2
glow: right
---

<div class="eyebrow">What Is EMC? · The Universal Model</div>

# The Three Elements of Every EMC Problem

<img :src="'figures/lecture1/three-elements.svg'" class="fig mt-3" style="height: 325px" alt="Block diagram showing Source (emitter) connected by a broad Coupling path arrow (conduction or radiation) to Receptor (victim device), with real-world examples listed cleanly under each column.">

<p class="say small text-center" mt-3>Compatibility fails only when <span class="mark">all three</span> are present at the same time — remove or weaken any one and the interference stops.</p>

<!--
Clock 0:15 to 0:18 (3 min).
Full-width diagram. Point out that a device like a high-speed data trace or a mobile phone appears in BOTH the Source and Receptor columns — modern systems must coexist peacefully with themselves as well as their neighbours.
-->

---
part: 2
glow: left
---

<div class="eyebrow">What Is EMC? · Four Faces &amp; Regulation</div>

# Emission, Immunity &amp; Legal Compliance

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-start">
<div>
  <div class="label">The Four Aspects of EMC</div>
  <table class="compact mt-3">
    <thead><tr><th></th><th>Conducted (150 kHz – 30 MHz)</th><th>Radiated (30 MHz – 6 GHz)</th></tr></thead>
    <tbody>
      <tr><td><b>Emission</b><br><span class="muted" text-xs>what you put out</span></td><td>Noise voltages (dBµV) pushed onto mains power or signal cables</td><td>EM waves (dBµV/m) launched by enclosures &amp; cables</td></tr>
      <tr><td><b>Immunity</b><br><span class="muted" text-xs>what you tolerate</span></td><td>Surviving surges, EFT bursts &amp; RF injected on cables</td><td>Operating reliably inside external RF &amp; radar fields</td></tr>
    </tbody>
  </table>
  <p class="footnote mt-2">30 MHz marks the classic compliance handover: cables dominate conduction below it and radiation above it.</p>
</div>
<div>
  <div class="label">Why EMC Is Mandatory</div>
  <ul class="mt-3 space-y-2" text-base>
    <li><b>Legal gate to market:</b> EU Directive <b>2014/30/EU</b>, UK <b>UKCA / OFCOM</b>, and US <b>FCC</b> (<b>CISPR 32</b>, up to 5th harmonic / 40 GHz; 54 dBµV/m AV above 1 GHz).</li>
    <li><b>Safety-critical sectors:</b> avionics (<b>RTCA DO-160</b>), defence (<b>MIL-STD-461G / DEFSTAN 59-411</b>), and automotive (<b>CISPR 25</b>).</li>
    <li><b>Systems vs. crisis design:</b> building EMC into the PCB costs pennies; band-aid fixes after chamber failure delay launch by months.</li>
  </ul>
</div>
</div>

<!--
Clock 0:18 to 0:22 (4 min).
Clear, jargon-free explanation of the 2x2 EMC matrix (Conducted/Radiated x Emission/Immunity) and why every engineering discipline in this room — EEE, Mechatronics, Robotics, Aerospace — encounters EMC standards.
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · Coupling Paths</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Four ways energy escapes<br><span text="[#E0A82E]">from source to receptor.</span>
</h1>

---
part: 3
glow: right
---

<div class="eyebrow">Coupling Paths · Big Picture</div>

# The Four Coupling Mechanisms

<img :src="'figures/lecture1/coupling-mechanisms.svg'" class="fig mt-2" style="height: 355px" alt="Four labelled mechanisms: 1 Common impedance via shared return Z_c; 2 Electric field (capacitive) i = C12 dv/dt; 3 Magnetic field (inductive) v = M di/dt; 4 Radiated far field where E is perpendicular to H at distances much larger than lambda over 2 pi.">

<p class="say small text-center" mt-2>Conducted: <span class="mark">1</span>. &nbsp; Near field: <span class="mark">2</span> and <span class="mark">3</span>. &nbsp; Far field: <span class="mark">4</span>.</p>

<!--
Clock 0:22 to 0:25 (3 min).
Walk calmly around all four panels. Emphasise intuition today: Path 1 needs a shared wire; Paths 2 and 3 happen between nearby circuits via electric and magnetic fields; Path 4 happens at larger distances when E and H detach as a propagating wave. Starting in Lecture 2 we derive Paths 2, 3, and 4 rigorously from Maxwell's equations.
-->

---
layout: video
part: 3
video: /videos/lecture1/L1-2-ElectricFieldCoupling.mp4
vtitle: Electric-field (capacitive) coupling
---

<div class="eyebrow">Coupling Paths · Mechanism 2</div>

# Electric-Field (Capacitive) Coupling

::right::

<div class="label">Physical intuition</div>

A changing voltage $v_1(t)$ on a source conductor sends <span class="efield">electric field lines</span> onto a nearby receptor conductor — acting like a hidden parasitic capacitor $C_{12}$.

$$i_2 = C_{12}\,\frac{dv_1}{dt}$$

<div class="lab mt-3">

<b>Lab 1 preview (Crosstalk):</b> you will measure how spacing, frequency, and shielding affect this exact coupled signal on parallel PCB traces.

</div>

<!--
Clock 0:25 to 0:29 (4 min).
Play the 30-second animation silently once, then connect what students saw to the intuitive rule i_2 = C_12 dv_1/dt: faster voltage transitions (larger dv/dt) and closer wires (larger C_12) push more noise current into the neighbour.
-->

---
layout: video
part: 3
video: /videos/lecture1/L1-3-MagneticFieldCoupling.mp4
vtitle: Magnetic-field (inductive) coupling
---

<div class="eyebrow">Coupling Paths · Mechanism 3</div>

# Magnetic-Field (Inductive) Coupling

::right::

<div class="label">Physical intuition</div>

A changing current $i_1(t)$ creates a <span class="hfield">magnetic field</span> whose flux threads a nearby victim loop — acting like an unintended transformer of mutual inductance $M$.

$$v_2 = M\,\frac{di_1}{dt}$$

<div class="lab mt-3">

<b>Coming in Lecture 2:</b> we will derive $M$ directly from Ampère's and Faraday's laws for a real motor–sensor cable harness.

</div>

<!--
Clock 0:29 to 0:33 (4 min).
Play silently once, then highlight the visual contrast with capacitive coupling: electric coupling is driven by voltage swings (dv/dt) and blocked by a grounded metal screen; magnetic coupling is driven by current swings (di/dt) and shrinks dramatically when you twist wires or shrink loop area.
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue calm">Think &amp; discuss · ~2 min</span></div>

<div class="eyebrow">Quick Diagnostic · Putting the Four Paths Together</div>

# Spot the Dominant Coupling Path

<div class="try mt-4" text-lg>

A robotics controller board reads a low-voltage strain-gauge sensor cleanly — until a $24\ \text{V}$ brushed DC motor spins up on the same PCB. Both circuits share a single long, thin ground return track back to the battery. **Which coupling path is the prime suspect, and what is the simplest layout fix?**

</div>

<div v-click="1" class="dcheck mt-6" style="font-size: 0.98rem; line-height: 1.5">

**Path 1 — Common-impedance coupling ($v_{\text{noise}} = I_{\text{motor}}\,Z_c$):** the motor's large return current creates a voltage drop across the shared track's resistance and inductance, shifting the sensor's ground reference. **Simplest fix:** give the motor and sensor separate return paths to a single star point (or use a solid ground plane). *(Note: high $di/dt$ from motor commutation can also add magnetic coupling if the harnesses run side-by-side!)*

</div>

<!--
Clock 0:33 to 0:36 (3 min).
Give the room two calm minutes to discuss with a neighbour — no ticking clock. Reward students who also spot secondary magnetic coupling from the motor's commutation current!
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · Spectra &amp; Design</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Why a 50 MHz clock<br><span text="[#E0A82E]">causes trouble at 250 MHz.</span>
</h1>

---
part: 4
glow: left
---

<div class="eyebrow">Signal Spectra · The Core Intuition</div>

# Sharp Edges Carry High Harmonics

<img :src="'figures/lecture1/square-spectrum.svg'" class="fig mt-2" style="height: 290px" alt="Left: a time-domain square wave built from its fundamental sine wave and the sum of odd harmonics 1 through 15. Right: discrete odd harmonic amplitudes falling slowly as 1/f.">

<div class="say small text-center mt-3">

A $50\ \text{MHz}$ digital clock does not live only at $50\ \text{MHz}$ — its sharp transitions generate strong harmonics at <span class="mark">$150,\ 250,\ 350\ \text{MHz}\dots$</span> right inside aviation and compliance bands.

</div>

<!--
Clock 0:36 to 0:39 (3 min).
Full-width figure. Keep it strictly conceptual today: Fourier synthesis tells us that sharp corners in time require high-frequency harmonics in frequency. Because short cables become efficient antennas at hundreds of megahertz, it is usually the 3rd, 5th, or 7th harmonic — not the clock fundamental — that fails an EMC test.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Signal Spectra · Your First EMC Design Lever</div>

# Slower Edges, Quieter Emissions

<img :src="'figures/lecture1/trapezoid-bound.svg'" class="fig mt-2" style="height: 305px" alt="Left: one period of a trapezoidal clock comparing a fast edge (solid navy) and a slower edge (dashed teal). Right: log-log spectral envelope showing flat region, -20 dB/decade roll-off above f1 = 1/(pi tau), and steeper -40 dB/decade roll-off above f2 = 1/(pi tau_r).">

<div class="say small text-center mt-3">

Above the second corner $f_2 = 1/(\pi\tau_r)$, emissions roll off twice as fast ($-40\ \text{dB/dec}$): <span class="mark">never use a faster edge than your circuit actually needs.</span>

</div>

<!--
Clock 0:39 to 0:43 (4 min).
Full-width figure — every axis tick and corner label is now large and legible. Give the crisp engineering rule of thumb: pulse width tau sets the first corner f1 = 1/(pi tau); rise time tau_r sets the second corner f2 = 1/(pi tau_r). Slowing tau_r (for instance with a small series resistor or lower GPIO drive strength) shifts f2 to the left and quietly trims high-frequency harmonics without touching the clock rate.
-->

---
part: 4
glow: left
---

<div class="eyebrow">Design Philosophy · Engineering Hierarchy</div>

# Where to Control Interference

<img :src="'figures/lecture1/prevention.svg'" class="fig mt-4" style="height: 300px" alt="Three-step EMC control hierarchy across Source, Coupling path, and Receptor: 1 Suppress at the source (slow rise times, shrink loops); 2 Break the coupling path (increase spacing, add a metal shield); 3 Harden the receptor (filtering, differential signalling).">

<p class="say small text-center" mt-4>Always follow the hierarchy <span class="mark">1 → 2 → 3</span>: suppressing noise at the source is cheaper, lighter, and more reliable than bolting shields on at the end.</p>

<!--
Clock 0:43 to 0:46 (3 min).
Full-width figure. Great takeaway for Aerospace and Robotics students too: every extra metal shield adds mass, cost, and thermal headaches — good layout and sensible edge speeds come first.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Summary</div>

# Four Ideas to Carry Forward

<div class="sum-grid">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div>

**Source – Path – Receptor:** every EMC failure requires all three; weaken or break any one to restore compatibility.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div>

**Four coupling paths:** common impedance ($I Z_c$), <span class="efield">capacitive</span> ($C_{12}\,dv/dt$), <span class="hfield">inductive</span> ($M\,di/dt$), and far-field radiation.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div>

**Fast edges drive emissions:** sharp digital transitions push harmonic energy far above the clock rate ($f_2 = 1/\pi\tau_r$).

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div>

**Design hierarchy:** control edges and return loops at the source first — before adding shields or filters.

</div></div>
</div>

<p class="say small" mt-4>Next lecture: <span class="mark">turning up the analytical volume</span> — deriving electric and magnetic coupling directly from Maxwell's equations.</p>

<div class="reading">

**Further reading — Paul, Scully &amp; Steffka (3rd ed.):** Ch. 1 (§1.1–1.3, pp. 1–30), Ch. 2 (§2.1.2–2.1.4, pp. 40–54), Ch. 3 (§3.2, pp. 93–111), App. E (pp. 823–826). &nbsp; **Companions:** **Ott (2009)** Ch. 1; **Sevgi (2017)** Ch. 1.

</div>

<!--
Clock 0:46 to 0:48 (2 min).
Calm, unhurried close. Point students to the exact Clayton Paul reading for Week 1, and preview that Block 2 (Lectures 2 and 3) is where we bring in the full mathematical toolkit.
-->

---
part: 4
glow: left
clicks: 3
---

<div class="cues"><span class="cue calm">Self-Check · Conceptual Warm-Up</span></div>

<div class="eyebrow">Before Lecture 2 · Check Your Intuition</div>

# Quick Conceptual Review

<div class="try mt-3" text-base>

A drone's flight controller sits $3\ \text{cm}$ from a brushless motor ESC (electronic speed controller) switching $30\ \text{A}$ pulses, causing occasional compass glitches. **(a)** Identify the **source**, **coupling path**, and **receptor**. **(b)** Is this primarily a conducted, near-field, or far-field problem? **(&#99;)** Name two practical design changes — one at the source and one on the path.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

**Source:** ESC switching stage &nbsp;·&nbsp; **Receptor:** magnetometer / compass

</div>
<div class="dwhy">

**(a) Triad:** large switching $di/dt$ currents in the ESC power loop disturb the sensitive magnetic sensor

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

**Near-field magnetic (inductive)** &nbsp;($3\ \text{cm} \ll \lambda/2\pi$)

</div>
<div class="dwhy">

**(b) Regime:** at kHz–MHz switching rates, $3\ \text{cm}$ is deep in the near field (plus possible shared-ground conduction)

</div>
</div>
<div v-click="3" class="dcheck">

**(&#99;) Practical fixes:** *(Source)* twist the ESC power/return wires tightly to collapse the current loop area, and add local decoupling capacitors right at the ESC; *(Path)* separate the compass onto a mast away from the power bus and route power &amp; sensor returns separately.

</div>
</div>

<!--
Clock 0:48 to 0:50 (2 min).
Friendly, zero-algebra conceptual check that ties directly to aerospace/robotics and reinforces the three-element model before students leave Week 1.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 1</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Maxwell's equations in integral form (Block 2)</div>

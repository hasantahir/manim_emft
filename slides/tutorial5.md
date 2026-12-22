---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Tutorial 5: One Circuit, Three Boards'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Tutorial 5: circuit boards and chips. The same clock
  circuit is laid out on one, two and four layers. The distance from each track to its return current
  sets the emission, and the checks built into design tools guard only what an engineer has described.
  The boards are real KiCad 10 files (eng3023/pcb). Hasan T Abbas, University of Glasgow.
block: 6
lectureTag: 'ENG3023 · Tutorial 5'
parts: ['The Layers', 'The Gap', 'The Checks', 'The Chip']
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
exportFilename: ENG3023-Tutorial-5-Circuit-Boards
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 · Electromagnetic Compatibility</div>

<h1 class="cv-title">Tutorial 5:<br><span>One Circuit, Three Boards</span></h1>

<div class="cv-sub">Circuit boards, chips and the checks in design tools</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering</div>

<!--
THE PLAN (50 minutes). Students work in pairs; each problem has a timer, then the answer is revealed with a click.
Today's problem and toolkit, 0:00 to 0:05.
Part 1, the layers, 0:05 to 0:15 (return current, Problem 1).
Part 2, the gap, 0:15 to 0:22 (the detour, Problem 2).
Part 3, the checks, 0:22 to 0:35 (what a design tool guards, vote, Problem 3).
Part 4, the chip, 0:35 to 0:47 (Problems 4 and 5, checks inside a chip).
Close, 0:47 to 0:50.
The boards were laid out in KiCad 10.0.9 and checked with its design rule checker. Files, scripts and the current calculation: eng3023/pcb in the course repository.
-->

---
glow: right
---

<div class="eyebrow">Today · Motivating Problem</div>

# A Board That Passes Every Check

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-5 items-start">
<div>

<img :src="'figures/tutorial5/board-slot.svg'" class="fig" style="height: 175px" alt="A circuit board seen from above. A 150 millimetre clock track on the top joins a clock to a chip. The bottom is a ground plane, cut from top to bottom by a motor supply track that passes under the clock track.">

<p text-base mt-4>A 20 MHz clock drives a chip 150 mm away. The motor supply has to cross the board, so the designer ran it through the ground plane.</p>

</div>
<div>
<div class="try" text-base>

The layout tool ran its **design rule check** and found **0 errors**. The board can be made as drawn.

**Will it pass an emissions test? What did the tool not look at?**

</div>
<p class="say small" mt-5>The core idea: <span class="mark">every current returns, and laying out a board means deciding where.</span></p>
</div>
</div>

<!--
Clock 0:00 to 0:03. This is a real KiCad layout and a real result: no errors and no warnings. Ask how many have laid out a board, and in which tool. Take one or two guesses and leave the question open.
-->

---
glow: left
---

<div class="eyebrow">Toolkit</div>

# The Results You Need

<div class="grid grid-cols-2 gap-10 mt-4">
<div>

**A track and its return, spacing $s$** (Lecture 10)

$$|E_D| = 1.32\times10^{-14}\,\frac{|I_D|f^2Ls}{d}$$

**A cable with common-mode current** (Lecture 10)

$$|E_C| = 1.26\times10^{-6}\,\frac{|I_C|fL}{d}$$

</div>
<div>

**Return current, track at height $h$** (Lecture 7)

$$J_s(x) \propto \frac{h}{h^2+x^2}$$

**Inductance, openings** (Lectures 2, 6)

$$v = L\frac{di}{dt},\qquad SE \approx 20\log_{10}\frac{\lambda}{2l}\ \text{dB}$$

</div>
</div>

<!--
Clock 0:03 to 0:05. Everything today comes from these lectures; only the setting is new. Both emission formulas are peak values at a distance d in the far field, for a length L that is short compared with the wavelength.
-->

---
layout: section
no: 1
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 1 · The Layers</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Every current<br><span text="[#E0A82E]">has to return.</span>
</h1>

---
part: 1
glow: right
---

<div class="eyebrow">The Layers</div>

# The Return Current Finds the Track

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-2">
<div>

<img :src="'figures/tutorial5/return-current.svg'" class="fig" style="height: 335px" alt="Return current in the ground plane under a 150 millimetre track, seen from above. At 1 kilohertz the current lines spread over the whole plane. At 1 megahertz they are packed under the track.">

</div>
<div>

<div class="label">Idea</div>

Current returns by the path of least impedance. At 1 kHz that is the least **resistance**, so it spreads out. By 1 MHz it is the least **inductance**: the smallest loop, directly under the track.

$$Z = R + j\omega L$$

<div class="label">Learning outcome</div>

Predict where the return current of a track flows at low and high frequency.

</div>
</div>

<!--
Clock 0:05 to 0:07. Calculated for this board: 35 um copper, 1.6 mm below the track, each line carrying one twelfth of the current. At 1 MHz 81 percent of the current flows within 3h of the track; the formula from Lecture 7 gives 80 percent. Displacement current is left out, which is fair at these frequencies.
Nobody routes the return current. It chooses its own path, and the designer can only leave the copper in place.
-->

---
part: 1
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="300" label="click to start" /></div>

<div class="eyebrow">The Layers · Problem 1</div>

# One Circuit, Three Boards

<img :src="'figures/tutorial5/three-boards.svg'" class="fig" style="height: 158px" alt="Cross-sections of three boards at the same scale, with electric field lines in red and magnetic field lines in blue. One layer: the ground track is 10 millimetres from the clock track and the field spreads widely. Two layers: the ground plane is 1.6 millimetres below. Four layers: the plane is 0.2 millimetres below and the field is confined to a tiny region.">

<div class="grid grid-cols-[1fr_1.25fr] gap-10 mt-1">
<div>

In Lecture 9, a 15 cm wire with 10 mA at 100 MHz gave 90 dB$\mu$V/m at 3 m, 46 dB over the Class B limit of 43.5.

Now put the return current nearby. Find $|E_D|$ for $s = 10$, 1.6 and 0.2 mm. Which boards pass?

</div>
<div v-click="1">

| Board | $s$ | $\lvert E_D\rvert$ at 3 m | Against 43.5 |
|---|---|---|---|
| One layer | 10 mm | 56 dB$\mu$V/m | fails by 13 dB |
| Two layers | 1.6 mm | 40 dB$\mu$V/m | passes by 3 dB |
| Four layers | 0.2 mm | 22 dB$\mu$V/m | passes by 21 dB |

<div class="say small">

Same circuit, same current. Only the distance to the return changed.

</div>
</div>
</div>

<!--
Clock 0:07 to 0:13. E_D = 1.32e-14 (0.01)(1e16)(0.15)(0.01)/3 = 660 uV/m = 56.4 dBuV/m; then 20 log(10/1.6) = 15.9 dB and 20 log(1.6/0.2) = 18.1 dB lower: 40.5 and 22.4. 100 MHz is the fifth harmonic of the 20 MHz clock; 10 mA is the value used in Lecture 9 and is on the high side for one clock track. The track is 1/20 of a wavelength long, so the formula applies.
The figure shows all three cross-sections at the same scale. The field is that of two line conductors, or a track and its image (Lecture 7); the board material is ignored.
A real board also has cables, which is Part 2.
-->

---
part: 1
glow: right
---

<div class="eyebrow">The Layers</div>

# What the Extra Layers Buy

<div class="grid grid-cols-3 gap-7 mt-7">
<div class="card">
<div class="label">One layer</div>

Cheapest. Ground is just another track, so the return is wherever there was room.

**Design rule:** run the ground track right beside the clock track.

</div>
<div class="card">
<div class="label">Two layers</div>

A ground plane under every track, until something else has to cross the board.

**Design rule:** keep the plane whole and route around it.

</div>
<div class="card">
<div class="label">Four layers</div>

Power and crossings move to their own layer. The ground plane stays whole, and much closer to the tracks.

**Design rule:** give every signal layer a plane next to it.

</div>
</div>

<p class="say small" mt-8>The extra layers are bought mainly for the return current, <span class="mark">not for more room to route.</span></p>

<!--
Clock 0:13 to 0:15. On the single-layer board, bringing the ground track to 1 mm from the clock track costs nothing and gains 20 dB. On the four-layer board of today's files the motor supply runs in the power layer, so nothing cuts the ground plane.
-->

---
layout: section
no: 2
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 2 · The Gap</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
Cut the plane,<br><span text="[#E0A82E]">move the current.</span>
</h1>

---
part: 2
glow: left
---

<div class="eyebrow">The Gap</div>

# The Return Current Has to Detour

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-3">
<div>

<img :src="'figures/tutorial5/slot-detour.svg'" class="fig mt-6" style="height: 215px" alt="Return current at 100 megahertz in a ground plane cut by the motor supply track. The current runs under the clock track, reaches the cut, travels along it to either end of the board, and comes back to the track on the other side.">

</div>
<div>

<div class="label">Idea</div>

The clock track crosses the cut on the top layer. Its return current cannot, so it runs along the cut and around both ends. The loop grows, and the extra inductance leaves a voltage between the two halves of the plane.

$$V = j\omega L I$$

<div class="label">Learning outcome</div>

Explain why a track must not cross a gap in its ground plane.

</div>
</div>

<!--
Clock 0:15 to 0:17. Calculated for the cut board of the opening slide. The same V = jwLI appeared in Tutorial 4, where it was the bond of a connector shell. Here the two halves of the ground plane become the two arms of an antenna, and any cable joined to them makes the arms longer.
-->

---
part: 2
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">The Gap · Problem 2</div>

# A Few Nanohenries Are Enough

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-4">
<div>

The cut adds **7 nH** to the return path. The clock current is again 10 mA at 100 MHz, and a 1 m cable is connected to one half of the board.

1. Find the voltage across the cut.
2. What common-mode current on the cable reaches the limit of 150 $\mu$V/m at 3 m?
3. The cable looks like about 150 $\Omega$. How far over the limit could it be?

</div>
<div v-click="1" class="mt-8">

$$V = 2\pi(10^8)(7\,\text{nH})(10\,\text{mA}) = 44\ \text{mV}$$

$$I_C = \frac{(150\times10^{-6})(3)}{1.26\times10^{-6}(10^8)(1)} = 3.6\ \mu\text{A}$$

$$\frac{44\ \text{mV}}{150\ \Omega} = 290\ \mu\text{A}:\quad 20\log_{10}\frac{290}{3.6} = 38\ \text{dB over}$$

<div class="say small">

This is an upper estimate. In [an experiment](https://cecas.clemson.edu/cvel/pdf/EMCS97-159.pdf) on a 20 cm track, a long gap raised the cable current by about 31 dB.

</div>
</div>
</div>

<!--
Clock 0:17 to 0:22. The 7 nH is calculated for this board (6.1, 6.6 and 6.9 nH with cells of 1, 0.5 and 0.25 mm); a slot of this size in a very large plane gives 7.3 nH from the capacitance of the complementary strip. 150 ohms is the common-mode impedance assumed for cables in immunity testing (IEC 61000-4-6). At 100 MHz a 1 m cable is a third of a wavelength, so the short-cable formula is only an estimate. Not all of the voltage drives the cable in practice.
Experiment: Britt, Hockanson, Sha, Drewniak, Hubing and Van Doren, "Effects of Gapped Groundplanes and Guard Traces on Radiated EMI", IEEE EMC Symposium 1997. Common-mode current on an attached cable, 5 to 50 MHz. The increase was only about 3 dB while the gap stopped at the edge of the track.
-->

---
layout: section
no: 3
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 3 · The Checks</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
A check is physics<br><span text="[#E0A82E]">written as a rule.</span>
</h1>

---
part: 3
glow: left
---

<div class="eyebrow">The Checks</div>

# What the Tool Does for You

<div class="grid grid-cols-[1.35fr_1fr] gap-9 mt-3">
<div>

<img :src="'figures/tutorial5/board-faults.svg'" class="fig" style="height: 215px" alt="The same board with three mistakes circled: a short circuit where a supply track touches the clock track, a missing connection beside the chip, and copper at the edge of the board.">

<p text-base mt-3>KiCad found all three mistakes within seconds. Each one would have meant a scrapped board. Run the check after every change, not once at the end.</p>

</div>
<div>

A **design rule check** compares every shape on the board with a list of rules:

- **Can it be made?** Track widths, clearances, drill sizes, distance to the edge.
- **Is it connected?** No shorts, nothing left out.
- **Is it safe?** Clearance and creepage between high and low voltage.

An **electrical rule check** does the same for the schematic, such as two outputs joined together.

</div>
</div>

<!--
Clock 0:22 to 0:24. The three mistakes were planted in a copy of today's board. KiCad 10 reported: items shorting two nets (+3V3 and CLK); board edge clearance violation, required 0.5 mm, actual 0; missing connection between items. It has about 60 types of check, and most are on from the start.
Creepage is the shortest distance along the surface of the board. Clearance and creepage are electric field rules: they keep E below breakdown.
-->

---
part: 3
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Vote</span><Countdown :seconds="60" label="predict" /></div>

<div class="eyebrow">The Checks · Predict</div>

# What Will It Miss?

<div class="say small" mt-4 mr-32>

A board has these three faults. The design rule check runs with its standard settings. Which fault does it report?

</div>

<div class="grid grid-cols-2 gap-12 mt-6 items-start">
  <Predict :mono="false" :options="['A clock track 0.1 mm from its neighbour', 'A clock track across a cut in the ground plane', 'A decoupling capacitor 40 mm from its chip']" :answer="0" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

**Only the clearance.** The other two can be manufactured and are connected correctly, so no standard rule is broken.

The tool does not know which track carries the clock, or where its return current should flow. **You do.**

</div>
</div>

<!--
Clock 0:24 to 0:27. Vote first; if 30 to 70 percent are right, a minute with a neighbour and re-vote. The standard clearance in a new KiCad board is 0.2 mm. This answers the opening question: the check passed because nobody had told the tool about the return current.
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">The Checks · Problem 3</div>

# Teach the Tool Your Rule

<div class="grid grid-cols-[1.3fr_1fr] gap-9 mt-3">
<div>

<img :src="'figures/tutorial5/board-guarded.svg'" class="fig" style="height: 200px" alt="The cut board with a hatched rule area drawn along the clock track. Where the motor supply track crosses it, the tool reports: items not allowed.">

A **rule area** on the bottom layer forbids other tracks under the clock. Now the check fails, as it should: *Items not allowed*.

</div>
<div class="mt-8">

The track is $h = 1.6$ mm above the plane. The share of the return current within $\pm w$ of the track is

$$\frac{2}{\pi}\arctan\frac{w}{h}$$

How wide must the area be to protect 80% of the current? And 90%?

<div v-click="1">

$$w_{80} = h\tan 72^\circ = 3.1h = 4.9\ \text{mm}$$

$$w_{90} = h\tan 81^\circ = 6.3h = 10\ \text{mm}$$

<div class="say small">

With the plane 0.2 mm away, 90% needs only 1.3 mm.

</div>
</div>
</div>
</div>

<!--
Clock 0:27 to 0:32. The share is the integral of h/(h^2 + x^2) from -w to w, divided by the total, pi. The rule area in the file is 4.8 mm wide on each side (3h). KiCad result with the rule area: one error, "Items not allowed". The same check passes on the other boards.
This is how the tools are used in practice: a senior engineer writes the rules once, and the tool applies them to every track, every time, without getting tired.
-->

---
part: 3
glow: right
---

<div class="eyebrow">The Checks</div>

# Each Check Comes From a Lecture

<div class="mt-2 text-base">

| The tool reports | Because | From |
|---|---|---|
| **Net crossing a split** | the return current detours, $V = j\omega LI$ | Lecture&nbsp;7 |
| **Net near its plane's edge** | the field spreads past the edge to nearby cables | Lecture&nbsp;7 |
| **Net changing planes** | the return current must change planes too, by a nearby via or capacitor | Lecture&nbsp;2 |
| **Capacitor far from its chip** | a larger loop has more inductance, $v = L\,di/dt$ | Lecture&nbsp;2 |
| **Gaps in shielding** | openings leak, $SE \approx 20\log_{10}(\lambda/2l)$ | Lecture&nbsp;6 |

</div>

<p text-base mt-3>EMC checkers include these rules: <a href="https://ansys.synopsys.com/en-gb/blog/pcb-design-rules">Ansys</a> has the first three, <a href="https://www.zuken.com/en/product/cr-8000/pcb-simulation-analyis/advanced-si-emc-pi-design-rule-checks/">Zuken</a> covers return paths, capacitors and shielding, and <a href="https://altium.com/documentation/altium-designer/pcb-high-speed-rule-return-path">Altium</a> has a return path rule.</p>

<!--
Clock 0:32 to 0:35. Read one row aloud and ask for the physics before showing the middle column with your hand. In the Ansys example, a clock net crossed two splits; adding two pairs of 0.1 uF capacitors across them lowered the emission by 5 to 10 dB between 30 MHz and 1 GHz. Altium's return path rule has to be added by the designer; it is not needed by default.
The point for students: these checks save weeks, and each exists because an engineer understood the field first.
-->

---
layout: section
no: 4
chrome: false
---

<div text-sm font-semibold tracking-widest uppercase text="white/70">Part 4 · The Chip</div>

<h1 text="[56px]!" leading="[1.05]!" font-bold mt-3>
A chip is small.<br><span text="[#E0A82E]">Its loops are not.</span>
</h1>

---
part: 4
glow: right
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="240" label="click to start" /></div>

<div class="eyebrow">The Chip · Problem 4</div>

# Where Should the Capacitor Go?

<div class="grid grid-cols-[1.15fr_1fr] gap-9 mt-3">
<div>

<img :src="'figures/tutorial5/decoupling.svg'" class="fig" style="height: 205px" alt="Cross-sections of a chip and its decoupling capacitor above a ground plane. With the capacitor 3 millimetres away the current loop is small; at 40 millimetres it is large.">

Each clock edge, the chip draws 50 mA more within 1 ns. The capacitor supplies it through a track of **0.7 nH/mm**. Find the dip in a 3.3 V supply for both positions.

</div>
<div v-click="1" class="mt-8">

$$L = 0.7\times 3 = 2.1\ \text{nH}:\quad v = \frac{2.1\,\text{nH}\times50\,\text{mA}}{1\,\text{ns}} = 0.1\ \text{V}$$

$$L = 0.7\times 40 = 28\ \text{nH}:\quad v = 1.4\ \text{V}$$

At 3 mm the supply hardly moves. At 40 mm the chip may reset, and the larger loop radiates.

<div class="say small">

A chip is too small to radiate much itself. It drives what it is connected to: the board, a heatsink and the cables.

</div>
</div>
</div>

<!--
Clock 0:35 to 0:40. 0.7 nH/mm is a 0.4 mm track 1.6 mm above a plane: (mu0/2pi) ln(8h/w + w/4h). The leads inside the chip package and the capacitor add a few nanohenries more, so real boards use several capacitors. Over a plane 0.2 mm away the track has 0.3 nH/mm.
Chips as sources: Clemson University, https://cecas.clemson.edu/cvel/emc/ic_emc/ic.html
-->

---
part: 4
glow: left
clicks: 1
---

<div class="cues"><span class="cue">Work in pairs</span><Countdown :seconds="180" label="click to start" /></div>

<div class="eyebrow">The Chip · Problem 5</div>

# A Shield Can Needs a Floor

<div class="grid grid-cols-[1.15fr_1fr] gap-9 mt-3">
<div>

<img :src="'figures/tutorial5/shield-can.svg'" class="fig" style="height: 220px" alt="Side views of a shield can on a board. Its wall is joined to the ground plane by vias, every 20 millimetres in the first view and every 5 millimetres in the second. The gaps between vias are openings under the wall.">

A metal can covers a 2.45 GHz radio chip. The ground plane is the sixth side of the box, joined to the wall by vias. Between them, the board itself is an opening.

</div>
<div class="mt-8">

In the board $\varepsilon_r = 4.7$. Find the shielding of one opening with a via every 20 mm, and every 5 mm.

<div v-click="1">

$$\lambda = \frac{122\ \text{mm}}{\sqrt{4.7}} = 56\ \text{mm}$$

$$SE_{20} = 20\log_{10}\frac{56}{40} = 3\ \text{dB},\qquad SE_{5} = 20\log_{10}\frac{56}{10} = 15\ \text{dB}$$

<div class="say small">

The can is the same. The vias decide. On a single-layer board there is no floor to join it to.

</div>
</div>
</div>
</div>

<!--
Clock 0:40 to 0:44. Same reasoning as the connector seam in Tutorial 4. Several equal openings leak more than one. The value 4.7 for glass-epoxy board is the one used in Tutorial 1. A can is also a cavity: an empty 30 mm by 30 mm can has its first resonance at 7.1 GHz, as in Tutorial 3.
A shield can is the last resort. A chip with a good plane and close capacitors often does not need one.
-->

---
part: 4
glow: right
---

<div class="eyebrow">The Chip</div>

# The Same Checks Inside a Chip

<div class="grid grid-cols-2 gap-10 mt-5">
<div>

A chip cannot be repaired after it is made, so nothing is manufactured until its checks pass.

- **Design rule check:** every shape can be manufactured.
- **Layout against schematic:** the drawn circuit is the intended one.
- **Supply voltage drop:** shared supply wires have resistance. This is common-impedance coupling from Lecture 1.
- **Antenna check:** see the example.

</div>
<div>
<div class="try" text-base>

**The antenna check has nothing to do with radio.** During manufacture, a long metal wire collects charge. If it is joined only to a transistor gate, the charge appears across the gate oxide.

$$E = \frac{V}{t}:\quad 10\ \text{MV/cm}\times 2\ \text{nm} = 2\ \text{V}$$

Two volts can destroy it. The check limits the area of metal joined to each gate.

</div>
</div>
</div>

<!--
Clock 0:44 to 0:46. A look ahead rather than a problem. Silicon dioxide breaks down at roughly 10 MV/cm. Open-source chip tools run these checks too: OpenROAD has an antenna checker, https://openroad.readthedocs.io/en/latest/main/src/ant/README.html, and KLayout and Magic do design rule checks. It is again a field, Lecture 2, turned into a rule.
-->

---
part: 4
glow: left
---

<!-- genai -->

<div class="eyebrow">Go further with AI</div>

# Write the Missing Check

<div class="say small" mt-3>KiCad is free: <a href="./handouts/tutorial5-kicad-boards.zip" download>download today's boards</a>. Have AI write a check that KiCad does not have, then test it on boards where you know the answer.</div>

<div grid grid-cols-2 gap-8 mt-5>
<div class="prompt">

**Start from a prompt like**

“Write a Python script for KiCad 10 (pcbnew). For every track of the net CLK, step along it and check that the GND copper on the next layer is unbroken under the track and for three times its height on each side. Report where it is missing.”

</div>
<div class="verify">

**Then verify it**

- `clock-2layer-slot`: fails for 2 mm, near x = 100 mm
- `clock-2layer` and `clock-4layer`: pass
- `clock-1layer`: fails along the whole 150 mm

</div>
</div>

<div class="ai-foot">Copilot is available with your UofG account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
Clock 0:46 to 0:47. The task itself is after the tutorial. Our version is eng3023/pcb/return_path.py, about 40 lines. To run KiCad's own check: open a board, Inspect, Design Rules Checker, Run DRC.
-->

---
part: 4
glow: right
---

<div class="eyebrow">Summary</div>

# What to Remember

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

Every current returns. At high frequency it flows **directly under its track**, if the copper is there.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

Emission grows with the distance to the return: keep a whole ground plane close to every signal layer.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

Design tools check rules tirelessly. **You decide which rules matter**, because you know the fields.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

Put capacitors beside the chip, and join a shield can to the plane with closely spaced vias.

</div></div>
</div>

<div class="skills"><b>Skills you used today:</b> reading a board layout; estimating emissions from a drawing; interpreting a design rule check; turning physics into a rule.</div>

<!--
Clock 0:47 to 0:50. Back to the problem: the check found no errors because the board can be made and is connected. It said nothing about the return current, because nobody had asked.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Tutorial 5</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Reading: Britt et al., Effects of Gapped Groundplanes and Guard Traces on Radiated EMI, IEEE EMC Symposium 1997</div>

<div class="cv-by cv-contact">Hasan.Abbas@glasgow.ac.uk</div>

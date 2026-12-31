---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Tutorial 5: One circuit, three boards'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Tutorial 5: an introduction to circuit boards. The same
  circuit is laid out on one, two and four layers. The current that returns to the source, and the loop it
  makes with the trace, explain the emission, the layout rules and which errors the automatic checks of a design
  tool find. The boards are real KiCad 10 files (eng3023/pcb).
  Hasan T Abbas, University of Glasgow.
block: 6
parts: ['Circuit boards', 'The ground plane', 'Automatic checks', 'Chips']
topics:
  - ["parts of a circuit board", "the return current and its loop", "Problem 1: emission of the three boards"]
  - ["a slot in the ground plane", "Problem 2: a supply that crosses the clock trace"]
  - ["the design rule check", "Problem 3: three faults in a layout", "a rule for the return path"]
  - ["a capacitor beside each chip", "shielding on a board"]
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
exportFilename: ENG3023-Tutorial-5-Circuit-Boards
layout: cover
figure: figures3d/tutorial5/parts.webp
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Tutorial 5: One circuit, three boards</h1>

<div class="cv-sub">Where does the current return on a circuit board?</div>

<div class="cv-by"><b>Hasan T Abbas</b> · James Watt School of Engineering, University of Glasgow</div>

<!--
OUTLINE (50 minutes). No experience of circuit boards is needed. The main idea of the tutorial: every current returns to its source, and its loop should be small.

- 0:00 to 0:04  The problem: three boards, one above the limit.
- 0:04 to 0:12  What a board is made of, and the return current.
- 0:12 to 0:26  Loop area, the fields, and the emission of the three boards.
- 0:26 to 0:35  A slot in the ground plane and how to repair the layout.
- 0:35 to 0:45  The automatic checks of a design tool.
- 0:45 to 0:50  Chips, shielding and summary.

If time runs short, leave out the shielding slide. The calculations behind the pictures are in the notes, for questions only.
-->

---
glow: right
---

# One circuit, three boards

<div class="mt-3">
<img :src="'figures3d/tutorial5/boards.webp'" class="fig" style="width: 860px; margin: 0 auto" alt="Three circuit boards side by side, each full of chips, small parts and connectors, with a bare copper clock trace between two of the chips. The first board has one copper layer, the second two and the third four. From above the second and third look the same.">
</div>

<div class="grid grid-cols-3 text-center text-lg mt-1">
<div>

One layer: <b>above the limit</b>

</div>
<div>

Two layers: <b>below the limit</b>

</div>
<div>

Four layers: <b>below the limit</b>

</div>
</div>

<div class="grid grid-cols-[1.3fr_1fr] gap-10 mt-5 items-center">
<div>

A clock circuit is built on three boards, and it works on all of them. In an **emissions test**, an antenna 3 m away measures the field of each board. The field must be below a legal limit.

</div>
<div class="try" text-lg>

The chips and the current are the same. **What is different?**

</div>
</div>

<!--
Clock 0:00 to 0:04. Ask how many have seen inside a phone or a laptop, and how many have designed a board. Expect very few of the second. Take two or three guesses and leave the question open.
A clock is a signal that switches on and off at a steady rate and keeps the chips in step. Here it runs at 20 MHz, and we look at its fifth harmonic, 100 MHz. The results are calculated with the formula of Lecture 9, not measured.
-->

---
layout: section
part: 1
colour: cyan
chrome: false
---

# Circuit boards

<!--
Section slide, a few seconds.
-->

---
part: 1
glow: left
---

# Parts of a circuit board

<div class="grid grid-cols-[1.35fr_1fr] gap-8 mt-2 items-center">
<div class="pl-4 pr-14">

<Labelled src="figures3d/tutorial5/parts.webp" :width="500" alt="A two-layer circuit board covered with parts: a large chip, smaller chips, dozens of small capacitors and resistors, and connectors along the edges. A bare copper trace joins the clock chip to the large chip. The ground plane, a full sheet of copper, is pulled away below the board, and copper posts, the vias, join the two." :labels="[{ text: 'Chip', at: [69, 33], to: [78, 3], side: 'right' }, { text: 'Trace', at: [45, 31], to: [40, -3], side: 'above' }, { text: 'Capacitor', at: [12.5, 24], to: [5, 8], side: 'above' }, { text: 'Board', at: [80, 77.6], to: [92, 84], side: 'right' }, { text: 'Ground plane', at: [78, 97], to: [86, 101], side: 'right' }, { text: 'Via', at: [30, 58], to: [14, 84], side: 'below' }]" />

</div>
<div class="flex flex-col gap-3 text-base">

<div><b>Trace</b> (or track): a flat copper wire on the board.</div>
<div><b>Chip:</b> many transistors in one package.</div>
<div><b>Board:</b> a sheet of insulator, usually 1.6 mm of glass and epoxy.</div>
<div><b>Ground plane:</b> a full sheet of copper, used as the 0 V connection of every chip.</div>
<div><b>Via:</b> a copper-lined hole that joins two layers.</div>

<p class="say small" mt-2>The number of <b>layers</b> is the number of copper sheets. This board has two.</p>

</div>
</div>

<!--
Clock 0:04 to 0:08. Pass a real board round if you have one; hold it up to the light to see the traces and vias. The ground plane is pulled away in the picture; on a real board it is bonded to the underside. Ask students to point to parts they know: the chips, the small capacitors and resistors, the connectors at the edges.
A one-layer board has no ground plane: 0 V is just another trace. A four-layer board has two more copper sheets inside it.
-->

---
part: 1
glow: right
---

# The return current

<div class="mt-8">

<Labelled src="figures3d/tutorial5/loop.webp" :width="650" alt="A board cut open along a trace. Current flows from the left chip to the right chip along the trace, down a via, and back to the left through the ground plane directly below. The area between the two paths is shaded gold." :labels="[{ text: 'Current in the trace', at: [48.6, 30], to: [48.6, -4], side: 'above' }, { text: 'Return current in the ground plane', at: [34, 70], to: [34, 100], side: 'below' }, { text: 'The current loop', at: [48.6, 53], side: 'mid', color: '#011451' }]" />

</div>

<div class="grid grid-cols-2 gap-10 mt-10">
<div>

A lamp needs **two wires** from its battery, because the current must return to the battery. A signal on a circuit board also needs two conductors.

</div>
<div>

The circuit diagram shows the trace, but not the return current in the ground plane. **Every current returns to its source.**

</div>
</div>

<!--
Clock 0:08 to 0:12. Trace the loop with a finger on the screen: out along the trace, down, back through the plane, up. The height of the board is drawn about eight times too large so that the loop can be seen.
At the frequencies of a fast signal the return current flows directly below the trace (Lecture 7: 80 percent within three times the height of the trace). At very low frequency it spreads over the whole plane. Mention this only if asked.
-->

---
part: 1
glow: left
clicks: 1
class: task
---

<div class="task-note">Poll, about 1 minute</div>

# Loop area and radiation

<div class="grid grid-cols-[1.35fr_1fr] gap-8 mt-3 items-center">
<div class="pl-20">

<Labelled src="figures3d/tutorial5/loops.webp" :width="440" alt="Three boards drawn to scale, with the current loop shaded gold. On one layer the return trace is 10 millimetres away and the loop is wide. On two layers the ground plane is 1.6 millimetres below the trace and the loop is a thin strip. On four layers it is 0.2 millimetres below and the loop can hardly be seen." :labels="[{ text: 'A: 10 mm', at: [10, 24], side: 'left' }, { text: 'B: 1.6 mm', at: [6, 51], side: 'left' }, { text: 'C: 0.2 mm', at: [2, 87], side: 'left' }]" />

<p text-base mt-5>The distances are from the trace to its return current. All three boards are drawn to the same scale.</p>

</div>
<div>

**Which board radiates least?**

<Predict :mono="false" :options="['One layer', 'Two layers', 'Four layers']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />

<div v-click="1" text-base mt-4>

The two currents are equal and opposite, so their fields almost cancel. **With a smaller distance they cancel better.**

</div>
</div>
</div>

<!--
Clock 0:12 to 0:16. Poll first, then reveal. Most will choose C from the picture; ask one student to say why in a full sentence.
The same argument works for reception: a small loop also picks up less from outside (Faraday's law, Lecture 2). One-layer boards are still used, because they are cheap; the ground trace is then placed right beside the fast trace.
-->

---
part: 1
glow: right
---

# Fields around a trace

<div class="mt-12">

<Labelled src="figures3d/tutorial5/fields.webp" :width="780" alt="Electric field lines in red and magnetic field lines in blue, drawn across the front edge of two boards at the same scale. On the one-layer board the lines spread over several centimetres around the two traces. On the two-layer board they stay in a small region between the trace and the ground plane." :labels="[{ text: 'One layer', at: [28, -3], side: 'above' }, { text: 'Two layers', at: [72, -3], side: 'above' }]" />

</div>

<div class="grid grid-cols-2 gap-10 mt-5">
<div>

<b class="efield">Red:</b> electric field lines, from one conductor to the other.<br>
<b class="hfield">Blue:</b> magnetic field lines, around each current.

</div>
<div>

If the return current is far away, the fields extend over the board and reach other circuits. With a ground plane, **they are strong only between the trace and the plane.**

</div>
</div>

<!--
Clock 0:16 to 0:19. Ask: where would you put a sensitive sensor trace on each board? On the left there is no quiet place near the clock trace; on the right almost anywhere is quiet.
Both boards are to the same scale. The lines are calculated for thin conductors, using the method of images for the plane (Lecture 7), and leave out the effect of the board material. This is the coupling between neighbouring traces from Lecture 1.
-->

---
part: 1
glow: left
clicks: 2
class: task
---

<div class="task-note">Problem 1 · In pairs, about 5 minutes</div>

# Emission of the three boards

<div class="grid grid-cols-[500px_minmax(0,1fr)] gap-8 mt-3 items-start">
<LiveT5 name="loop" :step="$clicks" :height="345" alt="A trace and its return current, side by side, with opposite currents and blue arrows of H around them. A bar shows the emission against the limit of 40 decibel microvolts per metre. At 10 millimetres the arrows are long and the bar is above the limit, at 50. At 1.6 millimetres most of the arrows are gone and the bar is at 34. At 0.2 millimetres the bar is at 16." />
<div>

The field is proportional to the distance between the trace and its return:

- 6 times closer: 16 dB lower
- 8 times closer: 18 dB lower

**Complete the other two rows.** The limit is 40 dBµV/m at a distance of 3 m.

<div class="text-[15px] mt-3">

| Board | Distance | <span style="white-space: nowrap">dB$\mu$V/m</span> | Limit |
|---|---|---|---|
| <span style="white-space: nowrap">1 layer</span> | <span style="white-space: nowrap">10 mm</span> | 50 | <span style="white-space: nowrap">10 above</span> |
| <span style="white-space: nowrap">2 layers</span> | <span style="white-space: nowrap">1.6 mm</span> | <span v-click="1" style="white-space: nowrap">50 − 16 = 34</span> | <span v-click="1" style="white-space: nowrap">6 below</span> |
| <span style="white-space: nowrap">4 layers</span> | <span style="white-space: nowrap">0.2 mm</span> | <span v-click="2" style="white-space: nowrap">34 − 18 = 16</span> | <span v-click="2" style="white-space: nowrap">24 below</span> |

</div>
<div v-click="2" class="say small" mt-3>

The circuit and its current are the same. **Only the distance of the return current differs.**

</div>
</div>
</div>

<!--
Clock 0:19 to 0:26. Two minutes on the table, one with a neighbour, then reveal one row with each click.
The figure: the blue arrows are the magnetic field of the two opposite currents, seen along the trace. Before the first click ask what happens to the arrows when the return moves closer. The two fields then cancel almost everywhere. The bar is the emission at 3 m. The figure draws the return beside the trace, as on the one-layer board; on the other two boards it is below the trace, which makes no difference to the cancellation.
The limit of 40 dBuV/m is a field of 100 microvolts per metre (Lecture 1). dB in one line: every 6 dB is a factor of 2 in the field, every 20 dB is a factor of 10.
10/1.6 is 6.25, which is 15.9 dB; 1.6/0.2 is 8, which is 18.1 dB.
Where 50 comes from, for a student who asks: the 15 cm trace of Lecture 9 gives 90 dBuV/m with 10 mA at 100 MHz. The harmonic here is 5 mA, half as much, so 84 dBuV/m. The return current multiplies the field by ks = 2 pi s / lambda, which is 0.021 for s = 10 mm, or 34 dB lower.
The limit is CISPR 32 Class B, 40 dBuV/m at 3 m from 30 to 230 MHz, as in the lectures.
This is the board alone. A cable plugged into it can radiate much more, which is the next topic.
-->

---
layout: section
part: 2
colour: yellow
chrome: false
---

# The ground plane

<!--
Section slide, a few seconds.
-->

---
part: 2
glow: right
clicks: 2
---

# A slot in the ground plane

<UntilClick :at="2">
<div class="relative mt-1" style="height: 285px">
<div v-click.hide="1" class="absolute inset-0">

<Labelled src="figures3d/tutorial5/whole.webp" :width="690" alt="A clock trace above a whole ground plane. The return current flows in a narrow band directly below the trace." :labels="[{ text: 'Clock trace', at: [67.7, 45], to: [72, 12], side: 'right' }, { text: 'Return current', at: [31, 41], to: [17, 80], side: 'below' }]" />

</div>
<div v-click="1" class="absolute inset-0">

<Labelled src="figures3d/tutorial5/cut.webp" :width="690" alt="The same board with a slot across the ground plane. The return current reaches the slot, turns, flows along it to both ends and comes back to the trace on the other side." :labels="[{ text: 'Clock trace', at: [67.7, 45], to: [72, 12], side: 'right' }, { text: 'Slot', at: [47, 64], to: [38, 93], side: 'left' }]" />

</div>
</div>

<div class="grid grid-cols-2 gap-10 mt-1">
<div>

The supply of a motor must cross the board, so the ground plane has a slot for it. **Which path does the return current take?**

</div>
<div v-click="1">

It flows round the slot, and the loop becomes much larger. In [an experiment](https://cecas.clemson.edu/cvel/pdf/EMCS97-159.pdf), a slot made the current on an attached cable **35 times larger**.

</div>
</div>
<template #live>
<div class="grid grid-cols-[560px_minmax(0,1fr)] gap-9 mt-1 items-center">
<LiveT5 name="gap" :step="0" :height="385" alt="Part of the board from above: the clock trace, and ten lines of return current in the ground plane below it. The slider sets the length of a slot in the plane from 0 to 55 millimetres. The lines go around both ends of the slot, and the longer the slot, the longer the detour." />
<div>

**How long may the slot be?** Move the slider and follow the lines.

The longer path produces a small voltage between the two halves of the plane. The halves act as the two arms of an antenna, and an attached cable makes one arm longer.

A short slot, such as the hole round a via, has almost no effect. **Avoid a long slot below a fast trace.**

</div>
</div>
</template>
</UntilClick>

<!--
Clock 0:26 to 0:30. Let students draw the path in the air or on paper before the click. The trace crosses the slot on the top layer without any trouble; only the return path is interrupted, as in Lecture 7.
The pictures show the return current calculated for the KiCad boards of this tutorial at 100 MHz. Each line carries one tenth of the current; the board is drawn only at its two ends, and its thickness is exaggerated.
Experiment: Britt, Hockanson, Sha, Drewniak, Hubing and Van Doren, IEEE EMC Symposium 1997: about 31 dB more common-mode current on a cable joined to the board, 5 to 50 MHz. The two halves of the plane act as the two arms of an antenna, and the cable makes one arm longer (Lecture 10).
Second click: the same calculation with a slider for the length of the slot. Each line carries one tenth of the current. At 5 mm only the lines beside the trace move, and the voltage is 1 mV. At 55 mm the slot reaches almost across the board, and the voltage is 22 mV: the slot adds about 7 nH to the return path, and the current is 5 mA at 100 MHz.
-->

---
part: 2
glow: left
clicks: 1
class: task
---

<div class="task-note">Problem 2 · In pairs, about 4 minutes</div>

# A supply that crosses the clock trace

<div class="grid grid-cols-2 gap-10 mt-5 items-start">
<div>

<img :src="'figures/tutorial5/board-slot.svg'" class="fig" style="width: 420px" alt="The board from above. A clock trace runs from left to right on the top layer. The motor supply crosses it on the bottom layer and cuts the ground plane in two.">

<p mt-4>The motor still needs its supply. <b>Suggest two ways to connect it without a slot below the clock trace.</b> You may move parts, use the top layer or add layers.</p>

</div>
<div v-click="1">

<img :src="'figures/tutorial5/board-rerouted.svg'" class="fig" style="width: 420px" alt="The repaired board. The motor supply runs on the top layer around the right-hand end of the clock trace, and the ground plane is whole.">

<div class="text-base mt-3">

1. **Another route:** the supply passes the end of the clock trace.
2. **A wire link:** a short wire carries the supply over the clock trace.
3. **More layers:** on four layers the supply has its own sheet of copper.

</div>
</div>
</div>

<!--
Clock 0:30 to 0:35. Collect ideas from two or three pairs before the click. Every answer that leaves the copper whole below the clock trace is right. Ask what each one costs: a longer supply trace, one more part to fit, or a more expensive board.
Moving the clock and the chip closer together is also a very good answer: it makes the loop shorter.
-->

---
layout: section
part: 3
colour: green
chrome: false
---

# Automatic checks

<!--
Section slide, a few seconds.
-->

---
part: 3
glow: right
---

# The design rule check

<div class="mt-5 text-lg">Boards are drawn with software such as KiCad or Altium. It compares the drawing with a list of rules, the design rules.</div>

<div class="mt-5 text-lg">

| Rule for | It checks | It prevents |
|---|---|---|
| **Manufacture** | widths, distances and hole sizes | a board that the factory cannot make |
| **Connections** | every connection in the circuit diagram | short circuits and missing traces |
| **Safety** | distance between high and low voltage | sparks and electric shock |

</div>

<p class="say small" mt-7>The check takes some seconds. If an error is found after manufacture, <b>new boards are needed, and they take weeks.</b></p>

<!--
Clock 0:35 to 0:37. The point is appreciation: these rules hold the experience of many engineers, and the tool applies all of them to every trace, every time. KiCad has about 60 types of check, and most are switched on from the start.
The third row is field theory: air breaks down at about 3 MV/m, so the distance keeps the electric field well below that.
Optional live demonstration (2 min): open clock-faults.kicad_pcb in KiCad, choose Inspect, Design Rules Checker, Run DRC. The file is in the download on the AI slide.
-->

---
part: 3
glow: left
clicks: 1
class: task
---

<div class="task-note">Problem 3 · In pairs, about 3 minutes</div>

# Three faults in a layout

<div class="relative mt-1" style="height: 300px">
<div v-click.hide="1" class="absolute inset-0">
<img :src="'figures/tutorial5/board-faults-open.svg'" class="fig" style="width: 770px; margin: 0 auto" alt="A circuit board from above with three faults to find.">
</div>
<div v-click="1" class="absolute inset-0">
<img :src="'figures/tutorial5/board-faults.svg'" class="fig" style="width: 770px; margin: 0 auto" alt="The same board with the three faults circled: a short circuit where a supply trace touches the clock trace, a break in the supply trace to the right-hand chip, and copper at the edge of the board.">
</div>
</div>

<div class="grid grid-cols-2 gap-10 mt-3">
<div>

This drawing has **three faults**. Find them. Two would stop the circuit from working and one would be refused by the factory.

</div>
<div v-click="1">

KiCad found all three **within seconds**. A real board has thousands of traces, too many to check by eye.

</div>
</div>

<!--
Clock 0:37 to 0:41. Let pairs point at the screen. Hint if needed: look for two traces that should not touch, a trace with a piece missing, and copper that runs off the board.
KiCad 10.0.9 reported: items shorting two nets; missing connection between items; board edge clearance violation. The faults were planted in a copy of the good board.
-->

---
part: 3
glow: right
clicks: 1
class: task
---

<div class="task-note">Poll, about 1 minute</div>

# Limits of the check

<div class="grid grid-cols-2 gap-10 mt-5 items-start">
<div>

<img :src="'figures/tutorial5/board-slot.svg'" class="fig" style="width: 420px" alt="The board with the slot in its ground plane, seen from above.">

<p mt-4>This is the board with the slot in its ground plane. <b>What does the standard check report?</b></p>

</div>
<div>

<Predict :mono="false" :options="['A slot below the trace', 'A short circuit', 'No errors']" :answer="2" :reveal="$nav.isPrintMode || $clicks >= 1" />

<div v-click="1" mt-5>

**No errors.** The board can be made and everything is connected. The standard rules do not include the return current.

**The engineer must check the path of the return current**, or write a rule for it.

</div>
</div>
</div>

<!--
Clock 0:41 to 0:43. This is a real result: KiCad 10.0.9 gives no errors and no warnings on this board. Stress that the tool is not at fault. It checks what it has been told to check.
-->

---
part: 3
glow: left
---

# A rule for the return path

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-5 items-start">
<div>

<img :src="'figures/tutorial5/board-guarded.svg'" class="fig" style="width: 490px" alt="The board with the slot, now with a hatched rule area drawn along the clock trace. The tool marks the point where the motor supply crosses it and reports: items not allowed.">

<p mt-4>An engineer draws a <b>rule area</b> below the clock trace, where no other trace is allowed. The check now reports the supply, on this board and on every later version.</p>

</div>
<div class="text-base">

**EMC software contains rules such as:**

| Rule | Reason |
|---|---|
| No fast trace across a slot | large loop (Lecture&nbsp;7) |
| Capacitor close to its chip | small loop (Lecture&nbsp;2) |
| No long opening in a shield | low shielding (Lecture&nbsp;6) |

</div>
</div>

<!--
Clock 0:43 to 0:45. KiCad's message with the rule area is "Items not allowed". The rule area reaches 4.8 mm to each side of the trace, three times the height of the board material, which protects 80 percent of the return current.
Tools with such rules: Ansys EMI Scanner (https://ansys.synopsys.com/en-gb/blog/pcb-design-rules), Zuken (https://www.zuken.com/en/product/cr-8000/pcb-simulation-analyis/advanced-si-emc-pi-design-rule-checks/) and the Return Path rule in Altium Designer (https://altium.com/documentation/altium-designer/pcb-high-speed-rule-return-path).
-->

---
layout: section
part: 4
colour: pink
chrome: false
---

# Chips

<!--
Section slide, a few seconds.
-->

---
part: 4
glow: right
---

# A capacitor beside each chip

<div class="mt-3">

<Labelled src="figures3d/tutorial5/capacitor.webp" :width="580" alt="Two boards cut open. On the first, a capacitor sits right beside the chip and the current loop between them is small. On the second the capacitor is far away and the loop is long." :labels="[{ text: 'Capacitor beside the chip: small loop', at: [40, 11], to: [66, -2], side: 'right' }, { text: 'Capacitor far away: large loop', at: [50, 74], to: [50, 101], side: 'below' }]" />

</div>

<div class="grid grid-cols-2 gap-10 mt-9">
<div>

Each time a chip switches, it needs a large current for some nanoseconds. The inductance of the long supply traces delays this current, so a **capacitor** beside the chip supplies the charge.

</div>
<div>

This current also flows in a loop. With the capacitor far away, the loop is large. The supply voltage of the chip then falls for a short time, and the loop radiates. **Place the capacitor beside the chip.**

</div>
</div>

<!--
Clock 0:45 to 0:47. The same idea a third time: keep the loop small. Ask students to look for the small brown blocks around every chip when they next see a board.
For a student who wants numbers: a chip that draws 50 mA more within 1 ns sees a dip of about 0.1 V with the capacitor 3 mm away and 1.4 V at 40 mm, from v = L di/dt with 0.7 nH per mm of trace (Lecture 2). On a 3.3 V supply, 1.4 V can reset the chip.
-->

---
part: 4
glow: left
---

# Shielding on a board

<div class="grid grid-cols-[1.25fr_1fr] gap-8 mt-1 items-center">
<div class="pr-16">

<Labelled src="figures3d/tutorial5/can.webp" :width="450" alt="A metal can lifted above a chip on a circuit board. A copper frame around the chip is joined to the ground plane below by a row of closely spaced vias." :labels="[{ text: 'Shield can', at: [74, 26], to: [86, 12], side: 'right' }, { text: 'Row of vias', at: [33, 73], to: [16, 97], side: 'below' }, { text: 'Ground plane', at: [82, 90], to: [90, 101], side: 'below' }]" />

</div>
<div class="flex flex-col gap-4">

<div>A radio chip in a phone often has a metal can over it. The can is a small version of the enclosure in Lecture 6.</div>

<div>The can has a lid and four walls. The <b>ground plane is its floor</b>, and the vias connect the floor to the walls.</div>

<div class="try">

The distance between two vias is the length of an opening. **Should the vias be close together or far apart?**

</div>
</div>
</div>

<!--
Clock 0:47 to 0:48. Close together: an opening leaks more as its longest side approaches half a wavelength (Lecture 6). At 2.45 GHz, vias 5 mm apart shield about 12 dB better than vias 20 mm apart.
Good layout comes first: a chip with a whole ground plane and close capacitors often needs no can.
-->

---
part: 4
glow: right
---

<!-- genai -->

# Explaining the return current

<div class="say small" mt-3>If you can explain an idea in your own words, you understand it. Let AI ask the questions.</div>

<div grid grid-cols-2 gap-8 mt-5>
<div class="prompt">

**Start from a prompt like**

“I am a third-year electronic engineering student. Ask me why a clock trace should not cross a slot in the ground plane of a circuit board. After each of my answers, tell me what is missing and ask one more question.”

</div>
<div class="verify">

**Then verify it**

- Does it say that the return current flows below the trace?
- Does it explain the result with the size of the loop?
- Does it agree with your table for the three boards?

</div>
</div>

<p text-base mt-5><b>Try the real tool:</b> KiCad is free. <a href="./handouts/tutorial5-kicad-boards.zip" download>Download today's boards</a>, open <code>clock-faults</code> and run Inspect, Design Rules Checker.</p>

<div class="ai-foot">Copilot is available with your University account. Record the tool, prompt, and hand-check whenever you use AI in your study.</div>

<!--
Clock 0:48 to 0:49. For after the tutorial. Students who already use KiCad can try a harder task: a script that finds slots below the clock trace. Ours is eng3023/pcb/return_path.py in the course repository, about 40 lines.
-->

---
part: 4
glow: left
---

# Four questions for any board

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><div text-lg>

**Where does each fast current return?** The return current should be close to the trace, so that the loop is small.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

**Does the ground plane have a slot** below a fast trace? The return current then takes a longer path.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><div text-lg>

**Is there a capacitor beside each chip?** It supplies the switching current through a small loop.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><div text-lg>

**Which rules does the automatic check contain?** Check the return currents yourself if they are not included.

</div></div>
</div>

<div class="skills"><b>Skills in this tutorial:</b> finding the loop of a current on a circuit board, and comparing emissions in decibels.</div>

<!--
Clock 0:49 to 0:50. Return to the opening question: the chips and the current were the same, and only the return path was different. Ask students to keep these four questions in mind whenever they see a board, in a lab, a project or a job.
-->

---
layout: end
chrome: false
---

<h1 class="cv-title">End of Tutorial 5</h1>

<div class="cv-sub">Reading: H. W. Ott, Electromagnetic Compatibility Engineering (Wiley, 2009), Chapter 16, PCB Layout and Stackup</div>

<div class="cv-by cv-contact">hasan.abbas@glasgow.ac.uk</div>

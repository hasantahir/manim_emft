---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Lecture 6: Reflection and Shielding'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Lecture 6: one product has failed its emissions
  test. Is its metal box to blame? Reflection and transmission at a boundary, shielding
  effectiveness, slots, and low-frequency magnetic fields.
  Hasan T Abbas, University of Glasgow.
block: 3
lectureTag: 'ENG3023 · Lecture 6'
parts: ['The Metal', 'The Evidence', 'The Verdict']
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
exportFilename: ENG3023-Lecture-6-Reflection-Shielding
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Reflection &amp; <span>Shielding</span></h1>

<div class="cv-sub">Lecture 6: is the box innocent?</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
ONE ARGUMENT (50 minutes): the metal is almost perfect, so why do real boxes leak?

- 0:00 to 0:04  The case. Students write down where they would look first.
- 0:04 to 0:12  Why metal reflects, and one vote.
- 0:12 to 0:20  Our own wall at 30 MHz: 650 dB on paper. Do you believe it?
- 0:20 to 0:28  Live demo: the box leaks.
- 0:28 to 0:36  Why? Students sketch the current first, then see the video.
- 0:36 to 0:43  In pairs: is our slot what failed the test?
- 0:43 to 0:48  The exception: a slow magnetic field.
- 0:48 to 0:50  The verdict, and the question for Lecture 7.

Do not say "slot", "seam" or "aperture" before the demo. The lecture works only if the room finds the leak.
The product is invented for teaching; say so. The numbers are calculated.
If time runs short, skip step 2 of the slot exercise (the ten holes), never the sketch.
-->

---
part: 1
glow: right
---

<div class="cues"><span class="cue calm">Write it down · 2 min</span></div>

<div class="eyebrow">The Case So Far</div>

# Is the Box Innocent?

<div class="grid grid-cols-[1.35fr_1fr] gap-10 mt-5 items-center">
<div>
<img :src="'figures/lecture6/case-box.svg'" class="fig" style="height: 310px" alt="Cross-section of the product: an aluminium box with 1 mm walls and a 10 cm ventilation slot. Inside, a circuit board carries a 10 MHz clock, a motor driver and a 2.4 GHz radio. A motor lead and a sensor lead leave on the left, and there is a USB port on the right.">
</div>
<div text-lg>

This motor controller **fails** its emissions test by $8\ \text{dB}$ at $30\ \text{MHz}$.

In Lecture 5 the metal looked safe: at $30\ \text{MHz}$, $1\ \text{mm}$ of aluminium is **64 skin depths** thick.

<div class="try mt-5">

**Where would you look first?** Write down one place, and one reason.

</div>
</div>
</div>

<!--
Clock 0:00 to 0:04 (4 min).
Remind the room of the failed test. It is a teaching example, not a real product. The limit is 40 dBuV/m at 3 m (FCC Class B, 30 to 88 MHz).
Give two quiet minutes, then take four or five answers without judging any of them. Keep the list on the board and come back to it at the end.
Skin depth of aluminium at 30 MHz, sigma = 3.5e7 S/m: 15.5 um.
-->

---
part: 1
glow: left
clicks: 4
---

<div class="eyebrow">The Metal · Two boundary conditions</div>

# Why Does Metal Reflect at All?

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture6/reflection.svg'" class="fig" style="height: 215px" alt="Normal-incidence plane wave at z = 0 between medium 1 (eta_1) and medium 2 (eta_2), showing incident, reflected (inverted H), and transmitted waves.">
<div v-click="4" class="dcheck mt-2.5">

**Limiting checks:**
- Matched ($\eta_2 = \eta_1$): $\Gamma = 0$, $\tau = 1$ (zero reflection)
- Perfect conductor ($\eta_2 \to 0$): $\Gamma = -1$, $\tau = 0$ (total reflection, $E_{\text{tan}} = 0$)
- Power balance: $|\Gamma|^2 + \frac{\eta_1}{\eta_2}|\tau|^2 = 1$

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$E_{i0} + E_{r0} = E_{t0}, \qquad \frac{E_{i0} - E_{r0}}{\eta_1} = \frac{E_{t0}}{\eta_2}$$

</div>
<div class="dwhy">

**1. Continuity of tangential $\vec{E}$ and $\vec{H}$ at $z = 0$:** minus sign on $H_r$ because it travels in $-\hat{z}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\eta_2(E_{i0} - E_{r0}) = \eta_1(E_{i0} + E_{r0}) \;\implies\; \Gamma \equiv \frac{E_{r0}}{E_{i0}} = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}$$

</div>
<div class="dwhy">

**2. Eliminate $E_{t0}$:** solve directly for the field reflection coefficient $\Gamma$

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\tau \equiv \frac{E_{t0}}{E_{i0}} = 1 + \Gamma = \frac{2\eta_2}{\eta_1 + \eta_2}$$

</div>
<div class="dwhy">

**3. Substitute back for $\tau$:** reflected power fraction is $|\Gamma|^2$, transmitted fraction is $1 - |\Gamma|^2$

</div>
</div>
</div>
</div>

<!--
Clock 0:04 to 0:10 (6 min).
The question before the algebra: nothing in the metal is pushing back, so why does a wave turn round? The boundary must carry one value of E and one value of H, and the two media want different ratios of the two. Walk calmly through the algebra rather than flashing boxed formulas. Point back to Lecture 4's backward-wave sign flip: without that minus sign in H_r = -E_r/eta_1, you would get the wrong formula!
-->

---
part: 1
glow: right
clicks: 1
---

<div class="cues"><span class="cue ">Vote by hand</span></div>

<div class="eyebrow">The Metal · Try it on glass</div>

# How Much Does Glass Reflect?

<div class="say small" mt-5>

A plane wave in air meets glass with $\varepsilon_r = 4$, $\mu_r = 1$, head on. What fraction of its <span class="mark">power</span> comes back?

</div>

<div class="grid grid-cols-[1fr_1.4fr] gap-12 mt-7 items-start">
  <Predict :options="['1/3', '1/9', '4/9', '2/3']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
  <div v-click="1" text-lg>

$\eta_2 = 377/\sqrt{4} = 188.5\ \Omega$, so $\Gamma = \dfrac{188.5 - 377}{188.5 + 377} = -\dfrac{1}{3}$

$\Gamma$ compares **fields**. Power goes as $|\Gamma|^2 = 1/9$, about $11\%$.

<div class="lab mt-5">

**Labs 2 &amp; 3:** a transmission line obeys the same algebra, with $Z_0$ and $Z_L$ in place of $\eta_1$ and $\eta_2$.

</div>
</div>
</div>

<!--
Clock 0:10 to 0:12 (2 min).
Most wrong answers are 1/3, which is the field ratio. Then ask: glass is a mismatch of two to one and reflects 11 percent. What mismatch does metal have?
-->

---
part: 1
glow: left
clicks: 4
---

<div class="eyebrow">The Metal · In one face, out of the other</div>

# How Much Gets Through a Metal Wall?

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-2 items-start">
<div>
<img :src="'figures/lecture6/shield.svg'" class="fig" style="height: 200px" alt="Metal shield of thickness t and impedance eta_s in air showing reflection at entry face (R), exponential absorption across thickness (A), and internal re-reflections (B).">
<div v-click="4" class="dcheck mt-2">

**What we left out:** waves bouncing inside the wall add a third term $B$, so $SE = R + A + B$. Once $A$ exceeds about $10\ \text{dB}$, $B \approx 0$.

</div>
</div>
<div class="deriv stack">
<div v-click="1" class="dstep">
<div class="dmath">

$$\tau_1 = \frac{2\eta_s}{\eta_0 + \eta_s} \approx \frac{2\eta_s}{\eta_0}, \qquad \tau_2 = \frac{2\eta_0}{\eta_0 + \eta_s} \approx 2$$

</div>
<div class="dwhy">

**1. Two faces ($|\eta_s| \ll \eta_0$):** tiny fraction enters face 1; field **doubles** at exit face 2

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{E_t}{E_i} \approx \tau_1\tau_2\,e^{-t/\delta} \approx \frac{4\eta_s}{\eta_0}\,e^{-t/\delta}$$

</div>
<div class="dwhy">

**2. Multiply both faces + internal decay** (for thickness $t \gtrsim \delta$)

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$SE = 20\log_{10}\!\left|\frac{E_i}{E_t}\right| = \underbrace{20\log_{10}\frac{\eta_0}{4|\eta_s|}}_{R\ (\text{reflection})} + \underbrace{8.686\,\frac{t}{\delta}}_{A\ (\text{absorption})}$$

</div>
<div class="dwhy">

**3. Convert to decibels:** reflection and absorption separate cleanly into additive terms

</div>
</div>
</div>
</div>

<!--
Clock 0:12 to 0:17 (5 min).
Take your time here — students are always surprised by tau_2 ~ 2 (why does the electric field DOUBLE as it leaves metal into air? Because the exit face looks like an open circuit, Gamma_2 ~ +1, so 1 + Gamma_2 ~ 2!). That explains the factor of 4 in R = 20 log10(eta_0 / 4 |eta_s|). The full expression for B is in the Lecture 6 handout.
-->

---
part: 1
glow: right
clicks: 3
---

<div class="eyebrow">The Metal · Our own wall</div>

# Our Wall at 30 MHz: Do You Believe It?

<div class="muted" text-base mt-1>

Aluminium, $t = 1\ \text{mm}$, $\sigma = 3.5\times 10^7\ \text{S/m}$, $\mu_r = 1$

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\delta = \frac{1}{\sqrt{\pi f\mu_0\sigma}} = 15.5\ \mu\text{m}, \qquad |\eta_s| = \frac{\sqrt{2}}{\sigma\delta} = 2.6\ \text{m}\Omega$$

</div>
<div class="dwhy">

**1. The metal at $30\ \text{MHz}$:** $377\ \Omega$ in the air meets a few thousandths of an ohm

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$R = 20\log_{10}\frac{377}{4(2.6\times 10^{-3})} = 91\ \text{dB}, \qquad A = 8.686\,\frac{1000}{15.5} \approx 560\ \text{dB}$$

</div>
<div class="dwhy">

**2. Reflection and absorption:** $A$ is far above $10\ \text{dB}$, so $B \approx 0$

</div>
</div>
</div>

<div v-click="3" class="say mt-7 text-center">

$SE \approx 650\ \text{dB}$. No instrument could measure it.<br>So what have we <span class="mark">assumed</span> about this box?

</div>

<!--
Clock 0:17 to 0:20 (3 min).
Let the number sit. 650 dB is a field ratio of about 10 to the 32. Ask what the calculation assumed, and wait. Useful answers: an infinite flat sheet, no openings, a plane wave, a source far away.
Do not confirm which one matters. Say "let's ask a box" and start the demo.
For a questioner: the noise source is close to the wall, so the plane-wave R is not strictly right. For a magnetic source 10 cm away the wave impedance is about 24 ohm and R drops by 24 dB. The metal is still over 600 dB.
-->

---
part: 2
glow: left
clicks: 1
---

<div class="cues"><span class="cue live">Live demo · vote</span></div>

<div class="eyebrow">The Evidence · Ask a box</div>

# What Will the Receiver Hear?

<div class="say small" mt-5>

A $2.4\ \text{GHz}$ transmitter goes inside a metal tin. A phone outside reads its signal strength. The lid has a cut $3\ \text{mm}$ wide, covered with copper tape. We peel the tape back in steps.

</div>

<div class="grid grid-cols-[1.3fr_1fr] gap-12 mt-7 items-start">
<div>
<div class="label">When does the signal jump the most?</div>

<Predict class="mt-3" :mono="false" :options="['Opening the first 1 cm', 'Going from 1 cm to 6 cm', 'Neither: the cut is only 3 mm wide']" :answer="1" :reveal="$nav.isPrintMode || $clicks >= 1" />
</div>
<div class="try" text-lg>

**Record three readings**

Taped shut: ______ dBm

$1\ \text{cm}$ open: ______ dBm

$6\ \text{cm}$ open: ______ dBm

</div>
</div>

<!--
Clock 0:20 to 0:28 (8 min).
Vote first (1 min). If 30 to 70 percent are right, a minute with a neighbour and vote again. Then run the demo and have students write down the three readings.
Kit: metal tin with a 6 cm x 3 mm slot in the lid under conductive copper tape; battery ESP32 advertising over BLE inside; phone with a BLE scanner app on the visualiser. File the cut edges.
REHEARSE THIS FIRST. Readings wander by several dB, so average a few and keep the tin and the phone still. The simple estimate gives 16 dB of shielding at 1 cm and almost none at 6 cm, but the tape, the lid seam and reflections in the room all matter. If the taped tin still leaks, that is a finding, not a failure: ask where else it is open.
If your readings disagree with the vote answer, trust the readings and discuss why.
Do not explain the result yet. End with: "The tin did not change. The metal did not change. What did?"
-->

---
part: 2
glow: right
clicks: 1
---

<div class="cues"><span class="cue calm">Sketch it · 3 min</span></div>

<div class="eyebrow">The Evidence · Follow the current</div>

# Where Does the Current Go?

<div class="say small" mt-3>

The wave drives a current up the metal wall. That current is what cancels the field behind it. Now cut a slot across its path. <span class="mark">Copy the right-hand wall and finish the arrows.</span>

</div>

<div class="mt-3" style="height: 250px">
<img v-if="!($nav.isPrintMode || $clicks >= 1)" :src="'figures/lecture6/slot-sketch.svg'" class="fig" style="height: 245px" alt="Two metal walls. On the left, straight current arrows run up an unbroken wall. On the right, the same wall has a horizontal slot; the arrows stop below it and a question mark sits above.">
<img v-else :src="'figures/lecture6/slot-current.svg'" class="fig" style="height: 245px" alt="Two metal walls. On the left, straight current arrows run up an unbroken wall. On the right, the arrows bend round both ends of the slot, and short red electric field arrows cross the gap.">
</div>

<div v-click="1" class="say small text-center" mt-2>

The detour puts a voltage across the gap, and a changing voltage across a gap <span class="mark">radiates</span>. A longer slot forces a longer detour.

</div>

<!--
Clock 0:28 to 0:33 (5 min).
This is the centre of the lecture. Do not click until most people have drawn something. Walk round and look; pick two different sketches to show.
Then click. Ask: what if the slot ran the other way, along the current? (Hardly any detour, so far less leakage. But the currents on a real box run in many directions, so we design for the worst case.)
Ask: does it matter how wide the slot is? Much less than its length. That is why a 3 mm cut can leak.
-->

---
layout: video
part: 2
video: /videos/part3/P3-32-SlotLeakage-Blender.mp4
vtitle: A slot acts as an antenna
---

<div class="eyebrow">The Evidence · Check your sketch</div>

# A Slot Behaves Like an Antenna

::right::

<div class="label">What to watch</div>

Compare the current with your sketch. Then watch the far side of the wall as the slot gets longer.

<div class="label" mt-6>The worst case</div>

When the slot reaches **half a wavelength** it resonates, and the shielding is gone.

$$SE_{\text{slot}} \approx 20\log_{10}\frac{\lambda}{2\,\ell}\ \text{dB}$$

<!--
Clock 0:33 to 0:36 (3 min).
Play once without talking. Then link the formula to the picture: at l = lambda/2 the logarithm is zero. It uses the longest dimension of the opening, not its area, and holds only for l below lambda/2.
Return to the readings: at 2.4 GHz lambda/2 is 6.25 cm, which is why 6 cm was so much worse than 1 cm.
-->

---
part: 3
glow: right
clicks: 2
---

<div class="cues"><span class="cue calm">Work in pairs · 4 min</span></div>

<div class="eyebrow">The Verdict · Our own slot</div>

# Is the Slot What Failed Our Test?

<div class="grid grid-cols-[1fr_1.25fr] gap-10 mt-6 items-start">
<div class="try" text-lg>

Our box has a **$10\ \text{cm}$** ventilation slot.

**1.** Find $SE_{\text{slot}}$ at $30\ \text{MHz}$ and at $1\ \text{GHz}$.

**2.** Replace it with ten $1\ \text{cm}$ holes. What changes at $1\ \text{GHz}$?

**3. Did the slot fail our test?**

<div class="muted" text-base mt-4>

For $n$ equal holes close together, subtract $10\log_{10} n$.

</div>
</div>
<div class="flex flex-col gap-4">
<div v-click="1" class="dcheck" style="margin-top: 0">

$$
\begin{aligned}
30\ \text{MHz},\ \lambda = 10\ \text{m}: &\quad 20\log_{10}\tfrac{10}{0.2} = \mathbf{34\ dB}\\[6pt]
1\ \text{GHz},\ \lambda = 30\ \text{cm}: &\quad 20\log_{10}\tfrac{30}{20} = \mathbf{3.5\ dB}\\[6pt]
\text{ten holes},\ 1\ \text{GHz}: &\quad 20\log_{10}\tfrac{30}{2} - 10 = \mathbf{13.5\ dB}
\end{aligned}
$$

The air still flows through the ten holes.

</div>
<div v-click="2" text-lg>

At $30\ \text{MHz}$ the slot is **an unlikely suspect**: it is tiny beside a $10\ \text{m}$ wavelength. At $1\ \text{GHz}$ the same slot would be the **first** place to look.

</div>
</div>
</div>

<!--
Clock 0:36 to 0:43 (7 min): 4 in pairs, 3 together.
650 dB of metal and 3.5 dB of slot: the weakest opening sets the shielding.
Be honest about the estimate. lambda/2l treats the slot alone in a plane wave. Close to a source inside a small box at 30 MHz it is only a rough guide, so say "unlikely", not "impossible".
Common slip: using the slot's width or area.
-->

---
part: 3
glow: left
clicks: 1
---

<div class="cues"><span class="cue calm">Think · 1 min</span></div>

<div class="eyebrow">The Verdict · One exception</div>

# What Still Gets Through Metal?

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-4 items-center">
<div>
<img :src="'figures/lecture6/se-two.svg'" class="fig" style="height: 300px" alt="Shielding of 0.5 mm copper against frequency from 100 Hz to 1 MHz. For a plane wave it stays above 134 dB. For a magnetic source 10 cm away it is about 6 dB at 100 Hz and rises to 120 dB at 1 MHz.">
<div class="footnote text-center mt-1">

$0.5\ \text{mm}$ copper, no openings, source $10\ \text{cm}$ away

</div>
</div>
<div text-lg>

At $100\ \text{Hz}$ a motor's magnetic field meets only about $6\ \text{dB}$. **Which of our two losses has failed: reflection, absorption, or both?**

<div v-click="1" class="mt-4">

**Both.** The sheet is $0.08$ skin depths thick, so $A < 1\ \text{dB}$. And near a coil $E/H$ is tiny:

$$Z_w \approx \omega\mu_0 r = 0.08\ \text{m}\Omega,\ \text{not}\ 377\ \Omega$$

The mismatch has almost gone, so little reflects. **Steel** helps, because its high $\mu_r$ draws the flux into the metal.

</div>
</div>
</div>

<!--
Clock 0:43 to 0:48 (5 min).
The metal was perfect at 30 MHz. This is where it is not. Link back to Lecture 2: magnetic field lines always close, so they cannot be made to end on a wall as electric field lines can.
Numbers at 100 Hz, copper, r = 10 cm: delta = 6.6 mm, |eta_s| = 3.7 micro-ohm, Zw = 79 micro-ohm. R is about 15 dB, A = 0.7 dB, and re-reflection B takes back about 9 dB, leaving about 6 dB. This uses magnitudes only; keeping the phase of Zw gives nearer 4 dB. The point does not change.
This is the field that reaches the sensor lead of Lecture 2, not the 30 MHz failure.
-->

---
part: 3
glow: right
clicks: 1
---

<div class="eyebrow">The Verdict</div>

# What Have We Ruled Out?

<div class="compact mt-4">

| Suspect | At $30\ \text{MHz}$, where we failed | When it would be guilty |
|---|---|---|
| **The metal wall** | Cleared: about $650\ \text{dB}$ | Slow magnetic fields, such as a motor at $100\ \text{Hz}$ |
| **The ventilation slot** | Unlikely: about $34\ \text{dB}$ | Near $\ell = \lambda/2$, which is $1.5\ \text{GHz}$ here |
| **The circuit board** | **Still open** | |
| **The leads and the port** | **Still open** | |

</div>

<div v-click="1" class="say mt-6 text-center">

A trace on the board carries current out. <span class="mark">Where does it come back?</span>

</div>

<div class="reading mt-6">

**Before Lecture 7:** Tutorial 1, and the self-check on the next slide. **Reading:** Paul et al. (3rd ed.) §10.1–10.5, pp. 557–590; Ott (2009) §6.10–6.17.

</div>

<!--
Clock 0:48 to 0:50 (2 min).
Go back to the list from the first slide and cross out what has been cleared. Do not answer the closing question. It opens Lecture 7.
If someone asks about the cable, say "good, write it down". It is settled in Lecture 10.
-->

---
part: 3
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Exam Practice · Section B (10 marks)</span></div>

<div class="eyebrow">Self-Check · Solid Shield vs. Lid Seam</div>

# Review Question: 0.5 mm Copper Box With a 5 cm Seam

<div class="try mt-3" text-base>

A $t = 0.5\ \text{mm}$ copper enclosure ($\sigma = 5.8\times 10^7\ \text{S/m}$) has $\delta = 66\ \mu\text{m}$ and $|\eta_s| = 0.37\ \text{m}\Omega$ at $1\ \text{MHz}$. **(a)** Compute the solid-wall plane-wave $SE = R + A + B$ at $1\ \text{MHz}$. *(5 marks)* **(b)** A $5\ \text{cm}$ gasketless lid seam is tested at $600\ \text{MHz}$ ($\lambda = 50\ \text{cm}$): find $SE_{\text{slot}}$, and recalculate if screws divide it into five $1\ \text{cm}$ gaps. *(5 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$R = 20\log_{10}\!\left(\frac{377}{4\times 3.7\times 10^{-4}}\right) = \mathbf{108\ \text{dB}}, \quad A = 8.686\,\frac{500}{66} = \mathbf{65.8\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) Solid wall ($1\ \text{MHz}$):** $A \gg 10\ \text{dB} \Rightarrow B \approx 0$; total $SE = \mathbf{174\ \text{dB}}$ *(5 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$SE_{\text{slot}} = 20\log_{10}\!\left(\frac{50\ \text{cm}}{2\times 5\ \text{cm}}\right) = 20\log_{10}(5) = \mathbf{14.0\ \text{dB}}$$

</div>
<div class="dwhy">

**(b) Single $5\ \text{cm}$ seam at $600\ \text{MHz}$:** collapses shielding to $14\ \text{dB}$ *(2 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**Five $1\ \text{cm}$ gaps:** $SE = 20\log_{10}\!\left(\dfrac{50}{2\times 1}\right) - 10\log_{10}(5) = 28.0 - 7.0 = \mathbf{21.0\ \text{dB}}$ *(3 marks)*. **Examiner's tip:** always state explicitly *why* you set $B \approx 0$ ($A \gtrsim 10\ \text{dB}$) to earn the full method mark.

</div>
</div>

<!--
Optional self-check / exam walkthrough slide.
-->

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Lecture 6</div>

<h1 class="cv-title">Thank you. <span>Questions?</span></h1>

<div class="cv-sub">Next: Tutorial 1, then where the return current flows</div>

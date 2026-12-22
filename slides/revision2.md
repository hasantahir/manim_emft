---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Revision 2: Mock Exam Walkthrough'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Revision 2: complete mock examination
  walkthrough matching the ENG3023 structure (Section A: 5 short questions, 50 marks;
  Section B: 3 multi-part design problems, attempt 2, 50 marks).
  Hasan T Abbas, University of Glasgow.
block: 6
lectureTag: 'ENG3023 · Revision 2'
parts: ['Exam Strategy', 'Section A (50m)', 'Section B (50m)']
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
exportFilename: ENG3023-Revision-2-Mock-Exam
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 - Electromagnetic Compatibility</div>

<h1 class="cv-title">Revision 2: <span>Mock Exam</span></h1>

<div class="cv-sub">Full Section A &amp; Section B walkthrough with mark-scheme guidance</div>

<div class="cv-by"><b>Hasan T Abbas</b> | Hasan.Abbas@glasgow.ac.uk · James Watt School of Engineering</div>

<!--
Revision Session 2 (50 minutes): walks calmly through a complete representative ENG3023 exam paper — five 10-mark Section A questions plus all three 25-mark Section B design questions (students pick 2 of 3 in the real exam).
-->

---
part: 1
glow: right
---

<div class="eyebrow">Exam Format &amp; Strategy</div>

# How the ENG3023 Examination Is Structured

<div class="grid grid-cols-2 gap-10 mt-5 items-start">
<div>
  <div class="label">Structure (100 marks · 2 hours)</div>
  <ul mt-2 text-base>
    <li><b>Section A (50 marks):</b> attempt <b>all</b> short questions (~55 min). Tests core definitions, regime checks, and 2–3 step calculations across all 6 blocks.</li>
    <li><b>Section B (50 marks):</b> attempt <b>two of three</b> multi-part engineering problems (~60 min, ~30 min each).</li>
    <li><b>Final 5 min:</b> check units, dB conversions, and signs.</li>
  </ul>
</div>
<div text-base>
<div class="label">How method marks are earned</div>

- State the governing equation and physical assumption **before** plugging in numbers.
- Show intermediate steps (e.g. $\delta$, $|\eta_s|$, $z_L$, $\text{FSPL}$) so an arithmetic slip loses at most 1 mark.
- In Section B, spend 2 minutes reading all three questions before choosing your strongest two.

</div>
</div>

<div class="dcheck mt-5">

**Note:** today we walk through **all five Section A questions** and **all three Section B choices** so you can practise choosing strategically.

</div>

---
part: 2
glow: left
clicks: 3
---

<div class="cues"><span class="cue exam">Section A · Q1 (10 marks)</span></div>

<div class="eyebrow">Section A · Block 1 (Coupling &amp; Clock Spectra)</div>

# Q1: Shared Ground Track &amp; Rise-Time Reduction

<div class="try mt-3" text-base>

**(a)** A stepper-motor driver and an ADC share a narrow PCB ground return. Name the dominant coupling path and give one layout fix. *(4 marks)* **(b)** A $20\ \text{MHz}$ clock ($50\%$ duty cycle) has $\tau_r = 3\ \text{ns}$. Find $f_1$ and $f_2$, and calculate the dB reduction above $120\ \text{MHz}$ if $\tau_r$ is slowed to $9\ \text{ns}$. *(6 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\text{Common-impedance coupling: }\; v_{\text{noise}} = I_{\text{motor}} Z_g$$

</div>
<div class="dwhy">

**(a) Fix:** separate power &amp; analogue returns (star ground or solid ground plane) *(4 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\tau = 25\ \text{ns} \;\Rightarrow\; f_1 = \frac{1}{\pi\tau} = \mathbf{12.7\ \text{MHz}}, \qquad f_2 = \frac{1}{\pi\tau_r} = \mathbf{106\ \text{MHz}}$$

</div>
<div class="dwhy">

**(b) Both corner frequencies** from $T = 50\ \text{ns}$ and $\tau_r = 3\ \text{ns}$ *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(b) Slowing $\tau_r: 3 \to 9\ \text{ns}$:** moves $f_2' = 35.4\ \text{MHz}$; above $106\ \text{MHz}$ harmonics drop by $20\log_{10}(9/3) = \mathbf{9.5\ \text{dB}}$ *(3 marks)*.

</div>
</div>

---
part: 2
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Section A · Q2 (10 marks)</span></div>

<div class="eyebrow">Section A · Blocks 2–3 (Maxwell, Phasors &amp; Skin Depth)</div>

# Q2: Phasor Curl Laws &amp; Submarine VLF Penetration

<div class="try mt-3" text-base>

**(a)** Write Faraday's and Maxwell–Ampère's differential laws in time-harmonic phasor form for a medium with parameters $(\varepsilon, \mu, \sigma)$. *(4 marks)* **(b)** Classify seawater ($\sigma = 4\ \text{S/m}$, $\varepsilon_r = 81$) at $f = 10\ \text{kHz}$ and calculate its skin depth $\delta$. *(6 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times\tilde{\vec{E}} = -j\omega\mu\tilde{\vec{H}}, \qquad \nabla\times\tilde{\vec{H}} = (\sigma + j\omega\varepsilon)\tilde{\vec{E}}$$

</div>
<div class="dwhy">

**(a) Time-harmonic ($\partial/\partial t \to j\omega$):** include Ohm's law $\tilde{\vec{J}} = \sigma\tilde{\vec{E}}$ *(4 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{\sigma}{\omega\varepsilon} = \frac{4}{2\pi(10^4)(81)(8.854\times 10^{-12})} = \mathbf{8.88\times 10^4} \gg 100$$

</div>
<div class="dwhy">

**(b) Regime check:** overwhelmingly a **good conductor** at $10\ \text{kHz}$ *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(b) Skin depth:** $\delta = \dfrac{1}{\sqrt{\pi(10^4)(4\pi\times 10^{-7})(4)}} = \mathbf{2.52\ \text{m}}$ (attenuation $8.69/2.52 = 3.45\ \text{dB/m}$) *(3 marks)*.

</div>
</div>

---
part: 2
glow: left
clicks: 3
---

<div class="cues"><span class="cue exam">Section A · Q3 (10 marks)</span></div>

<div class="eyebrow">Section A · Block 3 (Normal-Incidence Reflection)</div>

# Q3: Plane Wave Striking a Dielectric Radome

<div class="try mt-3" text-base>

A plane wave in air ($\eta_1 = 377\ \Omega$) strikes a lossless non-magnetic aircraft radome wall ($\varepsilon_r = 4$) at normal incidence. **(a)** Calculate $\eta_2$, $\Gamma$, and $\tau$. *(6 marks)* **(b)** What percentages of incident power are reflected and transmitted? *(4 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\eta_2 = \frac{377}{\sqrt{4}} = \mathbf{188.5\ \Omega}, \qquad \Gamma = \frac{188.5 - 377}{188.5 + 377} = \mathbf{-\frac{1}{3}}$$

</div>
<div class="dwhy">

**(a) Impedance &amp; reflection:** negative sign means $180^\circ$ phase reversal on reflected $\vec{E}$ *(4 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\tau = 1 + \Gamma = \frac{2\eta_2}{\eta_1 + \eta_2} = \mathbf{+\frac{2}{3}}$$

</div>
<div class="dwhy">

**(a) Field transmission coefficient** *(2 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(b) Power split:** reflected $= |\Gamma|^2 = 1/9 = \mathbf{11.1\%}$; transmitted $= 1 - |\Gamma|^2 = 8/9 = \mathbf{88.9\%}$ *(4 marks)*. *(Common slip: answering $1/3$ for reflected power — always square $|\Gamma|$!)*

</div>
</div>

---
part: 2
glow: right
clicks: 3
---

<div class="cues"><span class="cue exam">Section A · Q4 (10 marks)</span></div>

<div class="eyebrow">Section A · Block 4 (Boundary Conditions &amp; Images)</div>

# Q4: Perfect Conductor Rules &amp; Image Planes

<div class="try mt-3" text-base>

**(a)** Write the four electromagnetic boundary conditions on the surface of a perfect electric conductor (PEC). *(4 marks)* **(b)** Use them to explain *(i)* why cutting a slot across a shield wall causes radiation, and *(ii)* why a grounded conducting earth doubles the electric field directly beneath an overhead line. *(6 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\hat{n}\times\vec{E} = 0, \quad \hat{n}\cdot\vec{D} = \rho_s, \quad \hat{n}\times\vec{H} = \vec{J}_s, \quad \hat{n}\cdot\vec{B} = 0$$

</div>
<div class="dwhy">

**(a) All four PEC boundary rules** ($\vec{E} = \vec{H} = 0$ inside metal) *(4 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\text{Slot }\perp \vec{J}_s \;\implies\; \text{current detours} \;\implies\; V_{\text{slot}} \neq 0 \text{ (slot antenna)}$$

</div>
<div class="dwhy">

**(b)(i) Shield seam physics:** maximum leakage when slot length reaches $\lambda/2$ *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(b)(ii) Method of Images:** replacing the $V = 0$ ground by an image line charge $-\rho_l$ at depth $-d$ adds an equal downward field directly under the line — doubling $E$ at ground level *(3 marks)*.

</div>
</div>

---
part: 2
glow: left
clicks: 3
---

<div class="cues"><span class="cue exam">Section A · Q5 (10 marks)</span></div>

<div class="eyebrow">Section A · Blocks 5–6 (Smith Chart &amp; Dipoles)</div>

# Q5: Mismatch Metrics &amp; Dipole Radiation Resistance

<div class="try mt-3" text-base>

**(a)** A $50\ \Omega$ line terminates in $Z_L = 25 + j25\ \Omega$. Compute $z_L$, $|\Gamma_L|$, VSWR, and return loss in dB. *(6 marks)* **(b)** Compare the radiation resistance of a $10\ \text{cm}$ wire at $100\ \text{MHz}$ against a resonant $\lambda/2$ dipole, and explain the implication for antenna matching. *(4 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$z_L = 0.5 + j0.5, \qquad |\Gamma_L| = \left|\frac{-0.5 + j0.5}{1.5 + j0.5}\right| = \frac{\sqrt{0.5}}{\sqrt{2.5}} = \mathbf{0.447}$$

</div>
<div class="dwhy">

**(a) Normalise &amp; find $|\Gamma_L| = 1/\sqrt{5}$** ($20\%$ power reflected) *(3 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\text{VSWR} = \frac{1 + 0.447}{1 - 0.447} = \mathbf{2.62}, \qquad \text{RL} = -20\log_{10}(0.447) = \mathbf{7.0\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) VSWR &amp; Return Loss** *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(b) Dipoles:** $10\ \text{cm}$ wire ($\lambda/30$) has $R_r = 80\pi^2(1/30)^2 = \mathbf{0.88\ \Omega}$ (tiny, severe mismatch to $50\ \Omega$, high ohmic loss), whereas a $\lambda/2$ dipole has $R_r = \mathbf{73\ \Omega}$ — naturally close to $50\ \Omega$ coax *(4 marks)*.

</div>
</div>

---
part: 3
glow: right
clicks: 4
---

<div class="cues"><span class="cue exam">Section B · Choice 1 (25 marks)</span></div>

<div class="eyebrow">Section B · Aerospace &amp; Shielding Design</div>

# Choice 1: Avionics &amp; CFRP Shield

<div class="try mt-1.5" style="font-size: 0.84rem; line-height: 1.35">

Avionics box: $t = 1\ \text{mm}$ Al ($\sigma = 3.5\times 10^7\ \text{S/m}$, $\mu_r = 1$). **(a)** Find $\delta$, $|\eta_s|$, and plane-wave $SE = R+A+B$ at $10\ \text{MHz}$. *(12m)* **(b)** A $15\ \text{cm}$ hatch seam at $200\ \text{MHz}$ ($\lambda = 1.5\ \text{m}$): find $SE_{\text{slot}}$, then with fasteners every $2.5\ \text{cm}$ ($n = 6$). *(8m)* **(&#99;)** Why does a CFRP fuselage ($\sigma \approx 2\times 10^4\ \text{S/m}$) need copper mesh? *(5m)*

</div>

<div class="deriv" style="gap: 0.14rem; margin-top: 0.2rem">
<div v-click="1" class="dstep">
<div class="dmath">

$$\delta = \frac{1}{\sqrt{\pi(10^7)\mu_0(3.5\times 10^7)}} = \mathbf{26.9\ \mu\text{m}}, \qquad |\eta_s| = \frac{\sqrt{2}}{\sigma\delta} = \mathbf{1.50\ \text{m}\Omega}$$

</div>
<div class="dwhy">

**(a) Skin depth &amp; impedance at $10\ \text{MHz}$** ($t/\delta = 37.2$) *(5 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$R = 20\log_{10}\!\left(\frac{377}{4(1.50\times 10^{-3})}\right) = \mathbf{96.0\ \text{dB}},\quad A = 8.686(37.2) = \mathbf{323\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) Solid wall:** $A \gg 10\ \text{dB} \Rightarrow B \approx 0$; total $SE = \mathbf{419\ \text{dB}}$ *(7 marks)*

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\small SE_{15\text{cm}} = 20\log_{10}\!\left(\frac{1.5}{0.30}\right) = \mathbf{14.0\ \text{dB}},\quad SE_{6\times 2.5\text{cm}} = 29.5 - 7.8 = \mathbf{21.7\ \text{dB}}$$

</div>
<div class="dwhy">

**(b) Seam &amp; fasteners:** $20\log_{10}(1.5/0.05) - 10\log_{10}(6) = 21.7\ \text{dB}$ *(8 marks)*

</div>
</div>
<div v-click="4" class="dcheck">

**(&#99;) CFRP fuselage:** $1750\times$ lower conductivity raises $\delta$ by $\sim 42\times$ (to $\sim 1.1\ \text{mm}$ at $10\ \text{MHz}$) and lowers $R$ by $\sim 32\ \text{dB}$ — embedded copper mesh restores high-$\sigma$ reflection and lightning current conduction *(5 marks)*.

</div>
</div>

---
part: 3
glow: left
clicks: 4
---

<div class="cues"><span class="cue exam">Section B · Choice 2 (25 marks)</span></div>

<div class="eyebrow">Section B · Smith Chart &amp; Matching Design</div>

# Choice 2: 2.4 GHz Matching

<div class="try mt-1.5" style="font-size: 0.85rem; line-height: 1.35">

A $2.4\ \text{GHz}$ sensor antenna has $Z_L = 25\ \Omega$ on a $50\ \Omega$ line. **(a)** Find $\Gamma_L$, VSWR, and return loss. *(6m)* **(b)** Design a **low-pass** L-network (series $L_s$ + shunt $C_p$) to match $Z_L$ to $50\ \Omega$ at $2.4\ \text{GHz}$. *(12m)* **(&#99;)** Alternatively, design a $\lambda/4$ transformer on FR-4 ($\varepsilon_r = 4.4$) and compare. *(7m)*

</div>

<div class="deriv" style="gap: 0.16rem; margin-top: 0.2rem">
<div v-click="1" class="dstep">
<div class="dmath">

$$z_L = 0.5 \;\Rightarrow\; \Gamma_L = \mathbf{-\frac{1}{3}}, \qquad \text{VSWR} = \mathbf{2.0}, \qquad \text{RL} = \mathbf{9.5\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) Mismatch check:** $11.1\%$ reflected power *(6 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$z_L = 0.5 \;\xrightarrow{\;\Delta x = +0.5\;}\; z_1 = 0.5 + j0.5 \iff y_1 = 1 - j1 \;\xrightarrow{\;\Delta b = +1\;}\; y = 1$$

</div>
<div class="dwhy">

**(b) Path ($r_L < 1 \Rightarrow$ series first!):** ride $r = 0.5$ to $g = 1$, then $g = 1$ to centre *(6 marks)*

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$L_s = \frac{0.5\,Z_0}{\omega} = \mathbf{1.66\ \text{nH}}, \qquad C_p = \frac{1.0}{\omega Z_0} = \mathbf{1.33\ \text{pF}}$$

</div>
<div class="dwhy">

**(b) SMD values at $2.4\ \text{GHz}$** ($\omega = 1.508\times 10^{10}\ \text{rad/s}$) *(6 marks)*

</div>
</div>
<div v-click="4" class="dcheck">

**(&#99;) $\lambda/4$ transformer on FR-4:** $Z_q = \sqrt{50\times 25} = \mathbf{35.4\ \Omega}$, length $\ell = \dfrac{\lambda_0}{4\sqrt{4.4}} = \dfrac{12.5\ \text{cm}}{8.39} = \mathbf{1.49\ \text{cm}}$. Trade-off: printed trace avoids $2.4\ \text{GHz}$ SMD parasitics, while L-network saves board area and filters harmonics *(7 marks)*.

</div>
</div>

---
part: 3
glow: right
clicks: 4
---

<div class="cues"><span class="cue exam">Section B · Choice 3 (25 marks)</span></div>

<div class="eyebrow">Section B · Robotics Cable Emissions &amp; Wireless Link</div>

# Choice 3: Tether &amp; 5 GHz Link

<div class="try mt-1.5" style="font-size: 0.84rem; line-height: 1.35">

**(a)** A $0.8\ \text{m}$ robotics cable ($s = 2\ \text{mm}$) carries $I_{\text{DM}} = 2\ \text{mA}$ and $I_{\text{CM}} = 25\ \mu\text{A}$ at $100\ \text{MHz}$ ($\lambda = 3\ \text{m}$). Find both broadside fields at $r = 3\ \text{m}$ in $\text{dB}\mu\text{V/m}$ against $40\ \text{dB}\mu\text{V/m}$, and suggest fixes. *(15m)* **(b)** A $5\ \text{GHz}$ ($\lambda = 6\ \text{cm}$) link transmits $+17\ \text{dBm}$ ($G_t = 3\ \text{dBi}$, $G_r = 6\ \text{dBi}$) over $500\ \text{m}$: find $\text{FSPL}$ and $P_r$. *(10m)*

</div>

<div class="deriv" style="gap: 0.16rem; margin-top: 0.2rem">
<div v-click="1" class="dstep">
<div class="dmath">

$$|E_{\text{DM}}| = \frac{120\pi^2(2\times 10^{-3})(0.8)(2\times 10^{-3})}{3^2\cdot 3} = \mathbf{140\ \mu\text{V/m}} = \mathbf{42.9\ \text{dB}\mu\text{V/m}}$$

</div>
<div class="dwhy">

**(a) Differential mode:** $+2.9\ \text{dB}$ over limit — halving spacing $s$ to $1\ \text{mm}$ drops it $6\ \text{dB}$ to **PASS** *(6 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$|E_{\text{CM}}| = \frac{60\pi(25\times 10^{-6})(0.8)}{(3)(3)} = \mathbf{419\ \mu\text{V/m}} = \mathbf{52.4\ \text{dB}\mu\text{V/m}}$$

</div>
<div class="dwhy">

**(a) Common mode ($80\times$ smaller current!):** **FAILS by $+12.4\ \text{dB}$** — fit clamp-on ferrite *(9 marks)*

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$\text{FSPL} = 20\log_{10}\!\left(\frac{4\pi\cdot 500}{0.06}\right) = \mathbf{100.4\ \text{dB}}$$

</div>
<div class="dwhy">

**(b) Free-space path loss** at $5\ \text{GHz}$, $r = 500\ \text{m}$ *(5 marks)*

</div>
</div>
<div v-click="4" class="dcheck">

**(b) Received power:** $P_r = 17 + 3 + 6 - 100.4 = \mathbf{-74.4\ \text{dBm}}$ ($36\ \text{pW}$) *(5 marks)*. **Examiner's tip:** notice how both parts reuse the exact same far-field antenna physics — unintended emissions vs. intentional links!

</div>
</div>

---
part: 3
glow: left
---

<div class="eyebrow">Final Preparation</div>

# Exam-Day Checklist

<div class="flex flex-col gap-4 mt-6">
  <div class="numrow"><span class="big-number text-gradient" text-4xl>1</span><span text-lg><b>Read all three Section B choices first:</b> pick the two where you can execute every analytical step cleanly.</span></div>
<div class="numrow"><span class="big-number text-gradient" text-4xl>2</span><div text-lg>

**Show the regime &amp; assumption check:** $\sigma/(\omega\varepsilon)$, $kr = 1$, $A > 10\ \text{dB}$, or $r_L \gtrless 1$ earns immediate method marks.

</div></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>3</span><span text-lg><b>Bring a ruler, compass, and spare pen</b> for Smith chart constructions (blank charts are provided).</span></div>
  <div class="numrow"><span class="big-number text-gradient" text-4xl>4</span><span text-lg><b>Review all 10 end-of-lecture Exam Practice slides</b> plus Tutorials 1–2 and Revision 1 — every core exam archetype is covered.</span></div>
</div>

<p class="say small" mt-6>Stay calm, trust your physics, and check your units. <span class="mark">Best of luck in the exam!</span></p>

---
layout: end
chrome: false
---

<div class="cv-kicker">ENG3023 · Revision 2</div>

<h1 class="cv-title">Good luck in the <span>exam!</span></h1>

<div class="cv-sub">Office hours &amp; Moodle forum remain open throughout the revision period</div>

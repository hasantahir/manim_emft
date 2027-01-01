---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Revision 2: Mock exam walkthrough'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Revision 2: complete mock examination
  walkthrough matching the ENG3023 structure (Section A: 5 short questions, 50 marks;
  Section B: 3 multi-part design problems, attempt 2, 50 marks).
  Hasan T Abbas, University of Glasgow.
block: 6
parts: ['Exam strategy', 'Section A (50m)', 'Section B (50m)']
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
exportFilename: ENG3023-Revision-2-Mock-Exam
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Revision 2: <span>Mock exam</span></h1>

<div class="cv-sub">Solutions for Section A and Section B, with marks</div>

<div class="cv-by"><b>Hasan T Abbas</b> | hasan.abbas@glasgow.ac.uk · James Watt School of Engineering, University of Glasgow</div>

<!--
Revision Session 2 (50 minutes): works through a complete representative ENG3023 exam paper: five 10-mark Section A questions plus all three 25-mark Section B design questions (students pick 2 of 3 in the real exam).
-->

---
part: 1
glow: right
---

# Structure of the ENG3023 examination

<div class="grid grid-cols-2 gap-10 mt-5 items-start">
<div>
  <div class="label">Structure (100 marks · 2 hours)</div>
  <ul mt-2 text-base>
    <li><b>Section A (50 marks):</b> attempt <b>all</b> short questions (~55 min). They cover definitions and short calculations from all 6 blocks.</li>
    <li><b>Section B (50 marks):</b> attempt <b>two of three</b> longer problems (~60 min, ~30 min each).</li>
    <li><b>Final 5 min:</b> check units, dB conversions, and signs.</li>
  </ul>
</div>
<div text-base>
<div class="label">Marks for the method</div>

- State the equation and the assumption **before** you insert numbers.
- Show intermediate steps (e.g. $\delta$, $|\eta_s|$, $z_L$, $\text{FSPL}$) so that an arithmetic error costs at most 1 mark.
- In Section B, read all three questions before you choose two of them. This takes about 2 minutes.

</div>
</div>

<div class="dcheck mt-5">

**Today** we solve **all five questions of Section A** and **all three questions of Section B**.

</div>

---
part: 2
glow: left
clicks: 3
class: exam
---

<div class="task-note">Section A · 10 marks</div>

# Q1: Shared ground trace and slower edges

<div class="try mt-3" text-base>

**(a)** The driver of a stepper motor and an analogue-to-digital converter share a narrow ground trace. Name the main coupling path and one change to the layout that reduces it. *(4 marks)* **(b)** A $20\ \text{MHz}$ clock ($50\%$ duty cycle) has $\tau_r = 3\ \text{ns}$. Find $f_1$ and $f_2$, and calculate the reduction in dB above $120\ \text{MHz}$ if $\tau_r$ is increased to $9\ \text{ns}$. *(6 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\text{Common-impedance coupling: }\; v_{\text{noise}} = I_{\text{motor}} Z_g$$

</div>
<div class="dwhy">

**(a) Change:** separate return paths for the driver and the converter, or a continuous ground plane *(4 marks)*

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

**(b) With $\tau_r = 9\ \text{ns}$,** $f_2' = 35.4\ \text{MHz}$. Above $106\ \text{MHz}$ the harmonics are lower by $20\log_{10}(9/3) = \mathbf{9.5\ \text{dB}}$ *(3 marks)*.

</div>
</div>

---
part: 2
glow: right
clicks: 3
class: exam
---

<div class="task-note">Section A · 10 marks</div>

# Q2: Curl equations for phasors, and skin depth of seawater

<div class="try mt-3" text-base>

**(a)** Write Faraday's law and the Maxwell–Ampère law in point form for phasors, for a medium with the parameters $(\varepsilon, \mu, \sigma)$. *(4 marks)* **(b)** Is seawater ($\sigma = 4\ \text{S/m}$, $\varepsilon_r = 81$) a good conductor at $f = 10\ \text{kHz}$? Calculate its skin depth $\delta$. *(6 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\nabla\times\tilde{\vec{E}} = -j\omega\mu\tilde{\vec{H}}, \qquad \nabla\times\tilde{\vec{H}} = (\sigma + j\omega\varepsilon)\tilde{\vec{E}}$$

</div>
<div class="dwhy">

**(a) Replace $\partial/\partial t$ by $j\omega$,** and include Ohm's law $\tilde{\vec{J}} = \sigma\tilde{\vec{E}}$ *(4 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{\sigma}{\omega\varepsilon} = \frac{4}{2\pi(10^4)(81)(8.854\times 10^{-12})} = \mathbf{8.88\times 10^4} \gg 100$$

</div>
<div class="dwhy">

**(b) Loss tangent:** far above $100$, so seawater is a **good conductor** at $10\ \text{kHz}$ *(3 marks)*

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
class: exam
---

<div class="task-note">Section A · 10 marks</div>

# Q3: Plane wave at a dielectric radar cover

<div class="try mt-3" text-base>

A plane wave in air ($\eta_1 = 377\ \Omega$) arrives at the cover of an aircraft radar at normal incidence. The cover is lossless and non-magnetic ($\varepsilon_r = 4$). **(a)** Calculate $\eta_2$, $\Gamma$, and $\tau$. *(6 marks)* **(b)** What percentages of the incident power are reflected and transmitted at the first surface? *(4 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\eta_2 = \frac{377}{\sqrt{4}} = \mathbf{188.5\ \Omega}, \qquad \Gamma = \frac{188.5 - 377}{188.5 + 377} = \mathbf{-\frac{1}{3}}$$

</div>
<div class="dwhy">

**(a) Impedance and reflection:** the negative sign means that the reflected $\vec{E}$ is reversed *(4 marks)*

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

**(b) Power:** reflected $= |\Gamma|^2 = 1/9 = \mathbf{11.1\%}$; transmitted $= 1 - |\Gamma|^2 = 8/9 = \mathbf{88.9\%}$ *(4 marks)*. The reflected power is $|\Gamma|^2$; the value $1/3$ is the field ratio.

</div>
</div>

---
part: 2
glow: right
clicks: 3
class: exam
---

<div class="task-note">Section A · 10 marks</div>

# Q4: Boundary conditions at a perfect conductor, and images

<div class="try mt-3" text-base>

**(a)** Write the four boundary conditions for $\vec{E}$ and $\vec{H}$ at the surface of a perfect conductor. *(4 marks)* **(b)** Use them to explain *(i)* why a slot in the wall of a shield radiates, and *(ii)* why the conducting ground doubles the electric field directly below an overhead line. *(6 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\hat{n}\times\vec{E} = 0, \quad \hat{n}\cdot\vec{D} = \rho_s, \quad \hat{n}\times\vec{H} = \vec{J}_s, \quad \hat{n}\cdot\vec{B} = 0$$

</div>
<div class="dwhy">

**(a) The four boundary conditions** ($\vec{E} = \vec{H} = 0$ inside the metal) *(4 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\text{Slot }\perp \vec{J}_s \;\implies\; \text{current detours} \;\implies\; V_{\text{slot}} \neq 0 \text{ (slot antenna)}$$

</div>
<div class="dwhy">

**(b)(i) Slot in a shield:** the leakage is largest when the length of the slot is $\lambda/2$ *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(b)(ii) Method of images:** an image line charge $-\rho_l$ at the depth $d$ replaces the ground at $V = 0$. Directly below the line its field is equal to the field of the line and has the same direction, so $E$ at the ground is doubled *(3 marks)*.

</div>
</div>

---
part: 2
glow: left
clicks: 3
class: exam
---

<div class="task-note">Section A · 10 marks</div>

# Q5: Mismatch, and radiation resistance of a dipole

<div class="try mt-3" text-base>

**(a)** A $50\ \Omega$ line ends in $Z_L = 25 + j25\ \Omega$. Calculate $z_L$, $|\Gamma_L|$, the voltage standing-wave ratio (VSWR) and the return loss in dB. *(6 marks)* **(b)** Compare the radiation resistance of a $10\ \text{cm}$ wire at $100\ \text{MHz}$ with that of a resonant $\lambda/2$ dipole, and explain which of them can be connected to a $50\ \Omega$ cable. *(4 marks)*

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$z_L = 0.5 + j0.5, \qquad |\Gamma_L| = \left|\frac{-0.5 + j0.5}{1.5 + j0.5}\right| = \frac{\sqrt{0.5}}{\sqrt{2.5}} = \mathbf{0.447}$$

</div>
<div class="dwhy">

**(a) Normalise and find $|\Gamma_L| = 1/\sqrt{5}$** ($20\%$ power reflected) *(3 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\text{VSWR} = \frac{1 + 0.447}{1 - 0.447} = \mathbf{2.62}, \qquad \text{RL} = -20\log_{10}(0.447) = \mathbf{7.0\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) VSWR and return loss** *(3 marks)*

</div>
</div>
<div v-click="3" class="dcheck">

**(b) Dipoles:** $10\ \text{cm}$ wire ($\lambda/30$) has $R_r = 80\pi^2(1/30)^2 = \mathbf{0.88\ \Omega}$ (far from $50\ \Omega$, and small compared with the loss resistance). A $\lambda/2$ dipole has $R_r = \mathbf{73\ \Omega}$, which is close to $50\ \Omega$ *(4 marks)*.

</div>
</div>

---
part: 3
glow: right
clicks: 4
class: exam
---

<div class="task-note">Section B · 25 marks</div>

# Question B1: shielding in an aircraft

<div class="try mt-1.5" style="font-size: 0.84rem; line-height: 1.35">

An electronic unit in an aircraft has a wall of $t = 1\ \text{mm}$ aluminium ($\sigma = 3.5\times 10^7\ \text{S/m}$, $\mu_r = 1$). **(a)** Find $\delta$, $|\eta_s|$, and plane-wave $SE = R+A+B$ at $10\ \text{MHz}$. *(12m)* **(b)** The lid has a seam of $15\ \text{cm}$. Find $SE_{\text{slot}}$ at $200\ \text{MHz}$ ($\lambda = 1.5\ \text{m}$), first for the open seam, then with a screw every $2.5\ \text{cm}$ ($n = 6$). *(8m)* **(&#99;)** Why does a fuselage of carbon-fibre composite ($\sigma \approx 2\times 10^4\ \text{S/m}$) need a copper mesh? *(5m)*

</div>

<div class="deriv" style="gap: 0.14rem; margin-top: 0.2rem">
<div v-click="1" class="dstep">
<div class="dmath">

$$\delta = \frac{1}{\sqrt{\pi(10^7)\mu_0(3.5\times 10^7)}} = \mathbf{26.9\ \mu\text{m}}, \qquad |\eta_s| = \frac{\sqrt{2}}{\sigma\delta} = \mathbf{1.50\ \text{m}\Omega}$$

</div>
<div class="dwhy">

**(a) Skin depth and impedance at $10\ \text{MHz}$** ($t/\delta = 37.2$) *(5 marks)*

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

**(b) Seam with screws:** $20\log_{10}(1.5/0.05) - 10\log_{10}(6) = 21.7\ \text{dB}$ *(8 marks)*

</div>
</div>
<div v-click="4" class="dcheck">

**(&#99;) Composite fuselage:** its conductivity is $1750$ times lower than that of aluminium. At $10\ \text{MHz}$, $\delta$ is about $42$ times larger ($1.1\ \text{mm}$) and $R$ is about $32\ \text{dB}$ lower. A copper mesh in the composite increases the reflection and carries the current of a lightning strike *(5 marks)*.

</div>
</div>

---
part: 3
glow: left
clicks: 4
class: exam
---

<div class="task-note">Section B · 25 marks</div>

# Question B2: matching at 2.4 GHz

<div class="try mt-1.5" style="font-size: 0.85rem; line-height: 1.35">

A $2.4\ \text{GHz}$ sensor antenna has $Z_L = 25\ \Omega$ on a $50\ \Omega$ line. **(a)** Find $\Gamma_L$, VSWR, and return loss. *(6m)* **(b)** Design a **low-pass** network of an inductor $L_s$ in series and a capacitor $C_p$ in parallel to match $Z_L$ to $50\ \Omega$ at $2.4\ \text{GHz}$. *(12m)* **(&#99;)** Alternatively, design a $\lambda/4$ transformer on FR-4 ($\varepsilon_r = 4.4$) and compare. *(7m)*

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

**(b) Path ($r_L < 1 \Rightarrow$ series first):** follow $r = 0.5$ to $g = 1$, then $g = 1$ to centre *(6 marks)*

</div>
</div>
<div v-click="3" class="dstep">
<div class="dmath">

$$L_s = \frac{0.5\,Z_0}{\omega} = \mathbf{1.66\ \text{nH}}, \qquad C_p = \frac{1.0}{\omega Z_0} = \mathbf{1.33\ \text{pF}}$$

</div>
<div class="dwhy">

**(b) Component values at $2.4\ \text{GHz}$** ($\omega = 1.508\times 10^{10}\ \text{rad/s}$) *(6 marks)*

</div>
</div>
<div v-click="4" class="dcheck">

**(&#99;) $\lambda/4$ transformer on FR-4:** $Z_q = \sqrt{50\times 25} = \mathbf{35.4\ \Omega}$, length $\ell = \dfrac{\lambda_0}{4\sqrt{4.4}} = \dfrac{12.5\ \text{cm}}{8.39} = \mathbf{1.49\ \text{cm}}$. **Comparison:** the trace has no parasitic inductance and capacitance of components. The network of two components is smaller and also attenuates the harmonics *(7 marks)*.

</div>
</div>

---
part: 3
glow: right
clicks: 4
class: exam
---

<div class="task-note">Section B · 25 marks</div>

# Question B3: radiation from a cable, and a 5 GHz link

<div class="try mt-1.5" style="font-size: 0.84rem; line-height: 1.35">

**(a)** The cable of a robot is $0.8\ \text{m}$ long ($s = 2\ \text{mm}$) and carries $I_{\text{DM}} = 2\ \text{mA}$ and $I_{\text{CM}} = 25\ \mu\text{A}$ at $100\ \text{MHz}$ ($\lambda = 3\ \text{m}$). Find the largest field of each current at $r = 3\ \text{m}$ in $\text{dB}\mu\text{V/m}$, compare it with the limit of $40\ \text{dB}\mu\text{V/m}$, and suggest one change for each. *(15m)* **(b)** A $5\ \text{GHz}$ ($\lambda = 6\ \text{cm}$) link transmits $+17\ \text{dBm}$ ($G_t = 3\ \text{dBi}$, $G_r = 6\ \text{dBi}$) over $500\ \text{m}$: find $\text{FSPL}$ and $P_r$. *(10m)*

</div>

<div class="deriv" style="gap: 0.16rem; margin-top: 0.2rem">
<div v-click="1" class="dstep">
<div class="dmath">

$$|E_{\text{DM}}| = \frac{120\pi^2(2\times 10^{-3})(0.8)(2\times 10^{-3})}{3^2\cdot 3} = \mathbf{140\ \mu\text{V/m}} = \mathbf{42.9\ \text{dB}\mu\text{V/m}}$$

</div>
<div class="dwhy">

**(a) Differential mode:** $+2.9\ \text{dB}$ above the limit. Half the spacing, $s = 1\ \text{mm}$, gives $6\ \text{dB}$ less and meets the limit *(6 marks)*

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$|E_{\text{CM}}| = \frac{60\pi(25\times 10^{-6})(0.8)}{(3)(3)} = \mathbf{419\ \mu\text{V/m}} = \mathbf{52.4\ \text{dB}\mu\text{V/m}}$$

</div>
<div class="dwhy">

**(a) Common mode ($80\times$ smaller current):** $12.4\ \text{dB}$ above the limit. Add a clip-on ferrite *(9 marks)*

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

**(b) Received power:** $P_r = 17 + 3 + 6 - 100.4 = \mathbf{-74.4\ \text{dBm}}$ ($36\ \text{pW}$) *(5 marks)*. Both parts use the same far-field equations.

</div>
</div>

---
part: 3
glow: left
---

# Checklist for the examination

<div class="steps mt-4">

1. <b>Read all three questions of Section B first:</b> choose the two that you can complete.
2. **Show the check of the assumption:** $\sigma/(\omega\varepsilon)$, $kr = 1$, $A > 10\ \text{dB}$, or $r_L \gtrless 1$. It gives marks for the method.
3. <b>Bring a ruler, compass, and spare pen</b> for Smith chart constructions (blank charts are provided).
4. <b>Review the exam practice slide of each lecture,</b> Tutorials 1 and 2, and Revision 1.

</div>


---
layout: end
chrome: false
---

<h1 class="cv-title">End of Revision 2</h1>

<div class="cv-sub">Office hours and Moodle forum remain open throughout the revision period</div>

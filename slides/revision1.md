---
theme: default
title: 'ENG3023 Electromagnetic Compatibility, Revision 1: EMC, Maxwell, BVPs and antennas'
info: |
  ENG3023 Electromagnetic Compatibility (EMC). Revision 1: worked exam-style tutorial
  problems covering Blocks 1, 2, 4, and 6 (clock spectra, crosstalk, Maxwell integral laws,
  coaxial Laplace, images, finite differences, common-mode cable radiation, and arrays).
  Hasan T Abbas, University of Glasgow.
block: 2
parts: ['Spectra and Maxwell', 'BVPs and images', 'Antennas and cables']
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
exportFilename: ENG3023-Revision-1-Worked-Problems
layout: cover
chrome: false
---

<div class="cv-kicker">ENG3023 Electromagnetic Compatibility</div>

<h1 class="cv-title">Revision 1: <span>Worked problems</span></h1>

<div class="cv-sub">Exam-style practice across Blocks 1, 2, 4, and 6 (EMC, Maxwell, boundary value problems and antennas)</div>

<div class="cv-by"><b>Hasan T Abbas</b> | hasan.abbas@glasgow.ac.uk · James Watt School of Engineering, University of Glasgow</div>

<!--
Revision Session 1 (50 minutes). Fills every course block not covered by Tutorial 1 (Block 3) and Tutorial 2 (Block 5).
Students work through 7 structured problems in pairs, revealing each derivation step only after students have attempted the setup.
-->

---
glow: left
---

# Equations for this revision

<div class="grid grid-cols-2 gap-8 mt-4" text-sm>
<div>

<div class="label">Blocks 1 and 2: spectra, crosstalk and Maxwell's equations</div>

- **Corner frequencies of a trapezoidal signal:** $f_1 = \dfrac{1}{\pi\tau}$ ($-20\ \text{dB/dec}$), $f_2 = \dfrac{1}{\pi\tau_r}$ ($-40\ \text{dB/dec}$)
- **Capacitive crosstalk:** $\dfrac{V_2}{V_1} = \dfrac{j\omega R_{\text{eq}} C_{12}}{1 + j\omega R_{\text{eq}}(C_{12}+C_2)}$
- **Wire magnetic field:** $H_\phi = \dfrac{I}{2\pi r}$, $\;B_\phi = \dfrac{\mu_0 I}{2\pi r}$
- **Mutual inductance of a wire and a loop:** $M = \dfrac{\mu_0\ell}{2\pi}\ln\!\left(\dfrac{d+w}{d}\right)$, $\;v = -M\dfrac{dI}{dt}$

</div>
<div>

<div class="label">Blocks 4 and 6: boundary value problems, images and antennas</div>

- **Coaxial capacitance:** $C' = \dfrac{2\pi\varepsilon}{\ln(b/a)}$, $\;E_{\max} = \dfrac{V_0}{a\ln(b/a)}$
- **Return current below a trace:** $f(|x|\le x_0) = \dfrac{2}{\pi}\arctan\!\left(\dfrac{x_0}{h}\right)$
- **Laplace's equation on a grid:** $V_{i,j} = \frac{1}{4}(V_{\text{N}}+V_{\text{S}}+V_{\text{E}}+V_{\text{W}})$
- **Cable emissions ($r = 3\ \text{m}$):** $|E_{\text{CM}}| = \dfrac{60\pi I_{\text{CM}}\ell}{\lambda r}$, $|E_{\text{DM}}| = \dfrac{120\pi^2 I_{\text{DM}}\ell s}{\lambda^2 r}$
- **Two-element array factor:** $AF(\theta) = 2\cos\!\left(\dfrac{kd\cos\theta + \alpha}{2}\right)$

</div>
</div>

<!--
Keep this one-page reference open while students attempt the problems on paper.
-->

---
part: 1
glow: right
clicks: 3
class: task
---

<div class="task-note">Problem 1 · In pairs, about 5 minutes</div>

# Parallel PCB traces carrying a 40 MHz clock

<div class="try mt-3" text-base>

Two short parallel PCB traces have $C_{12} = 0.8\ \text{pF}$, $C_2 = 7.2\ \text{pF}$, and $R_{\text{eq}} = 50\ \Omega$. Line 1 carries a $40\ \text{MHz}$ clock ($50\%$ duty cycle, $\tau_r = 2.5\ \text{ns}$). Find **(a)** the corner frequency $f_c$ of the crosstalk and $|V_2/V_1|$ in dB at $40\ \text{MHz}$ and at $f \gg f_c$, and **(b)** both corner frequencies $f_1$ and $f_2$ of the clock spectrum.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$f_c = \frac{1}{2\pi R_{\text{eq}}(C_{12}+C_2)} = \frac{1}{2\pi(50)(8.0\times 10^{-12})} = \mathbf{398\ \text{MHz}}$$

</div>
<div class="dwhy">

**(a) Corner frequency:** $40\ \text{MHz}$ is far below $f_c$, so the crosstalk rises by $20\ \text{dB}$ per decade

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\small \left|\frac{V_2}{V_1}\right|_{40\ \text{MHz}} \approx \omega R_{\text{eq}} C_{12} = 0.0101 = \mathbf{-40.0\ \text{dB}}, \qquad |V_2/V_1|_{f \gg f_c} = \frac{0.8}{8.0} = \mathbf{-20.0\ \text{dB}}$$

</div>
<div class="dwhy">

**(a) Below and above $f_c$:** the crosstalk rises up to $398\ \text{MHz}$ and is then constant at $-20\ \text{dB}$

</div>
</div>
<div v-click="3" class="dcheck">

**(b) Clock spectrum ($T = 25\ \text{ns} \Rightarrow \tau = 12.5\ \text{ns}$):** $f_1 = \dfrac{1}{\pi(12.5\ \text{ns})} = \mathbf{25.5\ \text{MHz}}$, $f_2 = \dfrac{1}{\pi(2.5\ \text{ns})} = \mathbf{127\ \text{MHz}}$. Harmonics above $127\ \text{MHz}$ fall at $-40\ \text{dB/dec}$ while the capacitive crosstalk rises at $+20\ \text{dB/dec}$.

</div>
</div>

---
part: 1
glow: left
clicks: 3
class: task
---

<div class="task-note">Problem 2 · In pairs, about 4 minutes</div>

# Magnetic field inside and outside a coaxial cable

<div class="try mt-3" text-base>

A coaxial sensor cable (inner radius $a = 0.5\ \text{mm}$, outer braid inner radius $b = 2.0\ \text{mm}$) carries $I = 5\ \text{A}$ in the inner conductor. The return current, $-5\ \text{A}$, is uniform on the braid. **(a)** Find $H_\phi$ and $B_\phi$ at $r = 1.0\ \text{mm}$ between the conductors. **(b)** Show that $\vec{H} = 0$ outside the braid ($r > b$), and explain what this means for EMC.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\oint_C \vec{H}\cdot d\vec{l} = H_\phi(2\pi r) = I \;\implies\; H_\phi = \frac{5}{2\pi(10^{-3})} = \mathbf{796\ \text{A/m}}$$

</div>
<div class="dwhy">

**(a) Amperian circle at $r = 1.0\ \text{mm}$:** encloses only the inner current $+5\ \text{A}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$B_\phi = \mu_0 H_\phi = (4\pi\times 10^{-7})(796) = \mathbf{1.00\ \text{mT}}$$

</div>
<div class="dwhy">

**(a) Flux density** inside the non-magnetic dielectric ($\mu_r = 1$)

</div>
</div>
<div v-click="3" class="dcheck">

**(b) Outside the braid ($r > b$):** $I_{\text{enc}} = (+5\ \text{A}) + (-5\ \text{A}) = \mathbf{0} \;\implies\; H_\phi(2\pi r) = 0 \;\implies\; \vec{H} = 0$. The magnetic field of a coaxial cable is inside the cable if the whole return current flows on the braid. A part that returns through another path, such as the ground, produces a field outside.

</div>
</div>

---
part: 1
glow: right
clicks: 3
class: task
---

<div class="task-note">Problem 3 · In pairs, about 5 minutes</div>

# Inverter cable next to a control loop

<div class="try mt-3" text-base>

A $25\ \text{kHz}$ sinusoidal inverter cable ($I_{\text{peak}} = 40\ \text{A}$) runs $\ell = 0.8\ \text{m}$ parallel to a rectangular control loop of width $w = 2\ \text{cm}$ at separation $d = 8\ \text{cm}$. **(a)** Calculate the mutual inductance $M$. **(b)** Find the peak induced voltage $V_{\text{peak}}$ and suggest two changes that reduce it.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$M = \frac{\mu_0\ell}{2\pi}\ln\!\left(\frac{d+w}{d}\right) = (2\times 10^{-7})(0.8)\ln\!\left(\frac{10}{8}\right) = \mathbf{35.7\ \text{nH}}$$

</div>
<div class="dwhy">

**(a) Mutual inductance:** $\ln(1.25) = 0.2231$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$V_{\text{peak}} = \omega M I_{\text{peak}} = 2\pi(25\times 10^3)(35.7\times 10^{-9})(40) = \mathbf{224\ \text{mV}}$$

</div>
<div class="dwhy">

**(b) Faraday's law for a sinusoid:** $|j\omega M I_{\text{peak}}| = \omega M I_{\text{peak}}$

</div>
</div>
<div v-click="3" class="dcheck">

**Changes:** (1) **Twist the control pair.** The voltages of neighbouring loops cancel, and the total is more than $20\ \text{dB}$ lower. (2) **Place the return cable of the inverter next to its supply cable.** The two fields are opposite, and their sum falls as $1/r^2$.

</div>
</div>

---
part: 2
glow: left
clicks: 3
class: task
---

<div class="task-note">Problem 4 · In pairs, about 5 minutes</div>

# Capacitance and maximum field of a coaxial cable

<div class="try mt-3" text-base>

A coaxial cable with PTFE as its dielectric ($\varepsilon_r = 2.1$) has inner conductor radius $a = 1.0\ \text{mm}$ and outer shield radius $b = 3.5\ \text{mm}$. **(a)** Calculate its capacitance per unit length $C'$. **(b)** With $V_0 = 100\ \text{V}$ applied, find where the electric field is largest and calculate $E_{\max}$.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$C' = \frac{2\pi\varepsilon_r\varepsilon_0}{\ln(b/a)} = \frac{2\pi(2.1)(8.854\times 10^{-12})}{\ln(3.5)} = \mathbf{93.3\ \text{pF/m}}$$

</div>
<div class="dwhy">

**(a) Solution of Laplace's equation in a cylinder:** $\ln(3.5) = 1.253$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$E_r(r) = \frac{V_0}{r\ln(b/a)} \;\implies\; E_{\max} = E_r(a) = \frac{100}{(10^{-3})(1.253)} = \mathbf{79.8\ \text{kV/m}}$$

</div>
<div class="dwhy">

**(b) Largest field at $r = a$:** the field is proportional to $1/r$

</div>
</div>
<div v-click="3" class="dcheck">

**Comparison:** PTFE breaks down at about $20\ \text{MV/m}$, which is $250$ times higher than $79.8\ \text{kV/m}$. For a fixed outer radius $b$, $E_{\max}$ is smallest when $b/a = e \approx 2.72$.

</div>
</div>

---
part: 2
glow: right
clicks: 3
class: task
---

<div class="task-note">Problem 5 · In pairs, about 4 minutes</div>

# Potential on a grid and width of the return current

<div class="try mt-3" text-base>

**(a)** A square shielded channel has top wall at $100\ \text{V}$ and its other three walls grounded ($0\ \text{V}$). Use a grid with one point in the centre, and find its potential $V_c$ from the average of the four neighbours. **(b)** A trace is $h = 0.3\ \text{mm}$ above a ground plane. What percentage of the return current flows within $\pm 0.9\ \text{mm}$?

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$V_c = \frac{V_{\text{top}} + V_{\text{bottom}} + V_{\text{left}} + V_{\text{right}}}{4} = \frac{100 + 0 + 0 + 0}{4} = \mathbf{25.0\ \text{V}}$$

</div>
<div class="dwhy">

**(a) Average of the four neighbours:** by symmetry, $25\ \text{V}$ is also the exact value in the centre

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\frac{x_0}{h} = \frac{0.9\ \text{mm}}{0.3\ \text{mm}} = 3 \;\implies\; f = \frac{2}{\pi}\arctan(3) = \mathbf{79.5\%}$$

</div>
<div class="dwhy">

**(b) Return current within $3h$:** almost $80\%$ of the current at high frequency flows at $|x| \le 3h$

</div>
</div>
<div v-click="3" class="dcheck">

**For the layout:** place sensitive traces at least $3h$ away from the clock trace, measured between the centres, and make no slot in the ground plane within $\pm 3h$ of it.

</div>
</div>

---
part: 3
glow: left
clicks: 3
class: task
---

<div class="task-note">Problem 6 · In pairs, about 5 minutes</div>

# Choice of a clip-on ferrite for a cable at 150 MHz

<div class="try mt-3" text-base>

A $0.5\ \text{m}$ unshielded cable carries $I_{\text{CM}} = 30\ \mu\text{A}$ at $150\ \text{MHz}$ ($\lambda = 2.0\ \text{m}$). **(a)** Find the field at right angles to the cable at $r = 3\ \text{m}$ in $\text{dB}\mu\text{V/m}$, and compare it with the $40\ \text{dB}\mu\text{V/m}$ CISPR 32 limit. **(b)** Assuming a $50\ \Omega$ common-mode loop impedance, which ferrite impedance $Z_{\text{CM}}$ reduces the current by at least $15\ \text{dB}$?

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$|E_{\text{CM}}| = \frac{60\pi(30\times 10^{-6})(0.5)}{(2.0)(3.0)} = \mathbf{471\ \mu\text{V/m}} = \mathbf{53.5\ \text{dB}\mu\text{V/m}}$$

</div>
<div class="dwhy">

**(a) Far field:** $20\log_{10}(471) = 53.5\ \text{dB}\mu\text{V/m}$, which is $13.5\ \text{dB}$ **above the limit**

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\small 15\ \text{dB} \iff 10^{15/20} = 5.62\times \;\implies\; \frac{50 + Z_{\text{CM}}}{50} \ge 5.62 \;\implies\; Z_{\text{CM}} \ge \mathbf{231\ \Omega}$$

</div>
<div class="dwhy">

**(b) Impedance in series:** $Z_{\text{CM}}$ reduces $I_{\text{CM}}$ by the factor $50/(50 + Z_{\text{CM}})$

</div>
</div>
<div v-click="3" class="dcheck">

**Choice of the part:** a clip-on ferrite with at least $250$ to $300\ \Omega$ at $150\ \text{MHz}$. The datasheet shows the impedance against frequency.

</div>
</div>

---
part: 3
glow: right
clicks: 3
class: task
---

<div class="task-note">Problem 7 · In pairs, about 5 minutes</div>

# Two-element array with half-wavelength spacing

<div class="try mt-3" text-base>

Two equal elements that radiate equally in all directions are spaced by $d = \lambda/2$ along the $z$-axis. **(a)** Write $|AF(\theta)|$ for in-phase excitation ($\alpha = 0$) and find all maxima and zeros. **(b)** Repeat when the phase shift is changed to $\alpha = \pi$, and name both types of array.

</div>

<div class="deriv">
<div v-click="1" class="dstep">
<div class="dmath">

$$\alpha = 0:\quad |AF(\theta)| = 2\left|\cos\!\left(\frac{\pi}{2}\cos\theta\right)\right|$$

</div>
<div class="dwhy">

**(a) Broadside array:** max ($2$) at $\theta = \mathbf{90^\circ}$; nulls at $\theta = \mathbf{0^\circ, 180^\circ}$

</div>
</div>
<div v-click="2" class="dstep">
<div class="dmath">

$$\alpha = \pi:\quad |AF(\theta)| = 2\left|\sin\!\left(\frac{\pi}{2}\cos\theta\right)\right|$$

</div>
<div class="dwhy">

**(b) End-fire array:** the maxima ($2$) are now at $\theta = \mathbf{0^\circ, 180^\circ}$; null at $\theta = \mathbf{90^\circ}$

</div>
</div>
<div v-click="3" class="dcheck">

**Check:** along $\theta = 0^\circ$ the path difference $d = \lambda/2$ gives a phase difference of $\pi$. With $\alpha = 0$ the two fields therefore cancel along the axis, and with $\alpha = \pi$ they add.

</div>
</div>

---
part: 3
glow: left
---

# Checks for every problem

<div class="steps mt-4">

1. **Check which formula is valid:** calculate $\sigma/(\omega\varepsilon)$, $kr = 2\pi r/\lambda$, or compare $A$ with $10\ \text{dB}$ first.
2. **Use SI units:** convert $\text{cm} \to \text{m}$, $\mu\text{m} \to \text{m}$, $\text{MHz} \to \text{Hz}$ before you insert the numbers.
3. **Choose $20\log_{10}$ or $10\log_{10}$:** $20\log_{10}$ for fields, voltages and currents, and $10\log_{10}$ for powers and for the number of holes $n$.
4. **Check signs and directions:** $\vec{E}\times\vec{H}$ points in the direction of travel. For $r_L > 1$ the matching network starts with a component in parallel.
5. **Write one sentence about the result:** compare it with the limit, and name one change to the design.

</div>

<!--
Close Revision 1 and remind students that Revision 2 walks through a complete mock Section A + Section B exam paper.
-->

---
layout: end
chrome: false
---

<h1 class="cv-title">End of Revision 1</h1>

<div class="cv-sub">Next: Revision 2, a mock examination with Section A and Section B</div>

// The live figures of Tutorial 4 (components/LiveT4.vue):
//   spectrum, rate   spectrum of random data at 0.48 to 20 Gbit/s, relative to its low-frequency level, and the Wi-Fi bands at 2.4 and
//                    5 GHz; `rate` also has the 6 GHz band of Wi-Fi 6E and 7 (5.925 to 6.425 GHz, the part open to Wi-Fi in the UK and Europe)
//   options          a radio channel with noise: a filter, more gain, less noise (the poll)
//   seam             the field that leaves a 12 mm seam with 0 to 7 contacts between its ends (Problem 3)
//   range            the signal of a mouse over a floor, and the level that its receiver needs (Problem 5)
import { TAU, calm, ease, kit, space } from './kit'
import type { Figure, P3 } from './kit'

const PI = Math.PI, minus = (v: number, d = 1) => `${v < -0.04 ? '−' : ''}${Math.max(0, Math.abs(v) - 0.002).toFixed(Math.abs(v) >= 9.95 ? 0 : d)}`      // -3.751 dB is -3.7 dB in the videos and the handout

// ---- Random data with square edges: S(f) = 2 P T (sin(pi f T) / (pi f T))^2 ----------------------------------------------
/** Level in dB at f (GHz) for a data rate in Gbit/s. */
export const level = (f: number, rate: number) => { const a = PI * f / rate; return a < 1e-6 ? 0 : 20 * Math.log10(Math.max(1e-9, Math.abs(Math.sin(a) / a))) }
const spectrumOf = (seconds: number[], at: number[], ask: boolean, stills: [string, string][]): Figure => ({
  stills, tiles: [space(11.6, 5.6, -0.25)], view: { tilt: 0.42, turn: 0.2, head: 3.2 }, seconds, paper: 1,
  dial: { min: Math.log10(0.48), max: Math.log10(20), step: 0.005, at: at.map(Math.log10), seconds: 3.5, name: 'Data rate', text: q => { const r = 10 ** q; return `${r < 0.995 ? `${(1000 * r).toFixed(0)} Mbit/s` : `${r.toFixed(r < 9.95 ? 1 : 0).replace('.0', '')} Gbit/s`}` } },
  make(s, c) {
    const k = kit(s), nx = 351, ny = 36, LO = -30, H = 3, q0 = Math.log10(0.48), q1 = Math.log10(20), X = (f: number) => -4.9 + 1.4 * f, Y = (q: number) => -2.4 + 4.8 * (q - q0) / (q1 - q0), Z = (dB: number) => 0.04 + H * (Math.max(LO, dB) - LO) / -LO
    // The part in front of the chosen data rate is cut away, so that its spectrum is the front face.
    const f = k.surface(nx, ny, c.plate, { flat: true }), face = k.surface(nx, 2, c.plate, { flat: true, opacity: 0.8 }), ramp = k.ramp(c.plate, calm(c)), fill = ramp(0.45); let drawn = NaN
    const six = !ask, line = k.wire(350, c.current, 0.06), dots = k.balls(six ? 3 : 2, c.ink, 0.15), bands: [number, number, string, number][] = [[2.4, 2.4835, '2.4 GHz', 2.44], [5.15, 5.85, '5 GHz', six ? 5.3 : 5.5]]
    if (six) bands.push([5.925, 6.425, '6 GHz', 6.42])
    for (const [a, b] of bands) k.glass(X(b) - X(a), 5, H + 0.35, c.f, (X(a) + X(b)) / 2, 0, (H + 0.35) / 2, 0.24)
    k.wire(1, c.ink, 0.03)([[X(0), -2.5, 0], [X(7), -2.5, 0]]); k.wire(1, c.ink, 0.03)([[X(0), -2.5, 0], [X(0), -2.5, Z(0)]])
    for (let i = 1; i <= 7; i++) k.wire(1, c.ink, 0.03)([[X(i), -2.5, 0], [X(i), -2.68, 0]])
    return ({ p, dial: q }) => {
      const r = 10 ** q, y = Y(q), F = six ? [2.45, 5.5, 6.2] : [2.45, 5.5], v = F.map(x => level(x, r)), on = ask ? p[0] : 1
      if (q !== drawn) {
        drawn = q
        for (let i = 0; i < nx; i++) {
          const F = 7 * i / (nx - 1)
          for (let j = 0; j < ny; j++) { const u = q + (q1 - q) * j / (ny - 1), z = level(F, 10 ** u); f.set(i, j, X(F), Y(u), Z(z), ramp(0.08 + 0.55 * Math.max(0, 1 - z / LO))) }
          face.set(i, 0, X(F), y, 0, fill); face.set(i, 1, X(F), y, Z(level(F, r)), fill)
        }
        f.done(); face.done()
      }
      line(Array.from({ length: 351 }, (_, i): P3 => [X(i / 50), y, Z(level(i / 50, r)) + 0.03])); F.forEach((x, i) => dots.set(i, X(x), y, Z(v[i]) + 0.04)); dots.done()
      const { L, put } = k.labels()
      bands.forEach(([, , t, x]) => put(X(x), 2.5, H + 0.72, t, 1, { c: 'var(--accent-text)' }))
      // With three bands, the level at 5.5 GHz stands to the left of its dot, above the null or below the curve, and the one at 6.2 GHz below the curve.
      F.forEach((x, i) => { const [u, w] = six && i === 1 ? [4.95, Z(-11.5)] : six && i === 2 ? [6.8, Math.max(0.4, Z(v[2]) - 0.6)] : [x + 0.68, Math.max(0.5, Z(v[i]) + (Z(v[i]) < 1.2 ? 0.5 : -0.5))]; put(X(u), y, w, on > 0.5 ? `${minus(v[i])} dB` : '?', 1, { big: true }) })
      for (const i of [1, 3, 5, 7]) put(X(i), -3.1, 0, i === 7 ? '7 GHz' : `${i}`, 1)
      put(X(0) - 0.55, -2.5, Z(0), '0 dB', on); put(X(0) - 0.75, -2.5, Z(-15), '−15 dB', on)
      return L
    }
  },
})
const spectrum = spectrumOf([0.5], [5, 5], true, [
    ['figures3d/tutorial4/spectrum-0.webp', 'figures3d/tutorial4/spectrum-0-dark.webp'],
    ['figures3d/tutorial4/spectrum-1.webp', 'figures3d/tutorial4/spectrum-1-dark.webp'],
])
const rate = spectrumOf([0.1], [5, 10], false, [
    ['figures3d/tutorial4/rate-0.webp', 'figures3d/tutorial4/rate-0-dark.webp'],
    ['figures3d/tutorial4/rate-1.webp', 'figures3d/tutorial4/rate-1-dark.webp'],
])

// ---- The channel of a receiver ------------------------------------------------------------------------------------------
// Signal -60 dBm and noise -75 dBm in the channel, the numbers of Problems 2 and 4. The noise moves by about 1 dB, as on a spectrum analyser.
const options: Figure = {
  stills: [
    ['figures3d/tutorial4/options-0.webp', 'figures3d/tutorial4/options-0-dark.webp'],
    ['figures3d/tutorial4/options-1.webp', 'figures3d/tutorial4/options-1-dark.webp'],
    ['figures3d/tutorial4/options-2.webp', 'figures3d/tutorial4/options-2-dark.webp'],
    ['figures3d/tutorial4/options-3.webp', 'figures3d/tutorial4/options-3-dark.webp'],
  ],
  tiles: [space(9.4, 4.4)], view: { tilt: 0.4, turn: 0.26, head: 3.4 }, seconds: [1.6, 1.6, 1.8], t0: 1, paper: 3,
  make(s, c) {
    const k = kit(s), nx = 121, ny = 41, W = 8.4, D = 3.6, B = 1.3, Z = (dBm: number) => 0.05 + 0.072 * (dBm + 100), f = k.surface(nx, ny, calm(c)), sig = k.glass(2 * B, D, 1, c.f, 0, 0, 0.5, 0.34), rim = k.wire(4, c.f, 0.04), gap = s.arrows(2, c.ink, 0.07, s.scene)
    k.box(W + 0.4, D + 0.4, 0.08, c.plate, 0, 0, -0.04)
    // Slow waves in many directions add up to a smooth noise surface that keeps moving.
    const waves = Array.from({ length: 14 }, (_, i) => { const a = 2.4 * i, w = 1.3 + 0.42 * i; return [w * Math.cos(a), w * Math.sin(a), 1.7 * i, 0.5 + 0.13 * (i % 5)] })
    return ({ p, t }) => {
      const cut = ease(p[0]) * (1 - ease(p[1], 0, 0.35)), gain = 12 * ease(p[1], 0.35, 1) * (1 - ease(p[2], 0, 0.4)), away = 20 * ease(p[2], 0.4, 1), noise = -75 + gain - away, signal = -60 + gain
      for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) {
        const x = W * (i / (nx - 1) - 0.5), y = D * (j / (ny - 1) - 0.5), stop = cut * ease(Math.abs(x), B - 0.05, B + 0.45); let v = 0
        for (const [a, b, o, w] of waves) v += Math.sin(a * x + b * y + o + w * t)
        f.set(i, j, x, y, Z(noise + 0.42 * v) * (1 - stop) + 0.03 * stop)
      }
      f.done()
      const h = Z(signal), w = Z(noise), y = -D / 2; sig.scale.z = h; sig.position.z = h / 2; rim([[-B, y, h], [B, y, h], [B, D / 2, h], [-B, D / 2, h], [-B, y, h]])
      const mid = (h + w) / 2, len = (h - w) / 2 - 0.04; gap.set(0, 0, y - 0.25, (mid + h) / 2, 0, 0, 1, len); gap.set(1, 0, y - 0.25, (mid + w) / 2, 0, 0, -1, len); gap.done()
      const { L, put } = k.labels()
      put(0, 1.8, h + 0.5, 'Wi-Fi signal', 1, { c: 'var(--accent-text)' }); put(-2.9, y - 0.2, Math.max(0.9, w + 0.45), 'noise', 1 - cut, { c: 'var(--current)' }); put(0.85, y - 0.3, mid, `${(signal - noise).toFixed(0)} dB`, 1, { big: true })
      put(-2.9, y - 0.4, 0.75, 'after the filter', cut, { c: 'var(--current)' }); put(0.3, y - 1.05, 0, 'more gain', ease(p[1], 0.4, 1) * (1 - ease(p[2], 0, 0.3)), { big: true }); put(0.3, y - 1.05, 0, 'sharper filter', cut, { big: true }); put(0.3, y - 1.05, 0, 'drive further away', ease(p[2], 0.4, 1), { big: true })
      return L
    }
  },
}

// ---- A seam of 12 mm between the shell of a connector and the chassis ----------------------------------------------------
/** Shielding in dB of an opening of l mm at 2.45 GHz (wavelength 122.4 mm). */
export const seamLoss = (l: number) => 20 * Math.log10(122.4 / 2 / l)
const seam: Figure = {
  stills: [
    ['figures3d/tutorial4/seam-0.webp', 'figures3d/tutorial4/seam-0-dark.webp'],
    ['figures3d/tutorial4/seam-1.webp', 'figures3d/tutorial4/seam-1-dark.webp'],
    ['figures3d/tutorial4/seam-2.webp', 'figures3d/tutorial4/seam-2-dark.webp'],
  ],
  tiles: [space(9.6, 4.8, 0, -0.2)], view: { tilt: 0.36, turn: 0.42, head: 1.9, foot: -1.9 }, seconds: [0.5, 0.1], t0: 0.4, paper: 2,
  dial: { min: 1, max: 8, step: 1, at: [1, 1, 4], seconds: 2.5, name: 'Number of openings', text: (v, step) => { const n = Math.round(v), l = 12 / n; return `${n === 1 ? '1 opening' : `${n} openings`} of ${l.toFixed(1).replace('.0', '')} mm${step ? `: ${seamLoss(l).toFixed(0)} dB` : ''}` } },
  make(s, c) {
    // The seam lies along x, 0.6 units for 1 mm. The field of each opening is a half sine wave along it, and its reach grows with the length of the opening.
    const k = kit(s), U = 0.6, S = 12 * U, g = 0.16, m = 24, shells = 3, per = 4, E = s.arrows(m * shells * per, c.e, 0.04, s.scene), pins = k.bars(9, c.copper)
    k.box(S + 1.8, 0.14, 1.7, c.plateSide, 0, 0, -g / 2 - 0.85); k.box(S + 1.8, 0.14, 1.7, c.copper, 0, 0, g / 2 + 0.85)
    for (const q of [-1, 1]) k.box(0.9, 0.14, g, c.copper, q * (S / 2 + 0.45), 0, 0)
    return ({ p, t, dial }) => {
      const n = Math.round(dial), l = S / n, osc = Math.cos(TAU * t / 4)
      for (let i = 0; i < 9; i++) pins.set(i, -S / 2 + i * l, 0, -g / 2, i > 0 && i < n ? 0.16 : 0, 0.16, g); pins.done()
      for (let i = 0; i < m; i++) {
        const u = (i + 0.5) / m, x = -S / 2 + S * u, a = Math.sin(PI * ((u * n) % 1)), A = a * l / S
        for (let q = 0; q < shells; q++) {
          const r = 1.75 * A * (q + 1) / shells
          for (let j = 0; j < per; j++) { const th = PI * (j + 0.5) / per, o = (i * shells + q) * per + j; E.set(o, x, -0.07 - r * Math.sin(th), r * Math.cos(th), 0, -Math.cos(th) * Math.sign(osc), -Math.sin(th) * Math.sign(osc), 0.92 * r * PI / per * Math.min(1, 0.25 + Math.abs(osc)), r < 0.03 ? 0 : Math.min(1, 0.4 + r)) }
        }
      }
      E.done()
      const { L, put } = k.labels()
      put(-S / 2 + 0.7, 0, 2.15, 'connector shell', 1); put(-S / 2, 0, -2.15, 'chassis', 1); put(S / 2 - 0.1, 0, 1.0, 'E', 1, { big: true, c: 'var(--e-field)' })
      put(S / 2 - 0.3, -0.1, -1.35, p[0] > 0.5 ? `${seamLoss(12 / n).toFixed(0)} dB` : 'shielding: ?', 1, { big: true })
      return L
    }
  },
}

// ---- Friis: the signal falls by 20 log d ---------------------------------------------------------------------------------
const range: Figure = {
  stills: [
    ['figures3d/tutorial4/range-0.webp', 'figures3d/tutorial4/range-0-dark.webp'],
    ['figures3d/tutorial4/range-1.webp', 'figures3d/tutorial4/range-1-dark.webp'],
  ],
  tiles: [space(10.6, 5.0, 0, 0.9)], view: { tilt: 0.3, turn: 0.16, head: 3.4 }, seconds: [0.1], paper: 1,
  dial: { min: 0, max: 20, step: 0.5, at: [0, 10], seconds: 4, name: 'Reduction of the noise', text: (d, step) => `${d.toFixed(1).replace('.0', '')} dB less noise${step ? `: ${(2 * 10 ** (d / 20)).toFixed(1).replace('.0', '')} to ${(3 * 10 ** (d / 20)).toFixed(1).replace('.0', '')} ft` : ''}` },
  make(s, c) {
    // The receiver is in the middle. Measured with a shielded drive: normal at 2 ft, delayed at 3 ft, so the needed level lies between the signals at these distances.
    const k = kit(s), U = 0.56, far = 9.2, near = 0.75, nr = 61, na = 61, Z = (d: number) => 0.1 + 0.145 * 20 * Math.log10(far / d), hill = k.surface(nr, na, c.plate, { flat: true, opacity: 0.85 }), ramp = k.ramp(c.plate, c.f)
    for (let i = 0; i < nr; i++) for (let j = 0; j < na; j++) { const d = near * (far / near) ** (i / (nr - 1)), a = PI * j / (na - 1); hill.set(i, j, U * d * Math.cos(a), U * d * Math.sin(a), Z(d), ramp(0.12 + 0.7 * Z(d) / Z(near))) }
    hill.done()
    for (const q of [-1, 1]) k.wire(60, c.f, 0.055)(Array.from({ length: 61 }, (_, i): P3 => { const d = near * (far / near) ** (i / 60); return [q * U * d, 0, Z(d)] }))
    k.wire(1, c.ink, 0.03)([[-U * far, 0, 0], [U * far, 0, 0]])
    const slab = k.glass(2 * U * far + 0.3, U * far + 0.3, 1, c.current, 0, (U * far - 0.3) / 2, 0, 0.42), rings = [k.wire(48, c.current, 0.04), k.wire(48, c.current, 0.04)], mice = [2, 3, 6, 8]
    const feet = mice.map(d => k.wire(1, c.ink, 0.02)), dots = k.balls(4, c.ink, 0.13), good = k.balls(4, c.f, 0.2)
    feet.forEach((w, i) => w([[U * mice[i], 0, 0], [U * mice[i], 0, Z(mice[i])]]))
    return ({ dial }) => {
      const f = 10 ** (dial / 20), hi = Z(2 * f), lo = Z(3 * f), a = Math.max(0.02, lo), b = Math.max(0.03, hi)
      slab.scale.z = b - a; slab.position.z = (a + b) / 2
      ;[2 * f, 3 * f].forEach((d, i) => rings[i](d < far ? Array.from({ length: 49 }, (_, j): P3 => [U * d * Math.cos(PI * j / 48), U * d * Math.sin(PI * j / 48), Z(d) + 0.02]) : []))
      mice.forEach((d, i) => { const ok = d <= 2 * f * 1.001; dots.set(i, U * d, 0, Z(d), ok ? 0 : 1); good.set(i, U * d, 0, Z(d), ok ? 1 : 0) }); dots.done(); good.done()
      const { L, put } = k.labels()
      mice.forEach(d => put(U * d, -0.5, 0, `${d}${d === 8 ? ' ft' : ''}`, 1)); put(-1.55, 0, Z(1) + 0.2, 'signal', 1, { c: 'var(--accent-text)' }); put(-3.6, 0, (a + b) / 2, 'needed level', 1, { c: 'var(--current)' }); put(-0.9, -0.5, 0, 'receiver', 1)
      return L
    }
  },
}

export const figures: Record<string, Figure> = { spectrum, rate, options, seam, range }

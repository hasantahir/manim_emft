// The live figures of Lecture 10 (components/Live10.vue):
//   cable     a cable of 1 m from 30 to 450 MHz: its current, and the pattern of its radiation
//   array     the waves of two equal sources half a wavelength apart, and the pattern of the pair
//   signal    signal current of a cable: opposite currents, 1 mm apart, and their waves
//   common    common-mode current: equal currents, and their waves
//   link      a radio link at 2.4 GHz: the area that shares the power grows, the effective area stays the same
import { TAU, ease, hertz, kit, space } from './kit'
import type { Figure, P3 } from './kit'
import { pattern, twoCurrents } from './lecture9'

/** Pattern of a straight wire with the sinusoidal current sin(k(L/2 - |z|)): F(theta), and its integral. L in wavelengths. */
export const wireF = (L: number, th: number) => { const s = Math.sin(th), x = Math.PI * L; return s < 1e-3 ? 0 : (Math.cos(x * Math.cos(th)) - Math.cos(x)) / s }
export function wire(L: number) {
  let sum = 0, top = 0; const n = 400
  for (let i = 1; i < n; i++) { const th = Math.PI * i / n, f = wireF(L, th) ** 2; sum += f * Math.sin(th) * Math.PI / n; top = Math.max(top, f) }
  return { top, D: 2 * top / sum, R: 60 * sum / Math.sin(Math.PI * L) ** 2 }                 // directivity, and radiation resistance at the feed in the middle
}
const cable: Figure = {
  stills: [
    ['figures3d/lecture10/cable-0.webp', 'figures3d/lecture10/cable-0-dark.webp'],
    ['figures3d/lecture10/cable-1.webp', 'figures3d/lecture10/cable-1-dark.webp'],
    ['figures3d/lecture10/cable-2.webp', 'figures3d/lecture10/cable-2-dark.webp'],
  ],
  tiles: [space(9.8, 5.0)], view: { tilt: 0.26, turn: 0.3, head: 2.3, foot: -2.1 }, seconds: [0.1, 0.1], paper: 1,
  dial: { min: Math.log10(30e6), max: Math.log10(450e6), step: 0.005, at: [Math.log10(30e6), Math.log10(150e6), Math.log10(450e6)], seconds: 4.5, name: 'Frequency', text: v => { const L = 10 ** v / 3e8, w = wire(L); return `${hertz(10 ** v)}: ${L.toFixed(2)} λ, D = ${w.D.toFixed(2)}${L < 0.62 ? `, Rᵣ = ${w.R.toFixed(w.R < 9.95 ? 1 : 0)} Ω` : ''}` } },
  make(s, c) {
    const k = kit(s), xa = -3.1, xb = 1.9, H = 2.0, rod = k.wire(1, c.copper, 0.08), n = 21, I = s.arrows(n, c.current, 0.07, s.scene, false), env = k.wire(60, c.current, 0.03), d = pattern(k, c.plate, c.current, c.ink, 97, 49), ax = k.wire(1, c.copper, 0.06)
    rod([[xa, 0, -H], [xa, 0, H]]); ax([[xb, 0, -2.0], [xb, 0, 2.0]])
    return ({ t, dial }) => {
      const L = 10 ** dial / 3e8, i = (z: number) => Math.sin(Math.PI * L * (1 - Math.abs(z) / H)) / Math.min(1, Math.max(Math.sin(Math.min(Math.PI / 2, Math.PI * L)), 0.02)), C = Math.cos(TAU * t / 3.5), w = wire(L), size = 1.45 * w.D / 1.64
      for (let j = 0; j < n; j++) { const z = H * (-1 + 2 * (j + 0.5) / n), a = i(z) * C; I.set(j, xa + 0.55 * a, 0, z, Math.sign(a) || 1, 0, 0, 1.1 * Math.abs(a)) } I.done()
      env(Array.from({ length: 61 }, (_, j): P3 => { const z = H * (-1 + j / 30); return [xa + 1.1 * i(z) * C, 0, z] }))
      d(th => wireF(L, th) ** 2 / w.top, size, ([x, y, z]) => [xb + x, y, z])
      const { L: out, put } = k.labels()
      put(xa, 0, H + 0.4, 'size of the current', 1, { c: 'var(--current)' }); put(xb, 0, H + 0.4, 'power in each direction', 1); put(xa - 1.7, 0, 0, '1 m', 1)
      return out
    }
  },
}

const array: Figure = {
  stills: [
    ['figures3d/lecture10/array-0.webp', 'figures3d/lecture10/array-0-dark.webp'],
    ['figures3d/lecture10/array-1.webp', 'figures3d/lecture10/array-1-dark.webp'],
    ['figures3d/lecture10/array-2.webp', 'figures3d/lecture10/array-2-dark.webp'],
  ],
  tiles: [space(9.4, 9.4)], view: { tilt: 0.72, turn: 0.25, head: 1.6 }, seconds: [1.0, 0.1], t0: 0.6, paper: 1,
  dial: { min: 0, max: 180, step: 1, at: [0, 0, 180], seconds: 4.5, name: 'Phase between the two currents', text: (a, step) => !step ? 'one source: equal in all directions' : `α = ${a.toFixed(0)}°${a < 40 ? ': strongest across the pair' : a > 140 ? ': strongest along the pair' : ''}` },
  make(s, c) {
    const k = kit(s), n = 86, W = 4.6, lam = 1.7, K = TAU / lam, f = k.surface(n, n, c.plate, { flat: true }), ramp = k.ramp(c.plate, c.e), rods = [k.wire(1, c.copper, 0.09), k.wire(1, c.copper, 0.09)], I = s.arrows(2, c.current, 0.14, s.scene), gold = k.wire(120, c.current, 0.06)
    return ({ p, t, dial }) => {
      const b = ease(p[0]), d = lam / 2, h = dial * Math.PI / 360, w = TAU * t / 2.6, xa = d / 2 * b, src = [[xa, h, 1], [-xa, -h, b]]
      for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
        const x = -W + 2 * W * i / (n - 1), y = -W + 2 * W * j / (n - 1); let e = 0
        for (const [q, a, m] of src) { const r = Math.max(0.3, Math.hypot(x - q, y)); e += m * Math.cos(w - K * r + a * b) / Math.sqrt(r) }
        f.set(i, j, x, y, 0.05 + 0.16 * e, ramp(0.5 + 0.42 * e))
      }
      f.done()
      src.forEach(([q, a, m], i) => { const u = Math.cos(w + a * b); rods[i](m > 0.02 ? [[q, 0, 0], [q, 0, 1.25 * m]] : []); I.set(i, q, 0, 1.3, 0, 0, Math.sign(u) || 1, 0.9 * Math.abs(u) * m) }); I.done()
      gold(Array.from({ length: 121 }, (_, j): P3 => { const a = TAU * j / 120, one = 1, two = 4 * Math.cos((K * d * Math.cos(a) + 2 * h) / 2) ** 2, r = 1.05 * (one + (two - one) * b); return [r * Math.cos(a), r * Math.sin(a), 0.75] }))
      const { L, put } = k.labels()
      put(-2.9, 4.7, 0.6, 'power in each direction', 1, { c: 'var(--current)' }); put(4.2, -4.5, 0.3, 'E', 1, { big: true, c: 'var(--e-field)' })
      return L
    }
  },
}

const signal: Figure = twoCurrents(['wire 1', 'wire 2'], false, [0, 0], [
  ['figures3d/lecture10/signal-0.webp', 'figures3d/lecture10/signal-0-dark.webp'],
  ['figures3d/lecture10/signal-1.webp', 'figures3d/lecture10/signal-1-dark.webp'],
])
const common: Figure = twoCurrents(['wire 1', 'wire 2'], true, [0, 0], [
  ['figures3d/lecture10/common-0.webp', 'figures3d/lecture10/common-0-dark.webp'],
  ['figures3d/lecture10/common-1.webp', 'figures3d/lecture10/common-1-dark.webp'],
])

const link: Figure = {
  stills: [
    ['figures3d/lecture10/link-0.webp', 'figures3d/lecture10/link-0-dark.webp'],
    ['figures3d/lecture10/link-1.webp', 'figures3d/lecture10/link-1-dark.webp'],
    ['figures3d/lecture10/link-2.webp', 'figures3d/lecture10/link-2-dark.webp'],
  ],
  tiles: [space(10.6, 4.2, -0.2)], view: { tilt: 0.28, turn: -0.5, head: 2.3, foot: -2.2 }, seconds: [0.1, 0.1], t0: 0.5, paper: 2,
  dial: { min: 2, max: 30, step: 0.1, at: [5, 10, 20], seconds: 3.5, name: 'Distance', text: r => { const l = 20 * Math.log10(4 * Math.PI * r / 0.125); return `${r.toFixed(0)} m: path loss ${l.toFixed(0)} dB, received ${(10 - l).toFixed(0).replace('-', '−')} dBm` } },
  make(s, c) {
    const k = kit(s), x0 = -5, m = 0.3, cell = 0.8, half = (r: number) => cell / 2 * r / 5, X = (r: number) => x0 + m * r, src = k.balls(1, c.plus, 0.2), edge = [0, 1, 2, 3].map(() => k.wire(1, c.f, 0.022)), rim = k.wire(4, c.ink, 0.045)
    const lines = Array.from({ length: 28 }, () => k.wire(1, c.ink, 0.016)), sheet = k.box(0.02, 1, 1, c.plate, 0, 0, 0), get = k.box(0.06, cell, cell, c.current, 0, 0, 0), front = [0, 1, 2, 3, 4, 5].map(() => k.wire(4, c.e, 0.03))
    const ring = (x: number, h: number): P3[] => [[x, -h, -h], [x, h, -h], [x, h, h], [x, -h, h], [x, -h, -h]]
    src.set(0, x0, 0, 0); src.done()
    return ({ t, dial }) => {
      const x = X(dial), h = half(dial)
      edge.forEach((w, i) => { const a = i < 2 ? -h : h, b = i % 2 ? h : -h; w([[x0, 0, 0], [x, a, b]]) }); rim(ring(x, h)); sheet.position.x = x + 0.02; sheet.scale.set(1, 2 * h, 2 * h)
      const side = Math.min(cell, 2 * h), y0 = -h + cell * Math.max(0, Math.floor(h / cell - 0.499)) + side / 2      // the cell of the receiver
      get.position.set(x - 0.02, y0, y0); get.scale.set(1, side / cell, side / cell)
      let q = 0
      for (let y = -h + cell; y < h - 0.01 && q < 14; y += cell) { lines[2 * q]([[x - 0.02, y, -h], [x - 0.02, y, h]]); lines[2 * q + 1]([[x - 0.02, -h, y], [x - 0.02, h, y]]); q++ }
      for (let i = 2 * q; i < 28; i++) lines[i]([])
      front.forEach((w, i) => { const r = 5 * ((i + t * 0.8) % 6) + 0.6; w(r < dial - 0.2 ? ring(X(r), half(r)) : []) })
      const { L, put } = k.labels()
      put(x0 + 0.1, 0, 0.6, '10 dBm', 1, { c: 'var(--current)' }); put(x + 0.1, 0, h + 0.4, Math.abs(dial - 5) < 0.06 ? 'area at 5 m' : `${(dial * dial / 25).toFixed(dial < 7.9 ? 1 : 0).replace('.0', '')} times the area at 5 m`, 1); put(x - 0.1, y0, y0 - 0.05, 'Aₑ', 1, { big: true })
      return L
    }
  },
}

export const figures: Record<string, Figure> = { cable, array, signal, common, link }

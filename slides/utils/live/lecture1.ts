// The live figure of Lecture 1 (components/Live1.vue).
//   harmonics   a 10 MHz square wave between -1 and 1 V, and its harmonics 4 / (n pi) with n = 1, 3, 5 ...
import { TAU, ease, kit, plate } from './kit'
import type { Figure, P3 } from './kit'

const COUNT = 8                                                         // harmonics 1 to 15
const harmonics: Figure = {
  stills: [
    ['figures3d/lecture1/harmonics-0.webp', 'figures3d/lecture1/harmonics-0-dark.webp'],
    ['figures3d/lecture1/harmonics-1.webp', 'figures3d/lecture1/harmonics-1-dark.webp'],
    ['figures3d/lecture1/harmonics-2.webp', 'figures3d/lecture1/harmonics-2-dark.webp'],
  ],
  // Time runs along x, frequency along y (into the picture), and the voltage points up.
  tiles: [plate(9.6, 7.0)], view: { tilt: 0.4, turn: 0.36, head: 3.1 }, seconds: [2.2, 2.4], t0: 0, paper: 2,
  dial: { min: 1, max: COUNT, step: 0.02, at: [COUNT, 1, COUNT], seconds: 4, name: 'Harmonics in the sum', text: v => `sum up to ${(2 * Math.round(v) - 1) * 10} MHz` },
  make(s, c) {
    const k = kit(s), n = 150, w = 7.6, x0 = -4.3, zc = 1.6, A = 1.15, y0 = -3.0, dy = 0.76
    const sum = k.wire(n, c.ink, 0.05), waves = Array.from({ length: COUNT }, (_, i) => k.wire(n, i === 1 ? c.current : c.f, 0.032))
    const bars = Array.from({ length: COUNT }, (_, i) => k.box(0.28, 0.28, 1, i === 1 ? c.current : c.f, x0 + w + 0.75, y0 + (i + 1) * dy, 0))
    const line = k.wire(1, c.plateSide, 0.03); line([[x0 + w + 0.75, y0, 0.03], [x0 + w + 0.75, y0 + (COUNT + 0.4) * dy, 0.03]])
    return ({ p, t, dial }) => {
      const out = ease(p[0]), turned = ease(p[1]), phase = t * 0.35
      s.look(0.4 + 0.12 * turned, 0.36 + 0.76 * turned)
      const part = (i: number) => Math.min(1, Math.max(0, dial - i))        // how much of harmonic i is in the sum
      const wave = (i: number, u: number) => 4 / (Math.PI * (2 * i + 1)) * Math.sin(TAU * (2 * i + 1) * (2 * u - phase))
      const pts = (f: (u: number) => number, y: number) => Array.from({ length: n + 1 }, (_, j): P3 => [x0 + w * j / n, y, zc + A * f(j / n)])
      const full = p[0] === 0
      sum(pts(u => full ? Math.max(-1, Math.min(1, 60 * Math.sin(TAU * (2 * u - phase)))) : Array.from({ length: COUNT }, (_, i) => part(i) * wave(i, u)).reduce((a, b) => a + b, 0), y0))
      waves.forEach((f, i) => f(out > 0.01 ? pts(u => wave(i, u) * out, y0 + (i + 1) * dy * out) : []))
      bars.forEach((b, i) => { const h = 4 / (Math.PI * (2 * i + 1)) * 1.9 * out * part(i); b.visible = h > 0.01; b.scale.z = h; b.position.z = h / 2 })
      const { L, put } = k.labels(), xe = x0 + w + 0.75
      put(x0 + 0.9, y0, zc + A + 0.62, full ? '10 MHz clock' : 'sum', 1 - 0.4 * turned)
      ;[0, 1, 2, 7].forEach(i => put(xe + 0.75, y0 + (i + 1) * dy - 0.12, 0, `${(2 * i + 1) * 10}${i === 7 ? ' MHz' : ''}`, out * turned, i === 1 ? { c: 'var(--current)' } : {}))
      put(xe, y0 + dy, 4 / Math.PI * 1.9 + 0.35, '1.27 V', out * turned * part(0)); put(xe + 0.1, y0 + 2 * dy, 4 / Math.PI / 3 * 1.9 + 0.35, '0.42 V', out * turned * part(1), { c: 'var(--current)' })
      return L
    }
  },
}

export const figures: Record<string, Figure> = { harmonics }

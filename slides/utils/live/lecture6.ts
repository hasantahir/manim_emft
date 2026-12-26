// The live figures of Lecture 6 (components/Live6.vue):
//   reflect  a plane wave at the boundary of two media, for eta2 / eta1 from 0 (metal) to 2
//   shield   the level of E on its way through 1 mm of aluminium, from 100 Hz to 30 MHz
//   slot     the current of a metal wall round a slot (exact for a slot that is short compared with the wavelength),
//            and the electric field across the slot, at 1 GHz
import { TAU, ease, hertz, kit, planeWave, plate, space } from './kit'
import type { Figure, P3 } from './kit'
import { skinDepth } from './lecture5'

const sign = (v: number) => v < 0 ? -1 : 1

export const gamma = (r: number) => (r - 1) / (r + 1)
const signed = (v: number) => `${v < -0.005 ? '−' : ''}${Math.abs(v).toFixed(2)}`
const reflect: Figure = {
  stills: [
    ['figures3d/lecture6/reflect-0.webp', 'figures3d/lecture6/reflect-0-dark.webp'],
    ['figures3d/lecture6/reflect-1.webp', 'figures3d/lecture6/reflect-1-dark.webp'],
    ['figures3d/lecture6/reflect-2.webp', 'figures3d/lecture6/reflect-2-dark.webp'],
    ['figures3d/lecture6/reflect-3.webp', 'figures3d/lecture6/reflect-3-dark.webp'],
  ],
  tiles: [space(10.4, 4.4)], view: { tilt: 0.62, turn: 0.18, head: 1.6, foot: -1.6 }, seconds: [0.1, 0.1, 1.4], t0: 0.35, paper: 1,
  dial: { min: 0, max: 2, step: 0.01, at: [1, 180 / 377, 0, 0], seconds: 3.5, name: 'Ratio of the impedances', text: r => `η₂/η₁ = ${r.toFixed(2)}: Γ = ${signed(gamma(r))}, reflected power ${(100 * gamma(r) ** 2).toFixed(0)}%` },
  make(s, c) {
    const k = kit(s), o = { n: 34, x0: -5, len: 5, h: false, r: 0.034 }, inc = planeWave(s, c, { ...o, y: 1.3 }), ref = planeWave(s, c, { ...o, y: -1.3 }), sum = planeWave(s, c, { ...o, r: 0.045 }), tra = planeWave(s, c, { n: 60, x0: 0, len: 5, h: false, r: 0.034 })
    const block = k.glass(5, 4.2, 2.6, c.glass, 2.5, 0, 0, 0.2), face = k.glass(0.05, 4.2, 2.6, c.ink, 0, 0, 0, 0.25), way = s.arrows(3, c.ink, 0.06, s.scene)
    return ({ p, t, dial }) => {
      const g = gamma(dial), K = TAU / 3.6, w = TAU * t / 4.5, u = ease(p[2]), A = 0.75, near = 1 - ease(u, 0, 0.6), k2 = K / Math.max(dial, 0.03)
      const i = (x: number) => A * Math.cos(K * x - w), q = (x: number) => A * g * Math.cos(K * x + w)
      inc(x => i(x) * near, undefined, near > 0.02); ref(x => q(x) * near, undefined, near > 0.02 && Math.abs(g) > 0.01); sum(x => (i(x) + q(x)) * ease(u, 0.4, 1), undefined, u > 0.4)
      tra(x => dial < 0.03 ? 0 : A * (1 + g) * Math.cos(k2 * x - w), undefined, dial > 0.03)
      ;(block.material as any).opacity = 0.2 + 0.5 * ease(1 - dial, 0.75, 1); face.visible = true
      way.set(0, -4.3, 1.3, 1.25, 1, 0, 0, 0.9 * near); way.set(1, -4.3, -1.3, -1.15, -1, 0, 0, Math.abs(g) > 0.02 ? 0.9 * near : 0); way.set(2, 4.3, 0, 1.1, 1, 0, 0, dial > 0.03 ? 0.9 : 0); way.done()
      const { L, put } = k.labels()
      put(-2.9, 1.3, 1.4, 'incident', near); put(-2.9, -1.3, -1.25, 'reflected', Math.abs(g) > 0.02 ? near : 0); put(2.6, 0, 1.55, dial < 0.03 ? 'metal' : 'transmitted', 1); put(-2.6, 0, 1.75, 'total: a standing wave', ease(u, 0.5, 1))
      return L
    }
  },
}

const AL = 3.5e7
/** Reflection and absorption loss in dB of 1 mm of aluminium for a plane wave. */
export function losses(f: number) { const d = skinDepth(f) / 1000, z = Math.SQRT2 / (AL * d); return { R: 20 * Math.log10(376.7 / (4 * z)), A: 8.686 * 1e-3 / d } }
const shield: Figure = {
  stills: [
    ['figures3d/lecture6/shield-0.webp', 'figures3d/lecture6/shield-0-dark.webp'],
    ['figures3d/lecture6/shield-1.webp', 'figures3d/lecture6/shield-1-dark.webp'],
    ['figures3d/lecture6/shield-2.webp', 'figures3d/lecture6/shield-2-dark.webp'],
    ['figures3d/lecture6/shield-3.webp', 'figures3d/lecture6/shield-3-dark.webp'],
  ],
  tiles: [plate(10.4, 3.0)], view: { tilt: 0.24, head: 4.9 }, seconds: [0.8, 0.8, 0.1], paper: 3,
  dial: { min: 2, max: Math.log10(3e7), step: 0.01, at: [6, 6, 6, Math.log10(3e7)], seconds: 4, name: 'Frequency', text: v => { const l = losses(10 ** v); return `${hertz(10 ** v)}: R + A = ${(l.R + l.A).toFixed(0)} dB` } },
  make(s, c) {
    const k = kit(s), top = 4.4, dB = 4.2 / 655, wide = 1.6, line = k.wire(5, c.e, 0.075), ground = k.wire(1, c.plateSide, 0.03), R = s.arrows(1, c.ink, 0.05, s.scene, false), A = s.arrows(1, c.ink, 0.05, s.scene, false)
    k.glass(2 * wide, 2.4, 4.7, c.glass, 0, 0, 2.38, 0.26)
    ground([[-5, 0, 0.05], [5, 0, 0.05]])
    return ({ p, dial }) => {
      const l = losses(10 ** dial), a = ease(p[0]), b = ease(p[1]), z1 = top - l.R * dB * a, z2 = z1 - l.A * dB * b
      line(a > 0.01 ? [[-4.9, 0, top], [-wide, 0, top], [-wide, 0, z1], ...(b > 0.01 ? [[wide, 0, z2], [4.9, 0, z2]] as P3[] : [])] : [[-4.9, 0, top], [-wide, 0, top]])
      R.set(0, -wide - 0.55, 0, (top + z1) / 2, 0, 0, -1, (top - z1) * 0.92); R.done(); A.set(0, wide + 0.55, 0, (z1 + z2) / 2, 0, 0, -1, b > 0.5 ? Math.max(0, (z1 - z2) * 0.95) : 0); A.done()
      const { L, put } = k.labels()
      put(-3.6, 0, top + 0.35, 'level of E', 1, { c: 'var(--e-field)' }); put(0, -1.2, -0.05, '1 mm of aluminium', 1)
      put(-wide - 2.0, 0, (top + z1) / 2, `R = ${l.R.toFixed(0)} dB`, a > 0.6 ? 1 : 0, { big: true })
      put(wide + 1.75, 0, Math.max(0.5, (z1 + z2) / 2 + (z1 - z2 < 0.7 ? 0.45 : 0)), `A = ${l.A < 9.95 ? l.A.toFixed(1) : l.A.toFixed(0)} dB`, b > 0.6 ? 1 : 0, { big: true })
      return L
    }
  },
}

const LAM = 30                                                          // cm, at 1 GHz
/** Current density round a slot from -a to a on the x axis, for a density 1 along y far away: the derivative of sqrt(z^2 - a^2). */
export function aroundSlot(x: number, y: number, a: number): [number, number] {
  // z / sqrt(z^2 - a^2), with the root that goes to z far away
  const re = x * x - y * y - a * a, im = 2 * x * y, m = Math.sqrt(Math.hypot(re, im)), f = Math.atan2(im, re) / 2
  let u = m * Math.cos(f), v = m * Math.sin(f)
  if (u * x + v * y < 0) { u = -u; v = -v }
  const n = Math.max(1e-6, u * u + v * v), p = (x * u + y * v) / n, q = (y * u - x * v) / n
  return [q, p]
}
const slot: Figure = {
  stills: [
    ['figures3d/lecture6/slot-0.webp', 'figures3d/lecture6/slot-0-dark.webp'],
    ['figures3d/lecture6/slot-1.webp', 'figures3d/lecture6/slot-1-dark.webp'],
    ['figures3d/lecture6/slot-2.webp', 'figures3d/lecture6/slot-2-dark.webp'],
  ],
  tiles: [plate(10, 6.2)], view: { tilt: 0.6, turn: 0.4, head: 2.0 }, seconds: [0.1, 0.1], t0: 0.4, paper: 1,
  dial: { min: 1, max: 15, step: 0.1, at: [1, 10, 15], seconds: 4, name: 'Length of the slot', text: v => `slot of ${v.toFixed(v < 9.95 && v % 1 > 0.05 ? 1 : 0)} cm at 1 GHz: shielding ${Math.max(0, 20 * Math.log10(LAM / 2 / v)).toFixed(1)} dB` },
  make(s, c) {
    const k = kit(s), cm = 0.54, pts: [number, number][] = []
    for (let i = 0; i < 19; i++) for (let j = 0; j < 12; j++) pts.push([-4.5 + 0.5 * i, -2.75 + 0.5 * j])
    const J = s.arrows(pts.length, c.current, 0.034, s.scene), E = s.arrows(15, c.e, 0.05, s.scene), gap = k.box(1, 0.2, 0.05, '#05070F', 0, 0, 0.02), arcs = Array.from({ length: 9 }, () => k.wire(20, c.e, 0.032))
    return ({ t, dial }) => {
      const a = dial * cm / 2, leak = Math.min(1, 2 * dial / LAM), osc = Math.cos(TAU * t / 4)
      gap.scale.x = 2 * a
      pts.forEach(([x, y], i) => { const [u, v] = aroundSlot(x, y, a), l = Math.hypot(u, v); J.set(i, x, y, 0.1, u * sign(osc), v * sign(osc), 0, Math.min(0.62, 0.4 * l) * Math.abs(osc)) }); J.done()
      for (let i = 0; i < 15; i++) { const x = a * (-1 + 2 * (i + 0.5) / 15), e = Math.sqrt(1 - (x / a) ** 2) * leak * osc; E.set(i, x, 0, 0.16, 0, sign(e), 0, i % (dial < 4 ? 5 : 1) ? 0 : Math.abs(e) * 0.8) } E.done()
      arcs.forEach((w, i) => { const x = [-0.55, 0, 0.55][i % 3] * a, r = 0.45 + 0.45 * Math.floor(i / 3), h = leak * Math.abs(osc) * Math.cos(Math.PI * x / a / 2); w(h > 0.12 + 0.17 * Math.floor(i / 3) ? Array.from({ length: 21 }, (_, j): P3 => [x, -r * Math.cos(Math.PI * j / 20), 0.05 + r * Math.sin(Math.PI * j / 20)]) : []) })
      const { L, put } = k.labels()
      put(-2.6, -3.7, 0, 'current in the wall', 1, { c: 'var(--current)' }); put(0, 0, 1.75, 'E', leak > 0.3 ? 1 : 0, { big: true, c: 'var(--e-field)' })
      return L
    }
  },
}

export const figures: Record<string, Figure> = { reflect, shield, slot }

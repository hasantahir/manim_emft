// The live figures of Lecture 5 (components/Live5.vue):
//   lossy    a plane wave at 2.4 GHz that enters a medium with the permittivity of muscle and a conductivity from 0 to 3 S/m
//   neper    the same wave in muscle, and its level at a depth that the lecturer sets
//   tangent  conduction and displacement current as phasors; the angle between them and their sum is the loss angle
//   tube     a magnet that falls through a plastic tube and through a copper tube, with the induced ring currents
//   skin     the current in 1 mm of aluminium from 50 Hz to 30 MHz
import { TAU, hertz, kit, planeWave, plate, space } from './kit'
import type { Figure, P3 } from './kit'

const E0 = 8.8541878e-12, MU0 = 4e-7 * Math.PI
/** Attenuation constant (Np/m), phase constant (rad/m) and the angle of the impedance (rad). */
export function medium(f: number, er: number, sigma: number) {
  const w = TAU * f, e = er * E0, q = sigma / (w * e), k = w * Math.sqrt(MU0 * e / 2), r = Math.sqrt(1 + q * q)
  return { alpha: k * Math.sqrt(r - 1), beta: k * Math.sqrt(r + 1), angle: Math.atan(q) / 2, q }
}
const F = 2.4e9, ER = 53, MUSCLE = 1.7
const sign = (v: number) => v < 0 ? -1 : 1

const lossy: Figure = {
  stills: [
    ['figures3d/lecture5/lossy-0.webp', 'figures3d/lecture5/lossy-0-dark.webp'],
    ['figures3d/lecture5/lossy-1.webp', 'figures3d/lecture5/lossy-1-dark.webp'],
    ['figures3d/lecture5/lossy-2.webp', 'figures3d/lecture5/lossy-2-dark.webp'],
    ['figures3d/lecture5/lossy-3.webp', 'figures3d/lecture5/lossy-3-dark.webp'],
    ['figures3d/lecture5/lossy-4.webp', 'figures3d/lecture5/lossy-4-dark.webp'],
  ],
  tiles: [space(10, 3.4)], view: { tilt: 0.5, turn: 0.3, head: 1.9, foot: -1.5 }, seconds: [0.1, 0.1, 0.6, 0.1], t0: 0.5, paper: 4,
  dial: { min: 0, max: 3, step: 0.02, at: [0, MUSCLE], seconds: 4, name: 'Conductivity', text: v => { const m = medium(F, ER, v); return `σ = ${v.toFixed(1)} S/m: ${(8.686 * m.alpha * 0.05).toFixed(0)} dB in 5 cm` } },
  make(s, c) {
    const k = kit(s), x0 = -3.4, len = 8, cm = 1.6, wave = planeWave(s, c, { n: 60, x0, len, r: 0.032 })      // 1.6 units for 1 cm
    k.glass(len, 3.0, 2.9, c.glass, x0 + len / 2, 0, 0, 0.13)
    const env = [k.wire(50, c.ink, 0.022), k.wire(50, c.ink, 0.022)], mark = k.wire(4, c.ink, 0.045)
    return ({ p, t, dial }) => {
      const m = medium(F, ER, dial), a = m.alpha / 100 / cm, b = m.beta / 100 / cm, A = 1.25, w = TAU * t / 4.5
      wave(x => A * Math.exp(-a * (x - x0)) * Math.cos(b * (x - x0) - w), x => 0.95 * A * Math.exp(-a * (x - x0)) * Math.cos(b * (x - x0) - w + m.angle))
      env.forEach((e, i) => e(p[2] > 0.02 ? Array.from({ length: 51 }, (_, j): P3 => { const x = x0 + len * j / 50; return [x, 0, (i ? -1 : 1) * A * Math.exp(-a * (x - x0))] }) : []))
      const xm = x0 + 1 / Math.max(a, 1e-6), on = xm < x0 + len - 0.1 && p[2] > 0.5
      mark(on ? [[xm, 1.3, -1.35], [xm, -1.3, -1.35], [xm, -1.3, 1.35], [xm, 1.3, 1.35], [xm, 1.3, -1.35]] : [])
      const { L, put } = k.labels()
      put(x0 - 0.35, 0, 1.3, 'E', 1, { big: true, c: 'var(--e-field)' }); put(x0 - 0.3, -1.25, 0, 'H', 1, { big: true, c: 'var(--h-field)' })
      put(xm, 0, 2.0, '1/α: 37%', on ? 1 : 0)
      return L
    }
  },
}

/** A wave that enters a lossy medium (alpha and beta in 1/m), with a frame at the depth of the dial, in cm. `ask`: the text gives the depth and the loss only after the first click. */
export const depth = ({ alpha, beta, far, at, stills, ask = false }: { alpha: number, beta: number, far: number, at: number[], stills: [string, string][], ask?: boolean }): Figure => ({
  stills, tiles: [plate(10.4, 3.0)], view: { tilt: 0.34, head: 3.4 }, seconds: [0.1], t0: 0.3, paper: 1,
  dial: { min: 0, max: far, step: 0.05, at, seconds: 5, name: 'Depth', pick: false, text: (v, step) => { const n = alpha * v / 100; return ask && !step ? 'At which depth?' : `${v.toFixed(1)} cm: ${n.toFixed(1)} Np = ${(8.686 * n).toFixed(0)} dB` } },
  make(s, c) {
    const k = kit(s), x0 = -4.7, cm = 9.4 / far, zc = 1.45, A = 1.3, a = alpha / 100 / cm, b = beta / 100 / cm, wave = planeWave(s, c, { n: 90, x0, len: 9.4, z: zc, h: false, r: 0.028 })
    k.glass(9.4, 2.4, 2.75, c.glass, 0, 0, 1.42, 0.12)
    for (const q of [-1, 1]) k.wire(60, c.ink, 0.022)(Array.from({ length: 61 }, (_, j): P3 => { const x = 9.4 * j / 60; return [x0 + x, 0, zc + q * A * Math.exp(-a * x)] }))
    const pane = k.glass(0.04, 2.4, 2.75, c.current, 0, 0, 1.42, 0.45), bar = k.box(0.16, 0.16, 1, c.current, 0, -1.2, 0)
    return ({ t, dial }) => {
      wave(x => A * Math.exp(-a * (x - x0)) * Math.cos(b * (x - x0) - TAU * t / 4.5))
      const x = x0 + dial * cm, h = Math.max(0.02, 2.6 * Math.exp(-a * (x - x0))), left = 100 * Math.exp(-a * (x - x0))
      pane.position.x = x; bar.position.set(x, -1.2, h / 2 + 0.03); bar.scale.z = h
      const { L, put } = k.labels()
      put(Math.max(-3.6, Math.min(3.4, x)), 0, 3.35, `${left.toFixed(left < 9.95 ? 1 : 0)}% of the field`, 1, { big: true })
      return L
    }
  },
})
const muscle = medium(F, ER, MUSCLE)
const neper: Figure = depth({ alpha: muscle.alpha, beta: muscle.beta, far: 10, at: [100 / muscle.alpha, 10], stills: [
  ['figures3d/lecture5/neper-0.webp', 'figures3d/lecture5/neper-0-dark.webp'],
  ['figures3d/lecture5/neper-1.webp', 'figures3d/lecture5/neper-1-dark.webp'],
] })

const tangent: Figure = {
  stills: [
    ['figures3d/lecture5/tangent-0.webp', 'figures3d/lecture5/tangent-0-dark.webp'],
    ['figures3d/lecture5/tangent-1.webp', 'figures3d/lecture5/tangent-1-dark.webp'],
    ['figures3d/lecture5/tangent-2.webp', 'figures3d/lecture5/tangent-2-dark.webp'],
  ],
  tiles: [plate(7.4, 6.2)], view: { tilt: 1.0, head: 0.6 }, seconds: [0.1, 0.1], paper: 1,
  dial: { min: -3, max: 3, step: 0.02, at: [-2.7, Math.log10(0.24), 2.6], seconds: 4, name: 'Loss tangent', text: v => { const q = 10 ** v; return `${q < 0.0095 ? q.toFixed(3) : q < 9.5 ? q.toFixed(2) : q.toFixed(0)}: ${q < 0.01 ? 'good dielectric' : q > 100 ? 'good conductor' : 'general lossy medium'}` } },
  make(s, c) {
    const k = kit(s), J = s.arrows(2, c.current, 0.12, s.scene), T = s.arrows(1, c.ink, 0.085, s.scene), E = s.arrows(1, c.e, 0.085, s.scene), edge = k.wire(2, c.plateSide, 0.03), arc = k.wire(24, c.ink, 0.035)
    const o: [number, number] = [-2.3, -2.2], R = 4.3
    return ({ dial }) => {
      const q = 10 ** dial, a = Math.atan(q), jc = R * Math.sin(a), jd = R * Math.cos(a)            // the sum has a constant length
      J.set(0, o[0] + jc / 2, o[1], 0.2, 1, 0, 0, jc); J.set(1, o[0], o[1] + jd / 2, 0.2, 0, 1, 0, jd); J.done()
      T.set(0, o[0] + jc / 2, o[1] + jd / 2, 0.24, jc, jd, 0, R); T.done()
      E.set(0, o[0] + 0.9, o[1] - 0.5, 0.2, 1, 0, 0, 1.8); E.done()
      edge([[o[0], o[1] + jd, 0.06], [o[0] + jc, o[1] + jd, 0.06], [o[0] + jc, o[1], 0.06]])
      arc(a > 0.03 ? Array.from({ length: 25 }, (_, i): P3 => { const b = Math.PI / 2 - a * i / 24; return [o[0] + 1.3 * Math.cos(b), o[1] + 1.3 * Math.sin(b), 0.24] }) : [])
      const { L, put } = k.labels()
      put(o[0] + 2.25, o[1] - 0.5, 0.2, 'E', 1, { big: true, c: 'var(--e-field)' })
      put(o[0] + Math.max(1.2, jc) + 0.55, o[1] + (jc < 1 ? 0.35 : 0), 0.2, 'σE', 1, { big: true, c: 'var(--current)' })
      put(o[0] - 0.62, o[1] + Math.max(0.5, jd * 0.75), 0.2, 'ωεE', 1, { big: true, c: 'var(--current)' })
      put(o[0] + 1.75 * Math.sin(a / 2), o[1] + 1.75 * Math.cos(a / 2), 0.3, 'δ', a > 0.12 ? 1 : 0, { big: true })
      put(o[0] + jc / 2 + 0.75 * Math.cos(a) + 0.3, o[1] + jd / 2 - 0.75 * Math.sin(a) * 0.4, 0.3, 'total', a > 0.3 && a < 1.3 ? 1 : 0)
      return L
    }
  },
}

const tube: Figure = {
  stills: [
    ['figures3d/lecture5/tube-0.webp', 'figures3d/lecture5/tube-0-dark.webp'],
    ['figures3d/lecture5/tube-1.webp', 'figures3d/lecture5/tube-1-dark.webp'],
  ],
  tiles: [space(6.4, 1.8)], view: { tilt: 0.24, head: 2.9, foot: -2.7 }, seconds: [0.1], paper: 1,
  make(s, c) {
    const k = kit(s), X = [-1.9, 1.7], R = 0.62, top = 2.35, n = 18
    k.rod(R, 4.7, 'z', c.f, X[0], 0, 0, 0.22, true); k.rod(R, 4.7, 'z', c.copper, X[1], 0, 0, 0.42, true)
    for (const [i, x] of X.entries()) for (const z of [-2.35, 2.35]) k.wire(40, i ? c.copper : c.f, 0.03)(Array.from({ length: 41 }, (_, j): P3 => [x + R * Math.cos(TAU * j / 40), R * Math.sin(TAU * j / 40), z]))
    const mags = X.map(x => [k.rod(0.4, 0.3, 'z', c.h, x, 0, 0), k.rod(0.4, 0.3, 'z', c.plateSide, x, 0, 0)])
    const rings = Array.from({ length: n }, (_, i) => { const m = new s.three.Mesh(new s.three.TorusGeometry(R + 0.02, 0.055, 10, 60), s.mat(c.current)); m.position.set(X[1], 0, -2.2 + 4.4 * i / (n - 1)); s.scene.add(m); return m })
    const way = s.arrows(2, c.current, 0.1, s.scene)
    let t1: number | null = null                                         // the moment of the release
    return ({ p, t }) => {
      if (p[0] === 0) t1 = null
      else if (t1 === null) t1 = p[0] === 1 ? t - 2.6 : t                    // a picture that stands still shows the middle of the fall
      const age = t1 === null ? 0 : (t - t1) % 7.5, fall = Math.min(top - 0.2 + 2.6, 0.5 * 12 * age * age), z = [top - 0.2 - fall, top - 0.2 - Math.min(4.75, Math.max(0, age - 0.1) * 0.85)]
      mags.forEach(([a, b], i) => { a.position.z = z[i] + 0.15; b.position.z = z[i] - 0.15 })
      const moves = age > 0.15 && z[1] > -2.5 ? 1 : 0
      rings.forEach((m) => { const h = (m.position.z - z[1]) / 0.75, i = Math.abs(h) / (1 + h * h) ** 2.5 / 0.286 * moves; m.visible = i > 0.06; m.scale.set(1, 1, 0.3 + 1.6 * i); (m.material as any).opacity = Math.min(1, i * 1.4); (m.material as any).transparent = true })
      ;[1, -1].forEach((q, i) => { const h = z[1] + q * 0.62; way.set(i, X[1], -R - 0.12, h, q, 0, 0, moves && Math.abs(h) < 2.3 ? 0.75 : 0) }); way.done()
      const { L, put } = k.labels()
      put(X[0], 0, 2.75, 'plastic', 1); put(X[1], 0, 2.75, 'copper', 1); put(X[1] - 1.75, 0, z[1], 'eddy currents', moves, { c: 'var(--current)' })
      return L
    }
  },
}

const AL = 3.5e7, THICK = 1                                             // S/m, mm
/** Skin depth in mm, for aluminium if no other conductivity (S/m) is given. */
export const skinDepth = (f: number, sigma = AL) => 1000 / Math.sqrt(Math.PI * f * MU0 * sigma)
const mm = (d: number) => d >= 1 ? `${d.toFixed(d < 9.95 ? 1 : 0).replace('.0', '')} mm` : d >= 0.095 ? `${d.toFixed(2)} mm` : `${(1000 * d).toFixed(0)} μm`
/** The current in 1 mm of metal. `at` holds the frequencies in Hz. `ask`: at step 0 the metal has no current yet, and the text gives no result. */
export const sheet = ({ sigma = AL, at, seconds, paper, stills, ask = false }: { sigma?: number, at: number[], seconds: number[], paper: number, stills: [string, string][], ask?: boolean }): Figure => ({
  stills, tiles: [space(10, 3.2)], view: { tilt: 0.42, turn: 0.3, head: 2.1, foot: -1.6 }, seconds, t0: 0.25, paper,
  dial: { min: Math.log10(50), max: Math.log10(3e7), step: 0.01, at: at.map(Math.log10), seconds: 5, name: 'Frequency', text: (v, step) => { const d = skinDepth(10 ** v, sigma), b = 100 * Math.exp(-THICK / d); return ask && !step ? hertz(10 ** v) : `${hertz(10 ** v)}: δ = ${mm(d)}, ${b >= 9.95 ? b.toFixed(0) : b >= 0.05 ? b.toFixed(1) : '0'}% at the back` } },
  make(s, c) {
    const k = kit(s), x0 = -4, len = 8, n = 72, J = [-0.85, 0, 0.85].map(() => s.arrows(n, c.current, 0.036, s.scene)), tip = k.wire(120, c.current, 0.03), mark = k.wire(4, c.ink, 0.04)
    k.glass(len, 2.7, 3.0, c.h, 0, 0, 0, 0.13)
    return ({ p, t, dial }) => {
      const on = ask ? p[0] : 1, d = skinDepth(10 ** dial, sigma) / THICK * len, f = (x: number) => 1.35 * on * Math.exp(-(x - x0) / d) * Math.cos((x - x0) / d - TAU * t / 4)
      J.forEach((a, r) => {
        for (let i = 0; i < n; i++) { const u = i / (n - 1), x = x0 + 0.03 + (len - 0.06) * u * (0.25 + 0.75 * u), v = f(x); a.set(i, x, -0.85 + 0.85 * r, v / 2, 0, 0, sign(v), Math.abs(v)) }
        a.done()
      })
      tip(on > 0.02 ? Array.from({ length: 121 }, (_, i): P3 => { const u = i / 120, x = x0 + len * u * (0.15 + 0.85 * u); return [x, -0.85, f(x)] }) : [])
      const seen = (ask ? p[0] : p[1]) > 0.5 && d < len * 0.97, x = x0 + d
      mark(seen ? [[x, 1.35, -1.5], [x, -1.35, -1.5], [x, -1.35, 1.5], [x, 1.35, 1.5], [x, 1.35, -1.5]] : [])
      const { L, put } = k.labels()
      put(Math.max(x, x0 + 0.5), 0, 2.15, 'δ: 37%', seen ? 1 : 0); put(0, -1.35, -1.95, '1 mm of aluminium', 1); put(x0 - 0.55, -0.85, 0.75, ask && !on ? '?' : 'J', 1, { big: true, c: 'var(--current)' })
      return L
    }
  },
})
const skin: Figure = sheet({ at: [50, 50, 1e5, 1e5, 3e7], seconds: [0.1, 0.4, 0.1, 0.1], paper: 2, stills: [
  ['figures3d/lecture5/skin-0.webp', 'figures3d/lecture5/skin-0-dark.webp'],
  ['figures3d/lecture5/skin-1.webp', 'figures3d/lecture5/skin-1-dark.webp'],
  ['figures3d/lecture5/skin-2.webp', 'figures3d/lecture5/skin-2-dark.webp'],
  ['figures3d/lecture5/skin-3.webp', 'figures3d/lecture5/skin-3-dark.webp'],
  ['figures3d/lecture5/skin-4.webp', 'figures3d/lecture5/skin-4-dark.webp'],
] })

export const figures: Record<string, Figure> = { lossy, neper, tangent, tube, skin }

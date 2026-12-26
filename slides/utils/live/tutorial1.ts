// The live figures of Tutorial 1 (components/LiveT1.vue). Every figure asks first: the values of the solution appear after a click.
//   materials   the same frequency in air, in glass-epoxy and in silicon (Problem 1)
//   forward     E and H of a wave along +z in silicon at 1 GHz, and the phase at a distance z (Problem 2)
//   backward    the same for a wave along -z in Teflon at 500 kHz: H changes its sign (Problem 3)
//   conductor   a 1 MHz wave in a good conductor; measured in skin depths it looks the same in every one (Problem 4)
//   wall        the current in 1 mm of aluminium, as in Lecture 5 (Problem 5)
//   water       attenuation in water at 3 GHz (Problem 6)
//   sea         a wave from the air meets the sea: the share of the power that enters (Problem 7)
//   solid, slot the enclosure without and with a slot (Problems 8 and 9)
import { TAU, ease, hertz, kit, planeWave, plate, space } from './kit'
import type { Figure, P3 } from './kit'
import { depth, medium, sheet, skinDepth } from './lecture5'

const C0 = 3e8, ETA0 = 120 * Math.PI, MU0 = 4e-7 * Math.PI, AL = 3.82e7                 // the values of the tutorial
const sign = (v: number) => v < 0 ? -1 : 1
const SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹'
const length = (l: number) => l >= 0.995 ? `${l.toFixed(l < 9.95 ? 2 : 0)} m` : l >= 0.00995 ? `${(100 * l).toFixed(1)} cm` : `${(1000 * l).toFixed(2)} mm`

// ---- One frequency in three media: lambda = c / (f sqrt(er)) --------------------------------------------------------
const MEDIA: [string, number][] = [['air', 1], ['glass-epoxy', 4.7], ['silicon', 12]]
const materials: Figure = {
  stills: [
    ['figures3d/tutorial1/materials-0.webp', 'figures3d/tutorial1/materials-0-dark.webp'],
    ['figures3d/tutorial1/materials-1.webp', 'figures3d/tutorial1/materials-1-dark.webp'],
  ],
  tiles: [plate(10.6, 8.6)], view: { tilt: 0.78, head: 2.0 }, seconds: [1.0], t0: 0.6, paper: 1,
  dial: { min: 1, max: 2.5, step: 0.01, at: [1, 1], seconds: 2, name: 'Frequency', text: (f, step) => `${f.toFixed(2)} GHz${step ? `: ${(13.84 / f).toFixed(1)} cm and ${(8.66 / f).toFixed(1)} cm` : `: ${(30 / f).toFixed(0)} cm in air`}` },
  make(s, c) {
    const k = kit(s), x0 = -4.6, len = 9.2, ys = [3.0, 0.15, -2.75], zc = 0.95, A = 0.78                        // 9.2 units are 30 cm
    const waves = ys.map(y => planeWave(s, c, { n: 84, x0, len, y, z: zc, h: false, r: 0.03 })), marks = ys.map(() => k.wire(3, c.ink, 0.035))
    k.glass(len, 1.3, 1.85, c.f, 0, ys[1], zc, 0.2); k.glass(len, 1.3, 1.85, c.glass, 0, ys[2], zc, 0.22)
    return ({ p, t, dial: f }) => {
      const { L, put } = k.labels()
      ys.forEach((y, i) => {
        const lam = len / f / Math.sqrt(MEDIA[i][1]), on = i ? ease(p[0]) : 1, z = zc + A + 0.32
        waves[i](x => A * on * Math.cos(TAU * ((x - x0) / lam - t / 5)), undefined, on > 0.02)
        marks[i](on > 0.5 ? [[x0, y, z - 0.18], [x0, y, z], [x0 + lam, y, z], [x0 + lam, y, z - 0.18]] : [])
        put(x0 + lam / 2, y, z + 0.32, `λ = ${(100 * C0 / f / 1e9 / Math.sqrt(MEDIA[i][1])).toFixed(1)} cm`, on > 0.5 ? 1 : 0); put(0, y, z + 0.32, 'λ = ?', i ? 1 - on : 0, { big: true })
        put(3.9, y - 1.0, 0.05, MEDIA[i][0], 1)
      })
      return L
    }
  },
}

// ---- A travelling wave with the direction of H ----------------------------------------------------------------------
/** E = E0 cos(wt - dir beta z) along x. H is along dir y, so that E x H points along dir z. The dial is a distance z, up to `far` metres. */
const travel = (dir: 1 | -1, lam: number, far: number, at: number, stills: [string, string][]): Figure => ({
  stills, tiles: [space(10.6, 3.8, -0.1)], view: { tilt: 0.5, turn: 0.3, head: 1.7, foot: -1.4 }, seconds: [0.9], t0: 0.5, paper: 1,
  dial: { min: 0, max: far, step: far / 200, at: [0, at], seconds: 3, name: 'Distance from z = 0', text: (z, step) => `z = ${length(z)}${step ? `: E is ${(360 * z / lam).toFixed(0)}° ${dir > 0 ? 'behind' : 'ahead'}` : ': E at z = 0'}` },
  make(s, c) {
    const k = kit(s), x0 = -4.4, u = 5.6 / lam, wave = planeWave(s, c, { n: 52, x0, len: 8.8, r: 0.03 }), E = s.arrows(2, c.e, 0.085, s.scene), H = s.arrows(2, c.h, 0.085, s.scene), S = s.arrows(1, c.current, 0.1, s.scene), axis = k.wire(1, c.plateSide, 0.03)
    axis([[x0, 0, 0], [4.5, 0, 0]])
    return ({ p, t, dial }) => {
      const e = (x: number) => 1.3 * Math.cos(TAU * ((x - x0) / 5.6 - dir * t / 5)), h = ease(p[0])
      wave(e, x => dir * h * e(x))
      ;[x0, x0 + dial * u].forEach((x, i) => { const v = e(x), w = dir * h * v; E.set(i, x, 0, v / 2, 0, 0, sign(v), Math.abs(v)); H.set(i, x, -w / 2, 0, 0, -sign(w), 0, Math.abs(w)) }); E.done(); H.done()
      S.set(0, 0, -2.1, -0.9, dir, 0, 0, 1.8); S.done()
      const { L, put } = k.labels()
      put(x0 - 0.35, 0, 1.45, 'E along x', 1, { c: 'var(--e-field)' }); put(x0 - 0.2, -1.55, 0, dir > 0 ? 'H along y' : 'H along −y', h, { c: 'var(--h-field)' }); put(dir * -2.0, -2.1, -0.9, 'H = ?', 1 - h, { big: true, c: 'var(--h-field)' })
      put(dir * 1.9, -2.1, -0.9, dir > 0 ? 'z' : '−z', 1, { big: true, c: 'var(--current)' }); put(x0 + dial * u, 0, 1.6, 'z', p[0] > 0.5 && dial > 0.02 * far ? 1 : 0, { big: true })
      return L
    }
  },
})
const forward = travel(1, 0.0866, 0.12, 0.02165, [
    ['figures3d/tutorial1/forward-0.webp', 'figures3d/tutorial1/forward-0-dark.webp'],
    ['figures3d/tutorial1/forward-1.webp', 'figures3d/tutorial1/forward-1-dark.webp'],
  ])
const backward = travel(-1, 414, 570, 103.5, [
    ['figures3d/tutorial1/backward-0.webp', 'figures3d/tutorial1/backward-0-dark.webp'],
    ['figures3d/tutorial1/backward-1.webp', 'figures3d/tutorial1/backward-1-dark.webp'],
  ])

// ---- Good conductor: gamma = (1 + j) / delta, so lambda = 2 pi delta and u = 2 pi f delta -----------------------------
const F1 = 1e6
const conductor: Figure = {
  stills: [
    ['figures3d/tutorial1/conductor-0.webp', 'figures3d/tutorial1/conductor-0-dark.webp'],
    ['figures3d/tutorial1/conductor-1.webp', 'figures3d/tutorial1/conductor-1-dark.webp'],
    ['figures3d/tutorial1/conductor-2.webp', 'figures3d/tutorial1/conductor-2-dark.webp'],
  ],
  tiles: [space(10.2, 3.6)], view: { tilt: 0.5, turn: 0.3, head: 2.0, foot: -1.5 }, seconds: [0.5, 0.1], t0: 0.4, paper: 2,
  dial: {
    min: 0, max: Math.log10(5.8e7), step: 0.01, at: [Math.log10(5.8e7), Math.log10(5.8e7), Math.log10(4)], seconds: 4, name: 'Conductivity',
    text: (v, step) => { const g = 10 ** v, e = Math.floor(v + 1e-9), d = skinDepth(F1, g) / 1000, u = TAU * F1 * d; return `σ = ${e < 2 ? g.toFixed(e ? 0 : 1).replace('.0', '') : `${(g / 10 ** e).toFixed(1)}·10${e > 1 ? SUP[e] : ''}`} S/m${step ? `: λ = ${length(TAU * d)}, ${u >= 1e5 ? `${(u / 1000).toFixed(0)} km/s` : `${u.toFixed(0)} m/s`}` : ''}` },
  },
  make(s, c) {
    const k = kit(s), x0 = -3.9, lam = 7.6, d = lam / TAU, wave = planeWave(s, c, { n: 70, x0, len: 8.4, r: 0.032 }), mark = k.wire(3, c.ink, 0.04), one = k.wire(4, c.ink, 0.035)
    k.glass(8.4, 3.0, 3.0, c.copper, x0 + 4.2, 0, 0, 0.17)
    return ({ p, t, dial }) => {
      const A = 1.4, w = TAU * t / 4.5, z = 1.72, l = skinDepth(F1, 10 ** dial) / 1000 * TAU
      wave(x => A * Math.exp(-(x - x0) / d) * Math.cos((x - x0) / d - w), x => A * Math.exp(-(x - x0) / d) * Math.cos((x - x0) / d - w + Math.PI / 4))        // H is 45 degrees behind E
      mark([[x0, 0, z - 0.2], [x0, 0, z], [x0 + lam, 0, z], [x0 + lam, 0, z - 0.2]])
      const x = x0 + d; one(p[0] > 0.5 ? [[x, 1.4, -1.4], [x, -1.4, -1.4], [x, -1.4, 1.4], [x, 1.4, 1.4], [x, 1.4, -1.4]] : [])
      const { L, put } = k.labels()
      put(x0 + lam / 2, 0, z + 0.36, p[0] > 0.5 ? `λ = ${length(l)}` : 'λ = ?', 1, { big: true }); put(x + 0.95, -1.4, -1.65, `δ = λ/2π: 37%`, p[0])
      put(x0 - 0.35, 0, 1.4, 'E', 1, { big: true, c: 'var(--e-field)' }); put(x0 - 0.3, -1.3, 0, 'H', 1, { big: true, c: 'var(--h-field)' })
      return L
    }
  },
}

const wall = sheet({ sigma: AL, at: [50, 50, 1e3, 1e6], seconds: [0.6, 0.1, 0.1], paper: 2, ask: true, stills: [
    ['figures3d/tutorial1/wall-0.webp', 'figures3d/tutorial1/wall-0-dark.webp'],
    ['figures3d/tutorial1/wall-1.webp', 'figures3d/tutorial1/wall-1-dark.webp'],
    ['figures3d/tutorial1/wall-2.webp', 'figures3d/tutorial1/wall-2-dark.webp'],
    ['figures3d/tutorial1/wall-3.webp', 'figures3d/tutorial1/wall-3-dark.webp'],
  ] })

const w3 = medium(3e9, 76.7, 0.157 * TAU * 3e9 * 76.7 * 8.8541878e-12)                      // sigma = tan(theta) omega epsilon
const water = depth({ alpha: w3.alpha, beta: w3.beta, far: 10, at: [100 / w3.alpha, 100 / w3.alpha], ask: true, stills: [
    ['figures3d/tutorial1/water-0.webp', 'figures3d/tutorial1/water-0-dark.webp'],
    ['figures3d/tutorial1/water-1.webp', 'figures3d/tutorial1/water-1-dark.webp'],
  ] })

// ---- The sea: eta = sqrt(w mu / sigma) at 45 degrees, 1 - |Gamma|^2 enters -------------------------------------------
export function enters(f: number, sigma = 4) {
  const m = Math.sqrt(TAU * f * MU0 / sigma) / ETA0, a = m * Math.SQRT1_2, n = (1 + a) ** 2 + a * a        // eta2 / eta1 = a (1 + j)
  return { share: 1 - ((a - 1) ** 2 + a * a) / n, tau: 2 * m / Math.sqrt(n), delta: skinDepth(f, sigma) / 1000 }
}
const sea: Figure = {
  stills: [
    ['figures3d/tutorial1/sea-0.webp', 'figures3d/tutorial1/sea-0-dark.webp'],
    ['figures3d/tutorial1/sea-1.webp', 'figures3d/tutorial1/sea-1-dark.webp'],
  ],
  tiles: [space(9.4, 4.0)], view: { tilt: 0.22, turn: 0.16, head: 3.85, foot: -2.5 }, seconds: [1.0], t0: 0.3, paper: 1,
  dial: { min: 4, max: 8, step: 0.01, at: [6, 6], seconds: 3, name: 'Frequency', text: (v, step) => { const q = enters(10 ** v); return `${hertz(10 ** v)}${step ? `: ${(100 * q.share).toFixed(q.share < 0.0095 ? 2 : q.share < 0.095 ? 1 : 0).replace('.0', '')}% enters, 1/e after ${length(q.delta)}` : ''}` } },
  make(s, c) {
    const k = kit(s), n = 26, m = 30, top = 3.6, deep = 2.3, xs = [-2.9, 0.1], I = s.arrows(n, c.e, 0.04, s.scene), R = s.arrows(n, c.e, 0.04, s.scene), W = s.arrows(m, c.e, 0.04, s.scene), way = s.arrows(3, c.current, 0.1, s.scene)
    k.glass(9.4, 4.0, deep, c.h, 0, 0, -deep / 2, 0.24); k.glass(9.4, 4.0, 0.04, c.h, 0, 0, 0, 0.3)
    return ({ p, t, dial }) => {
      const q = enters(10 ** dial), a = ease(p[0]), K = TAU / 3.2, w = TAU * t / 4.5, d = q.delta * 2             // below the surface 2 units are 1 m, above it nothing is to scale
      for (let i = 0; i < n; i++) {
        const z = top * (i + 0.5) / n, e = 1.15 * Math.cos(K * z + w), r = -1.15 * a * (1 - q.share / 2) * Math.cos(K * z - w)
        I.set(i, xs[0] + e / 2, 0, z, sign(e), 0, 0, Math.abs(e)); R.set(i, xs[1] + r / 2, 0, z, sign(r), 0, 0, Math.abs(r))
      }
      for (let i = 0; i < m; i++) { const z = deep * (i + 0.3) / m, e = 100 * q.tau * a * 1.15 * Math.exp(-z / d) * Math.cos(z / d - w + 0.25 * Math.PI), v = Math.min(1.9, Math.abs(e)); W.set(i, xs[1] - 1.4 + sign(e) * v / 2, 0, -z, sign(e), 0, 0, v) }
      I.done(); R.done(); W.done()
      way.set(0, xs[0] - 1.55, 0, 1.8, 0, 0, -1, 2.4); way.set(1, xs[1] + 1.55, 0, 1.8, 0, 0, 1, 2.4 * a); way.set(2, xs[1] + 0.9, 0, -0.55, 0, 0, -1, 0.7 * a, 0.5); way.done()
      const { L, put } = k.labels(), g = { c: 'var(--current)' }
      put(xs[0] - 0.4, 0, top + 0.3, 'incident: 100%', 1, g); put(xs[1] + 0.7, 0, top + 0.3, `reflected: ${(100 * (1 - q.share)).toFixed(q.share < 0.0095 ? 1 : 0)}%`, a, g); put(xs[1] + 1.6, 0, top / 2, '?', 1 - a, { big: true })
      put(xs[1] + 2.35, 0, -0.6, `enters: ${(100 * q.share).toFixed(q.share < 0.0095 ? 1 : 0)}%`, a, g); put(xs[1] - 3.25, 0, -1.0, 'E, drawn 100 times larger', a, { c: 'var(--e-field)' }); put(3.9, -1.9, -2.05, 'sea', 1); put(3.9, 1.9, 0.5, 'air', 1)
      return L
    }
  },
}

// ---- The enclosure --------------------------------------------------------------------------------------------------
/** Reflection and absorption loss of 1 mm of aluminium, as in the equations of the tutorial. */
export const losses = (f: number) => ({ R: 20 * Math.log10(ETA0 / 4 / Math.sqrt(TAU * f * MU0 / AL)), A: 8.686 / skinDepth(f, AL) })
export const slotLoss = (cm: number) => Math.max(0, 20 * Math.log10(30 / 2 / cm))                    // at 1 GHz
const enclosure = (slot: boolean, seconds: number[], dial: Figure['dial'], stills: [string, string][]): Figure => ({
  stills, tiles: [space(9.6, 3.4, 0.2)], view: { tilt: 0.34, turn: -0.62, head: 1.9, foot: -1.6 }, seconds, t0: 0.4, paper: stills.length - 1, dial,
  make(s, c) {
    // The box is 21 cm long, 17 cm wide and 14 cm high: 0.2 units are 1 cm, and the wave of the slot figure (30 cm) has the same scale.
    const k = kit(s), xb = 0.6, X = 4.2, Y = 1.7, Z = 1.4, lam = 6, out = planeWave(s, c, { n: 30, x0: xb - 5.1, len: 5.0, h: false, r: 0.045 }), inn = planeWave(s, c, { n: 26, x0: xb + 0.05, len: X - 0.1, h: false, r: 0.045 })
    k.glass(X, 2 * Y, 2 * Z, c.plateSide, xb + X / 2, 0, 0, 0.3); k.glass(0.06, 2 * Y, 2 * Z, c.plateSide, xb, 0, 0, 0.72)
    for (const y of [-Y, Y]) for (const z of [-Z, Z]) k.wire(1, c.ink, 0.035)([[xb, y, z], [xb + X, y, z]])
    for (const x of [xb, xb + X]) k.wire(4, c.ink, 0.035)([[x, -Y, -Z], [x, Y, -Z], [x, Y, Z], [x, -Y, Z], [x, -Y, -Z]])
    const gap = k.box(0.09, 1, 0.13, '#05070F', xb - 0.02, 0, 0), rim = k.wire(4, c.current, 0.03)
    gap.visible = slot; rim([])
    return ({ p, t, dial: v }) => {
      const e = (x: number) => 1.25 * Math.cos(TAU * ((x - xb) / lam - t / 5)), a = p[0], w = 0.2 * v, pass = slot ? 10 ** (-slotLoss(v) / 20) : 0
      out(x => e(x) * ease(x, xb - 5.1, xb - 4.3)); inn(x => a * pass * e(x), undefined, a * pass > 0.01)
      if (slot) { gap.scale.y = w; const q = w / 2 + 0.04; rim([[xb - 0.07, -q, -0.1], [xb - 0.07, q, -0.1], [xb - 0.07, q, 0.1], [xb - 0.07, -q, 0.1], [xb - 0.07, -q, -0.1]]) }
      const { L, put } = k.labels()
      put(xb - 4.4, 0, 1.6, 'E', 1, { big: true, c: 'var(--e-field)' }); put(xb + X / 2, 0, Z + 0.85, '1 mm of aluminium', slot ? 0 : 1)
      put(xb + X / 2, 0, slot ? Z + 0.85 : 0, a > 0.5 ? slot ? `${(100 * pass).toFixed(0)}% of the field` : `${(losses(10 ** v).R + losses(10 ** v).A).toFixed(0)} dB below` : 'inside: ?', 1, { big: true })
      return L
    }
  },
})
const solid = enclosure(false, [0.5], { min: 5, max: 7.5, step: 0.01, at: [6, 6], seconds: 2, name: 'Frequency', text: (v, step) => { const l = losses(10 ** v); return `${hertz(10 ** v)}${step ? `: R = ${l.R.toFixed(0)} dB, A = ${l.A.toFixed(0)} dB` : ''}` } }, [
    ['figures3d/tutorial1/solid-0.webp', 'figures3d/tutorial1/solid-0-dark.webp'],
    ['figures3d/tutorial1/solid-1.webp', 'figures3d/tutorial1/solid-1-dark.webp'],
  ])
const slot = enclosure(true, [0.8, 0.1], { min: 0.5, max: 15, step: 0.1, at: [10, 10, 1.5], seconds: 4, name: 'Length of the slot', text: (v, step) => `slot of ${v.toFixed(1).replace('.0', '')} cm${step ? `: ${slotLoss(v).toFixed(slotLoss(v) < 9.95 ? 1 : 0)} dB at 1 GHz` : ' at 1 GHz'}` }, [
    ['figures3d/tutorial1/slot-0.webp', 'figures3d/tutorial1/slot-0-dark.webp'],
    ['figures3d/tutorial1/slot-1.webp', 'figures3d/tutorial1/slot-1-dark.webp'],
    ['figures3d/tutorial1/slot-2.webp', 'figures3d/tutorial1/slot-2-dark.webp'],
  ])

export const figures: Record<string, Figure> = { materials, forward, backward, conductor, wall, water, sea, solid, slot }

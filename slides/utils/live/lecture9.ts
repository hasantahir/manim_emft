// The live figures of Lecture 9 (components/Live9.vue):
//   charge   field lines of a charge at rest, with constant speed, and with a changing speed (to first order in v / c)
//   dipole   E of a Hertzian dipole in a plane through its axis, for pictures from 0.1 to 2 wavelengths wide, and its three terms
//   turned   a dipole that turns away from the receiver, with its pattern
//   average  the pattern of a short dipole and the sphere with the same total power: directivity 1.5
//   pair     the waves of a trace and of its return current at 30 MHz, and their sum
import { TAU, ease, kit, metres, planeWave, space } from './kit'
import type { Figure, P3 } from './kit'

const charge: Figure = {
  stills: [
    ['figures3d/lecture9/charge-0.webp', 'figures3d/lecture9/charge-0-dark.webp'],
    ['figures3d/lecture9/charge-1.webp', 'figures3d/lecture9/charge-1-dark.webp'],
    ['figures3d/lecture9/charge-2.webp', 'figures3d/lecture9/charge-2-dark.webp'],
  ],
  tiles: [space(9.4, 4.6)], view: { tilt: 0.24, turn: 0.12, head: 3.3, foot: -2.7 }, seconds: [0.1, 0.1], t0: 2.2, paper: 2,
  make(s, c) {
    const k = kit(s), n = 16, m = 72, lines = Array.from({ length: n }, () => k.wire(m, c.e, 0.03)), q = k.ball(0.26, c.plus, 0, 0, 0), v = s.arrows(1, c.current, 0.09, s.scene, false)
    return ({ p, t }) => {
      const st = p[1] > 0 ? 2 : p[0] > 0 ? 1 : 0, cc = 2.0, T = 1.9, w = TAU / T, A = 0.34, sp = 0.16, R = 6.4
      const z0 = st === 1 ? -3.4 + (6.8 * ((t * sp * cc / 6.8 + 0.42) % 1)) : 0
      const pos = (u: number) => st === 2 ? A * Math.sin(w * (t - u)) : st === 1 ? z0 - sp * cc * u : 0      // place of the charge at the time u ago
      const z = pos(0); q.position.x = z
      lines.forEach((l, i) => {
        const a = TAU * (i + 0.5) / n, out: P3[] = []
        for (let j = 0; j <= m; j++) { const r = 0.24 + (R - 0.24) * j / m, x = pos(r / cc) + r * Math.cos(a), h = r * Math.sin(a); if (Math.abs(x) > 4.7 || Math.abs(h) > 2.7) break; out.push([x, 0, h]) }
        l(out)
      })
      v.set(0, 0, 0, 0, 1, 0, 0, 0)
      if (st === 1) v.set(0, z + 0.75, 0, 0, 1, 0, 0, 0.8)
      if (st === 2) { const u = Math.cos(w * t); v.set(0, z + 0.6 * Math.sign(u), 0, 0, Math.sign(u), 0, 0, 0.75 * Math.abs(u)) }
      v.done()
      const { L, put } = k.labels()
      put(0, 0, 3.15, ['charge at rest', 'constant speed', 'speed changes: a wave'][st], 1, { big: true }); put(4.6, 0, 3.0, 'E', 1, { big: true, c: 'var(--e-field)' })
      return L
    }
  },
}

const dipole: Figure = {
  stills: [
    ['figures3d/lecture9/dipole-0.webp', 'figures3d/lecture9/dipole-0-dark.webp'],
    ['figures3d/lecture9/dipole-1.webp', 'figures3d/lecture9/dipole-1-dark.webp'],
    ['figures3d/lecture9/dipole-2.webp', 'figures3d/lecture9/dipole-2-dark.webp'],
  ],
  tiles: [space(12.6, 4.2, 0.95)], view: { tilt: 0.14, turn: 0.1, head: 2.8, foot: -2.7 }, seconds: [0.1, 0.1], t0: 0.7, paper: 2,
  dial: { min: -1, max: Math.log10(2), step: 0.01, at: [-1, Math.log10(0.5), Math.log10(2)], seconds: 4.5, name: 'Size of the picture', text: v => `edge at r = ${(10 ** v).toFixed(2)} λ: ${metres(10 * 10 ** v)} at 30 MHz` },
  make(s, c) {
    const k = kit(s), at: [number, number][] = [], X = 4.5
    for (let i = -10; i <= 10; i++) for (let j = -6; j <= 6; j++) at.push([i * 0.44, j * 0.42])
    const E = s.arrows(at.length, c.e, 0.05, s.scene, false), rod = k.wire(1, c.copper, 0.085), I = s.arrows(1, c.current, 0.12, s.scene, false), bars = [0, 1, 2].map(i => k.box(0.42, 0.42, 1, c.e, 5.4 + 0.95 * i, 0, 0)), foot = k.wire(1, c.ink, 0.03), spot = k.balls(1, c.ink, 0.11)
    rod([[0, 0, -0.42], [0, 0, 0.42]]); foot([[5.0, 0, -1.7], [7.7, 0, -1.7]])
    return ({ t, dial }) => {
      const R = 10 ** dial, w = TAU * t / 4, K = TAU * R / X
      at.forEach(([x, z], n) => {
        const r = Math.hypot(x, z)
        if (r < 0.55) { E.set(n, 0, 0, 0, 1, 0, 0, 0); return }
        const p = K * r, cs = z / r, sn = Math.abs(x) / r, a = w - p, C = Math.cos(a), S = Math.sin(a), g = 1 / (p * p), h = g / p
        // real part of (j/p + 1/p^2 - j/p^3) e^(j(wt - p)) and of 2 cos(theta) (1/p^2 - j/p^3) e^(j(wt - p))
        const et = sn * (-S / p + g * C + h * S), er = 2 * cs * (g * C + h * S), top = Math.sqrt((1 / p - h) ** 2 + g * g), sx = Math.sign(x) || 1
        const ex = (er * sn + et * cs) * sx, ez = er * cs - et * sn, l = Math.hypot(ex, ez)
        E.set(n, x, 0, z, ex, 0, ez, 0.48 * Math.min(1, (l / top) ** 0.6))
      })
      E.done()
      const i = Math.cos(w); I.set(0, 0, -0.05, 0, 0, 0, Math.sign(i), 0.95 * Math.abs(i)); I.done(); spot.set(0, X, 0, 0); spot.done()
      const e = TAU * R, q = [1 / (e * e), 1 / e, 1], sum = q[0] + q[1] + q[2]
      const { L, put } = k.labels(); bars.forEach((b, n) => { const h = 3.4 * q[n] / sum + 0.02; b.scale.z = h; b.position.z = -1.7 + h / 2; put(5.4 + 0.95 * n, 0, -2.1, ['1/r³', '1/r²', '1/r'][n], 1); put(5.4 + 0.95 * n, 0, -1.7 + h + 0.3, `${(100 * q[n] / sum).toFixed(0)}%`, 1, { c: 'var(--e-field)' }) })
      return L
    }
  },
}

/** A surface whose distance from the middle is the power density in each direction (theta from the z axis, phi round it). With `open` only the half behind the plane y = 0 is drawn. */
export function pattern(k: ReturnType<typeof kit>, from: string, to: string, ink: string, nt = 49, np = 49, open = false) {
  const f = k.surface(nt, np, to, { flat: true }), ramp = k.ramp(from, to), rings = [0.2, 0.35, 0.5, 0.65, 0.8].map(() => k.wire(48, ink, 0.014)), ribs = Array.from({ length: 8 }, () => k.wire(48, ink, 0.014))
  const turn = open ? Math.PI : TAU
  return (S: (th: number, ph: number) => number, size: number, put: (v: P3) => P3, top = 1) => {
    const at = (th: number, ph: number, k = 1): P3 => { const r = size * S(th, ph) * k; return put([r * Math.sin(th) * Math.cos(ph), r * Math.sin(th) * Math.sin(ph), r * Math.cos(th)]) }
    for (let i = 0; i < nt; i++) for (let j = 0; j < np; j++) { const th = Math.PI * i / (nt - 1), ph = turn * j / (np - 1); f.set(i, j, ...at(th, ph), ramp(0.25 + 0.75 * S(th, ph) / top)) }
    f.done()
    rings.forEach((w, n) => w(Array.from({ length: 49 }, (_, j) => at(Math.PI * [0.25, 0.375, 0.5, 0.625, 0.75][n], turn * j / 48, 1.004)))); ribs.forEach((w, n) => w(Array.from({ length: 49 }, (_, i) => at(Math.PI * i / 48, open ? turn * n / 7 : turn * n / 8, 1.004))))
    return f.mesh
  }
}

const turned: Figure = {
  stills: [
    ['figures3d/lecture9/turned-0.webp', 'figures3d/lecture9/turned-0-dark.webp'],
    ['figures3d/lecture9/turned-1.webp', 'figures3d/lecture9/turned-1-dark.webp'],
    ['figures3d/lecture9/turned-2.webp', 'figures3d/lecture9/turned-2-dark.webp'],
  ],
  tiles: [space(10.4, 5.4)], view: { tilt: 0.24, turn: 0.18, head: 2.7, foot: -2.5 }, seconds: [0.8, 0.1], t0: 0.4, paper: 2,
  dial: { min: 0, max: 90, step: 1, at: [0, 45, 90], seconds: 3.5, name: 'Turn of the transmitter', text: (a, step) => { const v = Math.cos(a * Math.PI / 180); return `turned by ${a.toFixed(0)}°${step ? `: ${v < 0.01 ? 'no signal' : `${(20 * Math.log10(v)).toFixed(1).replace('-', '−')} dB`}` : ''}` } },
  make(s, c) {
    const k = kit(s), x0 = -2.9, x1 = 4.3, rod = k.wire(1, c.copper, 0.09), rec = k.wire(1, c.copper, 0.09), feed = k.balls(2, c.ink, 0.14), wave = planeWave(s, c, { n: 52, x0: x0 + 0.1, len: x1 - x0 - 0.25, h: false, r: 0.034 }), d = pattern(k, c.plate, c.current, c.ink), E = s.arrows(1, c.e, 0.1, s.scene)
    rec([[x1, 0, -1.35], [x1, 0, 1.35]]); feed.set(0, x0, 0, 0); feed.set(1, x1, 0, 0); feed.done()
    return ({ p, t, dial }) => {
      const a = dial * Math.PI / 180, C = Math.cos(a), S = Math.sin(a), on = ease(p[0]), K = TAU / 3.0, w = TAU * t / 3
      rod([[x0 - 1.35 * S, 0, -1.35 * C], [x0 + 1.35 * S, 0, 1.35 * C]])
      const e = (x: number) => 0.85 * C * Math.cos(K * (x - x0) - w); wave(x => e(x) * ease(x, x0 + 0.1 + 1.9 * on * C, x0 + 0.6 + 1.9 * on * C))
      const m = d(th => Math.sin(th) ** 2, 1.95 * on, ([x, y, z]) => [x0 + x * C + z * S, y, z * C - x * S]); m.visible = on > 0.02
      const q = e(x1); E.set(0, x1 + 0.35, 0, 0, 0, 0, Math.sign(q) || 1, 1.5 * Math.abs(q)); E.done()
      const { L, put } = k.labels()
      put(x0, 0, -2.35, 'transmitter', 1); put(x1, 0, -1.75, 'receiver', 1); put(x0 + 0.3, 0, 2.4, 'power in each direction', on, { c: 'var(--current)' })
      return L
    }
  },
}

const average: Figure = {
  stills: [
    ['figures3d/lecture9/average-0.webp', 'figures3d/lecture9/average-0-dark.webp'],
    ['figures3d/lecture9/average-1.webp', 'figures3d/lecture9/average-1-dark.webp'],
    ['figures3d/lecture9/average-2.webp', 'figures3d/lecture9/average-2-dark.webp'],
  ],
  tiles: [space(7.0, 3.4)], view: { tilt: 0.34, turn: 0.16, head: 2.5, foot: -1.9 }, seconds: [1.4, 1.0], paper: 2,
  make(s, c) {
    const k = kit(s), R = 2.7, d = pattern(k, c.plate, c.current, c.ink, 49, 49, true), rod = k.wire(1, c.copper, 0.09), I = s.arrows(1, c.current, 0.13, s.scene, false), cut = k.wire(120, c.current, 0.045), ball = k.ball(1, c.glass, 0, 0, 0, 0.34), rim = k.wire(72, c.f, 0.035), top = s.arrows(1, c.ink, 0.07, s.scene, false), mean = s.arrows(1, c.f, 0.07, s.scene, false)
    return ({ p, t }) => {
      const a = ease(p[0]), b = ease(p[1]), i = Math.cos(TAU * t / 4)
      rod([[0, 0, -0.75], [0, 0, 0.75]]); I.set(0, 0.35, 0, 0, 0, 0, Math.sign(i) || 1, 1.1 * Math.abs(i) * (1 - a)); I.done()
      cut(a > 0.02 ? Array.from({ length: 121 }, (_, j): P3 => { const q = TAU * j / 120, r = R * a * Math.sin(q) ** 2; return [r * Math.sin(q), 0, r * Math.cos(q)] }) : [])
      d(th => Math.sin(th) ** 2, R * a, v => v).visible = a > 0.02
      ball.visible = b > 0.02; ball.scale.setScalar(Math.max(0.01, R * 2 / 3 * b)); rim(b > 0.02 ? Array.from({ length: 73 }, (_, j): P3 => [R * 2 / 3 * b * Math.cos(TAU * j / 72), 0, R * 2 / 3 * b * Math.sin(TAU * j / 72)]) : [])
      top.set(0, R / 2, -0.06, 0, 1, 0, 0, R * a * b); top.done(); mean.set(0, -R / 3 * b * Math.SQRT1_2, -0.06, -R / 3 * b * Math.SQRT1_2, -1, 0, -1, R * 2 / 3 * b); mean.done()
      const { L, put } = k.labels()
      put(R + 0.35, 0, 0, '1.5', b, { big: true }); put(-R * 0.55, 0, -R * 0.55, '1', b, { big: true }); put(0.75, 0, 1.75, 'no power along the axis', a * (1 - b))
      put(0, 0, 2.2, 'the same power, equal in all directions', b)
      return L
    }
  },
}

/** Two currents along z, a distance s (in m) apart along x, at 30 MHz. The factor is the sum of the two waves compared with one of them. */
export const factor = (s: number, same: boolean) => 2 * Math.abs(same ? Math.cos(Math.PI * s / 10) : Math.sin(Math.PI * s / 10))
const two = (v: number) => { const q = v > 500 ? 100 : 10 ** Math.max(0, Math.floor(Math.log10(v)) - 1); return v > 9.95 ? `${Math.round(v / q) * q}` : v.toFixed(1).replace('.0', '') }   // two digits
const compare = (f: number) => f < 0.95 ? `${two(1 / f)} times smaller` : f < 1.05 ? 'as large as one wave' : f > 1.95 ? 'twice as large' : `${two(f)} times larger`
const spacing = (v: number) => { const s = 10 ** v; return s < 9.95 ? `${s.toFixed(1).replace('.0', '')} mm` : s < 995 ? `${(s / 10).toFixed(0)} cm` : `${(s / 1000).toFixed(1).replace('.0', '')} m` }
export const twoCurrents = (names: [string, string], same: boolean, at: number[], stills: [string, string][]): Figure => ({
  stills, tiles: [space(11.2, 6.2)], view: { tilt: 0.8, turn: 0.2, head: 1.4, foot: -0.9 }, seconds: at.length > 3 ? [1.0, 1.0, 0.1] : at.length > 2 ? [1.0, 1.0] : [1.0], t0: 0.5, paper: at.length > 3 ? 2 : at.length - 1,
  dial: { min: 0, max: Math.log10(5000), step: 0.01, at, seconds: 5, name: 'Distance between the currents', text: (v, step) => step < Math.min(2, at.length - 1) ? `${spacing(v)} apart` : `${spacing(v)}: the sum is ${compare(factor(10 ** v / 1000, same))}` },
  make(s, c) {
    const k = kit(s), lane = [2.0, 0, -2.0], x0 = -3.5, len = 8.6, w = [0, 1, 2].map(i => planeWave(s, c, { n: 60, x0, len, y: lane[i], h: false, r: i === 2 ? 0.045 : 0.034 })), I = s.arrows(2, c.current, 0.15, s.scene)
    return ({ p, t, dial }) => {
      const two = at.length > 2 ? ease(p[0]) : 1, first = at.length > 2 ? 1 : ease(p[0]), sum = ease(at.length > 2 ? p[1] : p[0], 0.3, 1), l = 10 ** dial / 1000, K = TAU / 3.6, a = 0.66, g = same ? 1 : -1, W = TAU * t / 4, d = l * 0.36, xs = x0 - 0.35
      const e1 = (x: number) => a * Math.cos(K * (x - x0) - W), e2 = (x: number) => g * a * Math.cos(K * (x - x0 + d) - W)
      w[0](x => e1(x) * first, undefined, first > 0.01); w[1](x => e2(x) * two * first, undefined, two * first > 0.01); w[2](x => (e1(x) + e2(x)) * sum, undefined, sum > 0.01)
      const i1 = -Math.sin(W), i2 = g * i1; I.set(0, xs, lane[0], 0, 0, 0, Math.sign(i1) || 1, 1.7 * Math.abs(i1)); I.set(1, xs - d, lane[1], 0, 0, 0, Math.sign(i2) || 1, 1.7 * Math.abs(i2) * two); I.done()
      const { L, put } = k.labels()
      put(xs - 1.0, lane[0], -0.35, names[0], 1, { c: 'var(--current)' }); put(xs - d - 1.0, lane[1], -0.35, names[1], two, { c: 'var(--current)' }); put(xs - 0.6, lane[2], 0.1, 'sum', sum, { big: true })
      return L
    }
  },
})
const pair: Figure = twoCurrents(['trace', 'return'], false, [Math.log10(1.6), Math.log10(1.6), Math.log10(1.6), Math.log10(5000)], [
  ['figures3d/lecture9/pair-0.webp', 'figures3d/lecture9/pair-0-dark.webp'],
  ['figures3d/lecture9/pair-1.webp', 'figures3d/lecture9/pair-1-dark.webp'],
  ['figures3d/lecture9/pair-2.webp', 'figures3d/lecture9/pair-2-dark.webp'],
  ['figures3d/lecture9/pair-3.webp', 'figures3d/lecture9/pair-3-dark.webp'],
])

export const figures: Record<string, Figure> = { charge, dipole, turned, average, pair }

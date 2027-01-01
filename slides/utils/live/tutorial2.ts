// The live figures of Tutorial 2 (components/LiveT2.vue):
//   load, dipole   the voltage along a line with a mismatched load: incident and reflected wave, and their envelope (Problems 1 and 2)
//   shunt, series  the reflection of a load as a height over the Smith chart, and the two L-networks as paths to the centre (Problems 3 and 4)
//   quarter        a quarter-wave line: the reflections of its two ends cancel (Problem 5)
import { TAU, calm, ease, kit, planeWave, space } from './kit'
import type { Figure, P3 } from './kit'
import { toGamma, toZ } from './lecture8'

type C = [number, number]
const abs = (g: C) => Math.hypot(g[0], g[1])
const signed = (r: number, x: number) => `${r.toFixed(0)}${Math.abs(x) < 0.5 ? '' : ` ${x < 0 ? '−' : '+'} j${Math.abs(x).toFixed(x % 1 ? 1 : 0).replace('.0', '')}`} Ω`

// ---- Standing wave: |V(d)| = |1 + Gamma exp(-2j beta d)| for an incident wave of 1 --------------------------------------
const standing = (z: (v: number) => C, dial: { min: number, max: number, at: number[], name: string }, stills: [string, string][]): Figure => ({
  stills, tiles: [space(9.5, 1.6, -0.2)], view: { tilt: 0.24, turn: 0.1, head: 2.4, foot: -2.6 }, seconds: [1.2], t0: 0.45, paper: 1,
  dial: { ...dial, step: 0.5, seconds: 3, text: (v, step) => { const [r, x] = z(v), g = abs(toGamma([r / 50, x / 50])); return `Z = ${signed(r, x)}${step ? `: VSWR ${((1 + g) / (1 - g)).toFixed(2)}, ${(100 * (1 - g * g)).toFixed(0)}% delivered` : ''}` } },
  make(s, c) {
    const k = kit(s), xL = 3.9, len = 8.6, A = 1.05, lam = 7.2, V = planeWave(s, c, { n: 62, x0: xL - len, len, h: false, r: 0.034 }), env = [k.wire(120, c.ink, 0.026), k.wire(120, c.ink, 0.026)], marks = [k.wire(1, c.current, 0.045), k.wire(1, c.current, 0.045)]
    for (const h of [-1.95, -2.25]) k.rod(0.055, len, 'x', c.copper, xL - len / 2, 0, h)
    k.box(0.5, 0.6, 0.75, c.glass, xL + 0.25, 0, -2.1)
    return ({ p, t, dial: v }) => {
      const [r, x] = z(v), g = toGamma([r / 50, x / 50]), a = ease(p[0]), m = abs(g), K = TAU / lam, w = TAU * t / 4.5, th = Math.atan2(g[1], g[0])
      V(q => { const d = xL - q; return A * (Math.cos(w + K * d) + a * m * Math.cos(w - K * d + th)) })
      env.forEach((e, i) => e(a > 0.02 ? Array.from({ length: 121 }, (_, j): P3 => { const d = len * j / 120; return [xL - d, 0, (i ? -1 : 1) * A * Math.sqrt(1 + (a * m) ** 2 + 2 * a * m * Math.cos(th - 2 * K * d))] }) : []))
      const first = (q: number) => { let d = q / (2 * K); while (d < 0.35) d += lam / 2; while (d - lam / 2 > 0.35) d -= lam / 2; return d }, hi = first(th), lo = first(th - Math.PI)     // the distances of a maximum and of a minimum
      ;[[hi, 1 + a * m], [lo, 1 - a * m]].forEach(([d, h], i) => marks[i](a > 0.5 ? [[xL - d, -0.12, -A * h], [xL - d, -0.12, A * h]] : []))
      const { L, put } = k.labels()
      put(xL - hi, 0, A * (1 + m) + 0.33, `max ${(1 + m).toFixed(2)}`, a, { c: 'var(--current)' }); put(xL - lo, 0, -A * (1 - m) - 0.4, `min ${(1 - m).toFixed(2)}`, a, { c: 'var(--current)' })
      put(xL - len + 0.1, 0, 1.75, 'voltage', 1, { c: 'var(--e-field)' }); put(xL + 0.25, 0, -1.4, 'load', 1); put(xL - len / 2, 0, -2.65, '50 Ω line', 1); put(xL - 4.2, 0, 2.2, 'reflected wave = ?', 1 - 3 * a, { big: true })
      return L
    }
  },
})
const load = standing(x => [25, x], { min: -100, max: 100, at: [-50, -50], name: 'Reactance of the load' }, [
    ['figures3d/tutorial2/load-0.webp', 'figures3d/tutorial2/load-0-dark.webp'],
    ['figures3d/tutorial2/load-1.webp', 'figures3d/tutorial2/load-1-dark.webp'],
  ])
/** From the thin half-wave dipole, 73 + j42.5, to the resonant one, about 70 ohm. */
const dipole = standing(x => [70 + 3 * x / 42.5, x], { min: 0, max: 42.5, at: [42.5, 42.5, 0], name: 'Reactance of the dipole' }, [
    ['figures3d/tutorial2/dipole-0.webp', 'figures3d/tutorial2/dipole-0-dark.webp'],
    ['figures3d/tutorial2/dipole-1.webp', 'figures3d/tutorial2/dipole-1-dark.webp'],
    ['figures3d/tutorial2/dipole-2.webp', 'figures3d/tutorial2/dipole-2-dark.webp'],
  ])

// ---- L-networks -----------------------------------------------------------------------------------------------------
interface Step { k: 'b' | 'x', d: number }                              // a shunt part changes b, a series part changes x (both normalised)
const move = (z: C, m: Step, u: number): C => { if (m.k === 'x') return [z[0], z[1] + u * m.d]; const n = z[0] ** 2 + z[1] ** 2, g = z[0] / n, b = -z[1] / n + u * m.d, q = g * g + b * b; return [g / q, -b / q] }
/** The value of a part in a 50 ohm system at the frequency f. */
export const part = (m: Step, u: number, f: number) => {
  const w = TAU * f, v = Math.abs(m.d) * u, cap = (m.k === 'b') === (m.d > 0), q = m.k === 'b' ? cap ? v / w / 50 : 50 / w / v : cap ? 1 / w / v / 50 : v * 50 / w
  return cap ? `C = ${(q * 1e12).toFixed(2)} pF` : `L = ${(q * 1e9).toFixed(q > 9.95e-9 ? 1 : 2)} nH`
}
const network = (zl: C, f: number, ways: [Step[], Step[]], names: [string, string], stills: [string, string][]): Figure => ({
  stills, tiles: [space(7.2, 6.4)], view: { tilt: 0.68, turn: 0.32, head: 2.1, foot: 0.2 }, seconds: [0.6, 0.1], paper: 1,
  dial: {
    min: -2, max: 2, step: 0.01, at: [0, 2, -2], seconds: 5, name: 'Values of the components',
    text: v => { const m = Math.abs(v), w = ways[v < 0 ? 1 : 0], z = m > 1 ? move(move(zl, w[0], 1), w[1], m - 1) : move(zl, w[0], m), g = abs(toGamma(z)); return `${m < 0.01 ? 'No network' : m <= 1 ? part(w[0], m, f) : `${part(w[0], 1, f)}, ${part(w[1], m - 1, f)}`}: |Γ| = ${g.toFixed(2)}` },
  },
  make(s, c) {
    const k = kit(s), R = 3.6, H = 2.1, na = 25, nb = 73, floor = k.surface(na, nb, c.plate, { flat: true }), ramp = k.ramp(c.plate, calm(c)), at = (g: C, up = 0): P3 => [R * g[0], R * g[1], 0.02 + H * abs(g) + up]
    for (let i = 0; i < na; i++) for (let j = 0; j < nb; j++) { const q = i / (na - 1), a = TAU * j / (nb - 1); floor.set(i, j, ...at([q * Math.cos(a), q * Math.sin(a)]), ramp(0.9 * (1 - q * q))) }
    floor.done()
    const ring = (centre: number, r: number, n = 72) => Array.from({ length: n + 1 }, (_, i): P3 => { const a = TAU * i / n; return at([centre + r * Math.cos(a), r * Math.sin(a)], 0.015) })
    k.wire(72, c.ink, 0.045)(ring(0, 1))
    for (const r of [0.2, 0.5, 2, 5]) k.wire(72, c.ink, 0.011)(ring(r / (1 + r), 1 / (1 + r)))
    for (const x of [0.2, 0.5, 1, 2, 5, -0.2, -0.5, -1, -2, -5]) k.wire(40, c.ink, 0.011)(Array.from({ length: 41 }, (_, j) => at(toGamma([Math.tan(j / 40 * 1.5695), x]), 0.015)))
    k.wire(1, c.ink, 0.011)([at([-1, 0], 0.015), at([0, 0], 0.015)]); k.wire(1, c.ink, 0.011)([at([0, 0], 0.015), at([1, 0], 0.015)])
    // The circle of the last move, on which the match lies, and the circle of the load, on which the first part moves the point.
    const y = toZ([-toGamma(zl)[0], -toGamma(zl)[1]]), shunt = ways[0][0].k === 'b', last = k.wire(72, c.f, 0.035), first = k.wire(72, c.glass, 0.035)
    const pts = k.balls(3, c.ink, 0.13), now = k.balls(1, c.plus, 0.19), path = [k.wire(60, c.glass, 0.085), k.wire(60, c.f, 0.085)]
    return ({ p, dial: v }) => {
      const m = Math.abs(v), w = ways[v < 0 ? 1 : 0], z1 = move(zl, w[0], 1), on = p[0], u1 = Math.min(1, m), u2 = Math.max(0, m - 1)
      last(on > 0.3 ? ring(shunt ? 0.5 : -0.5, 0.5) : []); first(on > 0.3 ? ring((shunt ? -1 : 1) * (shunt ? y[0] : zl[0]) / (1 + (shunt ? y[0] : zl[0])), 1 / (1 + (shunt ? y[0] : zl[0]))) : [])
      path[0](u1 > 0.01 ? Array.from({ length: 61 }, (_, i) => at(toGamma(move(zl, w[0], u1 * i / 60)), 0.05)) : []); path[1](u2 > 0.01 ? Array.from({ length: 61 }, (_, i) => at(toGamma(move(z1, w[1], u2 * i / 60)), 0.05)) : [])
      const G = toGamma(m > 1 ? move(z1, w[1], u2) : move(zl, w[0], u1)), A = at(toGamma(zl), 0.05), B = at(toGamma(z1), 0.05)
      pts.set(0, ...A); pts.set(1, ...at([0, 0], 0.03), 0.8); pts.set(2, ...B, m > 1 ? 0.7 : 0); pts.done(); now.set(0, ...at(G, 0.08)); now.done()
      const { L, put } = k.labels(), mid = (a: C, q: Step, u: number, out: number) => { const g = toGamma(move(a, q, u)), l = abs(g); return at([g[0] * (1 + out / l), g[1] * (1 + out / l)], 0.15) }
      put(A[0] + (shunt ? 0.75 : -0.75), A[1] + (shunt ? 0.2 : 0.75), A[2] + 0.1, 'load', 1, { big: true }); put(0, -0.5, 0, 'match', m < 1.3 ? 1 : 0)
      put(...mid(zl, w[0], shunt && v < 0 ? 0.9 : 0.5, shunt && v < 0 ? 0.55 : 0.3), names[0], m > 0.6 && on > 0.5 ? 1 : 0, { c: 'var(--accent-text)' }); put(...mid(z1, w[1], shunt && v < 0 ? 0.75 : 0.4, shunt && v < 0 ? -0.62 : 0.3), names[1], m > 1.6 ? 1 : 0, { c: 'var(--accent-text)' })
      put(-R - 0.2, 0.2, H + 0.15, 'short', 1); put(R + 0.1, -0.2, H - 0.2, 'open', 1)
      return L
    }
  },
})
const root = Math.sqrt(2 / 9), half = Math.sqrt(0.24)                   // b on the circle g = 2/3 where r = 1, and x on the circle r = 0.4 where g = 1
const shunt = network([1.2, 0.6], 1e9, [[{ k: 'b', d: 1 / 3 + root }, { k: 'x', d: Math.SQRT1_2 }], [{ k: 'b', d: 1 / 3 - root }, { k: 'x', d: -Math.SQRT1_2 }]], ['parallel', 'series'], [
    ['figures3d/tutorial2/shunt-0.webp', 'figures3d/tutorial2/shunt-0-dark.webp'],
    ['figures3d/tutorial2/shunt-1.webp', 'figures3d/tutorial2/shunt-1-dark.webp'],
    ['figures3d/tutorial2/shunt-2.webp', 'figures3d/tutorial2/shunt-2-dark.webp'],
  ])
const series = network([0.4, -0.2], 2.4e9, [[{ k: 'x', d: 0.2 + half }, { k: 'b', d: half / 0.4 }], [{ k: 'x', d: 0.2 - half }, { k: 'b', d: -half / 0.4 }]], ['series', 'parallel'], [
    ['figures3d/tutorial2/series-0.webp', 'figures3d/tutorial2/series-0-dark.webp'],
    ['figures3d/tutorial2/series-1.webp', 'figures3d/tutorial2/series-1-dark.webp'],
    ['figures3d/tutorial2/series-2.webp', 'figures3d/tutorial2/series-2-dark.webp'],
  ])

// ---- Quarter-wave line ------------------------------------------------------------------------------------------------
const G1 = (Math.SQRT2 - 1) / (Math.SQRT2 + 1)                          // at each of the two steps, 50 to 70.7 ohm and 70.7 to 100 ohm
/** Gamma at the input of a 70.7 ohm line that is q wavelengths long and ends in 100 ohm, for a 50 ohm system. */
export const input = (q: number): C => { const a = 2 * TAU * q, e: C = [G1 * Math.cos(a), -G1 * Math.sin(a)], n: C = [G1 + e[0], e[1]], d: C = [1 + G1 * e[0], G1 * e[1]], m = d[0] ** 2 + d[1] ** 2; return [(n[0] * d[0] + n[1] * d[1]) / m, (n[1] * d[0] - n[0] * d[1]) / m] }
const quarter: Figure = {
  stills: [
    ['figures3d/tutorial2/quarter-0.webp', 'figures3d/tutorial2/quarter-0-dark.webp'],
    ['figures3d/tutorial2/quarter-1.webp', 'figures3d/tutorial2/quarter-1-dark.webp'],
  ],
  tiles: [space(9.4, 6.4, -0.3)], view: { tilt: 0.66, turn: 0.14, head: 1.2, foot: -0.2 }, seconds: [0.1], t0: 0.5, paper: 1,
  dial: { min: 0, max: 0.5, step: 0.005, at: [0, 0.25], seconds: 5, name: 'Length of the line', text: q => `ℓ = ${(14.3 * q).toFixed(1)} cm = ${q.toFixed(2)} λ: ${(100 * abs(input(q)) ** 2).toFixed(0)}% of the power reflected` },
  make(s, c) {
    // Lanes from the back: the line itself with the incident wave, the wave reflected at the first step, all waves that come back from the load end, and their sum.
    const k = kit(s), xa = -0.6, lam = 4.8, x0 = -4.7, len = xa - x0, ys = [2.7, 0.9, -0.9, -2.7], inc = planeWave(s, c, { n: 32, x0, len, y: ys[0], z: 0.75, h: false, r: 0.034 }), back = [1, 2, 3].map(i => planeWave(s, c, { n: 32, x0, len, y: ys[i], z: 0.55, h: false, r: i === 3 ? 0.05 : 0.036 }))
    k.box(len, 0.85, 0.08, c.copper, x0 + len / 2, ys[0], -0.05); const mid = k.box(1, 0.5, 0.08, c.copper, 0, ys[0], -0.05), end = k.box(0.6, 0.8, 0.8, c.glass, 0, ys[0], 0.2)
    const faces = [k.glass(0.04, 6.6, 1.5, c.ink, xa, 0.1, 0.55, 0.14)]
    return ({ t, dial: q }) => {
      const l = Math.max(0.001, q * lam), K = TAU / lam, w = TAU * t / 4.5, all = input(q), more: C = [all[0] - G1, all[1]], A = 0.8, big = 3 * A                      // the waves that come back are drawn 3 times larger
      mid.scale.x = l; mid.position.x = xa + l / 2; end.position.x = xa + l + 0.32; faces[0].visible = true
      const wave = (g: C) => (x: number) => big * (g[0] * Math.cos(K * (x - xa) + w) - g[1] * Math.sin(K * (x - xa) + w))
      inc(x => A * Math.cos(K * (x - xa) - w)); back[0](wave([G1, 0])); back[1](wave(more)); back[2](wave(all))
      const { L, put } = k.labels()
      put(x0 + 0.8, ys[0] - 0.75, 0, '50 Ω line', 1); put(xa + l / 2, ys[0] + 0.62, 0.25, '70.7 Ω', l > 0.9 ? 1 : 0); put(xa + l + 0.45, ys[0] + 0.2, 1.05, '100 Ω', 1)
      const X = xa + 2.45; put(X, ys[1], 0.5, 'reflected at the input', 1, { c: 'var(--e-field)' }); put(X, ys[2], 0.5, 'reflected at the load', 1, { c: 'var(--e-field)' }); put(X, ys[3], 0.5, 'both together', 1, { big: true, c: 'var(--e-field)' })
      return L
    }
  },
}

export const figures: Record<string, Figure> = { load, dipole, shunt, series, quarter }

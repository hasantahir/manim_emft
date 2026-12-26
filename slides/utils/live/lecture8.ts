// The live figures of Lecture 8 (components/Live8.vue):
//   sphere  the plane of the impedance z becomes the Smith chart: along the lines to the top of a sphere, a turn by 90 degrees, and flat again
//   line    the reflection coefficient of the antenna at 2.4 GHz along its line: one turn for each half wavelength
import { TAU, ease, kit, space } from './kit'
import type { Figure, P3 } from './kit'

type C = [number, number]
const div = (a: C, b: C): C => { const m = b[0] * b[0] + b[1] * b[1]; return [(a[0] * b[0] + a[1] * b[1]) / m, (a[1] * b[0] - a[0] * b[1]) / m] }
export const toGamma = (z: C): C => div([z[0] - 1, z[1]], [z[0] + 1, z[1]])
export const toZ = (g: C): C => div([1 + g[0], g[1]], [1 - g[0], -g[1]])

/** The place of z = [r, x] on the way: s from 0 (plane) to 1 (sphere of radius 1), 2 (sphere turned by 90 degrees) and 3 (chart). */
function place(z: C, s: number): P3 {
  const n = z[0] * z[0] + z[1] * z[1], S: P3 = [2 * z[0] / (n + 1), 2 * z[1] / (n + 1), (n - 1) / (n + 1)]
  if (s <= 1) {                                                          // along the line from the top N = (0, 0, 1) to z
    const l = Math.sqrt(n + 1), d = 1 / ((1 - s) / l + s * l / 2), k = d / l
    return [z[0] * k, z[1] * k, 1 - k]
  }
  const a = Math.min(1, s - 1) * Math.PI / 2, T: P3 = [S[0] * Math.cos(a) + S[2] * Math.sin(a), S[1], S[2] * Math.cos(a) - S[0] * Math.sin(a)]
  if (s <= 2) return T
  const u = s - 2, w = 1 / ((1 - u) + u * (1 - T[2]))                     // and along the line from the top to the plane of the chart
  return [T[0] * w, T[1] * w, 1 + (T[2] - 1) * w]
}
const sphere: Figure = {
  stills: [
    ['figures3d/lecture8/sphere-0.webp', 'figures3d/lecture8/sphere-0-dark.webp'],
    ['figures3d/lecture8/sphere-1.webp', 'figures3d/lecture8/sphere-1-dark.webp'],
    ['figures3d/lecture8/sphere-2.webp', 'figures3d/lecture8/sphere-2-dark.webp'],
  ],
  tiles: [space(8.6, 7.4)], view: { tilt: 0.62, turn: 0.3, head: 2.3, foot: -1.4 }, seconds: [0.1, 0.1], paper: 2,
  dial: { min: 0, max: 3, step: 0.01, at: [0, 1, 3], seconds: 5, name: 'From the plane to the chart', text: s => s < 0.02 ? 'plane of the impedance z = r + jx' : s < 0.98 ? 'towards the sphere' : s < 1.02 ? 'the same points on a sphere' : s < 2 ? 'the sphere turns by 90°' : s < 2.98 ? 'towards the chart' : 'Smith chart: plane of Γ' },
  make(s, c) {
    const k = kit(s), R = 4.1, na = 61, nb = 61, f = k.surface(na, nb, c.plate, { flat: true }), ramp = k.ramp(c.plate, c.current), rs = [0, 0.2, 0.5, 1, 2, 5], xs = [0, 0.2, 0.5, 1, 2, 5, -0.2, -0.5, -1, -2, -5]
    const cr = rs.map(r => k.wire(64, c.f, r === 1 ? 0.055 : 0.03)), cx = xs.map(x => k.wire(40, c.ink, x ? 0.018 : 0.035)), pts = k.balls(3, c.ink, 0.13), ant = k.balls(1, c.plus, 0.2)
    const all: C[] = [], n0 = 1e-4                                      // the points of the surface: circles and rays round z = 0
    for (let i = 0; i < na; i++) for (let j = 0; j < nb; j++) { const a = Math.PI * (i / (na - 1) - 0.5), q = Math.tan(j / (nb - 1) * 1.5695); all.push([q * Math.cos(a), q * Math.sin(a)]) }
    return ({ dial }) => {
      const U = 1.35 + 0.9 * ease(dial, 0.2, 1) + 0.5 * ease(dial, 2, 3), x0 = -2.3 * (1 - ease(dial, 0.1, 1.2)), up = 0.05 + 0.3 * U * ease(dial, 0, 0.8) * (1 - ease(dial, 2.1, 3))
      const at = (z: C, lift = 0): P3 => { const [a, b, h] = place(z, dial), l = Math.hypot(a, b) * U, q = l > R ? R / l : 1; return [x0 + a * U * q, b * U * q, up + h * U * (dial < 0.02 ? 0 : 1) + lift] }
      all.forEach((z, n) => { const g = toGamma(z); f.set(Math.floor(n / nb), n % nb, ...at(z), ramp(0.9 * (1 - g[0] * g[0] - g[1] * g[1]))) }); f.done()
      cr.forEach((w, i) => w(Array.from({ length: 65 }, (_, j) => { const u = -1 + 2 * j / 64; return at([rs[i] + n0, Math.tan(u * 1.5695)], 0.02) })))
      cx.forEach((w, i) => w(Array.from({ length: 41 }, (_, j) => at([Math.tan(j / 40 * 1.5695), xs[i]], 0.02))))
      const flat = ease(dial, 2.4, 3), P = [at([0, 0]), at([1, 0]), at([dial < 0.02 ? 9 : 900, 0])]
      P.forEach((q, i) => pts.set(i, ...q, i === 2 && dial < 0.5 ? 0 : 1)); pts.done()
      const A = at([0.4, 0.8]); ant.set(0, ...A); ant.done()
      s.look(0.62 + 0.62 * flat, (0.3 + 0.55 * ease(dial, 0.3, 1)) * (1 - ease(dial, 2, 3)))
      const { L, put } = k.labels()
      put(P[0][0] - (dial > 1.5 ? 0.85 : 0.55), P[0][1] - 0.35, P[0][2] - 0.1, dial > 2.5 ? '0: short' : '0', 1, { big: dial <= 2.5 }); put(P[1][0] + 0.1, P[1][1] - 0.42, P[1][2], '1', 1, { big: true })
      put(P[2][0] + (dial > 2.5 ? 0.85 : 0), P[2][1] - 0.35, P[2][2] + 0.15, dial > 2.5 ? '∞: open' : '∞', ease(dial, 0.6, 0.95), { big: dial <= 2.5 })
      put(A[0] - 0.2, A[1] + 0.5, A[2] + 0.1, 'antenna', 1, { c: 'var(--current)' })
      put(x0 + 2.9, 0.25, 0.35, 'r', 1 - ease(dial, 0, 0.15), { big: true }); put(x0 - 0.4, 3.5, 0.2, 'jx', 1 - ease(dial, 0, 0.15), { big: true })
      return L
    }
  },
}

export const LINE = 68                                                    // mm, the wavelength on the board at 2.4 GHz
const G0 = toGamma([0.4, 0.8])
const line: Figure = {
  stills: [
    ['figures3d/lecture8/line-0.webp', 'figures3d/lecture8/line-0-dark.webp'],
    ['figures3d/lecture8/line-1.webp', 'figures3d/lecture8/line-1-dark.webp'],
    ['figures3d/lecture8/line-2.webp', 'figures3d/lecture8/line-2-dark.webp'],
  ],
  tiles: [space(11.4, 4.6, 0.1)], view: { tilt: 0.3, turn: -0.92, head: 2.5, foot: -2.4 }, seconds: [0.1, 0.1], paper: 2,
  dial: {
    min: 0, max: 0.5, step: 0.001, at: [0, 97.13 / 720, 0.5], seconds: 5, name: 'Distance from the antenna',
    text: d => { const a = -2 * TAU * d, g: C = [G0[0] * Math.cos(a) - G0[1] * Math.sin(a), G0[0] * Math.sin(a) + G0[1] * Math.cos(a)], z = toZ(g), X = Math.round(50 * z[1]); return `${(LINE * d).toFixed(0)} mm: Z = ${(50 * z[0]).toFixed(0)}${X ? ` ${X < 0 ? '−' : '+'} j${Math.abs(X)}` : ''} Ω` },
  },
  make(s, c) {
    const k = kit(s), Lx = 9.6, xL = 4.9, Rr = 2.0, X = (d: number) => xL - Lx * d / 0.5, bar = k.wire(1, c.copper, 0.07), trail = k.wire(120, c.current, 0.05), ghost = k.wire(120, c.f, 0.018)
    const rim = k.wire(72, c.ink, 0.035), one = k.wire(60, c.f, 0.035), re = k.wire(1, c.ink, 0.02), arm = k.wire(1, c.current, 0.05), tip = k.balls(1, c.current, 0.15), end = k.balls(1, c.plus, 0.2)
    const disc = k.rod(Rr, 0.02, 'x', c.glass, 0, 0, 0, 0.22), Q = (d: number): C => { const a = -2 * TAU * d; return [G0[0] * Math.cos(a) - G0[1] * Math.sin(a), G0[0] * Math.sin(a) + G0[1] * Math.cos(a)] }
    const at = (x: number, g: C): P3 => [x, -g[0] * Rr, g[1] * Rr]        // seen from the transmitter: the real part to the right, the imaginary part up
    return ({ dial }) => {
      const x = X(dial), g = Q(dial), n = Math.max(1, Math.round(120 * dial / 0.5))
      bar([[X(0.5) - 0.3, 0, 0], [xL, 0, 0]]); disc.position.x = x
      ghost(Array.from({ length: 121 }, (_, i) => at(X(0.5 * i / 120), Q(0.5 * i / 120)))); trail(dial > 0.002 ? Array.from({ length: n + 1 }, (_, i) => at(X(dial * i / n), Q(dial * i / n))) : [])
      rim(Array.from({ length: 73 }, (_, i) => at(x, [Math.cos(TAU * i / 72), Math.sin(TAU * i / 72)]))); one(Array.from({ length: 61 }, (_, i) => at(x, [0.5 + 0.5 * Math.cos(TAU * i / 60), 0.5 * Math.sin(TAU * i / 60)])))
      re([at(x, [-1, 0]), at(x, [1, 0])]); arm([at(x, [0, 0]), at(x, g)]); tip.set(0, ...at(x, g)); tip.done(); end.set(0, xL, 0, 0); end.done()
      const { L, put } = k.labels()
      put(xL + 1.5, 0, -0.35, 'antenna', 1); put(X(0.5) - 0.2, 0, -0.5, 'transmitter', dial < 0.36 ? 1 : 0); const q = at(x, [g[0] * 1.32, g[1] * 1.32]); put(...q, 'Γ', 1, { big: true, c: 'var(--current)' })
      return L
    }
  },
}

export const figures: Record<string, Figure> = { sphere, line }

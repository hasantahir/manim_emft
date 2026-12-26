// The live figures of Tutorial 6 (components/LiveT6.vue):
//   comb      the harmonics of a clock of 10 to 60 MHz, and the three lines that the telescope saw (Problem 1)
//   distance  the field of one satellite at 10 m to 550 km (Problem 2)
//   sky       4,408 satellites round the Earth, and those above the horizon of a telescope (the poll)
//   cap       the sky over the telescope, to scale, for 100 to 10,000 satellites
// The numbers are those of eng3023/satellites/constellation.py: satellites spread evenly at 550 km.
import { TAU, ease, kit, metres, space } from './kit'
import type { Figure, P3 } from './kit'

const PI = Math.PI, minus = (v: number) => `${v < -0.5 ? '−' : ''}${Math.abs(v).toFixed(0)}`

// ---- Harmonics -----------------------------------------------------------------------------------------------------------
const SEEN = [125, 150, 175]
/** The harmonic of the clock f0 that lies on the line f (both in MHz), or 0. */
export const harmonic = (f0: number, f: number) => { const n = Math.round(f / f0); return Math.abs(n * f0 - f) < 0.6 ? n : 0 }
const comb: Figure = {
  stills: [
    ['figures3d/tutorial6/comb-0.webp', 'figures3d/tutorial6/comb-0-dark.webp'],
    ['figures3d/tutorial6/comb-1.webp', 'figures3d/tutorial6/comb-1-dark.webp'],
  ],
  tiles: [space(10.4, 5.4)], view: { tilt: 0.6, turn: 0.36, head: 2.3 }, seconds: [0.1], paper: 1,
  dial: { min: 10, max: 60, step: 0.5, at: [40, 25], seconds: 3, name: 'Clock frequency', text: f => `clock at ${f.toFixed(1).replace('.0', '')} MHz: ${SEEN.filter(v => harmonic(f, v)).length} of 3 lines` },
  make(s, c) {
    // On the floor: the lines f = n f0, one for each harmonic. The row of bars is the clock that the slider sets. The heights have no meaning.
    const k = kit(s), X = (f: number) => -4.8 + 0.048 * f, Y = (f0: number) => -2.3 + 0.092 * (f0 - 10), H = 1.5
    k.box(9.8, 4.9, 0.08, c.plate, 0, 0, -0.05)
    for (let n = 1; n <= 20; n++) { const top = Math.min(60, 200 / n); if (top > 10) k.wire(1, c.ink, 0.013)([[X(10 * n), Y(10), 0.01], [X(top * n), Y(top), 0.01]]) }
    for (const f of SEEN) { k.glass(0.05, 4.9, H + 0.3, c.f, X(f), 0, (H + 0.3) / 2, 0.42); k.wire(1, c.f, 0.03)([[X(f), -2.45, 0], [X(f), 2.45, 0]]) }
    const miss = k.bars(20, c.minus), hit = k.bars(20, c.current), rail = k.wire(1, c.current, 0.03)
    return ({ dial: f0 }) => {
      const y = Y(f0); rail([[X(0), y, 0.02], [X(200), y, 0.02]])
      for (let i = 0; i < 20; i++) { const f = (i + 1) * f0, on = f <= 200.5, ok = SEEN.some(v => Math.abs(v - f) < 0.6); miss.set(i, X(f), y, 0, on && !ok ? 0.09 : 0, 0.09, H * 0.72); hit.set(i, X(f), y, 0, on && ok ? 0.14 : 0, 0.14, H) }
      miss.done(); hit.done()
      const { L, put } = k.labels()
      SEEN.forEach(f => { put(X(f), 2.45, H + 0.65, `${f}`, 1, { c: 'var(--accent-text)' }); const n = harmonic(f0, f); put(X(f), y, H + 0.32, `${n}`, n ? 1 : 0, { big: true, c: 'var(--current)' }) })
      for (const f of [0, 50, 100, 200]) put(X(f), -2.85, 0, f === 200 ? '200 MHz' : `${f}`, 1)
      return L
    }
  },
}

// ---- One satellite: 20 dB less for each factor of ten ----------------------------------------------------------------------
/** Field in dBuV/m at d metres of a source that gives 30 at 10 m. */
export const field = (d: number) => 30 - 20 * Math.log10(d / 10)
const FAR = Math.log10(550e3)
const distance: Figure = {
  stills: [
    ['figures3d/tutorial6/distance-0.webp', 'figures3d/tutorial6/distance-0-dark.webp'],
    ['figures3d/tutorial6/distance-1.webp', 'figures3d/tutorial6/distance-1-dark.webp'],
  ],
  tiles: [space(10.8, 3.2, 0.2)], view: { tilt: 0.3, turn: 0.2, head: 4.4 }, seconds: [0.1], paper: 1,
  dial: { min: 1, max: FAR, step: 0.005, at: [1, FAR], seconds: 5, name: 'Distance', text: (q, step) => `${metres(10 ** q)}: ${step || q < 1.01 ? `${minus(field(10 ** q))} dBµV/m` : '?'}` },
  make(s, c) {
    const k = kit(s), X = (q: number) => -4.5 + 1.9 * (q - 1), Z = (v: number) => 0.04 * (v + 70), n = 61, ramp = k.ramp(c.plate, c.e), top = k.surface(n, 2, c.plate, { flat: true }), face = k.surface(n, 2, c.plate, { flat: true, opacity: 0.85 }), D = 1.0
    for (let i = 0; i < n; i++) { const q = 1 + (FAR - 1) * i / (n - 1), z = Z(field(10 ** q)), hue = ramp(0.75 - 0.65 * i / (n - 1)); for (const j of [0, 1]) { top.set(i, j, X(q), j ? D : -D, z, hue); face.set(i, j, X(q), -D, j ? z : 0, hue) } }
    top.done(); face.done(); k.wire(1, c.e, 0.05)([[X(1), -D, Z(30)], [X(FAR), -D, Z(field(550e3))]])
    k.glass(X(FAR) - X(1) + 1.2, 2 * D + 0.6, 0.05, c.f, (X(FAR) + X(1)) / 2 + 0.2, 0, Z(-62), 0.5)
    const marks = [1, 2, 3, 4, 5]; for (const q of marks) k.wire(1, c.ink, 0.02)([[X(q), -D - 0.02, 0], [X(q), -D - 0.02, Z(field(10 ** q))]]); k.wire(1, c.ink, 0.03)([[X(1), -D, 0], [X(FAR), -D, 0]])
    const body = k.box(0.34, 0.5, 0.34, c.ink, 0, 0, 0), wings = [-1, 1].map(() => k.box(0.42, 0.62, 0.04, c.glass, 0, 0, 0))
    return ({ dial: q, p }) => {
      const x = X(q), z = Z(field(10 ** q)) + 0.42; body.position.set(x, 0, z); wings.forEach((w, i) => w.position.set(x, (i ? 1 : -1) * 0.62, z))
      const { L, put } = k.labels()
      marks.forEach(m => put(X(m), -D - 0.75, 0, ['10 m', '100 m', '1 km', '10 km', '100 km'][m - 1], 1)); put(x + (q > 4 ? 0 : 0.95), 0, z + 0.62, q < 1.01 || p[0] > 0 ? `${minus(field(10 ** q))} dBµV/m` : '?', 1, { big: true, c: 'var(--e-field)' })
      put(X(1.62), -D - 0.1, Z(-62) + 0.32, 'telescope limit: −62', 1, { c: 'var(--accent-text)' })
      return L
    }
  },
}

// ---- The constellation --------------------------------------------------------------------------------------------------------
const R = 6371, HEIGHT = 550
/** Mean number above the horizon, and the number overhead that gives the same power. */
export const inView = (n: number) => n * HEIGHT / (2 * (R + HEIGHT))
export const overhead = (n: number) => n * HEIGHT ** 2 / (4 * R * (R + HEIGHT)) * Math.log(((R + HEIGHT) ** 2 - R ** 2) / HEIGHT ** 2)
/** Level of the sum in dB over the limit of the telescope; one satellite overhead is 2.4 dB below it. */
export const over = (n: number) => 10 * Math.log10(overhead(n)) - 2.4
/** n circular orbits in random directions: this spreads the satellites evenly. The function gives the place of one, for a radius of 1. */
function orbits(n: number, seconds: number) {
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, A = new Float32Array(6 * n), o = [0, 0, 0]
  for (let i = 0; i < n; i++) {
    const z = 2 * rnd() - 1, a = TAU * rnd(), r = Math.sqrt(1 - z * z), n0 = [r * Math.cos(a), r * Math.sin(a), z], h = Math.hypot(n0[0], n0[1]) || 1, u = [-n0[1] / h, n0[0] / h, 0], v = [n0[1] * u[2] - n0[2] * u[1], n0[2] * u[0] - n0[0] * u[2], n0[0] * u[1] - n0[1] * u[0]], b = TAU * rnd(), C = Math.cos(b), S = Math.sin(b)
    for (let q = 0; q < 3; q++) { A[6 * i + q] = C * u[q] + S * v[q]; A[6 * i + 3 + q] = -S * u[q] + C * v[q] }
  }
  return (t: number) => { const C = Math.cos(TAU * t / seconds), S = Math.sin(TAU * t / seconds); return (i: number) => { for (let q = 0; q < 3; q++) o[q] = C * A[6 * i + q] + S * A[6 * i + 3 + q]; return o } }
}
/** Many small satellites as one part. */
function specks(s: Parameters<Figure['make']>[0], n: number, colour: string, r: number, opacity = 1) {
  const T = s.three, M = new T.Matrix4(), o = new T.InstancedMesh(new T.OctahedronGeometry(1), s.mat(colour, { emissive: colour, emissiveIntensity: 0.35, ...(opacity < 1 ? { transparent: true, opacity } : {}) }), n)
  o.frustumCulled = false; s.scene.add(o); let i = 0
  return { add(x: number, y: number, z: number, k = 1) { if (i < n) o.setMatrixAt(i++, M.makeScale(r * k, r * k, r * k).setPosition(x, y, z)) }, done() { o.count = i; i = 0; o.instanceMatrix.needsUpdate = true } }
}
const sky: Figure = {
  stills: [
    ['figures3d/tutorial6/sky-0.webp', 'figures3d/tutorial6/sky-0-dark.webp'],
    ['figures3d/tutorial6/sky-1.webp', 'figures3d/tutorial6/sky-1-dark.webp'],
  ],
  tiles: [space(6.6, 3.0)], view: { tilt: 0.3, turn: 0.3, head: 3.7, foot: -3.3 }, seconds: [1.2], paper: 1,
  make(s, c) {
    const k = kit(s), n = 4408, r = 2.6, rs = r * (R + HEIGHT) / R, at = orbits(n, 60), all = specks(s, n, c.ink, 0.026), seen = specks(s, 320, c.current, 0.055), m = 72
    k.ball(r, c.plateSide, 0, 0, 0)
    for (let j = 1; j < 6; j++) { const z = r * Math.cos(PI * j / 6), q = r * Math.sin(PI * j / 6); k.wire(m, c.minus, 0.012)(Array.from({ length: m + 1 }, (_, i): P3 => [q * Math.cos(TAU * i / m), q * Math.sin(TAU * i / m), z])) }
    for (let j = 0; j < 6; j++) { const a = PI * j / 6; k.wire(m, c.minus, 0.012)(Array.from({ length: m + 1 }, (_, i): P3 => [r * Math.sin(TAU * i / m) * Math.cos(a), r * Math.sin(TAU * i / m) * Math.sin(a), r * Math.cos(TAU * i / m)])) }
    const plane = k.disc(Math.sqrt(rs * rs - r * r), c.f, 0.4, r + 0.01), rim = k.wire(m, c.f, 0.022), a = Math.sqrt(rs * rs - r * r)
    k.rod(0.03, 0.14, 'z', c.ink, 0, 0, r + 0.07); k.disc(0.1, c.ink, 1, r + 0.15)
    return ({ p, t }) => {
      const on = ease(p[0]), where = at(t); let count = 0
      for (let i = 0; i < n; i++) { const o = where(i), z = rs * o[2]; if (z > r) { count++; if (on > 0.02) { seen.add(rs * o[0], rs * o[1], z, 0.5 + 0.5 * on); continue } } all.add(rs * o[0], rs * o[1], z, 1 - 0.35 * on) }
      all.done(); seen.done(); plane.visible = on > 0.02; plane.scale.set(on || 1, 1, on || 1); rim(on > 0.02 ? Array.from({ length: m + 1 }, (_, i): P3 => [a * on * Math.cos(TAU * i / m), a * on * Math.sin(TAU * i / m), r + 0.02]) : [])
      const { L, put } = k.labels()
      put(0, 0, r + 0.75, 'telescope', 1 - 3 * on); put(0, 0, r + 0.95, `${count} above the horizon`, on, { big: true, c: 'var(--current)' }); put(0, 0, -r - 0.95, '4,408 satellites, 550 km up', 1)
      return L
    }
  },
}
const cap: Figure = {
  stills: [
    ['figures3d/tutorial6/cap-0.webp', 'figures3d/tutorial6/cap-0-dark.webp'],
  ],
  tiles: [space(10.4, 6.6)], view: { tilt: 0.34, turn: 0.1, head: 1.3, foot: -1.0 }, seconds: [], paper: 0,
  dial: { min: 2, max: 4, step: 0.005, at: [Math.log10(4408)], seconds: 1, name: 'Number of satellites', text: q => { const n = Math.abs(q - Math.log10(4408)) < 0.004 ? 4408 : 10 * Math.round(10 ** q / 10); return `${n.toLocaleString('en-GB')} satellites: ${inView(n).toFixed(0)} in view` } },
  make(s, c) {
    // To scale: 1 unit is 600 km. The telescope is at (0, 0, 0), and the plane through it is its horizon.
    const k = kit(s), U = 1 / 600, r = R * U, rs = (R + HEIGHT) * U, N = 10000, at = orbits(N, 80), low = specks(s, 1200, c.minus, 0.05), seen = specks(s, 640, c.current, 0.075), ways = k.wire(1200, c.current, 0.008)
    const na = 25, nb = 73, ground = k.surface(na, nb, c.plateSide), edge = Math.sqrt(rs * rs - r * r), out = 4.95
    for (let i = 0; i < na; i++) for (let j = 0; j < nb; j++) { const q = out * i / (na - 1), a = TAU * j / (nb - 1); ground.set(i, j, q * Math.cos(a), q * Math.sin(a), Math.sqrt(r * r - q * q) - r - 0.02) }
    ground.done()
    k.disc(edge, c.f, 0.16, 0); k.wire(72, c.f, 0.03)(Array.from({ length: 73 }, (_, i): P3 => [edge * Math.cos(TAU * i / 72), edge * Math.sin(TAU * i / 72), 0]))
    k.rod(0.035, 0.18, 'z', c.ink, 0, 0, 0.09); k.disc(0.14, c.ink, 1, 0.19)
    return ({ t, dial }) => {
      const n = Math.round(10 ** dial), where = at(t), rays: P3[] = []
      for (let i = 0; i < n; i++) {
        const o = where(i), z = rs * o[2] - r; if (z < -0.62) continue
        const x = rs * o[0], y = rs * o[1]; if (z <= 0) { low.add(x, y, z); continue }
        const d = Math.hypot(x, y, z); seen.add(x, y, z, 0.6 + 1.1 * HEIGHT * U / d); rays.push([0, 0, 0.2], [x, y, z])       // larger when its power at the telescope is larger
      }
      low.done(); seen.done(); ways(rays.slice(0, 1200))
      const { L, put } = k.labels(), eq = overhead(n), v = over(n)
      put(0, 0, 1.75, `as ${eq < 9.95 ? eq.toFixed(1) : eq.toFixed(0)} overhead: ${Math.abs(v).toFixed(0)} dB ${v < 0 ? 'below' : 'above'} the limit`, 1, { big: true, c: 'var(--current)' }); put(0, -5.1, -1.5, 'horizon: 2,700 km away', 1, { c: 'var(--accent-text)' })
      return L
    }
  },
}

export const figures: Record<string, Figure> = { comb, distance, sky, cap }

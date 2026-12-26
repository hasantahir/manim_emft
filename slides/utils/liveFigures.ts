// The figures of components/LiveFigure.vue. Each one is a plate, the parts that stand on it, and a function that
// draws one moment. Every length and every number on the screen is calculated here:
//   meters    two voltmeters on the same two points, round a changing flux
//   circuit   a circuit loop, and the flux of its own current (Biot and Savart, four straight wires)
//   trace     the electric field under a 15 cm trace, V = cos(wt - 2 pi x / lambda), effective permittivity 3.2
//   helix     a phasor in time, its projection on the real axis, and its derivative
//   currents  conduction and displacement current in seawater, for the same electric field
import type { Palette, Stage, Tile } from './field3d'

export interface Label { x: number, y: number, t: string, o: number, c?: string, big?: boolean }
export interface Moment { p: number[], t: number, dial: number }        // progress of each click (0 to 1), time in s, position of the dial
export interface Dial {
  min: number, max: number, step: number, name: string
  at: number[]                                                          // its position after 0, 1, 2 clicks
  seconds: number                                                       // time to go there
  text?: (v: number) => string
  pick?: boolean                                                        // the figure itself can be pulled along x
}
export interface Figure {
  tiles: Tile[]
  view: { tilt?: number, turn?: number, head?: number, fov?: number }
  seconds: number[]                                                     // how long the change after each click takes
  dial?: Dial
  t0?: number                                                           // the moment at which the figure starts, and stands still
  paper: number                                                         // the state (number of clicks) that the PDF shows
  make: (s: Stage, c: Palette) => (m: Moment) => Label[]
}

const TAU = 2 * Math.PI
type P3 = [number, number, number]
const plate = (w: number, h: number, cx = 0): Tile => ({ cx, shape: 'rect', w, h, color: 'e', grid: 1, gain: 0, field: () => [0, 0], probes: [] })

/** The parts from which the figures are built. */
function kit(s: Stage) {
  const { three: T, scene, mat } = s, M = new T.Matrix4()
  const add = (o: any, shadow = true) => { o.castShadow = shadow; o.frustumCulled = false; scene.add(o); return o }
  return {
    /** A bent wire of up to n straight pieces. The function that comes back moves it. */
    wire(n: number, colour: string, r: number) {
      const m = mat(colour), rod = add(new T.InstancedMesh(new T.CylinderGeometry(1, 1, 1, 14), m, n)), knee = add(new T.InstancedMesh(new T.SphereGeometry(1, 14, 10), m, n + 1))
      const q = new T.Quaternion(), up = new T.Vector3(0, 1, 0), a = new T.Vector3(), b = new T.Vector3(), d = new T.Vector3(), k = new T.Vector3()
      return (pts: P3[]) => {
        for (let i = 0; i <= n; i++) knee.setMatrixAt(i, i < pts.length ? M.makeScale(r, r, r).setPosition(...pts[i]) : M.makeScale(0, 0, 0))
        for (let i = 0; i < n; i++) {
          if (i + 1 >= pts.length) { rod.setMatrixAt(i, M.makeScale(0, 0, 0)); continue }
          a.set(...pts[i]); b.set(...pts[i + 1]); d.subVectors(b, a)
          const l = Math.max(d.length(), 1e-6)
          q.setFromUnitVectors(up, d.normalize())
          rod.setMatrixAt(i, M.compose(a.add(b).multiplyScalar(0.5), q, k.set(r, l, r)))
        }
        rod.instanceMatrix.needsUpdate = knee.instanceMatrix.needsUpdate = true
      }
    },
    /** Small balls: a current, or the points of a curve. */
    balls(n: number, colour: string, r: number, shadow = true) {
      const o = add(new T.InstancedMesh(new T.SphereGeometry(1, 12, 9), mat(colour, { emissive: colour, emissiveIntensity: 0.2 }), n), shadow)
      return { set(i: number, x: number, y: number, z: number, k = 1) { o.setMatrixAt(i, M.makeScale(r * k, r * k, r * k).setPosition(x, y, z)) }, done() { o.instanceMatrix.needsUpdate = true } }
    },
    box(w: number, h: number, d: number, colour: string, x: number, y: number, z: number) { const b = add(new T.Mesh(new T.BoxGeometry(w, h, d), mat(colour))); b.position.set(x, y, z); return b },
    disc(r: number, colour: string, opacity: number, z = 0.016) { const b = add(new T.Mesh(new T.CylinderGeometry(r, r, 0.03, 72), mat(colour, { transparent: true, opacity })), false); b.rotation.x = Math.PI / 2; b.position.z = z; return b },
    /** Collects the labels of one moment. */
    labels() {
      const L: Label[] = []
      return { L, put(x: number, y: number, z: number, t: string, o = 1, more: Partial<Label> = {}) { if (o > 0.02) { const [u, v] = s.project(x, y, z); L.push({ x: u, y: v, t, o, ...more }) } } }
    },
  }
}
/** The point at distance d along a closed path. */
function along(path: [number, number][], d: number): [number, number] {
  const len = path.map((p, i) => { const q = path[(i + 1) % path.length]; return Math.hypot(q[0] - p[0], q[1] - p[1]) }), all = len.reduce((a, b) => a + b, 0)
  d = ((d % all) + all) % all
  for (let i = 0; i < path.length; i++) { if (d <= len[i]) { const p = path[i], q = path[(i + 1) % path.length], k = d / len[i]; return [p[0] + k * (q[0] - p[0]), p[1] + k * (q[1] - p[1])] } d -= len[i] }
  return path[0]
}

// ---- Two voltmeters -------------------------------------------------------------------------------------------
// The flux points up and grows, so the induced field is clockwise. 1 V drives 1 mA through 100 and 900 ohm.
const RF = 1.2                                                          // radius of the region with flux
/** Part of the flux to the right of x. */
export const fluxRight = (x: number) => x >= RF ? 0 : x <= -RF ? 1 : (RF * RF * Math.acos(x / RF) - x * Math.sqrt(RF * RF - x * x)) / (Math.PI * RF * RF)
/** Reading of a meter whose leads pass at x: 0.9 V at the 900 ohm, less the part of the 1 V between the leads and that resistor. */
export const reading = (x: number) => 0.9 - fluxRight(x)
const volt = (v: number) => { const n = Math.abs(v).toFixed(1); return n === '0.0' ? '0.0 V' : `${v < 0 ? '−' : '+'}${n} V` }
const meters: Figure = {
  tiles: [plate(11.6, 6.4)], view: { tilt: 1.02, head: 1.0 }, seconds: [0.8, 0.1], paper: 1,
  dial: { min: -2.7, max: 4.4, step: 0.05, at: [4.4, 4.4, -2.7], seconds: 7, name: 'Position of the right meter', pick: true },
  make(s, c) {
    const k = kit(s), X = 2.2, Y = 1.7, Z = 0.24, up = 0.8
    k.wire(4, c.ink, 0.05)([[-X, -Y, Z], [X, -Y, Z], [X, Y, Z], [-X, Y, Z], [-X, -Y, Z]])
    for (const x of [-X, X]) k.box(0.42, 1.2, 0.42, c.glass, x, 0, Z)
    k.disc(RF, c.h, 0.3)
    const B = s.arrows(7, c.h, 0.06, s.scene)
    for (let i = 0; i < 7; i++) B.set(i, i ? 0.76 * Math.cos((i - 0.5) * TAU / 6) : 0, i ? 0.76 * Math.sin((i - 0.5) * TAU / 6) : 0, 0.5, 0, 0, 1, 0.92)
    B.done()
    const pins = k.balls(2, c.ink, 0.13)
    pins.set(0, 0, Y, Z); pins.set(1, 0, -Y, Z); pins.done()
    const dots = k.balls(18, c.current, 0.085)
    const meter = [c.f, c.current].map((colour, i) => {
      const parts = [k.box(1.5, 1.0, 0.3, colour, 0, 0, up), k.box(1.3, 0.8, 0.04, c.plate, 0, 0, up + 0.16)], wires = [k.wire(3, colour, 0.045), k.wire(3, colour, 0.045)], F = 2.5 - 0.22 * i
      return (x: number) => {
        for (const p of parts) p.position.x = x
        wires.forEach((w, j) => { const e = j ? -1 : 1; w([[0, e * Y, Z], [0, e * F, up], [x, e * F, up], [x, e * 0.5, up]]) })
      }
    })
    meter[0](-4.4)
    return ({ p, t, dial }) => {
      meter[1](dial)
      for (let i = 0; i < 18; i++) { const [x, y] = along([[-X, -Y], [-X, Y], [X, Y], [X, -Y]], i * 4 * (X + Y) / 18 + t * 0.7); dots.set(i, x, y, Z, Math.abs(y) < 0.66 ? 0 : p[0]) }
      dots.done()
      const { L, put } = k.labels(), known = p[0] > 0.5, free = (x: number) => Math.min(1, Math.max(0, (Math.abs(dial - x) - 1) * 4))
      put(-4.4, 0, up + 0.18, known ? volt(-0.1) : '?', 1, { big: true })
      put(dial, 0, up + 0.18, known ? volt(reading(dial)) : '?', 1, { big: true })
      put(-X + 0.68, -1.0, Z, '100 Ω', free(-X + 0.68)); put(X - 0.68, -1.0, Z, '900 Ω', free(X - 0.68))
      put(-0.36, Y - 0.32, Z, 'P', 1); put(-0.36, -Y + 0.34, Z, 'Q', 1)
      put(-1.35, Y - 0.32, Z, '1 mA', p[0], { c: 'var(--current)' })
      return L
    }
  },
}

// ---- A circuit loop and its own flux --------------------------------------------------------------------------
// i = cos(wt). The three parts stand on the wire at the back; the dial moves the return wire at the front.
/** B_z at (x, y) of a rectangle from (-a, y0) to (a, y1) with anticlockwise current 1, in units of mu0 / 4 pi. */
export function loopField(x: number, y: number, a: number, y0: number, y1: number) {
  const side = (d: number, p: number, q: number) => (p / Math.hypot(p, d) + q / Math.hypot(q, d)) / d       // straight wire at distance d, with p and q to its ends
  return side(y - y0, a + x, a - x) + side(y1 - y, a + x, a - x) + side(a - x, y - y0, y1 - y) + side(a + x, y - y0, y1 - y)
}
const circuit: Figure = {
  tiles: [plate(8.8, 5.7)], view: { tilt: 0.95, head: 1.2 }, seconds: [0.6, 1.2, 0.1], t0: 0, paper: 2,
  dial: { min: -2.35, max: 1.4, step: 0.05, at: [-2.35, -2.35, -2.35, 1.4], seconds: 4, name: 'Position of the return wire', pick: false },
  make(s, c) {
    const k = kit(s), a = 3.7, yb = 1.95, Z = 0.3, xs = [-2.3, 0, 2.3]
    const back = k.wire(4, c.ink, 0.055), front = k.wire(4, c.ink, 0.055)
    back([[-a, yb, Z], [xs[2] - 0.16, yb, Z]])
    k.wire(1, c.ink, 0.055)([[xs[2] + 0.16, yb, Z], [a, yb, Z]])
    // source, resistor, capacitor
    const src = new s.three.Mesh(new s.three.CylinderGeometry(0.46, 0.46, 0.5, 48), s.mat(c.plus))
    src.rotation.x = Math.PI / 2; src.position.set(xs[0], yb, Z); src.castShadow = true; s.scene.add(src)
    k.box(1.2, 0.42, 0.42, c.glass, xs[1], yb, Z)
    for (const e of [-1, 1]) k.box(0.08, 0.85, 0.85, c.ink, xs[2] + e * 0.16, yb, 0.45)
    const dots = k.balls(20, c.current, 0.09)
    const pts: [number, number][] = []
    for (let i = 0; i < 7; i++) for (let j = 0; j < 4; j++) pts.push([-3 + i, -1.7 + 0.92 * j])
    const B = s.arrows(pts.length, c.h, 0.05, s.scene)
    return ({ p, t, dial }) => {
      const w = 1.5, i0 = Math.cos(w * t), y0 = dial
      front([[-a, yb, Z], [-a, y0, Z], [a, y0, Z], [a, yb, Z]])
      const path: [number, number][] = [[-a, y0], [a, y0], [a, yb], [-a, yb]], all = 4 * a + 2 * (yb - y0)
      for (let i = 0; i < 20; i++) {
        const [x, y] = along(path, i * all / 20 + 0.55 * Math.sin(w * t))
        dots.set(i, x, y, Z, y > yb - 0.01 && (Math.abs(x - xs[0]) < 0.5 || Math.abs(x - xs[1]) < 0.65 || Math.abs(x - xs[2]) < 0.2) ? 0 : p[0])
      }
      dots.done()
      pts.forEach(([x, y], i) => {
        const gap = Math.min(y - y0, yb - y)
        const b = gap > 0.28 ? Math.min(1.5, 0.45 * loopField(x, y, a, y0, yb)) * i0 * p[1] * Math.min(1, (gap - 0.28) * 6) : 0
        B.set(i, x, y, b > 0 ? 0.03 + b / 2 : 0.03 - b / 2, 0, 0, Math.sign(b) || 1, Math.abs(b))
      })
      B.done()
      const { L, put } = k.labels()
      put(xs[0] - 0.82, yb + 0.42, Z, 'V', 1, { big: true }); put(xs[1] - 0.95, yb + 0.42, Z, 'R', 1, { big: true }); put(xs[2] - 0.62, yb + 0.42, Z, 'C', 1, { big: true })
      return L
    }
  },
}

// ---- The electric field under a board trace -------------------------------------------------------------------
export const TRACE = 0.15, EPS_EFF = 3.2                                // 15 cm; microstrip on FR-4
export const wavelength = (f: number) => 299792458 / Math.sqrt(EPS_EFF) / f
const unit = (v: number, u: string) => `${v >= 9.95 ? v.toFixed(0) : v.toFixed(1).replace('.0', '')} ${u}`
export const hertz = (f: number) => f >= 0.9995e9 ? unit(f / 1e9, 'GHz') : f >= 0.9995e6 ? unit(f / 1e6, 'MHz') : unit(f / 1e3, 'kHz')
export const metres = (l: number) => l >= 1000 ? unit(l / 1000, 'km') : l >= 1 ? unit(l, 'm') : unit(l * 100, 'cm')
const trace: Figure = {
  tiles: [plate(10.4, 3.4)], view: { tilt: 0.5, head: 1.75 }, seconds: [0.1, 0.1, 0.1], t0: 0, paper: 2,
  dial: { min: 4, max: 9, step: 0.01, at: [4, Math.log10(3e7), 9, 9], seconds: 3, name: 'Frequency', text: v => `${hertz(10 ** v)}, wavelength ${metres(wavelength(10 ** v))}` },
  make(s, c) {
    const k = kit(s), a = 4.7, zt = 1.5, n = 27
    k.box(2 * a, 0.62, 0.07, c.copper, 0, 0, zt)
    for (const x of [-a + 0.1, a - 0.1]) k.box(0.1, 0.1, zt, c.plateSide, x, 0, zt / 2)
    const E = s.arrows(n, c.e, 0.062, s.scene)
    return ({ t, dial }) => {
      const turns = TRACE / wavelength(10 ** dial)
      for (let i = 0; i < n; i++) {
        const u = (i + 0.5) / n, v = Math.cos(TAU * (t / 3.4 - turns * u))
        E.set(i, -a + 0.25 + u * (2 * a - 0.5), 0, zt / 2 - 0.02, 0, 0, v > 0 ? -1 : 1, Math.abs(v) * 1.36)
      }
      E.done()
      const { L, put } = k.labels()
      put(-a + 1.35, 0, zt + 0.62, 'trace, 15 cm', 1); put(-a + 0.9, -1.35, 0, 'ground', 1)
      return L
    }
  },
}

// ---- A phasor in time -----------------------------------------------------------------------------------------
// Along x runs time. The real axis lies in the plate (y) and the imaginary axis points up (z).
const helix: Figure = {
  tiles: [plate(10.4, 3.4)], view: { tilt: 0.42, turn: -0.62, head: 3.0 }, seconds: [0.8], t0: 0.55, paper: 1,
  make(s, c) {
    const { three: T, scene, mat } = s, k = kit(s), x0 = -4.6, len = 9, zc = 1.75, R = 1.3, turns = 3
    const coil = (colour: string) => {
      const pts = Array.from({ length: 180 }, (_, i) => { const u = i / 179, a = -TAU * turns * u; return new T.Vector3(len * u, R * Math.cos(a), R * Math.sin(a)) })
      const m = mat(colour, { transparent: true }), o = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 260, 0.05, 8), m)
      o.position.set(x0, 0, zc); scene.add(o)
      const arrow = s.arrows(1, colour, 0.085, scene, false), curve = k.balls(150, colour, 0.05, false)
      return (angle: number, on: number) => {
        o.rotation.x = angle; o.visible = on > 0.02; m.opacity = 0.75 * on
        const y = R * Math.cos(angle), z = R * Math.sin(angle)
        arrow.set(0, x0, y / 2, zc + z / 2, 0, y, z, R * on); arrow.done()
        for (let i = 0; i < 150; i++) { const u = i / 149; curve.set(i, x0 + len * u, R * Math.cos(angle - TAU * turns * u), 0.05, on) }
        curve.done()
      }
    }
    const ring = new T.Mesh(new T.TorusGeometry(R, 0.022, 8, 80), mat(c.ink)); ring.rotation.y = Math.PI / 2; ring.position.set(x0, 0, zc); scene.add(ring)
    const F = coil(c.f), D = coil(c.glass)
    const axis = k.wire(1, c.plateSide, 0.03); axis([[x0, 0, 0.03], [x0 + len + 0.3, 0, 0.03]])
    return ({ p, t }) => {
      const a = TAU * t / 5
      F(a, 1); D(a + TAU / 4, p[0])
      const { L, put } = k.labels()
      put(x0 + len - 0.7, -2.25, 0, 'time', 1)
      return L
    }
  },
}

// ---- Two currents in seawater ---------------------------------------------------------------------------------
export const SIGMA = 4, EPS = 81 * 8.8541878e-12, FX = SIGMA / (TAU * EPS)      // S/m, F/m, 890 MHz
const currents: Figure = {
  tiles: [plate(4.9, 4.0, -2.62), plate(4.9, 4.0, 2.62)], view: { tilt: 1.0, head: 0.5 }, seconds: [0.1, 0.1], t0: 0.5, paper: 1,
  dial: { min: Math.log10(2e4), max: 10, step: 0.01, at: [Math.log10(2e4), 10, 10], seconds: 9, name: 'Frequency', text: v => hertz(10 ** v) },
  make(s, c) {
    const k = kit(s), pts: [number, number][] = []
    for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) pts.push([-1.65 + 1.1 * i, -0.45 + 0.75 * j])
    const J = [0, 1].map(() => s.arrows(pts.length, c.current, 0.08, s.scene)), E = s.arrows(2, c.e, 0.07, s.scene)
    return ({ t, dial }) => {
      const f = 10 ** dial, top = Math.max(1, f / FX), a = TAU * t / 4
      const j = [Math.cos(a) / top, -Math.sin(a) * f / FX / top]              // sigma E, and epsilon dE/dt = -w epsilon sin(wt)
      J.forEach((set, n) => { pts.forEach(([x, y], i) => set.set(i, (n ? 2.62 : -2.62) + x, y, 0.28, Math.sign(j[n]) || 1, 0, 0, Math.abs(j[n]) * 1.04)); set.done() })
      for (const n of [0, 1]) E.set(n, n ? 2.62 : -2.62, -1.42, 0.2, Math.sign(Math.cos(a)) || 1, 0, 0, Math.abs(Math.cos(a)) * 2.6)
      E.done()
      const { L, put } = k.labels()
      for (const x of [-2.62, 2.62]) put(x - 1.85, -1.42, 0.1, 'E', 1, { c: 'var(--e-field)' })
      return L
    }
  },
}

export const figures: Record<string, Figure> = { meters, circuit, trace, helix, currents }

// What the live 3D figures of the lectures (utils/live/lectureN.ts) have in common: the form of a figure, and the parts
// from which it is built.
import type { Palette, Stage, Tile } from '../field3d'

export interface Label { x: number, y: number, t: string, o: number, c?: string, big?: boolean }
export interface Moment { p: number[], t: number, dial: number }        // progress of each click (0 to 1), time in s, position of the dial
export interface Dial {
  min: number, max: number, step: number, name: string
  at: number[]                                                          // its position after 0, 1, 2 clicks
  seconds: number                                                       // time to go there
  text?: (v: number, step: number) => string                            // step: the number of clicks so far
  pick?: boolean                                                        // the figure itself can be pulled along x
}
export interface Figure {
  tiles: Tile[]
  view: { tilt?: number, turn?: number, head?: number, fov?: number }
  seconds: number[]                                                     // how long the change after each click takes
  dial?: Dial
  t0?: number                                                           // the moment at which the figure starts, and stands still
  paper: number                                                         // the state (number of clicks) that the PDF shows
  stills: [string, string][]                                            // light and dark still image of each state; see below
  make: (s: Stage, c: Palette) => (m: Moment) => Label[]
}

export const TAU = 2 * Math.PI
export type P3 = [number, number, number]
/** The gold for large areas: on a dark slide the gold of the lines is too bright for them. */
export const calm = (c: Palette) => c.ink === '#FFFFFF' ? c.plus : c.current
export const plate = (w: number, h: number, cx = 0): Tile => ({ cx, shape: 'rect', w, h, color: 'e', grid: 1, gain: 0, field: () => [0, 0], probes: [] })

export const unit = (v: number, u: string) => `${v >= 9.95 ? v.toFixed(0) : v.toFixed(1).replace('.0', '')} ${u}`
export const hertz = (f: number) => f >= 0.9995e9 ? unit(f / 1e9, 'GHz') : f >= 0.9995e6 ? unit(f / 1e6, 'MHz') : f >= 999.5 ? unit(f / 1e3, 'kHz') : unit(f, 'Hz')
export const metres = (l: number) => l >= 1000 ? unit(l / 1000, 'km') : l >= 1 ? unit(l, 'm') : unit(l * 100, 'cm')
/** A space of w by h without a plate. */
export const space = (w: number, h: number, cx = 0, cy = 0): Tile => ({ ...plate(w, h, cx), cy, bare: true })
/** Goes smoothly from 0 to 1 while x goes from a to b. */
export const ease = (x: number, a = 0, b = 1) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u) }

/** The parts from which the figures are built. */
export function kit(s: Stage) {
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
    /** Many upright bars of one colour: a bar chart, or small parts. `z` is the height of the foot. */
    bars(n: number, colour: string, shadow = true) {
      const o = add(new T.InstancedMesh(new T.BoxGeometry(1, 1, 1), mat(colour), n), shadow)
      return { mesh: o, set(i: number, x: number, y: number, z: number, w: number, d: number, h: number) { o.setMatrixAt(i, h > 0.001 && w > 0 ? M.makeScale(w, d, h).setPosition(x, y, z + h / 2) : M.makeScale(0, 0, 0)) }, done() { o.instanceMatrix.needsUpdate = true } }
    },
    box(w: number, h: number, d: number, colour: string, x: number, y: number, z: number) { const b = add(new T.Mesh(new T.BoxGeometry(w, h, d), mat(colour))); b.position.set(x, y, z); return b },
    disc(r: number, colour: string, opacity: number, z = 0.016) { const b = add(new T.Mesh(new T.CylinderGeometry(r, r, 0.03, 72), mat(colour, { transparent: true, opacity })), false); b.rotation.x = Math.PI / 2; b.position.z = z; return b },
    /** A ball, or with an opacity below 1 a transparent one. */
    ball(r: number, colour: string, x: number, y: number, z: number, opacity = 1) {
      const b = add(new T.Mesh(new T.SphereGeometry(r, 48, 32), mat(colour, opacity < 1 ? { transparent: true, opacity, depthWrite: false } : {})), opacity === 1)
      b.position.set(x, y, z)
      return b
    },
    /** A rod or a tube along x, y or z. */
    rod(r: number, len: number, axis: 'x' | 'y' | 'z', colour: string, x: number, y: number, z: number, opacity = 1, open = false) {
      const b = add(new T.Mesh(new T.CylinderGeometry(r, r, len, 48, 1, open), mat(colour, opacity < 1 ? { transparent: true, opacity, depthWrite: false, side: T.DoubleSide } : {})), opacity === 1)
      if (axis === 'x') b.rotation.z = Math.PI / 2
      if (axis === 'z') b.rotation.x = Math.PI / 2
      b.position.set(x, y, z)
      return b
    },
    /** A transparent block. */
    glass(w: number, h: number, d: number, colour: string, x: number, y: number, z: number, opacity = 0.16) { const b = add(new T.Mesh(new T.BoxGeometry(w, h, d), mat(colour, { transparent: true, opacity, depthWrite: false })), false); b.position.set(x, y, z); return b },
    /** A surface of nx by ny points. With `flat` the colour is exactly the one that is given for each point, without light or shadow: use it when the colour shows a value. */
    surface(nx: number, ny: number, colour: string, { flat = false, opacity = 1 } = {}) {
      const g = new T.BufferGeometry(), at = new Float32Array(3 * nx * ny), hue = new Float32Array(3 * nx * ny).fill(1), idx: number[] = []
      for (let i = 0; i + 1 < nx; i++) for (let j = 0; j + 1 < ny; j++) { const a = i * ny + j; idx.push(a, a + ny, a + 1, a + 1, a + ny, a + ny + 1) }
      g.setAttribute('position', new T.BufferAttribute(at, 3)); g.setAttribute('color', new T.BufferAttribute(hue, 3)); g.setIndex(idx)
      const o: Record<string, unknown> = { side: T.DoubleSide, vertexColors: flat, transparent: opacity < 1, opacity, depthWrite: opacity === 1 }
      const mesh = add(new T.Mesh(g, flat ? new T.MeshBasicMaterial(o) : mat(colour, o)), false)
      return {
        mesh,
        set(i: number, j: number, x: number, y: number, z: number, rgb?: [number, number, number]) { const a = 3 * (i * ny + j); at[a] = x; at[a + 1] = y; at[a + 2] = z; if (rgb) { hue[a] = rgb[0]; hue[a + 1] = rgb[1]; hue[a + 2] = rgb[2] } },
        done() { g.attributes.position.needsUpdate = g.attributes.color.needsUpdate = true; if (!flat) g.computeVertexNormals() },
      }
    },
    /** The colours between two colours: 0 gives the first and 1 the second. */
    ramp(from: string, to: string) { const a = new T.Color(from), b = new T.Color(to); return (u: number): [number, number, number] => { const v = Math.min(1, Math.max(0, u)); return [a.r + (b.r - a.r) * v, a.g + (b.g - a.g) * v, a.b + (b.b - a.b) * v] } },
    /** Collects the labels of one moment. */
    labels() {
      const L: Label[] = []
      return { L, put(x: number, y: number, z: number, t: string, o = 1, more: Partial<Label> = {}) { if (o > 0.02) { const [u, v] = s.project(x, y, z); L.push({ x: u, y: v, t, o, ...more }) } } }
    },
  }
}
/** A plane wave along x: arrows of E (up) and H (to the front when E is up, so that E x H points to the right), and a line through their tips. */
export function planeWave(s: Stage, c: Palette, { n = 48, x0 = -4.6, len = 9.2, y = 0, z = 0, h = true, r = 0.036, line = true } = {}) {
  const k = kit(s), E = s.arrows(n, c.e, r, s.scene), H = h ? s.arrows(n, c.h, r, s.scene) : null
  const le = line ? k.wire(2 * n, c.e, 0.02) : null, lh = line && h ? k.wire(2 * n, c.h, 0.02) : null
  /** The size of E and of H at x; with `on` false nothing is drawn, not even the axis. */
  return (e: (x: number) => number, m: (x: number) => number = () => 0, on = true) => {
    for (let i = 0; i < n; i++) {
      const x = x0 + len * (i + 0.5) / n, a = on ? e(x) : 0, b = on ? m(x) : 0
      E.set(i, x, y, z + a / 2, 0, 0, Math.sign(a) || 1, Math.abs(a))
      H?.set(i, x, y - b / 2, z, 0, -(Math.sign(b) || 1), 0, Math.abs(b))
    }
    E.done(); H?.done()
    le?.(!on ? [] : Array.from({ length: 2 * n + 1 }, (_, i): P3 => { const x = x0 + len * i / (2 * n); return [x, y, z + e(x)] }))
    lh?.(!on ? [] : Array.from({ length: 2 * n + 1 }, (_, i): P3 => { const x = x0 + len * i / (2 * n); return [x, y - m(x), z] }))
  }
}
/** The point at distance d along a closed path. */
export function along(path: [number, number][], d: number): [number, number] {
  const len = path.map((p, i) => { const q = path[(i + 1) % path.length]; return Math.hypot(q[0] - p[0], q[1] - p[1]) }), all = len.reduce((a, b) => a + b, 0)
  d = ((d % all) + all) % all
  for (let i = 0; i < path.length; i++) { if (d <= len[i]) { const p = path[i], q = path[(i + 1) % path.length], k = d / len[i]; return [p[0] + k * (q[0] - p[0]), p[1] + k * (q[1] - p[1])] } d -= len[i] }
  return path[0]
}

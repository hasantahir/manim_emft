// The live figures of Lecture 7 (components/Live7.vue):
//   refract  field lines at the surface of a dielectric: the tangential part of E is continuous, the normal part of D is continuous
//   laplace  the potential between two electrodes and a frame, solved while you watch
//   images   a charge above a metal plane, its induced charge, and the image that gives the same field
//   mirror   a current above a metal plane, and its image
//   spread   the density of the return current below a trace, J = (I / pi) h / (h^2 + y^2)
//   average  a potential on a grid of 7 by 7 points after n rounds of averaging
import { ease, kit, plate, space } from './kit'
import type { Figure, P3 } from './kit'

const refract: Figure = {
  stills: [
    ['figures3d/lecture7/refract-0.webp', 'figures3d/lecture7/refract-0-dark.webp'],
    ['figures3d/lecture7/refract-1.webp', 'figures3d/lecture7/refract-1-dark.webp'],
    ['figures3d/lecture7/refract-2.webp', 'figures3d/lecture7/refract-2-dark.webp'],
  ],
  tiles: [space(9.4, 3.0)], view: { tilt: 0.2, turn: 0.12, head: 2.7, foot: -2.7 }, seconds: [0.6, 0.6], paper: 2,
  dial: { min: 1, max: 10, step: 0.1, at: [1, 4.4, 4.4], seconds: 3.5, name: 'Permittivity below', text: v => `medium 2: εᵣ = ${v.toFixed(1)}, normal part of E ${v < 1.05 ? 'equal' : `${v.toFixed(1)} times smaller`}` },
  make(s, c) {
    const k = kit(s), xs = [-3.9, -2.6, -1.3, 0, 1.3, 2.6, 3.9], rows = [0.7, -1.0], H = 2.5, tx = 0.62, tz = 1            // E above: 0.62 along x, 1 down
    k.glass(9.4, 3, 2.6, c.f, 0, 0, -1.3, 0.3)
    const lines = rows.flatMap(() => xs.map(() => k.wire(2, c.e, 0.035))), heads = s.arrows(28, c.e, 0.05, s.scene, false), part = s.arrows(4, c.ink, 0.075, s.scene, false)
    return ({ p, dial }) => {
      rows.forEach((y, r) => xs.forEach((x, i) => {
        const n = r * 7 + i, up = Math.min(H, (4.7 + x) / tx * tz), slope = tx * dial, dn = Math.min(H, (4.7 - x) / slope)       // below: dx/dz = tx / (tz / er)
        const main = p[0] > 0.02 && r === 1 && i === 3
        lines[n]([[x - up * tx, y, up], [x, y, 0], [x + dn * slope, y, -dn]])
        heads.set(2 * n, x - 0.5 * up * tx, y, 0.5 * up, tx, 0, -tz, main ? 0 : 0.4); heads.set(2 * n + 1, x + 0.5 * dn * slope, y, -0.5 * dn, slope, 0, -1, main ? 0 : 0.4)
      }))
      heads.done()
      const q = 1.55, a = ease(p[0]), b = ease(p[1]), y = -1.12, x0 = 0
      part.set(0, x0 - q * tx / 2, y, q, 1, 0, 0, q * tx * a); part.set(1, x0 + q * tx / 2, y, -0.42, 1, 0, 0, q * tx * a)
      part.set(2, x0, y, q / 2 + 0.04, 0, 0, -1, q * tz * b); part.set(3, x0, y, -0.42 - q * tz / dial / 2, 0, 0, -1, q * tz / dial * b); part.done()
      const { L, put } = k.labels()
      put(-3.7, -1.2, 2.6, 'medium 1', 1); put(-3.9, -1.2, -2.35, 'medium 2', 1)
      put(x0 - q * tx / 2, y, q + 0.38, 'E₁ₜ', a, { big: true }); put(x0 + q * tx + 0.42, y, -0.3, 'E₂ₜ', a, { big: true })
      put(x0 + 0.42, y, q / 2 + 0.1, 'E₁ₙ', b, { big: true }); put(x0 - 0.48, y, -0.55 - q / dial / 2, 'E₂ₙ', b, { big: true })
      return L
    }
  },
}

// ---- Laplace's equation ---------------------------------------------------------------------------------------
const laplace: Figure = {
  stills: [
    ['figures3d/lecture7/laplace-0.webp', 'figures3d/lecture7/laplace-0-dark.webp'],
    ['figures3d/lecture7/laplace-1.webp', 'figures3d/lecture7/laplace-1-dark.webp'],
    ['figures3d/lecture7/laplace-2.webp', 'figures3d/lecture7/laplace-2-dark.webp'],
  ],
  tiles: [plate(9.2, 6.8)], view: { tilt: 0.62, turn: 0.35, head: 2.9 }, seconds: [0.1, 0.5], paper: 2,
  dial: { min: 0, max: 1, step: 0.01, at: [0.35, 0.35, 0.35], seconds: 2, name: 'Second electrode', text: v => `second electrode at ${(100 * v).toFixed(0)}% of V₁` },
  make(s, c) {
    const k = kit(s), nx = 53, ny = 37, dx = 0.16, X = (i: number) => (i - (nx - 1) / 2) * dx, Y = (j: number) => (j - (ny - 1) / 2) * dx, top = 2.6
    const V = new Float64Array(nx * ny), kind = new Uint8Array(nx * ny), ramp = k.ramp(c.plateSide, c.current), f = k.surface(nx, ny, c.plate, { flat: true })
    const A = [-2.0, 0.8, 0.62], B = [1.9, -0.9, 0.62]
    for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) kind[i * ny + j] = !i || !j || i === nx - 1 || j === ny - 1 ? 1 : Math.hypot(X(i) - A[0], Y(j) - A[1]) < A[2] ? 2 : Math.hypot(X(i) - B[0], Y(j) - B[1]) < B[2] ? 3 : 0
    const sweep = (w: number) => { for (let i = 1; i < nx - 1; i++) for (let j = 1; j < ny - 1; j++) { const n = i * ny + j; if (!kind[n]) V[n] += w * ((V[n - 1] + V[n + 1] + V[n - ny] + V[n + ny]) / 4 - V[n]) } }
    const li = [6, 13, 20, 26, 32, 39, 46], lj = [6, 12, 18, 24, 30], wi = li.map(() => k.wire(ny - 1, c.ink, 0.016)), wj = lj.map(() => k.wire(nx - 1, c.ink, 0.016))
    const spot = k.balls(5, c.ink, 0.1), cross = [k.wire(2, c.ink, 0.035), k.wire(2, c.ink, 0.035)], ci = 27, cj = 20, m = 4
    let first = true
    return ({ p, dial }) => {
      for (let n = 0; n < V.length; n++) if (kind[n]) V[n] = [0, 0, 1, dial][kind[n]]; else if (p[0] === 0) V[n] = 0
      if (p[0] > 0) for (let q = first ? 500 : 5; q > 0; q--) sweep(first ? 1.8 : 1.35)
      first = false
      const at = (i: number, j: number): P3 => [X(i), Y(j), 0.05 + top * V[i * ny + j]]
      for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) { const q = at(i, j); f.set(i, j, ...q, ramp(V[i * ny + j])) }
      f.done()
      li.forEach((i, n) => wi[n](Array.from({ length: ny }, (_, j) => at(i, j)))); lj.forEach((j, n) => wj[n](Array.from({ length: nx }, (_, i) => at(i, j))))
      const o = p[1] > 0.02, five = [[ci, cj], [ci - m, cj], [ci + m, cj], [ci, cj - m], [ci, cj + m]]
      five.forEach(([i, j], n) => { const [x, y, z] = at(i, j); spot.set(n, x, y, z + 0.06, o ? n ? 0.9 : 1.5 : 0) }); spot.done()
      cross.forEach((w, n) => w(o ? (n ? [3, 0, 4] : [1, 0, 2]).map(q => { const [x, y, z] = at(five[q][0], five[q][1]); return [x, y, z + 0.06] as P3 }) : []))
      const { L, put } = k.labels()
      put(A[0], A[1], top + 0.45, 'V₁', 1, { big: true, c: 'var(--current)' }); put(B[0], B[1], top * dial + 0.5, 'V₂', 1, { big: true, c: 'var(--current)' }); put(-3.7, -3.2, 0, 'frame: 0 V', 1)
      const [x, y, z] = at(ci, cj); put(x + 0.2, y, z + 0.55, 'average', p[1])
      return L
    }
  },
}

// ---- Images ---------------------------------------------------------------------------------------------------
const field = (x: number, y: number, z: number, h: number): P3 => {      // charge 1 at height h, and -1 at -h
  const a = Math.max(0.12, (x * x + y * y + (z - h) ** 2)) ** 1.5, b = Math.max(0.12, (x * x + y * y + (z + h) ** 2)) ** 1.5
  return [x / a - x / b, y / a - y / b, (z - h) / a - (z + h) / b]
}
const images: Figure = {
  stills: [
    ['figures3d/lecture7/images-0.webp', 'figures3d/lecture7/images-0-dark.webp'],
    ['figures3d/lecture7/images-1.webp', 'figures3d/lecture7/images-1-dark.webp'],
  ],
  tiles: [space(9.6, 4.6)], view: { tilt: 0.26, turn: 0.2, head: 3.2, foot: -3.0 }, seconds: [1.0], paper: 1,
  dial: { min: 0.5, max: 2.5, step: 0.02, at: [1.5, 1.5], seconds: 2, name: 'Height of the charge' },
  make(s, c) {
    const k = kit(s), q = k.ball(0.24, c.plus, 0, 0, 0), i2 = k.ball(0.24, c.minus, 0, 0, 0, 0.999), nx = 41, ny = 21, f = k.surface(nx, ny, c.plate, { flat: true, opacity: 0.92 }), ramp = k.ramp(c.plate, c.h === '#1565C0' ? '#5B3FA8' : '#B9A8FF')
    const pts: [number, number][] = []
    for (let i = 0; i < 17; i++) for (let j = 0; j < 7; j++) pts.push([-4.4 + 0.55 * i, 0.22 + 0.45 * j])
    const E = s.arrows(pts.length, c.e, 0.036, s.scene, false), D = s.arrows(pts.length, c.e, 0.036, s.scene, false)
    return ({ p, dial: h }) => {
      const o = ease(p[0])
      q.position.z = h; i2.position.z = -h; i2.visible = o > 0.05; i2.scale.setScalar(Math.max(0.01, o))
      for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) { const x = -4.8 + 9.6 * i / (nx - 1), y = -2.3 + 4.6 * j / (ny - 1); f.set(i, j, x, y, 0, ramp(Math.min(1, 2.25 * h / (x * x + y * y + h * h) ** 1.5 * (h < 1.5 ? h * h / 2.25 : 1)))) }
      f.done(); (f.mesh.material as any).opacity = 0.92 - 0.75 * o
      pts.forEach(([x, z], n) => {
        const [u, , w] = field(x, 0, z, h), a = Math.hypot(u, w), l = Math.hypot(x, z - h) < 0.42 ? 0 : 0.5 * Math.min(1, (a * 1.6) ** 0.45)
        E.set(n, x, 0, z, u, 0, w, l); D.set(n, x, 0, -z, -u, 0, w, l * o)                                      // below the plane: the mirror picture
      })
      E.done(); D.done()
      const { L, put } = k.labels()
      put(0.5, 0, h + 0.2, '+q', 1, { big: true, c: 'var(--current)' }); put(1.35, 0, -h - 0.12, 'image −q', o, { big: true }); put(-3.6, -2.75, 0, o > 0.5 ? 'plane with V = 0' : 'metal plane, V = 0', 1)
      return L
    }
  },
}
const mirror: Figure = {
  stills: [
    ['figures3d/lecture7/mirror-0.webp', 'figures3d/lecture7/mirror-0-dark.webp'],
    ['figures3d/lecture7/mirror-1.webp', 'figures3d/lecture7/mirror-1-dark.webp'],
  ],
  tiles: [space(6.4, 7.2)], view: { tilt: 0.3, turn: 0.95, head: 2.9, foot: -2.4 }, seconds: [0.8], paper: 1,
  dial: { min: 0.5, max: 2.2, step: 0.02, at: [1.3, 1.3], seconds: 2, name: 'Height of the current' },
  make(s, c) {
    const k = kit(s), wire = k.rod(0.1, 6, 'x', c.copper, 0, 0, 0), ghost = k.rod(0.1, 6, 'x', c.copper, 0, 0, 0, 0.5), I = s.arrows(2, c.current, 0.15, s.scene, false), f = k.glass(6.4, 7.2, 0.06, c.plateSide, 0, 0, -0.03, 0.8)
    const pts: [number, number][] = []
    for (let i = 0; i < 13; i++) for (let j = 0; j < 6; j++) pts.push([-3.3 + 0.55 * i, 0.14 + 0.48 * j])
    const H = s.arrows(pts.length, c.h, 0.04, s.scene, false)
    return ({ p, dial: h }) => {
      const o = ease(p[0])
      wire.position.z = h; ghost.position.z = -h; ghost.visible = o > 0.1; (f.material as any).opacity = 0.8 - 0.5 * o
      I.set(0, 1.4, 0, h, 1, 0, 0, 1.5); I.set(1, 1.4, 0, -h, -1, 0, 0, 1.5 * o); I.done()
      pts.forEach(([y, z], n) => {      // H of a current along +x at height h, and of the opposite one at -h
        const a = Math.max(0.1, y * y + (z - h) ** 2), b = Math.max(0.1, y * y + (z + h) ** 2), u = -(z - h) / a + (z + h) / b, v = y / a - y / b
        H.set(n, 0, y, z, 0, u, v, Math.hypot(y, z - h) < 0.36 ? 0 : 0.5 * Math.min(1, (0.75 * Math.hypot(u, v)) ** 0.6) * o)
      })
      H.done()
      const { L, put } = k.labels()
      put(3.4, 0, h + 0.25, 'I', 1, { big: true, c: 'var(--current)' }); put(3.3, 0, -h - 0.35, 'image: −I', o, { big: true, c: 'var(--current)' }); put(0, -3.2, 2.9, 'H', o, { big: true, c: 'var(--h-field)' }); put(-2.2, -3.4, -0.35, 'metal plane', 1)
      return L
    }
  },
}

const spread: Figure = {
  stills: [
    ['figures3d/lecture7/spread-0.webp', 'figures3d/lecture7/spread-0-dark.webp'],
    ['figures3d/lecture7/spread-1.webp', 'figures3d/lecture7/spread-1-dark.webp'],
    ['figures3d/lecture7/spread-2.webp', 'figures3d/lecture7/spread-2-dark.webp'],
    ['figures3d/lecture7/spread-3.webp', 'figures3d/lecture7/spread-3-dark.webp'],
  ],
  tiles: [plate(10, 8.4)], view: { tilt: 0.95, turn: 0.4, head: 1.9 }, seconds: [0.1, 0.8, 0.8], t0: 0, paper: 3,
  dial: { min: 0.2, max: 3, step: 0.05, at: [1.6, 1.6, 1.6, 1.6], seconds: 3, name: 'Height of the trace', text: h => `h = ${h.toFixed(1)} mm: 80% of the current in ${(6 * h).toFixed(1)} mm` },
  make(s, c) {
    const k = kit(s), mm = 0.4, trace = k.box(9.4, 0.42, 0.08, c.copper, 0, 0, 0), I = s.arrows(3, c.current, 0.09, s.scene), nx = 9, ny = 31, J = s.arrows(nx * ny, c.current, 0.04, s.scene, false)
    const f = k.surface(2, 101, c.current, { opacity: 0.55 }), rim = k.wire(100, c.current, 0.045), edge = [k.wire(1, c.ink, 0.035), k.wire(1, c.ink, 0.035)]
    return ({ p, t, dial }) => {
      const h = dial * mm, dens = (y: number) => 1 / (1 + (y / h) ** 2), z = Math.max(0.14, h)
      trace.position.z = z
      for (let i = 0; i < 3; i++) I.set(i, -3.2 + 3.2 * i + (t * 0.5) % 0.6, 0, z + 0.14, 1, 0, 0, 1.2); I.done()
      for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) { const y = -4.05 + 0.27 * j; J.set(i * ny + j, -4.2 + 1.05 * i - (t * 0.5) % 0.3, y, 0.05, -1, 0, 0, 0.95 * dens(y) * ease(p[1])) } J.done()
      const x = -4.85, hi = (y: number) => 0.03 + 1.7 * dens(y) * ease(p[1])
      for (let j = 0; j <= 100; j++) { const y = -4.1 + 8.2 * j / 100; f.set(0, j, x, y, 0.02); f.set(1, j, x, y, hi(y)) } f.done(); f.mesh.visible = p[1] > 0.02
      rim(p[1] > 0.02 ? Array.from({ length: 101 }, (_, j): P3 => { const y = -4.1 + 8.2 * j / 100; return [x, y, hi(y)] }) : [])
      edge.forEach((w, i) => { const y = (i ? -3 : 3) * h; w(p[2] > 0.02 && Math.abs(y) < 4.1 ? [[-4.7, y, 0.06], [4.7, y, 0.06]] : []) })
      const { L, put } = k.labels()
      put(4.0, 0, z + 0.6, 'trace', 1); put(2.9, -3 * h - 0.4, 0.05, '3h', p[2] > 0.5 && 3 * h < 3.8 ? 1 : 0, { big: true }); put(-3.7, -1.2, 1.75, 'density', p[1], { c: 'var(--current)' })
      return L
    }
  },
}

// ---- Averages on a grid ---------------------------------------------------------------------------------------
const G = 7
/** Potential on 7 by 7 inner points after n rounds (Jacobi), with 10 V on the side j = G + 1 and 0 V on the others. */
export function rounds(n: number) {
  let v = Array.from({ length: G + 2 }, () => Array.from({ length: G + 2 }, (_, j) => j === G + 1 ? 10 : 0))
  for (let k = 0; k < n; k++) v = v.map((r, i) => r.map((x, j) => i && j && i <= G && j <= G ? (v[i - 1][j] + v[i + 1][j] + v[i][j - 1] + v[i][j + 1]) / 4 : x))
  return v
}
/** The largest change of a point in round n, in V. */
const change = (n: number) => { const a = rounds(n), b = rounds(n - 1); return Math.max(...a.flatMap((r, i) => r.map((v, j) => Math.abs(v - b[i][j])))).toFixed(2) }
const average: Figure = {
  stills: [
    ['figures3d/lecture7/average-0.webp', 'figures3d/lecture7/average-0-dark.webp'],
    ['figures3d/lecture7/average-1.webp', 'figures3d/lecture7/average-1-dark.webp'],
    ['figures3d/lecture7/average-2.webp', 'figures3d/lecture7/average-2-dark.webp'],
    ['figures3d/lecture7/average-3.webp', 'figures3d/lecture7/average-3-dark.webp'],
  ],
  tiles: [plate(8.2, 8.2)], view: { tilt: 0.55, turn: 0.42, head: 2.7 }, seconds: [0.6, 0.1, 0.1], paper: 3,
  dial: { min: 0, max: 60, step: 1, at: [0, 0, 1, 60], seconds: 6, name: 'Rounds', text: v => { const n = Math.round(v); return n ? `round ${n}: largest change ${change(n)} V` : 'before the first round' } },
  make(s, c) {
    const k = kit(s), d = 0.92, N = G + 2, X = (i: number) => (i - (N - 1) / 2) * d, z = (v: number) => 0.1 + 0.24 * v, set = Array.from({ length: 61 }, (_, n) => rounds(n))
    const free = k.balls(G * G, c.current, 0.13), fix = k.balls(4 * N, c.ink, 0.1), rows = Array.from({ length: N }, () => k.wire(N - 1, c.f, 0.022)), cols = Array.from({ length: N }, () => k.wire(N - 1, c.f, 0.022)), give = s.arrows(4, c.ink, 0.06, s.scene, false)
    return ({ p, dial }) => {
      const a = Math.floor(dial), b = Math.min(60, a + 1), u = dial - a, V = (i: number, j: number) => set[a][i][j] * (1 - u) + set[b][i][j] * u
      let q = 0, e = 0
      for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) i && j && i <= G && j <= G ? free.set(q++, X(i), X(j), z(V(i, j)), i === 4 && j === 7 && p[0] > 0.5 ? 1.5 : 1) : fix.set(e++, X(i), X(j), z(V(i, j)))
      while (e < 4 * N) fix.set(e++, 0, 0, 0, 0)
      free.done(); fix.done()
      rows.forEach((w, i) => w(Array.from({ length: N }, (_, j): P3 => [X(i), X(j), z(V(i, j))]))); cols.forEach((w, j) => w(Array.from({ length: N }, (_, i): P3 => [X(i), X(j), z(V(i, j))])))
      const o: P3 = [X(4), X(7), z(V(4, 7))]
      ;[[3, 7], [5, 7], [4, 6], [4, 8]].forEach(([i, j], n) => { const f: P3 = [X(i), X(j), z(V(i, j))], g: P3 = [o[0] - f[0], o[1] - f[1], o[2] - f[2]], l = Math.hypot(...g); give.set(n, (f[0] + o[0]) / 2, (f[1] + o[1]) / 2, (f[2] + o[2]) / 2, ...g, l * 0.62 * ease(p[0])) }); give.done()
      const { L, put } = k.labels()
      put(0, X(N - 1) + 0.3, 2.95, '10 V', 1, { big: true }); put(X(1), X(0) - 0.35, 0, '0 V', 1, { big: true })
      return L
    }
  },
}

export const figures: Record<string, Figure> = { refract, laplace, images, mirror, spread, average }

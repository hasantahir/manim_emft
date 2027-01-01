// The live figures of Lecture 2 (components/Live2.vue):
//   gauss      a charge and a closed surface: the flux through the surface does not depend on its place inside
//   ampere     a closed path round a wire: the sum of H along the path does not depend on the form of the path
//   leads      motor lead and sensor lead: M = (mu0 l / 2 pi) ln(1 + w / d), v = M dI/dt
//   twist      a twisted sensor lead in the same field: neighbouring half-turns have opposite signs
//   capacitor  two surfaces with the same edge: one is crossed by the current, the other by the changing D
import { TAU, ease, kit, plate, space } from './kit'
import type { Figure, P3 } from './kit'

// ---- Gauss's law ----------------------------------------------------------------------------------------------
const POINTS = Array.from({ length: 90 }, (_, i): P3 => { const z = 1 - (2 * i + 1) / 90, r = Math.sqrt(1 - z * z), a = i * 2.399963; return [r * Math.cos(a), r * Math.sin(a), z] })
/** Flux of a charge 1 at distance q from the centre of a sphere with radius 1, added up over n small areas. */
export function sphereFlux(q: number, n = 20000) {
  let f = 0
  for (let i = 0; i < n; i++) { const u = 1 - (2 * i + 1) / n, r2 = 1 + q * q - 2 * q * u; f += (1 - q * u) / r2 ** 1.5 / n }       // u = cos(angle) on the sphere
  return f
}
const RS = 1.7
const gauss: Figure = {
  stills: [
    ['figures3d/lecture2/gauss-0.webp', 'figures3d/lecture2/gauss-0-dark.webp'],
    ['figures3d/lecture2/gauss-1.webp', 'figures3d/lecture2/gauss-1-dark.webp'],
    ['figures3d/lecture2/gauss-2.webp', 'figures3d/lecture2/gauss-2-dark.webp'],
  ],
  tiles: [space(7.4, 3.4, 0.55)], view: { tilt: 0.3, head: 2.3, foot: -2.3 }, seconds: [0.1, 0.1], paper: 1,
  dial: { min: 0, max: 3.4, step: 0.02, at: [0, 1.05, 3], seconds: 3, name: 'Position of the charge', text: v => `net flux through the surface: ${Math.abs(v - RS) < 0.06 ? '…' : v < RS ? 'Q' : '0'}` },
  make(s, c) {
    const k = kit(s), q = k.ball(0.2, c.plus, 0, 0, 0)
    k.ball(RS, c.glass, 0, 0, 0, 0.16)
    const ring = [0, 1, 2].map(() => k.wire(60, c.glass, 0.014))
    ring.forEach((w, i) => w(Array.from({ length: 61 }, (_, j): P3 => { const a = TAU * j / 60, x = RS * Math.cos(a), y = RS * Math.sin(a); return i === 0 ? [x, y, 0] : i === 1 ? [x, 0, y] : [0, x, y] })))
    const D = s.arrows(POINTS.length, c.e, 0.042, s.scene)
    return ({ dial }) => {
      const x = dial * RS / 1.7
      q.position.x = x
      POINTS.forEach(([a, b, h], i) => {
        const p: P3 = [RS * a, RS * b, RS * h], d: P3 = [p[0] - x, p[1], p[2]], r = Math.max(0.25, Math.hypot(...d)), l = Math.min(1.5, 0.62 * (RS / r) ** 2)
        D.set(i, p[0] + d[0] / r * l / 2, p[1] + d[1] / r * l / 2, p[2] + d[2] / r * l / 2, ...d, l)
      })
      D.done()
      const { L, put } = k.labels()
      put(x, 0, -0.45, 'Q', 1, { big: true, c: 'var(--current)' })
      return L
    }
  },
}

// ---- Ampere's law on any closed path --------------------------------------------------------------------------
const N = 72
/** Point of the path: a circle of radius 1.35 that changes into a free form. The centre is at (x, 0). */
const loop = (a: number, m: number, x: number): [number, number] => { const r = 1.35 * (1 + m * (0.42 * Math.cos(2 * a + 0.6) + 0.17 * Math.sin(3 * a))); return [x + r * Math.cos(a), r * Math.sin(a) * (1 - 0.12 * m)] }
/** Sum of H along the path, for a current 1 at the origin. */
export function circulation(m: number, x: number, n = 3000) {
  let sum = 0
  for (let i = 0; i < n; i++) { const [a, b] = loop(TAU * i / n, m, x), [e, f] = loop(TAU * (i + 1) / n, m, x), u = (a + e) / 2, v = (b + f) / 2, r2 = u * u + v * v; sum += (-v * (e - a) + u * (f - b)) / r2 / TAU }
  return sum
}
const ampere: Figure = {
  stills: [
    ['figures3d/lecture2/ampere-0.webp', 'figures3d/lecture2/ampere-0-dark.webp'],
    ['figures3d/lecture2/ampere-1.webp', 'figures3d/lecture2/ampere-1-dark.webp'],
    ['figures3d/lecture2/ampere-2.webp', 'figures3d/lecture2/ampere-2-dark.webp'],
  ],
  tiles: [plate(9.6, 5.6, 1.0)], view: { tilt: 0.8, head: 1.9 }, seconds: [1.6, 0.1], paper: 1,
  dial: { min: 0, max: 3.6, step: 0.02, at: [0, 0, 3.5], seconds: 3.5, name: 'Position of the path', pick: true, text: v => `sum along the path: ${circulation(v > 0.01 ? 1 : 0, v) > 0.5 ? 'I' : '0'}` },
  make(s, c) {
    const k = kit(s), pts: [number, number][] = []
    k.rod(0.11, 2.6, 'z', c.copper, 0, 0, 0.6)
    const I = s.arrows(1, c.current, 0.12, s.scene); I.set(0, 0, 0, 1.75, 0, 0, 1, 1.0); I.done()
    for (let i = 0; i <= 14; i++) for (let j = 0; j <= 8; j++) { const x = -3.5 + 0.64 * i, y = -2.45 + 0.6125 * j; if (Math.hypot(x, y) > 0.4) pts.push([x, y]) }
    const H = s.arrows(pts.length, c.h, 0.026, s.scene, false)
    pts.forEach(([x, y], i) => { const r = Math.hypot(x, y); H.set(i, x, y, 0.08, -y, x, 0, Math.min(0.56, 0.75 / r)) }); H.done()
    const path = k.wire(N, c.ink, 0.04), along = s.arrows(24, c.h, 0.075, s.scene)
    return ({ p, dial }) => {
      const m = ease(p[0])
      path(Array.from({ length: N + 1 }, (_, i): P3 => [...loop(TAU * i / N, m, dial), 0.3]))
      for (let i = 0; i < 24; i++) {          // the part of H along the path, in the middle of each piece
        const a = TAU * (i + 0.5) / 24, [x, y] = loop(a, m, dial), [x2, y2] = loop(a + 0.01, m, dial), l = Math.hypot(x2 - x, y2 - y), ex = (x2 - x) / l, ey = (y2 - y) / l, r2 = Math.max(0.09, x * x + y * y), h = (-y * ex + x * ey) / r2
        along.set(i, x, y, 0.3, Math.sign(h) * ex, Math.sign(h) * ey, 0, Math.min(1.1, Math.abs(h) * 0.95))
      }
      along.done()
      const { L, put } = k.labels()
      put(-0.42, 0, 1.9, 'I', 1, { big: true, c: 'var(--current)' })
      return L
    }
  },
}

// ---- Two leads ------------------------------------------------------------------------------------------------
const MU0 = 2e-7 * TAU, LEN = 1.5, WIDE = 1                              // H/m, m, cm
/** Mutual inductance in nH; d in cm. */
export const mutual = (d: number) => MU0 * LEN / TAU * Math.log(1 + WIDE / d) * 1e9
/** Current of the motor lead in A at time t in s of the figure: 20 A in 0.5 us, and back. */
const pulse = (t: number) => { const u = t % 6; return 20 * (u < 0.8 ? 0 : u < 2 ? (u - 0.8) / 1.2 : u < 3.8 ? 1 : u < 5 ? 1 - (u - 3.8) / 1.2 : 0) }
const slope = (t: number) => { const u = t % 6; return u > 0.8 && u < 2 ? 1 : u > 3.8 && u < 5 ? -1 : 0 }     // times 40 A/us
const volts = (v: number) => `${v > 0 ? '+' : v < 0 ? '−' : ''}${Math.abs(v) >= 0.995 ? Math.abs(v).toFixed(1) : v === 0 ? '0' : Math.abs(v).toFixed(2)} V`
const leads: Figure = {
  stills: [
    ['figures3d/lecture2/leads-0.webp', 'figures3d/lecture2/leads-0-dark.webp'],
    ['figures3d/lecture2/leads-1.webp', 'figures3d/lecture2/leads-1-dark.webp'],
    ['figures3d/lecture2/leads-2.webp', 'figures3d/lecture2/leads-2-dark.webp'],
  ],
  // Across the leads 1 cm is 0.5 units. Along them the figure is much shorter than 1.5 m.
  tiles: [plate(10.4, 6.6)], view: { tilt: 0.86, head: 1.5 }, seconds: [0.6, 0.1], t0: 1.4, paper: 1,
  dial: { min: 1, max: 9.5, step: 0.1, at: [5, 5, 9.5], seconds: 3, name: 'Distance', text: d => `${d.toFixed(1)} cm: M = ${mutual(d).toFixed(0)} nH, peak ${volts(mutual(d) * 0.04).slice(1)}` },
  make(s, c) {
    const k = kit(s), y0 = 2.6, X = 3.9, Z = 0.22, cm = 0.5
    k.rod(0.09, 9.8, 'x', c.copper, 0, y0, Z)
    const dots = k.balls(16, c.current, 0.13), lead = k.wire(5, c.ink, 0.05), area = k.glass(1, 1, 0.03, c.h, 0, 0, 0.05, 0.35), box = k.box(1.35, 0.75, 0.3, c.glass, X + 0.45, 0, 0.32)
    const nx = 13, ny = 10, B = s.arrows(nx * ny, c.h, 0.045, s.scene), S = s.arrows(nx, c.h, 0.085, s.scene)
    return ({ p, t, dial }) => {
      const i0 = pulse(t) / 20, ya = y0 - cm * dial, yb = ya - cm * WIDE
      for (let i = 0; i < 16; i++) dots.set(i, ((i * 0.6 + (t % 6 < 2 ? Math.max(0, t % 6 - 0.8) ** 2 / 2.4 : t % 6 - 1.4) * 0.9) % 9.6 + 9.6) % 9.6 - 4.8, y0, Z, i0 > 0.02 ? 1 : 0)
      dots.done()
      lead([[X, ya, Z], [-X, ya, Z], [-X, yb, Z], [X, yb, Z]])
      area.scale.set(2 * X, cm * WIDE, 1); area.position.set(0, (ya + yb) / 2, 0.05)
      box.position.y = (ya + yb) / 2
      for (let i = 0; i < nx; i++) {
        const x = -3.6 + 7.2 * i / (nx - 1)
        for (let j = 0; j < ny; j++) { const y = y0 - 0.55 - 0.55 * j, b = (y0 - y) > cm * dial - 0.16 && (y0 - y) < cm * (dial + WIDE) + 0.16 ? 0 : 0.8 * i0 / (y0 - y); B.set(i * ny + j, x, y, 0.03 + b / 2, 0, 0, 1, b) }
        const b = 0.8 * i0 / (y0 - (ya + yb) / 2); S.set(i, x, (ya + yb) / 2, 0.05 + b / 2, 0, 0, 1, b)
      }
      B.done(); S.done()
      const { L, put } = k.labels()
      put(-3.4, y0 + 0.62, Z, 'motor lead', 1); put(X + 0.45, yb - 0.42, 0, p[0] > 0.5 ? volts(slope(t) * mutual(dial) * 0.04) : '?', 1, { big: true, c: p[0] > 0.5 ? 'var(--e-field)' : undefined })
      put(-3.35, yb - 0.42, 0, 'sensor lead', 1)
      put(3.6, y0 + 0.62, Z, `${(20 * i0).toFixed(0)} A`, 1, { c: 'var(--current)' })
      return L
    }
  },
}

// ---- A twisted pair -------------------------------------------------------------------------------------------
const twist: Figure = {
  stills: [
    ['figures3d/lecture2/twist-0.webp', 'figures3d/lecture2/twist-0-dark.webp'],
    ['figures3d/lecture2/twist-1.webp', 'figures3d/lecture2/twist-1-dark.webp'],
  ],
  tiles: [plate(10.4, 5.2)], view: { tilt: 0.86, head: 1.5 }, seconds: [0.1], t0: 0.8, paper: 1,
  dial: { min: 1, max: 12, step: 1, at: [1, 6], seconds: 4, name: 'Half-turns', text: v => { const n = Math.round(v); return `${n === 1 ? 'no twist' : `${n} half-turns`}: ${n % 2 ? volts(2.2 / n) : '0 V'} in total` } },
  make(s, c) {
    const k = kit(s), X = 4.4, y0 = 1.9, y1 = -0.55, A = 0.62, n = 240
    k.rod(0.09, 9.8, 'x', c.copper, 0, y0, 0.22)
    const dots = k.balls(16, c.current, 0.13), wires = [k.wire(n, c.ink, 0.05), k.wire(n, c.glass, 0.05)], B = s.arrows(24, c.h, 0.06, s.scene)
    const parts = [0, 1].map(i => k.surface(2, 121, i ? c.minus : c.plus, { opacity: 0.75 })), bars = Array.from({ length: 12 }, () => [k.box(1, 0.34, 1, c.e, 0, 0, 0)])
    return ({ t, dial }) => {
      const m = Math.max(1, Math.round(dial)), h = (u: number) => A * Math.sin(Math.PI * m * u), up = 0.85 + 0.15 * Math.sin(t)
      for (let i = 0; i < 16; i++) dots.set(i, (i * 0.6 + t * 0.6) % 9.6 - 4.8, y0, 0.22)
      dots.done()
      wires.forEach((w, j) => w(Array.from({ length: n + 1 }, (_, i): P3 => { const u = i / n; return [-X + 2 * X * u, y1 + (j ? -1 : 1) * h(u), 0.3 + (j ? -1 : 1) * 0.09 * Math.cos(Math.PI * m * u)] })))
      parts.forEach((f, j) => { for (let i = 0; i <= 120; i++) { const u = i / 120, v = (h(u) > 0) === (j === 0) ? Math.abs(h(u)) : 0; f.set(0, i, -X + 2 * X * u, y1 + v, 0.06); f.set(1, i, -X + 2 * X * u, y1 - v, 0.06) } f.done() })
      for (let i = 0; i < 24; i++) B.set(i, -X + 2 * X * (i + 0.5) / 24, y1, 0.08 + 0.55 * up, 0, 0, 1, 1.0 * up)
      B.done()
      const { L, put } = k.labels()
      bars.forEach(([b], i) => { b.visible = i < m; const w = 2 * X / m; b.scale.set(w * 0.7, 1, 0.75); b.position.set(-X + w * (i + 0.5), -2.05, 0.38) })
      for (let i = 0; i < m; i++) put(-X + 2 * X / m * (i + 0.5), -2.72, 0, i % 2 ? '−' : '+', 1, { big: true, c: 'var(--e-field)' })
      put(-3.4, y0 + 0.5, 0.2, 'motor lead', 1)
      return L
    }
  },
}

// ---- A capacitor and two surfaces -----------------------------------------------------------------------------
const capacitor: Figure = {
  stills: [
    ['figures3d/lecture2/capacitor-0.webp', 'figures3d/lecture2/capacitor-0-dark.webp'],
    ['figures3d/lecture2/capacitor-1.webp', 'figures3d/lecture2/capacitor-1-dark.webp'],
    ['figures3d/lecture2/capacitor-2.webp', 'figures3d/lecture2/capacitor-2-dark.webp'],
  ],
  tiles: [space(8.6, 4.2)], view: { tilt: 0.36, turn: 0.35, head: 2.2, foot: -2.2 }, seconds: [0.1, 0.8], t0: 1.6, paper: 2,
  dial: { min: 0, max: 1, step: 0.01, at: [0, 1, 1], seconds: 3, name: 'Surface', text: v => v < 0.38 ? 'crossed by the current I' : v < 0.52 ? 'at the plate' : 'crossed only by the changing D' },
  make(s, c) {
    // The axis is x. Plates at x = 0.4 and 2.4; the path C is a circle round the wire at x = -2.2.
    const k = kit(s), xc = -2.2, R = 1.25, RP = 1.75, pl = [0.4, 2.4]
    k.rod(0.09, 4.4, 'x', c.copper, -1.9, 0, 0); k.rod(0.09, 1.8, 'x', c.copper, 3.3, 0, 0)
    for (const x of pl) k.rod(RP, 0.1, 'x', c.plateSide, x, 0, 0)
    const dots = k.balls(14, c.current, 0.13), E = s.arrows(19, c.e, 0.055, s.scene), H = s.arrows(12, c.h, 0.06, s.scene)
    const path = k.wire(72, c.ink, 0.045); path(Array.from({ length: 73 }, (_, i): P3 => [xc, R * Math.cos(TAU * i / 72), R * Math.sin(TAU * i / 72)]))
    const bag = k.surface(25, 49, c.glass, { opacity: 0.42 })
    const spots = Array.from({ length: 19 }, (_, i): [number, number] => i ? i < 7 ? [0.75 * Math.cos(i * TAU / 6), 0.75 * Math.sin(i * TAU / 6)] : [1.42 * Math.cos((i + 0.5) * TAU / 12), 1.42 * Math.sin((i + 0.5) * TAU / 12)] : [0, 0])
    for (let i = 0; i < 12; i++) { const a = TAU * i / 12; H.set(i, xc, R * Math.cos(a), R * Math.sin(a), 0, -Math.sin(a), Math.cos(a), 0.52) }
    H.done()
    return ({ p, t, dial }) => {
      const grow = 0.25 + 0.75 * ((t % 5) / 5), step = (t * 0.55) % 0.62
      let n = 0
      for (let x = -4.1 + step; x < pl[0] - 0.12 && n < 9; x += 0.62) dots.set(n++, x, 0, 0)
      for (let x = pl[1] + 0.15 + step; x < 4.2 && n < 14; x += 0.62) dots.set(n++, x, 0, 0)
      for (; n < 14; n++) dots.set(n, 0, 0, 0, 0)
      dots.done()
      spots.forEach(([y, z], i) => E.set(i, 1.4, y, z, 1, 0, 0, 1.7 * grow)); E.done()
      // A disc of radius R at the wire (dial 0) that becomes a bag round the first plate (dial 1).
      const depth = 3.75 * dial, wide = RP + 0.35
      for (let i = 0; i < 25; i++) {
        const u = i / 24                                                  // 0 on the path, 1 on the axis
        const r = u < 0.6 ? R + (wide - R) * ease(u, 0, 0.35) * ease(dial, 0, 0.6) : (R + (wide - R) * ease(dial, 0, 0.6)) * (1 - (u - 0.6) / 0.4), x = xc + depth * (u < 0.6 ? u / 0.6 : 1), q = dial < 0.02 ? R * (1 - u) : r
        for (let j = 0; j < 49; j++) { const a = TAU * j / 48; bag.set(i, j, x, q * Math.cos(a), q * Math.sin(a)) }
      }
      bag.done()
      const { L, put } = k.labels()
      put(-3.9, 0, 0.45, 'I', 1, { big: true, c: 'var(--current)' }); put(xc, 0, R + 0.32, 'path C', 1); put(1.4, 0, RP + 0.35, 'E grows', p[1], { c: 'var(--e-field)' })
      return L
    }
  },
}

export const figures: Record<string, Figure> = { gauss, ampere, leads, twist, capacitor }

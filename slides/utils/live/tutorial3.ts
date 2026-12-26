// The live figures of Tutorial 3 (components/LiveT3.vue). The box is 30 by 30 by 3 mm; its height is drawn larger.
//   mode      E and H of the lowest resonance of the box, a quarter of a period apart
//   size      the first two resonances of an empty box, and its size (Problem 1)
//   layers    the box with a layer of silicon: E in the two layers, and the resonance (Problem 2)
//   pads      two pads side by side in the field of the mode, and the difference between them
//   array     the coupling of 10 by 10 qubits, for pads that point along x or along y
//   few       the same, with the values of three qubits (Problem 4)
//   crossing  two resonances for a coupling g from 0 to 16 MHz
import { TAU, calm, ease, kit, plate, space } from './kit'
import type { Figure, P3 } from './kit'

const sign = (v: number) => v < 0 ? -1 : 1, PI = Math.PI
const ghz = (f: number) => `${f.toFixed(f < 9.95 ? 2 : 1)} GHz`
/** Resonance in GHz of the TM(m, n, 0) mode of a square box with the side a in mm. */
export const resonance = (a: number, m: number, n: number) => 150 / a * Math.hypot(m, n)

/** The walls of a box with its floor at z = 0, and arrows of E (vertical) and H (in circles) of the mode (m, 1). */
function boxMode(s: Parameters<Figure['make']>[0], c: Parameters<Figure['make']>[1], n: number) {
  const k = kit(s), E = s.arrows(n * n, c.e, 0.062, s.scene), H = s.arrows(n * n, c.h, 0.05, s.scene), body = k.glass(1, 1, 1, c.plateSide, 0, 0, 0.5, 0.22), rims = Array.from({ length: 6 }, () => k.wire(4, c.ink, 0.03))
  return (a: number, h: number, m: number, e: number, q: number) => {
    const w = a / 2, l = 0.92 * h
    body.scale.set(a, a, h); body.position.z = h / 2
    ;[0, h].forEach((z, i) => rims[i]([[-w, -w, z], [w, -w, z], [w, w, z], [-w, w, z], [-w, -w, z]])); [[-w, -w], [w, -w], [w, w], [-w, w]].forEach(([x, y], i) => rims[i + 2]([[x, y, 0], [x, y, h]]))
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
      const u = (i + 0.5) / n, v = (j + 0.5) / n, x = a * (u - 0.5), y = a * (v - 0.5), o = i * n + j
      const ez = Math.sin(m * PI * u) * Math.sin(PI * v) * e                                    // and H = -(dEz/dy, -dEz/dx) / (w mu), a quarter of a period later
      const hx = -Math.sin(m * PI * u) * Math.cos(PI * v) * q, hy = m * Math.cos(m * PI * u) * Math.sin(PI * v) * q, b = Math.hypot(hx, hy) / m
      E.set(o, x, y, h / 2, 0, 0, sign(ez), l * Math.abs(ez)); H.set(o, x, y, h * 0.5, hx, hy, 0, 1.2 * a / n * Math.min(1, b))
    }
    E.done(); H.done()
  }
}
const mode: Figure = {
  stills: [
    ['figures3d/tutorial3/mode-0.webp', 'figures3d/tutorial3/mode-0-dark.webp'],
    ['figures3d/tutorial3/mode-1.webp', 'figures3d/tutorial3/mode-1-dark.webp'],
  ],
  tiles: [space(6.4, 6.4)], view: { tilt: 0.6, turn: 0.42, head: 1.5, foot: -0.1 }, seconds: [0.8], t0: 0.62, paper: 1,
  make(s, c) {
    const k = kit(s), draw = boxMode(s, c, 9)
    return ({ p, t }) => {
      const w = TAU * t / 5
      draw(6, 1.3, 1, Math.cos(w), -ease(p[0]) * Math.sin(w))
      const { L, put } = k.labels()
      put(-2.6, -3.7, 0, '30 mm', 1); put(3.75, -0.6, 0, '30 mm', 1); put(0, 0.4, 2.0, 'E', 0.3 + 0.7 * Math.abs(Math.cos(w)), { big: true, c: 'var(--e-field)' }); put(-3.6, 1.4, 1.2, 'H', ease(p[0]) * (0.3 + 0.7 * Math.abs(Math.sin(w))), { big: true, c: 'var(--h-field)' })
      return L
    }
  },
}
const size: Figure = {
  stills: [
    ['figures3d/tutorial3/size-0.webp', 'figures3d/tutorial3/size-0-dark.webp'],
    ['figures3d/tutorial3/size-1.webp', 'figures3d/tutorial3/size-1-dark.webp'],
    ['figures3d/tutorial3/size-2.webp', 'figures3d/tutorial3/size-2-dark.webp'],
    ['figures3d/tutorial3/size-3.webp', 'figures3d/tutorial3/size-3-dark.webp'],
  ],
  tiles: [space(7.4, 7.4)], view: { tilt: 0.62, turn: 0.42, head: 1.4, foot: -0.1 }, seconds: [0.1, 0.1, 0.1], t0: 0.45, paper: 3,
  dial: { min: 15, max: 40, step: 0.1, at: [30, 30, 30, 21.2], seconds: 3, name: 'Side of the box', text: (a, step) => `${a.toFixed(1).replace('.0', '')} mm${!step ? ': resonance at ?' : step === 2 ? `: second mode at ${ghz(resonance(a, 2, 1))}` : `: lowest mode at ${ghz(resonance(a, 1, 1))}`}` },
  make(s, c) {
    const k = kit(s), draw = boxMode(s, c, 10)
    return ({ p, t, dial }) => {
      const w = TAU * t / 5, second = p[1] > 0.02 && p[2] < 0.98
      draw(0.19 * dial, 1.15, second ? 2 : 1, Math.cos(w), p[0] > 0 ? -Math.sin(w) : 0)
      const { L, put } = k.labels()
      put(-0.03 * dial, -0.095 * dial - 0.65, 0, `a = ${dial.toFixed(dial % 1 > 0.05 && dial % 1 < 0.95 ? 1 : 0)} mm`, 1); put(0, 1.4, 2.2, second ? 'TM₂₁₀' : 'TM₁₁₀', 1, { big: true, c: 'var(--e-field)' })
      return L
    }
  },
}

// ---- Series capacitors: D is the same in both layers, so E in silicon is 11.9 times smaller ----------------------------
export const filled = (d: number) => { const e = 3 / (3 - d + d / 11.9); return { e, f: resonance(30, 1, 1) / Math.sqrt(e) } }
const layers: Figure = {
  stills: [
    ['figures3d/tutorial3/layers-0.webp', 'figures3d/tutorial3/layers-0-dark.webp'],
    ['figures3d/tutorial3/layers-1.webp', 'figures3d/tutorial3/layers-1-dark.webp'],
    ['figures3d/tutorial3/layers-2.webp', 'figures3d/tutorial3/layers-2-dark.webp'],
  ],
  tiles: [space(9.8, 2.6, 0.4)], view: { tilt: 0.24, turn: 0.2, head: 4.4, foot: -0.4 }, seconds: [0.6, 0.1], paper: 1,
  dial: { min: 0, max: 3, step: 0.02, at: [0.5, 0.5, 3], seconds: 4, name: 'Thickness of the silicon', text: (d, step) => { const q = filled(d); return `silicon ${d.toFixed(1)} mm${step ? `: εₑ = ${q.e.toFixed(2)}, ${ghz(q.f)}` : ''}` } },
  make(s, c) {
    const k = kit(s), W = 4.5, xc = -2.55, u = 1.36, nx = 7, ny = 2, up = s.arrows(nx * ny * 3, c.e, 0.055, s.scene), low = s.arrows(nx * ny, c.e, 0.05, s.scene), chip = k.glass(W, 2.4, 1, c.f, xc, 0, 0, 0.5)
    k.box(W, 2.4, 0.08, c.plateSide, xc, 0, -0.04); k.glass(W, 2.4, 0.08, c.plateSide, xc, 0, 3 * u + 0.04, 0.6)
    const xf = 3.0, bar = k.wire(1, c.ink, 0.035), Z = (f: number) => 0.2 + (f - 2) * 0.72, mark = k.balls(1, c.current, 0.17), way = k.wire(1, c.current, 0.05), ticks = [2, 3, 4, 5, 6, 7].map(() => k.wire(1, c.ink, 0.025)), band = k.glass(0.75, 0.75, 0.16, c.f, xf, 0, Z(6.5), 0.75)
    bar([[xf, 0, Z(2)], [xf, 0, Z(7.3)]]); ticks.forEach((w, i) => w([[xf - 0.12, 0, Z(2 + i)], [xf + 0.12, 0, Z(2 + i)]])); band.visible = true
    return ({ p, dial: d }) => {
      const h = Math.max(0.001, d * u), top = 3 * u, gap = top - h, rows = Math.min(3, Math.floor(gap / 0.62)), f = filled(d).f
      chip.scale.z = h; chip.position.z = h / 2; chip.visible = d > 0.01
      for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) {
        const x = xc - W / 2 + W * (i + 0.5) / nx, y = j ? 0.6 : -0.6, o = i * ny + j
        for (let r = 0; r < 3; r++) up.set(3 * o + r, x, y, h + gap * (r + 0.5) / Math.max(1, rows), 0, 0, 1, r < rows ? 0.84 : 0)
        low.set(o, x, y, h / 2, 0, 0, 1, h > 0.12 ? 0.84 / 11.9 : 0, 1.6)
      }
      up.done(); low.done()
      const on = p[0], z = Z(f); mark.set(0, xf, 0, z, on > 0.5 ? 1 : 0); mark.done(); way(on > 0.5 ? [[xf, 0, Z(resonance(30, 1, 1))], [xf, 0, z]] : [])
      const { L, put } = k.labels()
      put(0.75, 0, h + gap * 0.5, 'vacuum: E', gap > 1.7 ? 1 : 0, { c: 'var(--e-field)' }); put(1.05, 0, Math.max(0.12, h / 2 - 0.1), 'silicon: E/11.9', d > 0.05 ? 1 : 0, { c: 'var(--e-field)' })
      put(xf - 0.95, 0, Z(6.5), 'qubits', 1); put(xf + 1.1, 0, Z(2), '2 GHz', d > 2.8 ? 0 : 1); put(xf + 1.1, 0, Z(4), '4', 1); put(xf + 1.25, 0, z, on > 0.5 ? ghz(f) : 'box: ?', 1, { big: true, c: 'var(--current)' })
      return L
    }
  },
}

// ---- Two pads in the field of the mode ----------------------------------------------------------------------------------
const pads: Figure = {
  stills: [
    ['figures3d/tutorial3/pads-0.webp', 'figures3d/tutorial3/pads-0-dark.webp'],
    ['figures3d/tutorial3/pads-1.webp', 'figures3d/tutorial3/pads-1-dark.webp'],
  ],
  tiles: [plate(7.0, 6.6)], view: { tilt: 0.42, turn: 0.3, head: 3.3 }, seconds: [0.6], paper: 1,
  dial: { min: 1.5, max: 28.5, step: 0.1, at: [15, 1.5], seconds: 4.5, name: 'Position of the qubit', text: x => `x = ${x.toFixed(1)} mm: difference ${(100 * Math.abs(Math.cos(PI * x / 30))).toFixed(0)}% of the maximum` },
  make: (s, c) => padsAt(s, c, true),
}
/** For the poll: the qubit stands at the wall, and the difference shows only after the click. */
const poll: Figure = { ...pads, stills: [
    ['figures3d/tutorial3/poll-0.webp', 'figures3d/tutorial3/poll-0-dark.webp'],
    ['figures3d/tutorial3/poll-1.webp', 'figures3d/tutorial3/poll-1-dark.webp'],
  ], dial: { ...pads.dial!, at: [1.5, 15], text: (x, step) => step ? pads.dial!.text!(x, step) : `qubit at x = ${x.toFixed(1)} mm` }, make: (s, c) => padsAt(s, c, false) }
function padsAt(s: Parameters<Figure['make']>[0], c: Parameters<Figure['make']>[1], always: boolean) {
  const k = kit(s), a = 6.2, A = 2.7, n = 41, sep = 0.62, f = k.surface(n, 21, c.plate, { flat: true, opacity: 0.8 }), ramp = k.ramp(c.plate, c.e), X = (u: number) => a * (u - 0.5), z = (u: number, v: number) => 0.05 + A * Math.sin(PI * u) * Math.sin(PI * v)
  for (let i = 0; i < n; i++) for (let j = 0; j < 21; j++) { const u = i / (n - 1), v = 0.5 + 0.5 * j / 20; f.set(i, j, X(u), X(v), z(u, v), ramp(0.15 + 0.6 * Math.sin(PI * u) * Math.sin(PI * v))) }
  f.done()
  for (let q = 1; q < 10; q++) k.wire(20, c.e, 0.012)(Array.from({ length: 21 }, (_, j): P3 => [X(q / 10), X(0.5 + j / 40), z(q / 10, 0.5 + j / 40)]))
  k.wire(80, c.e, 0.055)(Array.from({ length: 81 }, (_, i): P3 => [X(i / 80), 0, z(i / 80, 0.5)]))
  k.wire(4, c.ink, 0.03)([[-a / 2, -a / 2, 0.03], [a / 2, -a / 2, 0.03], [a / 2, a / 2, 0.03], [-a / 2, a / 2, 0.03], [-a / 2, -a / 2, 0.03]])
  const pad = [0, 1].map(() => k.box(0.46, 0.75, 0.12, c.current, 0, -0.05, 0.09)), stem = [0, 1].map(() => k.wire(1, c.current, 0.04)), tip = k.balls(2, c.current, 0.12), gap = k.wire(3, c.ink, 0.05), join = k.box(0.2, 0.1, 0.08, c.ink, 0, -0.05, 0.09), diff = k.box(0.42, 0.42, 1, c.current, 2.75, -2.5, 0)
  return ({ p, dial }: { p: number[], t: number, dial: number }) => {
    const o = always ? 1 : p[0], xq = X(dial / 30), h = [-1, 1].map(q => z(Math.max(0, Math.min(1, dial / 30 + q * sep / 2 / a)), 0.5)), top = Math.abs(z(0.05 + sep / 2 / a, 0.5) - z(Math.max(0, 0.05 - sep / 2 / a), 0.5))
    ;[-1, 1].forEach((q, i) => { const x = xq + q * sep / 2; pad[i].position.x = x; stem[i](o > 0.3 ? [[x, 0, 0.1], [x, 0, h[i]]] : []); tip.set(i, x, 0, h[i], o > 0.3 ? 1 : 0) }); tip.done(); join.position.x = xq
    const d = Math.abs(h[1] - h[0]), side = xq + sep / 2 + 0.28; gap(o > 0.5 && d > 0.03 ? [[side - 0.14, 0, h[0]], [side, 0, h[0]], [side, 0, h[1]], [side - 0.14, 0, h[1]]] : [])
    const b = Math.max(0.01, 1.5 * d / top) * o; diff.visible = o > 0.3; diff.scale.z = b; diff.position.z = b / 2
    const { L, put } = k.labels()
    put(-1.9, 0.6, 2.75, 'E of the box mode', 1, { c: 'var(--e-field)' }); put(xq, -0.95, 0.05, 'qubit', 1, { c: 'var(--current)' }); put(1.55, -2.7, 0.25, 'difference', o, { c: 'var(--current)' }); put(-2.6, -3.55, 0, 'wall', 1)
    return L
  }
}

// ---- The coupling of the array ------------------------------------------------------------------------------------------
/** Coupling in MHz of a qubit at (x, y) in mm whose pads point in a direction th from the x axis: the slope of the mode in this direction. */
export const coupling = (x: number, y: number, th = 0) => 15.6 * (Math.cos(th) * Math.cos(PI * x / 30) * Math.sin(PI * y / 30) + Math.sin(th) * Math.sin(PI * x / 30) * Math.cos(PI * y / 30))
const FEW: [number, number][] = [[0, 0], [1, 1], [0, 4]]
const qubits = (few: boolean, dial: Figure['dial'], stills: [string, string][]): Figure => ({
  stills, tiles: [plate(7.4, 7.4)], view: { tilt: 0.66, turn: -0.42, head: 2.2 }, seconds: [0.9], paper: few ? 1 : 0, dial,
  make(s, c) {
    const k = kit(s), u = 0.22, H = 0.13, all = k.bars(100, calm(c)), mark = k.bars(3, few ? c.f : calm(c)), pad = k.balls(200, c.ink, 0.05, false), X = (i: number) => (i + 0.5) * 3 * u - 3.3
    k.wire(4, c.ink, 0.03)([[-3.3, -3.3, 0.03], [3.3, -3.3, 0.03], [3.3, 3.3, 0.03], [-3.3, 3.3, 0.03], [-3.3, -3.3, 0.03]])
    return ({ p, dial: a }) => {
      const th = few ? 0 : a * PI / 180, o = few ? ease(p[0]) : 1, { L, put } = k.labels()
      for (let i = 0; i < 10; i++) for (let j = 0; j < 10; j++) {
        const g = Math.abs(coupling(3 * i + 1.5, 3 * j + 1.5, th)), m = few && FEW.some(([q, r]) => q === i && r === j), n = 10 * i + j, x = X(i), y = X(j)
        all.set(n, x, y, 0.02, 0.36, 0.36, m ? 0 : g * H * o)
        for (const q of [0, 1]) { const v = q ? 0.2 : -0.2; pad.set(2 * n + q, x + v * Math.cos(th), y + v * Math.sin(th), 0.04 + (g * H * o) * 1, 1) }
      }
      if (few) FEW.forEach(([i, j], n) => { const g = coupling(3 * i + 1.5, 3 * j + 1.5); mark.set(n, X(i), X(j), 0.02, 0.4, 0.4, Math.max(0.05, g * H * o)); put(X(i) - 0.1, X(j) - 0.25, g * H * o + 0.42, o > 0.5 ? g.toFixed(g > 9.95 ? 1 : 2) : `(${i},${j})`, 1, { big: true }) })
      else for (let n = 0; n < 3; n++) mark.set(n, 0, 0, 0, 0, 0, 0)
      all.done(); mark.done(); pad.done()
      if (!few) put(a < 45 ? -3.5 : 0.2, a < 45 ? 0.3 : -3.7, 2.4, 'strong', 1, { c: 'var(--current)' })
      put(1.9, -3.95, 0, 'x', 1, { big: true }); put(-3.95, 2.1, 0, 'y', 1, { big: true })
      return L
    }
  },
})
const array = qubits(false, { min: 0, max: 90, step: 1, at: [0, 90], seconds: 4, name: 'Direction of the pads', text: a => a < 0.5 ? 'pads along x' : a > 89.5 ? 'pads along y' : `pads turned by ${a.toFixed(0)}°` }, [
    ['figures3d/tutorial3/array-0.webp', 'figures3d/tutorial3/array-0-dark.webp'],
    ['figures3d/tutorial3/array-1.webp', 'figures3d/tutorial3/array-1-dark.webp'],
  ])
const few = qubits(true, undefined, [
    ['figures3d/tutorial3/few-0.webp', 'figures3d/tutorial3/few-0-dark.webp'],
    ['figures3d/tutorial3/few-1.webp', 'figures3d/tutorial3/few-1-dark.webp'],
  ])

// ---- Avoided crossing: f = fm + D/2 +- sqrt((D/2)^2 + g^2), D the distance of the qubit from the box mode ----------------
export const branch = (D: number, g: number, up: boolean) => D / 2 + (up ? 1 : -1) * Math.hypot(D / 2, g)
const crossing: Figure = {
  stills: [
    ['figures3d/tutorial3/crossing-0.webp', 'figures3d/tutorial3/crossing-0-dark.webp'],
    ['figures3d/tutorial3/crossing-1.webp', 'figures3d/tutorial3/crossing-1-dark.webp'],
  ],
  tiles: [space(8.6, 5.2)], view: { tilt: 0.36, turn: 0.42, head: 2.6, foot: -2.4 }, seconds: [0.1], paper: 1,
  dial: { min: 0, max: 16, step: 0.1, at: [0, 10], seconds: 5, name: 'Coupling', text: g => `g = ${g.toFixed(1)} MHz: smallest gap ${(2 * g).toFixed(1)} MHz` },
  make(s, c) {
    const k = kit(s), W = 40, u = 0.095, v = 0.062, G = 16, Y = (g: number) => -2.3 + 4.6 * g / G, n = 61, m = 17, sheets = [true, false].map(() => k.surface(n, m, c.f, { opacity: 0.3 })), lines = [true, false].map(() => k.wire(80, c.f, 0.075)), gap = s.arrows(2, c.current, 0.06, s.scene, false)
    sheets.forEach((f, q) => { for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const D = -W + 2 * W * i / (n - 1), g = G * j / (m - 1); f.set(i, j, D * u, Y(g), branch(D, g, !q) * v) } f.done() })
    const axis = [k.wire(1, c.ink, 0.03), k.wire(1, c.ink, 0.03)], qubit = k.wire(1, c.ink, 0.02), box = k.wire(1, c.ink, 0.02)
    axis[0]([[-W * u, -2.3, -2.4], [W * u, -2.3, -2.4]]); axis[1]([[-W * u, -2.3, -2.4], [-W * u, -2.3, 2.5]])
    return ({ dial: g }) => {
      const y = Y(g)
      lines.forEach((w, q) => w(Array.from({ length: 81 }, (_, i): P3 => { const D = -W + 2 * W * i / 80; return [D * u, y, branch(D, g, !q) * v] })))
      qubit([[-W * u, y, -W * v], [W * u, y, W * v]]); box([[-W * u, y, 0], [W * u, y, 0]])
      gap.set(0, 0, y - 0.05, g * v / 2, 0, 0, 1, g * v * 0.96); gap.set(1, 0, y - 0.05, -g * v / 2, 0, 0, -1, g * v * 0.96); gap.done()
      const { L, put } = k.labels()
      put(0.5, y - 0.1, 0.02, '2g', g > 5 ? 1 : 0, { big: true, c: 'var(--current)' }); put(W * u - 0.4, y, W * v + 0.35, 'qubit', 1); put(-W * u + 0.7, y, 0.3 + branch(-W, g, true) * v, 'box mode', 1)
      put(1.2, -2.6, -2.75, 'tuning of the qubit', 1); put(-W * u - 0.1, -2.3, 2.75, 'frequency', 1)
      return L
    }
  },
}

export const figures: Record<string, Figure> = { mode, size, layers, poll, pads, array, few, crossing }

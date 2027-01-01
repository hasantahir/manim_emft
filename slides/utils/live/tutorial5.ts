// The live figures of Tutorial 5 (components/LiveT5.vue):
//   loop   a trace and its return current, the magnetic field around them, and the level of the emission (Problem 1)
//   gap    the return current in a ground plane with a slot of 0 to 55 mm
import { TAU, kit, space } from './kit'
import type { Figure, P3 } from './kit'
import { ADDED, LENGTHS, LINES, MIDDLE } from './gapCurrent'

const mm = (v: number) => `${v < 0.995 ? v.toFixed(2).replace(/0$/, '') : v.toFixed(1).replace('.0', '')} mm`

// ---- Two opposite currents ----------------------------------------------------------------------------------------------
/** Emission in dBuV/m at 3 m for a distance of s mm between the trace and its return: 50 at 10 mm, and in proportion to s. */
export const emission = (s: number) => 50 + 20 * Math.log10(s / 10)
const loop: Figure = {
  stills: [
    ['figures3d/tutorial5/loop-0.webp', 'figures3d/tutorial5/loop-0-dark.webp'],
    ['figures3d/tutorial5/loop-1.webp', 'figures3d/tutorial5/loop-1-dark.webp'],
    ['figures3d/tutorial5/loop-2.webp', 'figures3d/tutorial5/loop-2-dark.webp'],
  ],
  tiles: [space(10.6, 4.4, 0.5)], view: { tilt: 0.36, turn: 0.2, head: 2.6, foot: -2.5 }, seconds: [0.1, 0.1], t0: 0.3, paper: 1,
  dial: { min: Math.log10(0.2), max: 1, step: 0.005, at: [1, Math.log10(1.6), Math.log10(0.2)], seconds: 3.5, name: 'Distance to the return current', text: (q, step) => { const s = 10 ** q; return `${mm(s)}: ${step || s > 9.9 ? `${emission(s).toFixed(0)} dBµV/m` : '?'}` } },
  make(s, c) {
    // 0.36 units for 1 mm. The arrows are the exact field of two thin straight currents; the longest ones are cut off.
    const k = kit(s), U = 0.36, D = 4.2, nx = 14, nz = 9, H = s.arrows(nx * nz, c.h, 0.045, s.scene), area = k.glass(1, D, 0.02, c.current, 0, 0, 0, 0.5), rods = [k.rod(1, D, 'y', c.copper, 0, 0, 0), k.rod(1, D, 'y', c.copper, 0, 0, 0)], q = k.balls(22, c.current, 0.13)
    const X = 5.0, h = (dB: number) => 0.084 * dB - 2.4, bar = k.box(0.55, 0.55, 1, c.current, X, 0, 0); k.box(1.0, 1.0, 0.06, c.plateSide, X, 0, -2.43); k.glass(1.25, 1.25, 0.05, c.ink, X, 0, h(40), 0.45)
    return ({ dial, t }) => {
      const d = 10 ** dial, a = d * U / 2, now = Math.cos(TAU * t / 5), r = Math.min(0.1, 0.8 * a)
      area.scale.x = 2 * a; rods.forEach((o, i) => { o.position.x = (i ? 1 : -1) * a; o.scale.set(r, 1, r) })
      for (let i = 0; i < 22; i++) { const side = i % 2 ? 1 : -1, u = ((Math.floor(i / 2) / 11 - side * 0.13 * Math.sin(TAU * t / 5)) % 1 + 1) % 1; q.set(i, side * a, D * (u - 0.5), 0, Math.max(0.35, Math.min(1, 6 * a))) } q.done()
      for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) {
        const x = -4.2 + 8 * i / (nx - 1), z = -2.4 + 4.8 * j / (nz - 1); let hx = 0, hz = 0
        for (const [x0, I] of [[-a, 1], [a, -1]]) { const dx = x - x0, r2 = Math.max(0.02, dx * dx + z * z); hx += I * z / r2; hz -= I * dx / r2 }
        const m = Math.hypot(hx, hz) || 1e-9, l = Math.min(0.56, 1.35 * m) * Math.abs(now), g = Math.sign(now); H.set(i * nz + j, x, -D / 2, z, g * hx / m, 0, g * hz / m, l < 0.012 ? 0 : l, Math.min(1, 0.35 + 1.6 * l))
      }
      H.done()
      const v = emission(d), top = h(v); bar.scale.z = top + 2.4; bar.position.z = (top - 2.4) / 2
      const { L, put } = k.labels()
      put(-a - 0.1, D / 2, 0.55, 'trace', a > 0.6 ? 1 : 0, { c: 'var(--current)' }); put(a + 0.15, D / 2, 0.55, 'return', a > 0.6 ? 1 : 0, { c: 'var(--current)' }); put(0, D / 2, 0.55, 'trace and return', a > 0.6 ? 0 : 1, { c: 'var(--current)' }); put(-4.7, -D / 2, 2.4, 'H', 1, { big: true, c: 'var(--h-field)' })
      put(X + 0.1, 0, h(40) + (v > 42 ? -0.4 : 0.35), 'limit: 40', 1); put(X, 0, 2.3, 'dBµV/m', 1)
      return L
    }
  },
}

// ---- The slot ----------------------------------------------------------------------------------------------------------
const between = (l: number) => { let i = 0; while (i < LENGTHS.length - 2 && l > LENGTHS[i + 1]) i++; const u = Math.min(1, (l - LENGTHS[i]) / (LENGTHS[i + 1] - LENGTHS[i])); return { i, mix: (a: number, b: number) => a + (b - a) * u } }
/** Voltage in mV between the two halves of the plane: omega L I for 5 mA at 100 MHz. */
export const across = (l: number) => { const q = between(l); return TAU * 1e8 * q.mix(ADDED[q.i], ADDED[q.i + 1]) * 1e-9 * 5e-3 * 1e3 }
const gap: Figure = {
  stills: [
    ['figures3d/tutorial5/gap-0.webp', 'figures3d/tutorial5/gap-0-dark.webp'],
  ],
  tiles: [space(8.6, 6.4)], view: { tilt: 0.62, turn: 0.2, head: 1.0 }, seconds: [], paper: 0,
  dial: { min: 0, max: 55, step: 0.5, at: [40], seconds: 1, name: 'Length of the slot', text: l => l < 0.6 ? 'no slot: 0 mV' : `slot of ${l.toFixed(0)} mm: ${across(l).toFixed(0)} mV between the halves` },
  make(s, c) {
    // The board from x = 61 to 139 mm, 0.108 units for 1 mm; the height of the trace over the plane is drawn 3.5 times larger.
    const k = kit(s), U = 0.108, P = (x: number, y: number, z = 0): P3 => [(x - 100) * U, (30 - y) * U, z], n = 41, th = 0.08
    for (const [a, b] of [[61, 99], [101, 139]]) k.box((b - a) * U, 59 * U, th, c.plate, ((a + b) / 2 - 100) * U, 0, -th / 2)
    const ends = [k.box(2 * U, 1, th, c.plate, 0, 0, -th / 2), k.box(2 * U, 1, th, c.plate, 0, 0, -th / 2)], edge = k.wire(4, c.ink, 0.022), rim = k.wire(4, c.ink, 0.022)
    rim([P(61, 0.5), P(139, 0.5), P(139, 59.5), P(61, 59.5), P(61, 0.5)])
    const lines = Array.from({ length: 10 }, () => k.wire(n - 1, c.current, 0.025)), q = k.balls(90, c.current, 0.075), up = k.balls(12, c.current, 0.12), zt = 0.6, track = k.box(78 * U, 0.13, 0.05, c.copper, 0, 2 * U, zt); void track
    let drawn = NaN; const at: number[][] = Array.from({ length: 10 }, () => new Array(2 * n).fill(0))
    return ({ t, dial: l }) => {
      if (l !== drawn) {
        drawn = l
        const { i, mix } = between(l), m = mix(MIDDLE[i], MIDDLE[i + 1]), a = m - l / 2, b = m + l / 2
        ;[[0.5, a], [b, 59.5]].forEach(([y0, y1], j) => { ends[j].scale.y = Math.max(0.001, (y1 - y0) * U); ends[j].position.y = (30 - (y0 + y1) / 2) * U })
        edge(l > 0.4 ? [P(99, a), P(101, a), P(101, b), P(99, b), P(99, a)] : [])
        lines.forEach((w, j) => { for (let o = 0; o < 2 * n; o++) at[j][o] = mix(LINES[i][j][o], LINES[i + 1][j][o]) / 10; w(Array.from({ length: n }, (_, o) => P(at[j][o], at[j][n + o], 0.03))) })
      }
      // The current goes to the right along the trace and comes back to the left in the plane.
      for (let j = 0; j < 10; j++) for (let o = 0; o < 9; o++) { const v = ((o + 0.1 * j) / 9 + t / 14) % 1 * (n - 1), a = Math.min(n - 2, Math.floor(v)), f = v - a; q.set(9 * j + o, ...P(at[j][a] + f * (at[j][a + 1] - at[j][a]), at[j][n + a] + f * (at[j][n + a + 1] - at[j][n + a]), 0.04)) }
      q.done(); for (let o = 0; o < 12; o++) { const v = (o / 12 + t / 14) % 1; up.set(o, ...P(61 + 78 * v, 28, zt + 0.05)) } up.done()
      const { L, put } = k.labels()
      put(...P(75, 28, zt + 0.42), 'clock trace', 1); put(...P(74, 46, 0.05), 'return current', 1, { c: 'var(--current)' }); put(...P(107.5, 53, 0), 'slot', l > 12 ? 1 : 0)
      return L
    }
  },
}

export const figures: Record<string, Figure> = { loop, gap }

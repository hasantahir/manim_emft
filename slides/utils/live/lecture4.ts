// The live figures of Lecture 4 (components/Live4.vue). The wave travels to the right, E points up or down:
//   coupling   a plane wave with a small loop for Faraday's law and one for Ampere's law
//   bend       the wave equation: the curvature of E in space is mu epsilon times its acceleration in time
//   fronts     wavefronts of a small source at a distance of 1 to 24 wavelengths
//   medium     the same frequency in air and in a dielectric
//   grid       two crossed horns and a wire grid
//   impedance  E and H in a dielectric, H = E / eta, and the backward wave
//   poynting   S = E x H at every point of the wave
import { TAU, ease, kit, planeWave, plate, space } from './kit'
import type { Figure, P3 } from './kit'

const sign = (v: number) => v < 0 ? -1 : 1

// ---- Two curl equations on one wave ---------------------------------------------------------------------------
const coupling: Figure = {
  stills: [
    ['figures3d/lecture4/coupling-0.webp', 'figures3d/lecture4/coupling-0-dark.webp'],
    ['figures3d/lecture4/coupling-1.webp', 'figures3d/lecture4/coupling-1-dark.webp'],
    ['figures3d/lecture4/coupling-2.webp', 'figures3d/lecture4/coupling-2-dark.webp'],
  ],
  tiles: [space(10, 3.0)], view: { tilt: 0.5, turn: 0.3, head: 1.5, foot: -1.4 }, seconds: [0.5, 0.5], t0: 2.05, paper: 2,
  dial: { min: -3.2, max: 3.4, step: 0.02, at: [0, 0, 0], seconds: 2, name: 'Position of the loops', pick: true },
  make(s, c) {
    const k = kit(s), wave = planeWave(s, c, { n: 56, x0: -4.8, len: 9.6, r: 0.024 }), K = TAU / 5.4, w = TAU / 7, A = 1.15, d = 0.95
    const f = k.wire(4, c.ink, 0.04), a = k.wire(4, c.ink, 0.04), Ee = s.arrows(3, c.e, 0.075, s.scene), He = s.arrows(3, c.h, 0.075, s.scene)
    return ({ p, t, dial: x }) => {
      const e = (u: number) => Math.cos(K * u - w * t), rate = Math.sin(K * x - w * t)      // dE/dt and dH/dt are both proportional to `rate`
      wave(u => A * e(u), u => A * 0.85 * e(u))
      const l = x - d / 2, r = x + d / 2, o = p[0], q = p[1]
      f(o > 0.02 ? [[l, 0, -1.25], [r, 0, -1.25], [r, 0, 1.25], [l, 0, 1.25], [l, 0, -1.25]] : [])
      a(q > 0.02 ? [[l, -1.2, 0], [r, -1.2, 0], [r, 1.2, 0], [l, 1.2, 0], [l, -1.2, 0]] : [])
      ;[l, r].forEach((u, i) => { const v = A * e(u), g = A * 0.85 * e(u); Ee.set(i, u, 0, v / 2, 0, 0, sign(v), Math.abs(v) * o); He.set(i, u, -g / 2, 0, 0, -sign(g), 0, Math.abs(g) * q) })
      const j = 1.0 * rate
      He.set(2, x, -j / 2, 0, 0, -sign(j), 0, Math.abs(j) * o * (1 - q)); Ee.set(2, x, 0, j / 2, 0, 0, sign(j), Math.abs(j) * q)
      Ee.done(); He.done()
      const { L, put } = k.labels()
      put(-4.55, 0, 1.45, 'E', 1, { big: true, c: 'var(--e-field)' }); put(-4.6, -1.35, 0, 'H', 1, { big: true, c: 'var(--h-field)' }); put(4.75, 0, -0.35, 'z', 1)
      const grows = Math.abs(rate) < 0.12 ? 'steady' : rate * e(x) > 0 ? 'grows' : 'falls'
      put(x, 0, -1.6, `H ${grows}`, o * (1 - q), { c: 'var(--h-field)' }); put(x, 0, 1.6, `E ${grows}`, q, { c: 'var(--e-field)' })
      return L
    }
  },
}

// ---- The wave equation ----------------------------------------------------------------------------------------
const bend: Figure = {
  stills: [
    ['figures3d/lecture4/bend-0.webp', 'figures3d/lecture4/bend-0-dark.webp'],
    ['figures3d/lecture4/bend-1.webp', 'figures3d/lecture4/bend-1-dark.webp'],
  ],
  tiles: [plate(10.4, 2.4)], view: { tilt: 0.28, head: 3.3 }, seconds: [0.6], t0: 1.5, paper: 1,
  dial: { min: 1, max: 9, step: 0.1, at: [1, 1], seconds: 2, name: 'Permittivity', text: v => `εᵣ = ${v.toFixed(1)}: speed ${v < 1.05 ? 'c' : `${(1 / Math.sqrt(v)).toFixed(2)} c`}` },
  make(s, c) {
    const k = kit(s), n = 110, line = k.wire(n, c.e, 0.06), base = k.wire(1, c.plateSide, 0.03), m = 23, F = s.arrows(m, c.ink, 0.05, s.scene), wd = 0.95
    base([[-5, 0, 0.9], [5, 0, 0.9]])
    let x = 0, last = -1
    return ({ p, t, dial }) => {
      if (last < 0) x = -5.6 + 1.9 * t
      else x += Math.max(0, t - last) * 1.9 / Math.sqrt(dial)
      last = t
      if (x > 6.4) x = -6.4
      const g = (u: number) => Math.exp(-(((u - x) / wd) ** 2)), g2 = (u: number) => (4 * ((u - x) / wd) ** 2 - 2) * g(u)      // the pulse and its second derivative
      line(Array.from({ length: n + 1 }, (_, i): P3 => { const u = -5 + 10 * i / n; return [u, 0, 0.9 + 1.75 * g(u)] }))
      for (let i = 0; i < m; i++) { const u = -4.95 + 9.9 * i / (m - 1), a = 0.56 * g2(u) * p[0], z = 0.9 + 1.75 * g(u); F.set(i, u, -0.12, z + a / 2, 0, 0, sign(a), Math.abs(a)) }
      F.done()
      const { L, put } = k.labels()
      put(Math.max(-4.4, Math.min(4.4, x)), 0, 3.05, 'E', x > -5 && x < 5 ? 1 : 0, { big: true, c: 'var(--e-field)' }); put(4.8, 0, 0.55, 'z', 1)
      return L
    }
  },
}

// ---- Wavefronts -----------------------------------------------------------------------------------------------
const fronts: Figure = {
  stills: [
    ['figures3d/lecture4/fronts-0.webp', 'figures3d/lecture4/fronts-0-dark.webp'],
    ['figures3d/lecture4/fronts-1.webp', 'figures3d/lecture4/fronts-1-dark.webp'],
  ],
  tiles: [space(9.4, 3.4)], view: { tilt: 0.42, turn: 0.42, head: 1.7, foot: -1.7 }, seconds: [0.1], t0: 0.3, paper: 1,
  dial: { min: 0, max: Math.log10(24), step: 0.01, at: [0, Math.log10(24)], seconds: 5, name: 'Distance from the source', text: v => { const r = 10 ** v; return `${r < 9.95 ? r.toFixed(1) : r.toFixed(0)} wavelengths from the source` } },
  make(s, c) {
    const k = kit(s), lam = 3.5, g = [-1.25, 0, 1.25], cols = 12, E = s.arrows(cols * 9, c.e, 0.042, s.scene), H = s.arrows(cols * 9, c.h, 0.042, s.scene)
    const caps = Array.from({ length: 4 }, () => k.surface(11, 11, c.glass, { opacity: 0.26 })), src = k.ball(0.16, c.current, 0, 0, 0)
    return ({ t, dial }) => {
      const r0 = 10 ** dial * lam, xs = -4.3 - r0 + lam, ph = (t / 5) % 1       // the first front is about r0 from the source
      const at = (R: number, y: number, z: number): P3 => [xs + Math.sqrt(Math.max(0, R * R - y * y - z * z)), y, z]
      src.position.x = xs; src.visible = xs > -5
      for (let i = 0; i < cols; i++) {
        const R = r0 - lam * 0.98 + 0.55 + (i + 0.5) * 8.6 / cols, e = Math.cos(TAU * (R / lam - ph)) * Math.min(1, r0 / R)
        g.forEach((y, a) => g.forEach((z, b) => {
          const [x] = at(R, y, z), q = i * 9 + a * 3 + b, ux = (x - xs) / R, uz = z / R, uy = y / R, ok = R > Math.max(0.6 * lam, Math.hypot(y, z) + 0.05) && x > -4.7 ? 1 : 0
          let tx = -uz * ux, ty = -uz * uy, tz = 1 - uz * uz; const l = Math.hypot(tx, ty, tz); tx /= l; ty /= l; tz /= l            // E lies on the sphere
          const hx = uy * tz - uz * ty, hy = uz * tx - ux * tz, hz = ux * ty - uy * tx, len = Math.abs(e) * 1.0 * ok
          E.set(q, x + tx * e * 0.5, y + ty * e * 0.5, z + tz * e * 0.5, tx * sign(e), ty * sign(e), tz * sign(e), len)
          H.set(q, x + hx * e * 0.5, y + hy * e * 0.5, z + hz * e * 0.5, hx * sign(e), hy * sign(e), hz * sign(e), len)
        }))
      }
      E.done(); H.done()
      caps.forEach((f, m) => {
        const R = (Math.floor(r0 / lam - 1) + m + ph) * lam, seen = R > 1.95 && at(R, 0, 0)[0] < 4.6 && at(R, 0, 0)[0] > -4.3
        f.mesh.visible = seen
        if (seen) { for (let i = 0; i < 11; i++) for (let j = 0; j < 11; j++) { const y = -1.7 + 0.34 * i, z = -1.7 + 0.34 * j, r = Math.hypot(y, z), q = r > R * 0.98 ? R * 0.98 / r : 1; f.set(i, j, ...at(R, y * q, z * q)) } f.done() }
      })
      const { L, put } = k.labels()
      put(4.6, -1.9, -1.7, 'z', 1)
      return L
    }
  },
}

// ---- Wavelength in a dielectric -------------------------------------------------------------------------------
const medium: Figure = {
  stills: [
    ['figures3d/lecture4/medium-0.webp', 'figures3d/lecture4/medium-0-dark.webp'],
    ['figures3d/lecture4/medium-1.webp', 'figures3d/lecture4/medium-1-dark.webp'],
  ],
  tiles: [plate(10.4, 5.4)], view: { tilt: 0.5, head: 2.9 }, seconds: [0.1], t0: 0.8, paper: 1,
  dial: { min: 1, max: 10, step: 0.1, at: [1, 4.4], seconds: 4, name: 'Permittivity', text: v => `εᵣ = ${v.toFixed(1)}: wavelength ${(12.5 / Math.sqrt(v)).toFixed(1)} cm` },
  make(s, c) {
    const k = kit(s), lam = 4.4, zc = 1.15, A = 0.9, air = planeWave(s, c, { y: 1.5, z: zc, h: false }), diel = planeWave(s, c, { y: -1.3, z: zc, h: false })
    k.glass(9.8, 1.7, 2.3, c.f, 0, -1.3, zc, 0.24)
    const dots = k.balls(2, c.current, 0.17), marks = [k.wire(1, c.ink, 0.04), k.wire(1, c.ink, 0.04)]
    return ({ t, dial }) => {
      const m = Math.sqrt(dial), ph = t / 5
      air(x => A * Math.cos(TAU * ((x + 4.6) / lam - ph))); diel(x => A * Math.cos(TAU * ((x + 4.6) * m / lam - ph)))
      dots.set(0, -4.6 + (ph % 1) * lam, 1.5, zc + A); dots.set(1, -4.6 + (ph % 1) * lam / m, -1.3, zc + A); dots.done()
      const xa = -4.6 + (ph % 1) * lam, xd = -4.6 + (ph % 1) * lam / m, zt = zc + A + 0.28       // from one crest to the next
      marks[0]([[xa, 1.5, zt], [xa + lam, 1.5, zt]]); marks[1]([[xd, -1.3, zt], [xd + lam / m, -1.3, zt]])
      const { L, put } = k.labels()
      put(xa + lam / 2, 1.5, zt + 0.36, '12.5 cm', 1); put(xd + lam / m / 2, -1.3, zt + 0.36, `${(12.5 / m).toFixed(1)} cm`, 1)
      put(4.6, 2.4, 0.1, 'air', 1); put(4.2, -2.45, 0.1, 'dielectric', 1)
      return L
    }
  },
}

// ---- Two crossed horns and a wire grid ------------------------------------------------------------------------
const grid: Figure = {
  stills: [
    ['figures3d/lecture4/grid-0.webp', 'figures3d/lecture4/grid-0-dark.webp'],
    ['figures3d/lecture4/grid-1.webp', 'figures3d/lecture4/grid-1-dark.webp'],
  ],
  tiles: [space(11.4, 2.8)], view: { tilt: 0.3, turn: 0.42, head: 1.55, foot: -1.55 }, seconds: [0.8], t0: 0.2, paper: 1,
  dial: { min: 0, max: 90, step: 1, at: [45, 45], seconds: 2, name: 'Angle of the wires', text: v => `wires at ${v.toFixed(0)}° to the first field` },
  make(s, c) {
    const { three: T } = s, k = kit(s), E1 = s.arrows(22, c.e, 0.045, s.scene), E2 = s.arrows(22, c.e, 0.055, s.scene), E3 = s.arrows(1, c.e, 0.085, s.scene)
    const horn = (x: number, dir: number, turned: boolean) => {
      const h = new T.Mesh(new T.CylinderGeometry(1.0, 0.28, 1.5, 4, 1, true), s.mat(c.plateSide, { side: T.DoubleSide })), g = new T.Group()
      h.rotation.y = Math.PI / 4; g.add(h); g.rotation.z = dir > 0 ? -Math.PI / 2 : Math.PI / 2; g.position.set(x, 0, 0)
      const o = new T.Group(); o.add(g); o.scale.set(1, turned ? 0.8 : 1.15, turned ? 1.15 : 0.8); s.scene.add(o)
    }
    horn(-4.7, 1, false); horn(4.7, -1, true)
    const frame = new T.Group(), rim = new T.Mesh(new T.TorusGeometry(1.45, 0.06, 12, 80), s.mat(c.ink)); rim.rotation.y = Math.PI / 2; frame.add(rim)
    for (let i = -6; i <= 6; i++) { const y = i * 0.21, l = 2 * Math.sqrt(1.45 ** 2 - y * y), r = new T.Mesh(new T.CylinderGeometry(0.022, 0.022, l, 8), s.mat(c.ink)); r.rotation.x = Math.PI / 2; r.position.y = y; frame.add(r) }
    s.scene.add(frame)
    return ({ p, t, dial }) => {
      const w = dial * Math.PI / 180, K = TAU / 2.2, e = (x: number) => 1.05 * Math.cos(K * x - TAU * t / 4), pass = Math.sin(w)
      frame.rotation.x = -w                                              // the wires turn from the vertical towards +y
      const ey = Math.cos(w), ez = -Math.sin(w)                          // direction across the wires
      for (let i = 0; i < 22; i++) {
        const x = -3.75 + 3.6 * (i + 0.5) / 22, a = e(x), u = 0.15 + 3.4 * (i + 0.5) / 22, b = -e(u) * pass * p[0]
        E1.set(i, x, 0, a / 2, 0, 0, sign(a), Math.abs(a)); E2.set(i, u, ey * b / 2, ez * b / 2, 0, ey * sign(b), ez * sign(b), Math.abs(b))
      }
      E1.done(); E2.done()
      const g = -1.05 * pass * ey * p[0]
      E3.set(0, 3.72, 0, 0, 0, sign(g), 0, Math.abs(g) * 1.6); E3.done()
      const { L, put } = k.labels()
      put(-4.7, 0, 1.45, 'transmitter', 1); put(4.75, 0, 1.75, 'receiver', 1)
      put(4.2, 0, -1.6, p[0] > 0.5 ? `${(100 * pass * ey).toFixed(0)}% of the field` : '?', 1, { big: true, c: 'var(--e-field)' })
      return L
    }
  },
}

// ---- Impedance and power --------------------------------------------------------------------------------------
const impedance: Figure = {
  stills: [
    ['figures3d/lecture4/impedance-0.webp', 'figures3d/lecture4/impedance-0-dark.webp'],
    ['figures3d/lecture4/impedance-1.webp', 'figures3d/lecture4/impedance-1-dark.webp'],
    ['figures3d/lecture4/impedance-2.webp', 'figures3d/lecture4/impedance-2-dark.webp'],
    ['figures3d/lecture4/impedance-3.webp', 'figures3d/lecture4/impedance-3-dark.webp'],
    ['figures3d/lecture4/impedance-4.webp', 'figures3d/lecture4/impedance-4-dark.webp'],
  ],
  tiles: [space(10, 4.4)], view: { tilt: 0.5, turn: 0.3, head: 1.3, foot: -1.3 }, seconds: [0.1, 0.1, 0.1, 1.2], t0: 0.4, paper: 3,
  dial: { min: 1, max: 10, step: 0.1, at: [1, 1, 1, 4.4, 1], seconds: 3, name: 'Permittivity', text: v => `εᵣ = ${v.toFixed(1)}: E/H = ${(376.7 / Math.sqrt(v)).toFixed(0)} Ω` },
  make(s, c) {
    const k = kit(s), wave = planeWave(s, c, { x0: -4.6, len: 9.2 }), way = s.arrows(1, c.ink, 0.075, s.scene)
    let ph = 0, last = -1
    return ({ p, t, dial }) => {
      const m = Math.sqrt(dial), b = 1 - 2 * ease(p[3])                  // b = -1: the backward wave
      if (last >= 0) ph += Math.max(0, t - last) / 5 * b; else ph = t / 5
      last = t
      const e = (x: number) => 1.1 * Math.cos(TAU * ((x + 4.6) * m / 5.6 - ph))
      wave(e, x => e(x) * 0.62 * m * b)
      way.set(0, 0.2, -2.1, -1.0, b, 0, 0, 1.7 * Math.abs(b)); way.done()
      const { L, put } = k.labels()
      put(-4.75, 0, 1.25, 'E', 1, { big: true, c: 'var(--e-field)' }); put(-4.7, -0.62 * m * 1.1 * b - 0.3 * b, 0, 'H', Math.abs(b), { big: true, c: 'var(--h-field)' })
      put(1.55 * sign(b) + 0.2, -2.1, -1.0, sign(b) > 0 ? 'z' : '−z', 1)
      return L
    }
  },
}
const poynting: Figure = {
  stills: [
    ['figures3d/lecture4/poynting-0.webp', 'figures3d/lecture4/poynting-0-dark.webp'],
    ['figures3d/lecture4/poynting-1.webp', 'figures3d/lecture4/poynting-1-dark.webp'],
  ],
  tiles: [space(10, 3.4)], view: { tilt: 0.5, turn: 0.3, head: 1.3, foot: -1.3 }, seconds: [0.8], t0: 0.4, paper: 1,
  make(s, c) {
    const k = kit(s), wave = planeWave(s, c, { x0: -4.6, len: 9.2, r: 0.028 }), S = s.arrows(17, c.current, 0.085, s.scene)
    return ({ p, t }) => {
      const e = (x: number) => Math.cos(TAU * ((x + 4.6) / 5.6 - t / 5))
      wave(x => 1.1 * e(x), x => 1.1 * e(x))
      for (let i = 0; i < 17; i++) { const x = -4.35 + 0.54 * i, v = e(x) ** 2 * p[0]; S.set(i, x + v * 0.5, 0, 0, 1, 0, 0, v * 1.05) }
      S.done()
      const { L, put } = k.labels()
      put(-4.75, 0, 1.25, 'E', 1, { big: true, c: 'var(--e-field)' }); put(-4.7, -1.4, 0, 'H', 1, { big: true, c: 'var(--h-field)' }); put(4.95, 0, 0.05, 'S', p[0], { big: true, c: 'var(--current)' })
      return L
    }
  },
}

export const figures: Record<string, Figure> = { coupling, bend, fronts, medium, grid, impedance, poynting }

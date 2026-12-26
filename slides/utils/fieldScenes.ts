// The scenes of components/FieldProbe.vue for Lecture 3. All fields are exact solutions:
//   a long body of radius a with uniform charge density (or current density) 1 has a field r/2 inside
//   and a^2/(2r) outside, radial for D and circular for H; a wide flat conductor with current density 1
//   and half thickness b has H_x = -y inside and -b or +b outside.
import type { Field, Tile } from './field3d'

const prof = (r: number, a: number) => r < a ? 0.5 : a * a / (2 * r * r)        // field divided by r
const radial = (x0: number, y0: number, a: number, k = 1): Field => (x, y) => { const f = k * prof(Math.hypot(x - x0, y - y0), a); return [f * (x - x0), f * (y - y0)] }
const circular = (x0: number, y0: number, a: number, k = 1): Field => (x, y) => { const f = k * prof(Math.hypot(x - x0, y - y0), a); return [-f * (y - y0), f * (x - x0)] }
const sum = (...F: Field[]): Field => (x, y) => F.reduce<[number, number]>((s, f) => { const [u, v] = f(x, y); return [s[0] + u, s[1] + v] }, [0, 0])

export interface SceneDef { tiles: Tile[], view: { tilt?: number, head?: number, fov?: number }, map?: boolean }

const A = 1.25, P = [-2.5, 0.75], M = [2.5, -0.75]
const charge = (boxes: [number, number][]): SceneDef => ({
  view: { tilt: 0.98 },
  tiles: [{
    cx: 0, shape: 'rect', w: 10, h: 6.2, color: 'e', grid: 0.76, gain: 1.0, particles: 210,
    field: sum(radial(P[0], P[1], A), radial(M[0], M[1], A, -1)),
    rho: (x, y) => Math.hypot(x - P[0], y - P[1]) < A ? 1 : Math.hypot(x - M[0], y - M[1]) < A ? -1 : 0,
    probes: boxes.map(([x, y]) => ({ type: 'box' as const, x, y, size: 1 })),
    regions: [{ type: 'round', x: P[0], y: P[1], r: A, look: 'plus' }, { type: 'round', x: M[0], y: M[1], r: A, look: 'minus' }],
  }],
})

const tile4 = (i: number, t: Partial<Tile>): Tile => ({ cx: -4.65 + 3.1 * i, shape: 'rect', w: 2.8, h: 2.8, color: 'f', grid: 0.56, gain: 0.66, wall: 2.2, particles: 34, probes: [], field: () => [0, 0], ...t } as Tile)

export const scenes: Record<string, SceneDef> = {
  // Poll: three boxes. The charge is not drawn before the answer.
  'boxes': charge([[0, 0], [P[0], P[1]], [M[0], M[1]]]),
  // One box to move, and the map of the net outflow of many small boxes.
  'divergence': { ...charge([[0.6, 1.5]]), map: true },
  // Poll: wheel 1 inside a round wire, wheel 2 outside it, wheel 3 inside a flat conductor.
  'wheels': {
    view: { tilt: 0.98 },
    tiles: [
      { cx: -2.45, shape: 'disc', w: 5.2, color: 'h', grid: 0.66, gain: 0.86, particles: 100, field: circular(0, 0, 1.2), regions: [{ type: 'round', r: 1.2, look: 'copper' }], posts: [{ x: -0.6, y: 0, look: 'copper', len: 1.3 }], probes: [{ type: 'wheel', x: 0.6, y: 0, size: 0.44 }, { type: 'wheel', x: -0.45, y: -1.85, size: 0.44 }] },
      { cx: 2.65, shape: 'rect', w: 4.5, h: 4.7, color: 'h', grid: 0.7, gain: 0.74, particles: 90, field: (_x, y) => [-Math.max(-0.92, Math.min(0.92, y)), 0], regions: [{ type: 'band', r: 0.92, look: 'copper' }], posts: [{ x: -1.4, y: 0, look: 'copper', len: 1.3 }, { x: 1.4, y: 0, look: 'copper', len: 1.3 }], probes: [{ type: 'wheel', x: 0, y: 0.44, size: 0.44 }] },
    ],
  },
  // One wheel to move across the wire, above a graph on the same axis.
  'curl': {
    view: { tilt: 0.95 },
    tiles: [{ cx: 0, shape: 'rect', w: 8, h: 3.9, color: 'h', grid: 0.62, gain: 0.86, particles: 170, field: circular(0, 0, A), regions: [{ type: 'round', r: A, look: 'copper' }], probes: [{ type: 'wheel', x: -3.4, y: 0, size: 0.3 }] }],
  },
  // The four partial derivatives.
  'partials': {
    view: { tilt: 1.0, fov: 11 },
    tiles: [
      tile4(0, { field: x => [0.6 * x, 0], rho: () => 0.6, probes: [{ type: 'box', x: 0, y: 0, size: 1.0 }] }),
      tile4(1, { field: (_x, y) => [0, 0.6 * y], rho: () => 0.6, probes: [{ type: 'box', x: 0, y: 0, size: 1.0 }] }),
      tile4(2, { field: x => [0, 0.6 * x], probes: [{ type: 'wheel', x: 0, y: 0, size: 0.5 }] }),
      tile4(3, { field: (_x, y) => [0.6 * y, 0], probes: [{ type: 'wheel', x: 0, y: 0, size: 0.5 }] }),
    ],
  },
  // The four laws at a point.
  'laws': {
    view: { tilt: 1.0, fov: 11 },
    tiles: [
      tile4(0, { color: 'e', gain: 1.1, wall: 0.75, field: radial(0, 0, 0.75, 1.3), rho: (x, y) => Math.hypot(x, y) < 0.75 ? 1.3 : 0, regions: [{ type: 'round', r: 0.75, look: 'plus' }], probes: [{ type: 'box', x: 0, y: 0, size: 1.0 }] }),
      tile4(1, { color: 'h', gain: 1.1, wall: 0.95, field: circular(0.3, -2.6, 1.6, 1.1), probes: [{ type: 'box', x: 0, y: 0, size: 1.0 }] }),
      tile4(2, { color: 'e', gain: 1.1, field: circular(0, 0, 0.75, -1.3), regions: [{ type: 'round', r: 0.75, look: 'blue' }], posts: [[-0.6, 0.1], [0.6, 0.1]].map(([x, y]) => ({ x, y, look: 'blue' as const, len: 1.35 })), probes: [{ type: 'wheel', x: 0, y: 0, size: 0.42 }] }),
      tile4(3, { color: 'h', gain: 1.1, field: circular(0, 0, 0.75, 1.3), regions: [{ type: 'round', r: 0.75, look: 'copper' }], posts: [[-0.6, 0.1], [0.6, 0.1]].map(([x, y]) => ({ x, y, look: 'copper' as const, len: 1.35 })), probes: [{ type: 'wheel', x: 0, y: 0, size: 0.42 }] }),
    ],
  },
}

// The still images: for each state of the figure, light and dark. They show in the PDF, in a browser without WebGL, and
// until the live picture is ready. The paths are written in full, because scripts/prune_media.py removes from a
// build every picture that its code does not name. scripts/field-stills.mjs makes the files.
export const stills: Record<string, [string, string][]> = {
  boxes: [
    ['figures3d/lecture3/boxes-0.webp', 'figures3d/lecture3/boxes-0-dark.webp'],
    ['figures3d/lecture3/boxes-1.webp', 'figures3d/lecture3/boxes-1-dark.webp'],
  ],
  divergence: [
    ['figures3d/lecture3/divergence-0.webp', 'figures3d/lecture3/divergence-0-dark.webp'],
    ['figures3d/lecture3/divergence-1.webp', 'figures3d/lecture3/divergence-1-dark.webp'],
  ],
  wheels: [
    ['figures3d/lecture3/wheels-0.webp', 'figures3d/lecture3/wheels-0-dark.webp'],
    ['figures3d/lecture3/wheels-1.webp', 'figures3d/lecture3/wheels-1-dark.webp'],
  ],
  curl: [
    ['figures3d/lecture3/curl-0.webp', 'figures3d/lecture3/curl-0-dark.webp'],
    ['figures3d/lecture3/curl-1.webp', 'figures3d/lecture3/curl-1-dark.webp'],
  ],
  partials: [
    ['figures3d/lecture3/partials-0.webp', 'figures3d/lecture3/partials-0-dark.webp'],
  ],
  loop: [
    ['figures3d/lecture3/loop-0.webp', 'figures3d/lecture3/loop-0-dark.webp'],
    ['figures3d/lecture3/loop-1.webp', 'figures3d/lecture3/loop-1-dark.webp'],
    ['figures3d/lecture3/loop-2.webp', 'figures3d/lecture3/loop-2-dark.webp'],
    ['figures3d/lecture3/loop-3.webp', 'figures3d/lecture3/loop-3-dark.webp'],
  ],
  laws: [
    ['figures3d/lecture3/laws-0.webp', 'figures3d/lecture3/laws-0-dark.webp'],
  ],
  meters: [
    ['figures3d/lecture3/meters-0.webp', 'figures3d/lecture3/meters-0-dark.webp'],
    ['figures3d/lecture3/meters-1.webp', 'figures3d/lecture3/meters-1-dark.webp'],
    ['figures3d/lecture3/meters-2.webp', 'figures3d/lecture3/meters-2-dark.webp'],
  ],
  circuit: [
    ['figures3d/lecture3/circuit-0.webp', 'figures3d/lecture3/circuit-0-dark.webp'],
    ['figures3d/lecture3/circuit-1.webp', 'figures3d/lecture3/circuit-1-dark.webp'],
    ['figures3d/lecture3/circuit-2.webp', 'figures3d/lecture3/circuit-2-dark.webp'],
    ['figures3d/lecture3/circuit-3.webp', 'figures3d/lecture3/circuit-3-dark.webp'],
  ],
  trace: [
    ['figures3d/lecture3/trace-0.webp', 'figures3d/lecture3/trace-0-dark.webp'],
    ['figures3d/lecture3/trace-1.webp', 'figures3d/lecture3/trace-1-dark.webp'],
    ['figures3d/lecture3/trace-2.webp', 'figures3d/lecture3/trace-2-dark.webp'],
  ],
  helix: [
    ['figures3d/lecture3/helix-0.webp', 'figures3d/lecture3/helix-0-dark.webp'],
    ['figures3d/lecture3/helix-1.webp', 'figures3d/lecture3/helix-1-dark.webp'],
  ],
  currents: [
    ['figures3d/lecture3/currents-0.webp', 'figures3d/lecture3/currents-0-dark.webp'],
    ['figures3d/lecture3/currents-1.webp', 'figures3d/lecture3/currents-1-dark.webp'],
  ],
}

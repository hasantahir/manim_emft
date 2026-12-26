// Live 3D pictures of a plane field, used by components/FieldProbe.vue (needs three).
//
// A scene is a row of tiles. Each tile is a flat plate with a field F(x, y) in its plane:
//   arrows      the field, length to scale
//   particles   the same field read as a flow of water: they move with F, appear where div F > 0
//               and disappear where div F < 0, so their density stays the same everywhere
//   box         shows the flux through its four walls; `boxFlow` is the net outflow per unit area
//   wheel       turns with the angular velocity of the flow, half of the mean curl under it
// Everything that moves is calculated from F, and nothing is drawn by hand.
// World axes: x to the right, y up the plate, z out of the plate (so curl_z > 0 is anticlockwise).
import type * as THREE_NS from 'three'

export type Vec2 = [number, number]
export type Field = (x: number, y: number) => Vec2

export interface Probe { type: 'box' | 'wheel', x: number, y: number, size: number }
export interface Tile {
  cx: number
  cy?: number
  shape: 'rect' | 'disc'
  w: number                       // width, or diameter of a disc
  h?: number
  field: Field                    // in coordinates of the tile
  color: 'e' | 'h' | 'f'
  grid: number                    // distance between arrows
  gain: number                    // arrow length for |F| = 1
  wall?: number                   // length of the arrows on the walls of a box, relative to `gain`
  rho?: (x: number, y: number) => number   // div F, where it is not zero
  particles?: number
  probes: Probe[]
  regions?: { type: 'round' | 'band', x?: number, y?: number, r: number, look: 'plus' | 'minus' | 'copper' | 'blue' }[]
  posts?: { x: number, y: number, look: 'copper' | 'blue', len?: number }[]   // arrows out of the plate
  bare?: boolean                                                              // no plate: only the space that the picture needs
}

const TAU = 2 * Math.PI

/** Net outward flux of F through a square box, divided by its area. */
export function boxFlow(F: Field, x: number, y: number, s: number, n = 40) {
  const h = s / 2, d = s / n
  const w = [0, 0, 0, 0]          // right, top, left, bottom: outward flux of each wall
  for (let i = 0; i < n; i++) {
    const t = -h + (i + 0.5) * d
    w[0] += F(x + h, y + t)[0] * d
    w[1] += F(x + t, y + h)[1] * d
    w[2] -= F(x - h, y + t)[0] * d
    w[3] -= F(x + t, y - h)[1] * d
  }
  return { walls: w, net: (w[0] + w[1] + w[2] + w[3]) / (s * s) }
}

/** Circulation of F round a circle, divided by its area (the mean curl inside it). */
export function meanCurl(F: Field, x: number, y: number, r: number, n = 180) {
  let c = 0
  for (let i = 0; i < n; i++) {
    const a = (i + 0.5) * TAU / n
    const [u, v] = F(x + r * Math.cos(a), y + r * Math.sin(a))
    c += (-u * Math.sin(a) + v * Math.cos(a)) * r * TAU / n
  }
  return c / (Math.PI * r * r)
}

export interface Palette { e: string, h: string, f: string, ink: string, plate: string, plateSide: string, glass: string, copper: string, current: string, plus: string, minus: string, mark: string }
export const LIGHT: Palette = { e: '#C62828', h: '#1565C0', f: '#2F6F73', ink: '#011451', plate: '#ECEAF6', plateSide: '#CFCBE6', glass: '#4C2683', copper: '#E3B183', current: '#A96F00', plus: '#F0C95A', minus: '#B9B0DE', mark: '#F2D25C' }
export const DARK: Palette = { e: '#FF7F7C', h: '#7FBAFF', f: '#8FD3D6', ink: '#FFFFFF', plate: '#1C2F73', plateSide: '#31458C', glass: '#CECBE4', copper: '#A8703F', current: '#F2D25C', plus: '#B38A1C', minus: '#6E63B0', mark: '#F2D25C' }

const SPEED = 1.5                 // tile units per second for |F| = 1

export async function fieldStage(canvas: HTMLCanvasElement, tiles: Tile[], look: { tilt?: number, turn?: number, head?: number, foot?: number, fov?: number }, colours: Palette, light = false) {
  const T: typeof THREE_NS = await import('three')
  const view = { ...look }
  const renderer = new T.WebGLRenderer({ canvas, antialias: !light, alpha: true })
  renderer.shadowMap.enabled = true
  renderer.shadowMap.type = T.PCFShadowMap
  const scene = new T.Scene()
  const camera = new T.PerspectiveCamera(view.fov ?? 20, 1, 0.1, 300)
  camera.up.set(0, 0, 1)
  scene.add(new T.HemisphereLight(0xFFFFFF, 0xD9DDEE, 2.1))
  const sun = new T.DirectionalLight(0xFFFFFF, 1.9)
  sun.position.set(-7, -5, 14)
  sun.castShadow = true
  const phone = light || matchMedia('(pointer: coarse)').matches
  sun.shadow.mapSize.setScalar(phone ? 1024 : 2048)
  const half = Math.max(...tiles.map(t => Math.abs(t.cx) + t.w / 2)) + 1
  Object.assign(sun.shadow.camera, { left: -half, right: half, top: half, bottom: -half, near: 1, far: 40 })
  sun.shadow.radius = 4
  sun.shadow.bias = -0.0006
  scene.add(sun)

  const mat = (c: string, o: Record<string, unknown> = {}) => new T.MeshStandardMaterial({ color: c, roughness: 0.62, metalness: 0, ...o })
  const colour = { e: colours.e, h: colours.h, f: colours.f }
  const up = new T.Vector3(0, 1, 0)
  const shaft = new T.CylinderGeometry(1, 1, 1, 14)
  const cone = new T.ConeGeometry(1, 1, 20)
  const m4 = new T.Matrix4(), q = new T.Quaternion(), dir = new T.Vector3(), pos = new T.Vector3(), scl = new T.Vector3()

  // A set of arrows that share one material. Each arrow is centred on its point.
  function arrows(n: number, c: string, r: number, parent: THREE_NS.Object3D, shadow = true) {
    const m = mat(c)
    const s = new T.InstancedMesh(shaft, m, n), h = new T.InstancedMesh(cone, m, n)
    s.castShadow = h.castShadow = shadow
    s.frustumCulled = h.frustumCulled = false
    parent.add(s, h)
    return {
      set(i: number, x: number, y: number, z: number, dx: number, dy: number, dz: number, len: number, k = 1) {
        const hl = Math.min(len * 0.62, r * 5.2 * k), rr = r * k * Math.min(1, len / (r * 4))
        dir.set(dx, dy, dz)
        if (len < 0.02 || dir.lengthSq() < 1e-12) { m4.makeScale(0, 0, 0); s.setMatrixAt(i, m4); h.setMatrixAt(i, m4); return }
        dir.normalize()
        q.setFromUnitVectors(up, dir)
        pos.set(x, y, z).addScaledVector(dir, -hl / 2)
        s.setMatrixAt(i, m4.compose(pos, q, scl.set(rr, len - hl, rr)))
        pos.set(x, y, z).addScaledVector(dir, (len - hl) / 2)
        h.setMatrixAt(i, m4.compose(pos, q, scl.set(rr * 2.5, hl, rr * 2.5)))
      },
      done() { s.instanceMatrix.needsUpdate = h.instanceMatrix.needsUpdate = true },
      visible(v: boolean) { s.visible = h.visible = v },
      material: m,
    }
  }

  const inside = (t: Tile, x: number, y: number, m = 0) => t.shape === 'disc' ? Math.hypot(x, y) < t.w / 2 - m : Math.abs(x) < t.w / 2 - m && Math.abs(y) < (t.h ?? t.w) / 2 - m
  const late: { ob: THREE_NS.Object3D, mats: THREE_NS.Material[], full: number[] }[] = []      // shown when `reveal` goes to 1
  const updates: ((dt: number, moving: boolean) => void)[] = []
  const probes: { tile: Tile, probe: Probe, group: THREE_NS.Group, refresh: () => void, value: () => number }[] = []
  let reveal = 0

  for (const t of tiles) {
    const g = new T.Group()
    g.position.set(t.cx, t.cy ?? 0, 0)
    scene.add(g)
    const th = 0.16, H = t.h ?? t.w
    // plate
    let geo: THREE_NS.BufferGeometry
    if (t.shape === 'disc') { geo = new T.CylinderGeometry(t.w / 2, t.w / 2, th, 96); geo.rotateX(Math.PI / 2); geo.translate(0, 0, -th / 2) }
    else {
      const s = new T.Shape(), r = 0.22, a = t.w / 2, b = H / 2
      s.moveTo(-a + r, -b); s.lineTo(a - r, -b); s.quadraticCurveTo(a, -b, a, -b + r); s.lineTo(a, b - r); s.quadraticCurveTo(a, b, a - r, b); s.lineTo(-a + r, b); s.quadraticCurveTo(-a, b, -a, b - r); s.lineTo(-a, -b + r); s.quadraticCurveTo(-a, -b, -a + r, -b)
      geo = new T.ExtrudeGeometry(s, { depth: th, bevelEnabled: false, curveSegments: 10 })
      geo.translate(0, 0, -th)
    }
    const plate = new T.Mesh(geo, mat(colours.plate, { roughness: 0.95 }))
    plate.receiveShadow = true
    if (!t.bare) g.add(plate)
    // charge or current, drawn as a coloured part of the plate
    for (const r of t.regions ?? []) {
      const c = r.look === 'copper' ? colours.copper : r.look === 'blue' ? colours.h : r.look === 'plus' ? colours.plus : colours.minus
      const m = mat(c, { roughness: 0.9, transparent: true, opacity: 0 })
      let rg: THREE_NS.BufferGeometry
      if (r.type === 'round') { rg = new T.CylinderGeometry(r.r, r.r, 0.03, 72); rg.rotateX(Math.PI / 2) }
      else rg = new T.BoxGeometry(t.w, 2 * r.r, 0.03)
      const o = new T.Mesh(rg, m)
      o.position.set(r.x ?? 0, r.y ?? 0, 0.016)
      o.receiveShadow = true
      g.add(o)
      late.push({ ob: o, mats: [m], full: [r.look === 'blue' ? 0.35 : 1] })
    }
    for (const p of t.posts ?? []) {
      const grp = new T.Group()
      const a = arrows(1, p.look === 'copper' ? colours.current : colours.h, 0.075, grp)
      const len = p.len ?? 1.5
      a.set(0, p.x, p.y, len / 2, 0, 0, 1, len, 1.1)
      a.done()
      a.material.transparent = true
      g.add(grp)
      late.push({ ob: grp, mats: [a.material], full: [1] })
    }
    // arrows of the field
    const pts: Vec2[] = []
    const nx = Math.floor((t.w - 0.5) / t.grid), ny = Math.floor((H - 0.5) / t.grid)
    for (let i = 0; i <= nx; i++) for (let j = 0; j <= ny; j++) {
      const x = (i - nx / 2) * t.grid, y = (j - ny / 2) * t.grid
      if (inside(t, x, y, 0.2)) pts.push([x, y])
    }
    const fa = arrows(pts.length, colour[t.color], 0.034, g)
    pts.forEach(([x, y], i) => { const [u, v] = t.field(x, y), a = Math.hypot(u, v); fa.set(i, x, y, 0.17, u, v, 0, Math.min(a * t.gain, t.grid * 1.05)) })
    fa.done()

    // the same field as a flow
    const n = t.particles ?? 0
    if (n) {
      const pm = mat(colour[t.color], { roughness: 0.4, emissive: colour[t.color], emissiveIntensity: 0.25 })
      const balls = new T.InstancedMesh(new T.SphereGeometry(1, 10, 8), pm, n)
      balls.frustumCulled = false
      balls.castShadow = true
      g.add(balls)
      const px = new Float32Array(n), py = new Float32Array(n), age = new Float32Array(n)
      let seed = 7
      const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647 }
      const any = (): Vec2 => { for (;;) { const x = (rnd() - 0.5) * t.w, y = (rnd() - 0.5) * H; if (inside(t, x, y, 0.04)) return [x, y] } }
      const vmax = Math.max(...pts.map(([x, y]) => Math.hypot(...t.field(x, y))), 1e-6) * 1.4
      let rmax = 0, src = 0
      for (let i = 0; i < 4000; i++) { const [x, y] = any(), r = t.rho?.(x, y) ?? 0; rmax = Math.max(rmax, r); src += Math.max(0, r) / 4000 }
      src *= t.shape === 'disc' ? Math.PI * t.w * t.w / 4 : t.w * H
      let inflow = 0
      const per = 2 * (t.w + H)
      const edge = (s: number): [number, number, number, number] => {      // point of the rim and the inward normal
        if (t.shape === 'disc') { const a = s * TAU; return [t.w / 2 * Math.cos(a), t.w / 2 * Math.sin(a), -Math.cos(a), -Math.sin(a)] }
        let d = s * per
        if (d < t.w) return [d - t.w / 2, -H / 2, 0, 1]
        d -= t.w
        if (d < H) return [t.w / 2, d - H / 2, -1, 0]
        d -= H
        if (d < t.w) return [t.w / 2 - d, H / 2, 0, -1]
        return [-t.w / 2, H / 2 - (d - t.w), 1, 0]
      }
      for (let i = 0; i < 2000; i++) { const [x, y, a, b] = edge((i + 0.5) / 2000), [u, v] = t.field(x * 0.995, y * 0.995); inflow += Math.max(0, u * a + v * b) / 2000 }
      inflow *= t.shape === 'disc' ? Math.PI * t.w : per
      const born = (): Vec2 => {
        if (rmax > 0 && rnd() * (src + inflow) < src) { for (;;) { const [x, y] = any(); if (rnd() * rmax < (t.rho?.(x, y) ?? 0)) return [x, y] } }
        for (let k = 0; k < 400; k++) { const [x, y, a, b] = edge(rnd()), [u, v] = t.field(x * 0.99, y * 0.99); if (rnd() * vmax < u * a + v * b) return [x + a * 0.05, y + b * 0.05] }
        return any()
      }
      for (let i = 0; i < n; i++) { [px[i], py[i]] = any(); age[i] = 9 }
      const draw = () => {
        for (let i = 0; i < n; i++) { const s = 0.047 * Math.min(1, age[i] / 0.35); m4.makeScale(s, s, s).setPosition(px[i], py[i], 0.09); balls.setMatrixAt(i, m4) }
        balls.instanceMatrix.needsUpdate = true
      }
      const move = (dt: number) => {
        for (let i = 0; i < n; i++) {
          const [u, v] = t.field(px[i], py[i]), [u2, v2] = t.field(px[i] + u * SPEED * dt / 2, py[i] + v * SPEED * dt / 2)
          px[i] += u2 * SPEED * dt; py[i] += v2 * SPEED * dt; age[i] += dt
          const r = t.rho?.(px[i], py[i]) ?? 0
          if (!inside(t, px[i], py[i], 0.03) || (r < 0 && rnd() < -r * SPEED * dt)) { [px[i], py[i]] = born(); age[i] = 0 }
        }
      }
      for (let i = 0; i < 200; i++) move(0.05)
      draw()
      updates.push((dt, moving) => { if (moving) { move(dt); draw() } })
    }

    // boxes and wheels
    for (const p of t.probes) {
      const pg = new T.Group()
      g.add(pg)
      if (p.type === 'box') {
        const s = p.size, bh = Math.min(0.62, s * 0.7)
        const glass = new T.Mesh(new T.BoxGeometry(s, s, bh), new T.MeshStandardMaterial({ color: colours.glass, transparent: true, opacity: 0.13, depthWrite: false }))
        glass.position.z = bh / 2 + 0.02
        pg.add(glass)
        const em = mat(colours.ink)
        const bar = (x: number, y: number, z: number, lx: number, ly: number, lz: number) => { const b = new T.Mesh(new T.BoxGeometry(lx + 0.045, ly + 0.045, lz + 0.045), em); b.position.set(x, y, z); b.castShadow = true; pg.add(b) }
        for (const z of [0.03, bh + 0.02]) for (const k of [-1, 1]) { bar(0, k * s / 2, z, s, 0, 0); bar(k * s / 2, 0, z, 0, s, 0) }
        for (const i of [-1, 1]) for (const j of [-1, 1]) bar(i * s / 2, j * s / 2, bh / 2 + 0.02, 0, 0, bh)
        const wa = arrows(4, colour[t.color], 0.085, pg)
        const refresh = () => {
          pg.position.set(p.x, p.y, 0)
          const { walls } = boxFlow(t.field, p.x, p.y, s)
          const ax = [[1, 0], [0, 1], [-1, 0], [0, -1]]
          walls.forEach((f, i) => { const k = Math.sign(f); wa.set(i, ax[i][0] * s / 2, ax[i][1] * s / 2, bh * 0.62, ax[i][0] * k, ax[i][1] * k, 0, reveal > 0.02 ? Math.min(1.5, Math.abs(f) / s * t.gain * (t.wall ?? 1.25)) * reveal : 0) })
          wa.done()
        }
        probes.push({ tile: t, probe: p, group: pg, refresh, value: () => boxFlow(t.field, p.x, p.y, s).net })
        refresh()
      }
      else {
        const R = p.size, wheel = new T.Group(), im = mat(colours.ink), mm = mat(colours.mark)
        pg.add(wheel)
        for (let i = 0; i < 4; i++) {
          const b = new T.Mesh(new T.BoxGeometry(R * 0.96, 0.055, 0.42), i ? im : mm)
          b.position.set(Math.cos(i * TAU / 4) * R * 0.5, Math.sin(i * TAU / 4) * R * 0.5, 0.33)
          b.rotation.z = i * TAU / 4
          b.castShadow = true
          wheel.add(b)
        }
        const axle = new T.Mesh(new T.CylinderGeometry(0.06, 0.06, 0.95, 16), im)
        axle.rotation.x = Math.PI / 2
        axle.position.z = 0.47
        axle.castShadow = true
        pg.add(axle)
        const rim = new T.Mesh(new T.TorusGeometry(R, 0.028, 10, 60), im)
        rim.position.z = 0.1
        pg.add(rim)
        const curl = () => meanCurl(t.field, p.x, p.y, R)
        let w = curl()
        const refresh = () => { pg.position.set(p.x, p.y, 0); w = curl() }
        wheel.rotation.z = 0.5
        updates.push((dt, moving) => { if (moving && turning) wheel.rotation.z += 0.5 * w * SPEED * dt })
        probes.push({ tile: t, probe: p, group: pg, refresh, value: curl })
        refresh()
      }
    }
  }
  let turning = false

  function frame() {
    const w = canvas.clientWidth, h = canvas.clientHeight
    if (!w || !h) return
    // As many pixels as the screen shows: a slide on a phone is much smaller than its 980 px.
    const shown = canvas.getBoundingClientRect().width / w || 1
    renderer.setPixelRatio(Math.max(1, Math.min(light ? 1 : phone ? 2 : 3, (window.devicePixelRatio || 1) * shown)))
    renderer.setSize(w, h, false)
    camera.aspect = w / h
    aim()
  }
  function aim() {
    const w = canvas.clientWidth, h = canvas.clientHeight
    camera.clearViewOffset()
    const tilt = view.tilt ?? 0.95, turn = view.turn ?? 0      // height of the eye, and its angle to the right
    // The smallest distance at which every plate, and what stands on it, is inside the picture.
    let lo = 5, hi = 250, best = 0, mid = 0
    const fits = (d: number) => {
      let top = -9, bot = 9, left = 9, right = -9
      camera.position.set(d * Math.sin(turn) * Math.cos(tilt), -d * Math.cos(turn) * Math.cos(tilt), d * Math.sin(tilt))
      camera.lookAt(0, 0, 0)
      camera.updateProjectionMatrix()
      camera.updateMatrixWorld()
      for (const t of tiles) for (const i of [-1, 1]) for (const j of [-1, 1]) for (const z of [view.foot ?? -0.16, view.head ?? 0.7]) {
        const v = new T.Vector3(t.cx + i * t.w / 2, (t.cy ?? 0) + j * (t.h ?? t.w) / 2, z).project(camera)
        top = Math.max(top, v.y); bot = Math.min(bot, v.y); left = Math.min(left, v.x); right = Math.max(right, v.x)
      }
      best = (top + bot) / 2
      mid = turn ? (left + right) / 2 : 0
      return Math.max(right - mid, mid - left) < 0.985 && top - bot < 1.96
    }
    for (let i = 0; i < 24; i++) { const d = (lo + hi) / 2; if (fits(d)) hi = d; else lo = d }
    fits(hi)
    camera.setViewOffset(w, h, mid * w / 2, -best * h / 2, w, h)      // centre the picture without changing the perspective
    camera.updateProjectionMatrix()
    camera.updateMatrixWorld()
  }
  frame()

  const setReveal = (v: number) => {
    reveal = v
    for (const l of late) { l.ob.visible = v > 0.01; l.mats.forEach((m, i) => { (m as any).opacity = v * l.full[i] }) }
    for (const p of probes) if (p.probe.type === 'box') p.refresh()
  }
  setReveal(0)

  const ray = new T.Raycaster(), ground = new T.Plane(new T.Vector3(0, 0, 1), 0), hit = new T.Vector3()
  return {
    three: T, scene, camera, renderer, probes, arrows, mat, frame, setReveal,
    /** Turns the eye: `tilt` is its height and `turn` its angle to the right. */
    look(tilt: number, turn: number) { if (Math.abs(tilt - (view.tilt ?? 0.95)) + Math.abs(turn - (view.turn ?? 0)) > 1e-4) { view.tilt = tilt; view.turn = turn; aim() } },
    setTurning(v: boolean) { turning = v },
    render(dt = 0, moving = false) { for (const u of updates) u(dt, moving); renderer.render(scene, camera) },
    /** Pixel position in the canvas of a point in the world. */
    project(x: number, y: number, z = 0) { const v = new T.Vector3(x, y, z).project(camera); return [(v.x + 1) / 2 * canvas.clientWidth, (1 - v.y) / 2 * canvas.clientHeight] as Vec2 },
    /** Point of the plate under a pointer event. */
    pick(e: PointerEvent): Vec2 | null {
      const b = canvas.getBoundingClientRect()
      ray.setFromCamera(new T.Vector2((e.clientX - b.left) / b.width * 2 - 1, 1 - (e.clientY - b.top) / b.height * 2), camera)
      return ray.ray.intersectPlane(ground, hit) ? [hit.x, hit.y] : null
    },
    /** Moves probe i to (x, y) in tile coordinates and keeps it on the plate. */
    move(i: number, x: number, y: number) {
      const { tile: t, probe: p, refresh } = probes[i], m = p.type === 'box' ? p.size / 2 : p.size
      if (t.shape === 'disc') { const r = Math.hypot(x, y), k = Math.min(1, (t.w / 2 - m) / Math.max(r, 1e-6)); p.x = x * k; p.y = y * k }
      else { p.x = Math.max(-t.w / 2 + m, Math.min(t.w / 2 - m, x)); p.y = Math.max(-(t.h ?? t.w) / 2 + m, Math.min((t.h ?? t.w) / 2 - m, y)) }
      refresh()
    },
    dispose() { scene.traverse((o: any) => { o.geometry?.dispose?.(); o.material?.dispose?.() }); renderer.dispose(); renderer.forceContextLoss() },
  }
}
export type Stage = Awaited<ReturnType<typeof fieldStage>>

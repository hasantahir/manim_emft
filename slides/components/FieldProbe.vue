<script setup lang="ts">
// A live 3D field with a small box or a paddle wheel in it (utils/field3d.ts, utils/fieldScenes.ts).
//   <FieldProbe scene="divergence" drag :reveal="$clicks >= 1" :height="330" alt="..." />
// `reveal` shows the result (flux through the walls, charge or current, turning wheels), `drag` lets
// the presenter move the probe with the mouse or by a click on the plate, `scan` moves the wheel
// across the wire by itself. The PDF, and a browser without WebGL, show still images (utils/liveStage.ts).
import { computed, ref, watch } from 'vue'
import { asset } from '../utils/asset'
import { DARK, LIGHT, boxFlow, fieldStage } from '../utils/field3d'
import type { Stage } from '../utils/field3d'
import { scenes, stills } from '../utils/fieldScenes'
import { useLiveStage } from '../utils/liveStage'
import MotionButton from './MotionButton.vue'

const props = withDefaults(defineProps<{ scene: string, alt: string, height?: number, reveal?: boolean, drag?: boolean, scan?: boolean, names?: string[], values?: string[] }>(), { height: 330, reveal: false, drag: false, scan: false, names: () => [], values: () => [] })
const emit = defineEmits<{ probe: [{ x: number, y: number, value: number, unit: number }] }>()

const wanted = ref(typeof matchMedia === 'undefined' || !matchMedia('(prefers-reduced-motion: reduce)').matches)
const labels = ref<{ x: number, y: number, name: string, value: string }[]>([])
const at = ref({ x: 0, y: 0 })
const def = scenes[props.scene]
const home = def.tiles.map(t => t.probes.map(p => [p.x, p.y]))
let raf = 0, shown = 0, map: any = null, scanT = 0, held = false
const single = computed(() => props.drag)

const { canvas, on, live, isDark, isPrintMode, stage } = useLiveStage({
  build: (el, light) => fieldStage(el, def.tiles.map((t, i) => ({ ...t, probes: t.probes.map((p, j) => ({ ...p, x: home[i][j][0], y: home[i][j][1] })) })), def.view, isDark.value ? DARK : LIGHT, light),
  ready(s) {
    if (def.map) { map = makeMap(s); map.set(0) }
    shown = props.reveal ? 1 : 0
    scanT = 0
    apply(s, shown)
    relabel(s)
    loop(s)
  },
  resize(s) { relabel(s); s.render() },
  stop() { cancelAnimationFrame(raf); map = null; held = false },
})
const still = computed(() => {
  const set = stills[props.scene], done = props.scene === 'curl' ? props.scan : props.reveal
  const state = isPrintMode.value || done ? set.length - 1 : 0
  return set[state][isDark.value && !isPrintMode.value ? 1 : 0]
})

const fmt = (v: number) => Math.abs(v) < 0.05 ? '0' : `${v > 0 ? '+' : '−'}${Math.abs(v).toFixed(1)}`
function relabel(s: Stage) {
  labels.value = s.probes.map((p, i) => {
    const box = p.probe.type === 'box'                       // the label stands above the far edge of a box
    const [x, y] = s.project(p.tile.cx + p.probe.x, (p.tile.cy ?? 0) + p.probe.y + (box ? p.probe.size / 2 : 0), box ? 1.12 : 1.2)
    return { x, y, name: props.names[i] ?? '', value: props.values[i] ?? (props.scene === 'boxes' || props.scene === 'divergence' ? fmt(p.value()) : '') }
  })
  const p = s.probes[0]
  at.value = { x: p.probe.x, y: p.probe.y }
  emit('probe', { x: p.probe.x, y: p.probe.y, value: p.value(), unit: s.project(1, 0)[0] - s.project(0, 0)[0] })
}

// A mosaic of small boxes, each coloured by its own net outflow.
function makeMap(s: Stage) {
  const { three: T, scene } = s, t = def.tiles[0], d = 0.25, nx = Math.floor((t.w - 0.2) / d), ny = Math.floor((t.h! - 0.2) / d)
  const c = isDark.value ? DARK : LIGHT, zero = new T.Color(isDark.value ? '#2B3F86' : '#FFFFFF'), plus = new T.Color(c.plus), minus = new T.Color(c.minus)
  const m = new T.InstancedMesh(new T.BoxGeometry(1, 1, 0.02), new T.MeshStandardMaterial({ roughness: 0.95 }), nx * ny)
  m.receiveShadow = true
  m.frustumCulled = false
  const cells: { x: number, y: number }[] = []
  for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) {
    const x = (i - (nx - 1) / 2) * d, y = (j - (ny - 1) / 2) * d, v = Math.max(-1, Math.min(1, boxFlow(t.field, x, y, d, 12).net))
    m.setColorAt(cells.length, zero.clone().lerp(v > 0 ? plus : minus, Math.abs(v)))
    cells.push({ x, y })
  }
  scene.add(m)
  const M = new T.Matrix4()
  return { set(v: number) { const front = -t.w / 2 + v * (t.w + 1); cells.forEach((q, i) => { const k = Math.max(0, Math.min(1, front - q.x)) * d * 0.88; M.makeScale(k, k, k > 0 ? 1 : 0).setPosition(q.x, q.y, 0.012); m.setMatrixAt(i, M) }); m.instanceMatrix.needsUpdate = true } }
}

function apply(s: Stage, v: number) {
  if (map) {
    map.set(v)
    s.setReveal(1)
    // On the map slide the charge itself stays hidden: the mosaic shows it.
    for (const g of s.scene.children as any[]) for (const o of g.children ?? []) if (o.geometry?.type === 'CylinderGeometry' && o.material?.transparent) o.visible = false
  }
  else s.setReveal(v)
  s.setTurning(props.scene === 'curl' || props.scene === 'partials' || v > 0.5)
}

function loop(s: Stage) {
  cancelAnimationFrame(raf)
  let last = performance.now()
  const step = (now: number) => {
    const dt = Math.max(0, Math.min(0.05, (now - last) / 1000))
    last = now
    const goal = props.reveal ? 1 : 0
    if (shown !== goal) { const rate = map ? 3.2 : 0.7; shown = wanted.value ? (goal > shown ? Math.min(1, shown + dt / rate) : 0) : goal; apply(s, shown) }
    if (props.scan && wanted.value && !held && scanT < 1) {
      scanT = Math.min(1, scanT + dt / 9)
      s.move(0, -3.4 + 6.8 * scanT, 0)
      relabel(s)
    }
    s.render(dt, wanted.value)
    raf = requestAnimationFrame(step)
  }
  raf = requestAnimationFrame(step)
}

function grab(e: PointerEvent) { if (!props.drag) return; held = true; e.stopPropagation(); (e.target as HTMLElement).setPointerCapture(e.pointerId); drag(e) }
function drag(e: PointerEvent) {
  const s = stage()
  if (!held || !s) return
  e.stopPropagation()
  const p = s.pick(e)
  if (p) go(p[0] - s.probes[0].tile.cx, p[1] - (s.probes[0].tile.cy ?? 0))
}
function drop() { if (held) { held = false; scanT = 1 } }
function go(x: number, y: number) { const s = stage(); if (!s) return; s.move(0, x, y); relabel(s); scanT = 1 }
watch(() => props.scan, (v) => { if (v) scanT = 0 })
function toggle(e: MouseEvent) { if (e.detail > 0) (e.currentTarget as HTMLElement).blur(); wanted.value = !wanted.value }
</script>

<template>
  <div class="fp" :data-still="scene" :data-live="live || null" :style="{ height: `${height}px` }">
    <img v-if="!live" :src="asset(still)" :alt="alt" class="fp-still">
    <template v-if="on">
      <canvas ref="canvas" role="img" :aria-label="alt" :class="{ drag, live }" @pointerdown="grab" @pointermove="drag" @pointerup="drop" @pointercancel="drop" />
      <template v-if="live">
        <div v-for="(l, i) in labels" :key="i" class="fp-label" :style="{ left: `${l.x}px`, top: `${l.y}px` }">
          <span v-if="l.name">{{ l.name }}</span><b v-if="l.value" :class="{ off: !reveal && !single }">{{ l.value }}</b>
        </div>
        <div v-if="single" class="fp-keys">
          <label>Left to right <input type="range" min="-6" max="6" step="0.1" :value="at.x" @input="go(+($event.target as HTMLInputElement).value, at.y)"></label>
          <label>Front to back <input type="range" min="-3.2" max="3.2" step="0.1" :value="at.y" @input="go(at.x, +($event.target as HTMLInputElement).value)"></label>
        </div>
        <MotionButton :playing="wanted" @toggle="toggle" />
      </template>
    </template>
  </div>
</template>

<style scoped>
.fp { position: relative; width: 100%; }
.fp-still { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; }
canvas { position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0; }
canvas.live { opacity: 1; }
canvas.drag { cursor: grab; touch-action: none; }
canvas.drag:active { cursor: grabbing; }
.fp-label {
  position: absolute; transform: translate(-50%, -100%); pointer-events: none; white-space: nowrap; text-align: center; line-height: 1.15;
  font-size: 18px; font-weight: 700; color: var(--ink);
  text-shadow: 0 0 4px var(--paper), 0 0 4px var(--paper), 0 0 7px var(--paper), 0 0 7px var(--paper);
}
.fp-label b { display: block; font-size: 21px; transition: opacity 500ms ease; }
.fp-label b.off { opacity: 0; }
/* The probe can also be moved with the keyboard: Tab to a slider, then the arrow keys. */
.fp-keys { position: absolute; left: 0; bottom: 0; display: flex; gap: 18px; font-size: 14px; opacity: 0; pointer-events: none; }
.fp-keys:focus-within { opacity: 1; background: var(--paper); }
</style>

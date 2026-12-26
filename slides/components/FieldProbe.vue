<script setup lang="ts">
// A live 3D field with a small box or a paddle wheel in it (utils/field3d.ts, utils/fieldScenes.ts).
//   <FieldProbe scene="divergence" drag :reveal="$clicks >= 1" :height="330" alt="..." />
// `reveal` shows the result (flux through the walls, charge or current, turning wheels), `drag` lets
// the presenter move the probe with the mouse or by a click on the plate, `scan` moves the wheel
// across the wire by itself. The PDF, and a browser without WebGL, show the still image
// public/figures3d/lecture3/<scene>.webp (or <scene>-dark.webp), made by scripts/field-stills.mjs.
import { useDarkMode, useIsSlideActive, useNav } from '@slidev/client'
import { computed, onMounted, onUnmounted, ref, watch } from 'vue'
import { asset } from '../utils/asset'
import { DARK, LIGHT, boxFlow, fieldStage } from '../utils/field3d'
import type { Stage } from '../utils/field3d'
import { scenes, stills } from '../utils/fieldScenes'
import MotionButton from './MotionButton.vue'

const props = withDefaults(defineProps<{ scene: string, alt: string, height?: number, reveal?: boolean, drag?: boolean, scan?: boolean, names?: string[], values?: string[] }>(), { height: 330, reveal: false, drag: false, scan: false, names: () => [], values: () => [] })
const emit = defineEmits<{ probe: [{ x: number, y: number, value: number, unit: number }] }>()
const { isPrintMode } = useNav()
const { isDark } = useDarkMode()
const active = useIsSlideActive()
const still = computed(() => stills[props.scene][isDark.value && !isPrintMode.value ? 1 : 0])

const canvas = ref<HTMLCanvasElement | null>(null)
const failed = ref(false)
const wanted = ref(true)
const labels = ref<{ x: number, y: number, name: string, value: string }[]>([])
const at = ref({ x: 0, y: 0 })
const def = scenes[props.scene]
const home = def.tiles.map(t => t.probes.map(p => [p.x, p.y]))
let size: ResizeObserver | null = null
let stage: Stage | null = null, raf = 0, last = 0, shown = 0, map: any = null, dead = false, scanT = 0
const single = computed(() => props.drag)

const fmt = (v: number) => Math.abs(v) < 0.05 ? '0' : `${v > 0 ? '+' : '−'}${Math.abs(v).toFixed(1)}`
function relabel() {
  if (!stage) return
  labels.value = stage.probes.map((p, i) => {
    const box = p.probe.type === 'box'                       // the label stands above the far edge of a box
    const [x, y] = stage!.project(p.tile.cx + p.probe.x, (p.tile.cy ?? 0) + p.probe.y + (box ? p.probe.size / 2 : 0), box ? 1.12 : 1.2)
    return { x, y, name: props.names[i] ?? '', value: props.values[i] ?? (props.scene === 'boxes' || props.scene === 'divergence' ? fmt(p.value()) : '') }
  })
  const p = stage.probes[0]
  at.value = { x: p.probe.x, y: p.probe.y }
  emit('probe', { x: p.probe.x, y: p.probe.y, value: p.value(), unit: stage.project(1, 0)[0] - stage.project(0, 0)[0] })
}

// A mosaic of small boxes, each coloured by its own net outflow.
function makeMap() {
  const { three: T, scene } = stage!, t = def.tiles[0], d = 0.25, nx = Math.floor((t.w - 0.2) / d), ny = Math.floor((t.h! - 0.2) / d)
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
  return { set(v: number) { const front = -t.w / 2 + v * (t.w + 1); cells.forEach((q, i) => { const s = Math.max(0, Math.min(1, front - q.x)) * d * 0.88; M.makeScale(s, s, s > 0 ? 1 : 0).setPosition(q.x, q.y, 0.012); m.setMatrixAt(i, M) }); m.instanceMatrix.needsUpdate = true } }
}

async function build() {
  try { stage = await fieldStage(canvas.value!, def.tiles.map((t, i) => ({ ...t, probes: t.probes.map((p, j) => ({ ...p, x: home[i][j][0], y: home[i][j][1] })) })), def.view, isDark.value ? DARK : LIGHT) }
  catch { failed.value = true; return }
  if (dead) { stage.dispose(); return }
  // The slide can be hidden when it is mounted, and then the canvas has no size yet.
  size?.disconnect()
  size = new ResizeObserver(() => { if (stage) { stage.frame(); relabel(); stage.render() } })
  size.observe(canvas.value!)
  if (def.map) { map = makeMap(); map.set(0) }
  shown = props.reveal ? 1 : 0
  apply(shown)
  relabel()
  stage.render()
  loop()
}
function apply(v: number) {
  if (!stage) return
  if (map) { map.set(v); stage.setReveal(1); for (const o of hidden()) o.visible = false }
  else stage.setReveal(v)
  stage.setTurning(props.scene === 'curl' || props.scene === 'partials' || v > 0.5)
}
// On the map slide the charge itself stays hidden: the mosaic shows it.
const hidden = () => stage!.scene.children.flatMap((g: any) => g.children?.filter((o: any) => o.geometry?.type === 'CylinderGeometry' && o.material?.transparent) ?? [])

function loop() {
  cancelAnimationFrame(raf)
  if (!stage || !active.value) return
  last = performance.now()
  const step = (now: number) => {
    const dt = Math.max(0, Math.min(0.05, (now - last) / 1000))
    last = now
    const goal = props.reveal ? 1 : 0
    if (shown !== goal) { const rate = map ? 3.2 : 0.7; shown = wanted.value ? (goal > shown ? Math.min(1, shown + dt / rate) : 0) : goal; apply(shown) }
    if (props.scan && wanted.value && !held) {
      scanT = Math.min(1, scanT + dt / 9)
      stage!.move(0, -3.4 + 6.8 * scanT, 0)
      relabel()
    }
    stage!.render(dt, wanted.value)
    raf = requestAnimationFrame(step)
  }
  raf = requestAnimationFrame(step)
}

let held = false
function grab(e: PointerEvent) { if (!props.drag) return; held = true; e.stopPropagation(); (e.target as HTMLElement).setPointerCapture(e.pointerId); drag(e) }
function drag(e: PointerEvent) {
  if (!held || !stage) return
  e.stopPropagation()
  const p = stage.pick(e)
  if (p) go(p[0] - stage.probes[0].tile.cx, p[1] - (stage.probes[0].tile.cy ?? 0))
}
function drop() { if (held) { held = false; scanT = 1 } }
function go(x: number, y: number) { stage?.move(0, x, y); relabel(); scanT = 1 }

onMounted(() => {
  if (isPrintMode.value) return
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) wanted.value = false
  build()
})
onUnmounted(() => { dead = true; cancelAnimationFrame(raf); size?.disconnect(); stage?.dispose(); stage = null })
watch(active, (a) => { if (!a) { cancelAnimationFrame(raf); return } if (!props.scan) scanT = 0; loop() }, { flush: 'post' })
watch(() => props.scan, (s) => { if (s && scanT >= 1) scanT = 0 })
watch(isDark, () => { cancelAnimationFrame(raf); map = null; const s = stage; stage = null; key.value++; s?.dispose() })
const key = ref(0)
watch(key, () => build(), { flush: 'post' })
function toggle(e: MouseEvent) { if (e.detail > 0) (e.currentTarget as HTMLElement).blur(); wanted.value = !wanted.value }
</script>

<template>
  <img v-if="isPrintMode || failed" :src="asset(still)" :alt="alt" class="fp-still" :style="{ height: `${height}px` }">
  <div v-else class="fp" :data-still="scene" :style="{ height: `${height}px` }">
    <canvas :key="key" ref="canvas" role="img" :aria-label="alt" :class="{ drag }" @pointerdown="grab" @pointermove="drag" @pointerup="drop" @pointercancel="drop" />
    <div v-for="(l, i) in labels" :key="i" class="fp-label" :style="{ left: `${l.x}px`, top: `${l.y}px` }">
      <span v-if="l.name">{{ l.name }}</span><b v-if="l.value" :class="{ off: !reveal && !single }">{{ l.value }}</b>
    </div>
    <div v-if="single" class="fp-keys">
      <label>Left to right <input type="range" min="-6" max="6" step="0.1" :value="at.x" @input="go(+($event.target as HTMLInputElement).value, at.y)"></label>
      <label>Front to back <input type="range" min="-3.2" max="3.2" step="0.1" :value="at.y" @input="go(at.x, +($event.target as HTMLInputElement).value)"></label>
    </div>
    <MotionButton :playing="wanted" @toggle="toggle" />
  </div>
</template>

<style scoped>
.fp { position: relative; width: 100%; }
.fp-still { display: block; margin: 0 auto; max-width: 100%; object-fit: contain; }
canvas { display: block; width: 100%; height: 100%; }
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

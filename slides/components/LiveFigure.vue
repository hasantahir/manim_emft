<script setup lang="ts">
// A live 3D figure that follows the clicks of the slide. Each lecture has its own set of figures, in utils/live/lectureN.ts, and its
// own component, so that a deck contains only its own figures:
//   <Live3 name="meters" :step="$clicks" :height="330" alt="..." />
// Some figures have a dial (a frequency, a position). It moves by itself after a click, and the lecturer can move it
// with the slider or, if the figure allows it, by pulling the figure. `bare` hides the slider: then a component round
// this one shows the dial (SeaDial.vue). `small` is for a figure below 450 px. Still images of each state show in print and
// without WebGL (utils/liveStage.ts); `print` is the state for print, if it is not the `paper` state of the figure.
import { computed, ref, watch } from 'vue'
import { asset } from '../utils/asset'
import { DARK, LIGHT, fieldStage } from '../utils/field3d'
import type { Stage } from '../utils/field3d'
import type { Figure, Label } from '../utils/live/kit'
import { useLiveStage } from '../utils/liveStage'
import MotionButton from './MotionButton.vue'

const props = withDefaults(defineProps<{ set: Record<string, Figure>, name: string, alt: string, step?: number, height?: number, bare?: boolean, small?: boolean, print?: number }>(), { step: 0, height: 330, bare: false, small: false })
const asked = typeof location === 'undefined' ? null : new URLSearchParams(location.search).get('state')      // scripts/field-stills.mjs sets the state in the address
const state = computed(() => asked === null ? props.step : +asked)
const def = props.set[props.name], d = def.dial
const place = (step: number) => d ? d.at[Math.min(step, d.at.length - 1)] : 0
const dial = defineModel<number>('dial', { default: 0 })
const calm = typeof matchMedia !== 'undefined' && matchMedia('(prefers-reduced-motion: reduce)').matches
const wanted = ref(!calm)
const labels = ref<Label[]>([])
let draw: ReturnType<typeof def.make> | null = null, raf = 0, t = def.t0 ?? 0, p: number[] = [], from = 0, way = 1, held = false
const goal = () => def.seconds.map((_, i) => state.value > i ? 1 : 0)

const { canvas, on, live, isDark, isPrintMode, stage } = useLiveStage({
  build: (el, light) => fieldStage(el, def.tiles, def.view, isDark.value ? DARK : LIGHT, light),
  ready(s) { draw = def.make(s, isDark.value ? DARK : LIGHT); p = goal(); way = 1; dial.value = place(state.value); show(s); loop() },
  resize: show,
  stop() { cancelAnimationFrame(raf); draw = null; held = false },
})
const still = computed(() => { const set = def.stills; return set[isPrintMode.value ? props.print ?? def.paper : Math.min(set.length - 1, state.value)][isDark.value ? 1 : 0] })
if (d) dial.value = place(isPrintMode.value ? props.print ?? def.paper : state.value)

function show(s: Stage) { if (draw) { labels.value = draw({ p, t, dial: dial.value }); s.render() } }
function loop() {
  cancelAnimationFrame(raf)
  let last = performance.now()
  const step = (now: number) => {
    const s = stage(), g = goal(), dt = Math.max(0, Math.min(0.05, (now - last) / 1000))
    if (!s) return
    last = now
    if (wanted.value) t += dt
    p = p.map((v, i) => calm || g[i] < v ? g[i] : Math.min(g[i], v + dt / def.seconds[i]))
    if (d && way < 1 && !held) { way = calm ? 1 : Math.min(1, way + dt / d.seconds); dial.value = from + (place(state.value) - from) * way * way * (3 - 2 * way) }
    show(s)
    raf = requestAnimationFrame(step)
  }
  raf = requestAnimationFrame(step)
}
defineExpose({ set: move })
watch(state, (step, old) => { if (d && place(step) !== place(old)) { from = dial.value; way = 0; if (!live.value) dial.value = place(step) } })
function move(v: number) { if (d) { way = 1; dial.value = Math.max(d.min, Math.min(d.max, v)) } }
function pull(e: PointerEvent) {
  const s = stage()
  if (!d?.pick || !s || (e.type === 'pointermove' && !held)) return
  e.stopPropagation()
  if (e.type === 'pointerdown') { held = true; (e.target as HTMLElement).setPointerCapture(e.pointerId) }
  const at = s.pick(e)
  if (at) move(at[0])
}
function toggle(e: MouseEvent) { if (e.detail > 0) (e.currentTarget as HTMLElement).blur(); wanted.value = !wanted.value }
</script>

<template>
  <div class="lf">
    <div class="lf-view" :class="{ small }" :data-still="name" :data-states="def.stills.length" :data-live="live || null" :style="{ height: `${height}px` }">
      <img v-if="!live" :src="asset(still)" :alt="alt" class="lf-still">
      <template v-if="on">
        <canvas ref="canvas" role="img" :aria-label="alt" :class="{ live, pick: d?.pick }" @pointerdown="pull" @pointermove="pull" @pointerup="held = false" @pointercancel="held = false" />
        <template v-if="live">
          <div v-for="(l, i) in labels" :key="i" class="lf-label" :class="{ big: l.big }" :style="{ left: `${l.x}px`, top: `${l.y}px`, opacity: l.o, color: l.c }">{{ l.t }}</div>
          <MotionButton :playing="wanted" @toggle="toggle" />
        </template>
      </template>
    </div>
    <label v-if="d && !bare && !isPrintMode" class="lf-dial" :class="{ off: !live, text: d.text }"><span>{{ d.text ? d.text(dial, state) : d.name }}</span>
      <input type="range" :aria-label="d.name" :min="d.min" :max="d.max" :step="d.step" :value="dial" @input="move(+($event.target as HTMLInputElement).value)" @pointerup="($event.target as HTMLElement).blur()" @keydown.stop>
    </label>
  </div>
</template>

<style scoped>
.lf-view { position: relative; width: 100%; font-size: 17px; }
.lf-view.small { font-size: 12.5px; }
.lf-still { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; }
canvas { position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0; }
canvas.live { opacity: 1; }
canvas.pick { cursor: grab; touch-action: none; }
.lf-label {
  position: absolute; transform: translate(-50%, -50%); white-space: nowrap; pointer-events: none; font-size: 1em; font-weight: 700; color: var(--ink);
  text-shadow: 0 0 4px var(--paper), 0 0 4px var(--paper), 0 0 7px var(--paper);
}
.lf-label.big { font-size: 1.18em; }
.lf-dial { display: flex; align-items: center; gap: 14px; margin-top: 6px; font-size: 16px; font-weight: 700; color: var(--ink); font-variant-numeric: tabular-nums; }
.lf-dial span { flex: none; min-width: 15.5em; }
.lf-dial input { flex: 1; min-width: 0; accent-color: var(--current); }
.lf-dial.off:not(.text), .lf-dial.off input { visibility: hidden; }        /* nothing to move without the live figure */
</style>

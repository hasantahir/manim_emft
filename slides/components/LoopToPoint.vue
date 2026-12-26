<script setup lang="ts">
// Faraday's law from a loop to a point, with numbers. A loop of 4 cm x 2 cm lies 2 cm from the motor lead,
// whose current rises by 20 A in 0.5 us. Step 1: eight small loops, whose voltages add up to the voltage of
// the large loop. Step 2: the arrows on shared edges cancel. Step 3: one small loop shrinks to a point.
// Voltage of a loop from r1 to r2 with length l: (mu0 / 2 pi) (dI/dt) l ln(r2 / r1).
import { computed, ref, watch } from 'vue'
import { asset } from '../utils/asset'
import { DARK, LIGHT, fieldStage } from '../utils/field3d'
import type { Stage } from '../utils/field3d'
import { stills } from '../utils/fieldScenes'
import { useLiveStage } from '../utils/liveStage'

const props = withDefaults(defineProps<{ step?: number, height?: number, alt: string }>(), { step: 0, height: 330 })
const DI = 20 / 0.5e-6                                       // A/s
const mV = (r1: number, r2: number, l: number) => 2e-7 * DI * (l / 100) * Math.log(r2 / r1) * 1000      // lengths in cm
const S = 1.42, X = (r: number) => (r - 3.05) * S             // world units per cm; r is the distance from the lead
const cells = [0, 1].flatMap(j => [2, 3, 4, 5].map(r => ({ r, j, v: mV(r, r + 1, 1) })))
const RC = 2.5, YC = -0.5                                    // the point to which the small loop shrinks, in cm

const labels = ref<{ x: number, y: number, t: string, o: number, c?: string }[]>([])
let big: any, small: any, one: any, cell: any, raf = 0
let state = [0, 0, 0]                                        // progress of the three steps, 0 to 1

const show = (v: number) => v >= 9.95 ? v.toFixed(0) : v >= 0.995 ? v.toFixed(1) : v.toFixed(2)
function draw(stage: Stage) {
  const [a, b, c] = state
  const edge = (set: any, i: number, x0: number, y0: number, x1: number, y1: number, k: number) => set.set(i, (x0 + x1) / 2, (y0 + y1) / 2, 0.08, x1 - x0, y1 - y0, 0, k > 0.02 ? Math.hypot(x1 - x0, y1 - y0) : 0, k)
  const rect = (set: any, i0: number, r0: number, r1: number, y0: number, y1: number, inset: number, k: number[]) => {
    const A = X(r0) + inset, B = X(r1) - inset, C = y0 * S + inset, D = y1 * S - inset
    edge(set, i0, A, C, B, C, k[0]); edge(set, i0 + 1, B, C, B, D, k[1]); edge(set, i0 + 2, B, D, A, D, k[2]); edge(set, i0 + 3, A, D, A, C, k[3])
  }
  rect(big, 0, 2, 6, -1, 1, 0, Array(4).fill(1 - a))
  cells.forEach((q, i) => {
    const sh = 1 - b, on = a * (1 - c)
    rect(small, 4 * i, q.r, q.r + 1, q.j - 1, q.j, 0.09, [q.j === 1 ? sh * on : on, q.r < 5 ? sh * on : on, q.j === 0 ? sh * on : on, q.r > 2 ? sh * on : on])
  })
  const s = 5 ** -c                                          // side of the small loop: 1 cm to 0.2 cm
  rect(one, 0, RC - s / 2, RC + s / 2, YC - s / 2, YC + s / 2, 0, Array(4).fill(c > 0 ? Math.min(1, 0.45 + 0.55 * s) : 0))
  cell.visible = c > 0.05
  big.done(); small.done(); one.done()
  const L: typeof labels.value = []
  const put = (x: number, y: number, z: number, t: string, o: number) => { const [u, v] = stage.project(x, y, z); if (o > 0.02) L.push({ x: u, y: v, t, o }) }
  put(X(3.82), -0.55 * S, 0, `${show(mV(2, 6, 2))} mV`, 1 - a)
  for (const q of cells) put(X(q.r + 0.62), (q.j - 0.68) * S, 0, show(q.v), a * (1 - c))
  put(X(RC), -1.34 * S, 0, `${show(mV(RC - s / 2, RC + s / 2, s))} mV`, c)
  put(X(0.98), -1.55 * S, 0, 'motor lead', 1)
  labels.value = L
  stage.render()
}
function furnish(stage: Stage) {
  const c = isDark.value ? DARK : LIGHT
  const { three: T, scene, mat, arrows } = stage
  const lead = new T.Mesh(new T.CylinderGeometry(0.17, 0.17, 5.8, 40), mat(c.copper))
  lead.position.set(X(0), 0, 0.2)
  lead.castShadow = true
  scene.add(lead)
  const I = arrows(1, c.current, 0.1, scene)
  I.set(0, X(0) + 0.02, 0.4, 0.55, 0, 1, 0, 2.2); I.done()
  const B = arrows(8, c.h, 0.06, scene)
  cells.forEach((q, i) => { const len = 2.9 / (q.r + 0.5); B.set(i, X(q.r + 0.3), (q.j - 0.32) * S, 0.05 + len / 2, 0, 0, -1, len) })
  B.done()
  cell = new T.LineLoop(new T.BufferGeometry().setFromPoints([[2, -1], [3, -1], [3, 0], [2, 0]].map(([r, y]) => new T.Vector3(X(r), y * S, 0.03))), new T.LineBasicMaterial({ color: c.ink }))
  scene.add(cell)
  big = arrows(4, c.e, 0.062, scene); small = arrows(32, c.e, 0.042, scene); one = arrows(4, c.e, 0.05, scene)
}
const goal = () => [1, 2, 3].map(n => props.step >= n ? 1 : 0)
const { canvas, on, live, isDark, isPrintMode, stage } = useLiveStage({
  build: (el, light) => fieldStage(el, [{ cx: 0, shape: 'rect', w: 9.7, h: 5.7, color: 'e', grid: 1, gain: 1, field: () => [0, 0], probes: [] }], { tilt: 1.02, head: 0.9 }, isDark.value ? DARK : LIGHT, light),
  ready(s) { furnish(s); state = goal(); draw(s) },
  resize: draw,
  stop() { cancelAnimationFrame(raf) },
})
// The eight small loops say more on paper than the loop that has become a point.
const still = computed(() => stills.loop[isPrintMode.value ? 1 : Math.min(3, props.step)][isDark.value && !isPrintMode.value ? 1 : 0])

function run() {
  cancelAnimationFrame(raf)
  const jump = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  let last = performance.now()
  const step = (now: number) => {
    const s = stage(), g = goal(), dt = Math.max(0, Math.min(0.05, (now - last) / 1000))
    if (!s) return
    last = now
    state = state.map((v, i) => jump || g[i] < v ? g[i] : Math.min(g[i], v + dt / [0.9, 1.4, 3.5][i]))
    draw(s)
    if (state.some((v, i) => v !== g[i])) raf = requestAnimationFrame(step)
  }
  raf = requestAnimationFrame(step)
}
watch(() => props.step, run)
</script>

<template>
  <div class="lp" data-still="loop" :data-live="live || null" :style="{ height: `${height}px` }">
    <img v-if="!live" :src="asset(still)" :alt="alt" class="lp-still">
    <template v-if="on">
      <canvas ref="canvas" role="img" :aria-label="alt" :class="{ live }" />
      <template v-if="live">
        <div v-for="(l, i) in labels" :key="i" class="lp-label" :style="{ left: `${l.x}px`, top: `${l.y}px`, opacity: l.o }">{{ l.t }}</div>
      </template>
    </template>
  </div>
</template>

<style scoped>
.lp { position: relative; width: 100%; }
.lp-still { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; }
canvas { position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0; }
canvas.live { opacity: 1; }
.lp-label {
  position: absolute; transform: translate(-50%, -50%); white-space: nowrap; pointer-events: none; font-size: 19px; font-weight: 700; color: var(--ink);
  text-shadow: 0 0 4px var(--paper), 0 0 4px var(--paper), 0 0 7px var(--paper);
}
</style>

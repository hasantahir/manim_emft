<script setup lang="ts">
// The circuit board from above: the signal goes along the U-shaped trace, the return current flows in the
// plane below it. mode: ask (no return yet), low (1 kHz, spread over the short path), high (30 MHz, below the trace).
import { computed, ref } from 'vue'
import { useMotion } from '../utils/motion'
import Flow from './Flow.vue'
import MotionButton from './MotionButton.vue'
const props = withDefaults(defineProps<{ mode?: 'ask' | 'low' | 'high', title?: string, button?: boolean }>(), { mode: 'ask', button: false })
const svg = ref<SVGSVGElement | null>(null)
const { wanted, still, toggle } = useMotion(svg)
const said = { ask: 'the return path is not shown', low: 'the return current takes the short direct path from the load to the clock and spreads out', high: 'the return current follows the trace, directly below it' }
const label = computed(() => `Circuit board from above${props.title ? ` at ${props.title}` : ''}: a U-shaped trace leads from the clock to the load over a copper plane; ${said[props.mode]}.`)
</script>

<template>
  <div class="rp">
    <div v-if="title" class="cap">{{ title }}</div>
    <svg ref="svg" viewBox="0 0 400 220" role="img" :aria-label="label">
      <rect x="4" y="4" width="392" height="212" rx="12" fill="var(--paper)" />
      <rect x="4" y="4" width="392" height="212" rx="12" fill="rgb(242 210 92 / 24%)" stroke="var(--ink)" stroke-width="2.5" />
      <Flow v-if="mode === 'high'" d="M322 150V66Q322 56 312 56H88Q78 56 78 66V150" color="var(--current)" :still="still" :dots="9" :dur="5" :r="5" :width="5" />
      <template v-if="mode === 'low'">
        <Flow v-for="(y, i) in [96, 124, 150, 176, 204]" :key="y" :d="`M306 166C250 ${y} 150 ${y} 94 166`" color="var(--current)" :still="still" :dots="3" :dur="4 + i % 2" :r="4" :width="2.6" />
      </template>
      <Flow d="M62 150V58Q62 40 80 40H320Q338 40 338 58V150" color="var(--ink)" :still="still" :dots="7" :dur="5" :r="4.5" :width="5" />
      <g v-for="b in [{ x: 62, t: 'clock' }, { x: 338, t: 'load' }]" :key="b.t">
        <rect :x="b.x - 32" y="150" width="64" height="34" rx="7" fill="var(--paper)" stroke="var(--ink)" stroke-width="2.5" />
        <text :x="b.x" y="172" text-anchor="middle" class="b">{{ b.t }}</text>
      </g>
      <text x="200" y="30" text-anchor="middle" class="s">signal</text>
      <text v-if="mode === 'ask'" x="200" y="140" text-anchor="middle" class="q">?</text>
      <text v-else x="200" :y="mode === 'low' ? 100 : 78" text-anchor="middle" class="r">return current</text>
    </svg>
    <MotionButton v-if="button" :playing="wanted" @toggle="toggle" />
  </div>
</template>

<style scoped>
.rp { position: relative; margin: 0; }
.rp :deep(.mo-btn) { bottom: -28px; }
.rp svg { display: block; width: 100%; height: auto; }
.cap { margin-bottom: 0.35rem; text-align: center; font-size: 1.15rem; font-weight: 700; color: var(--ink); }
.b { font-size: 16px; font-weight: 600; fill: var(--ink); }
.s { font-size: 15px; font-weight: 600; fill: var(--ink); }
.r { font-size: 15px; font-weight: 700; fill: var(--current); }
.q { font-size: 62px; font-weight: 700; fill: var(--current); }
</style>

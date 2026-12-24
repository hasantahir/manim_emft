<script setup lang="ts">
// Three planes below the same trace: solid, with a slot, with separate holes. One appears per click.
import { ref } from 'vue'
import { useMotion } from '../utils/motion'
import Flow from './Flow.vue'
import MotionButton from './MotionButton.vue'
const props = withDefaults(defineProps<{ clicks?: number }>(), { clicks: 0 })
const svg = ref<SVGSVGElement | null>(null)
const { wanted, still, toggle, isPrintMode } = useMotion(svg)
const rows = [
  { y: 0, t: 'Solid plane', v: '15 mV', d: 'M400 62H28' },
  { y: 112, t: 'Slot, 1.5 inches long', v: '75 mV', d: 'M400 62H262C240 62 240 98 214 98S188 62 166 62H28' },
  { y: 224, t: 'Row of separate holes', v: '15 mV', d: 'M400 62H28' },
]
const on = (i: number) => isPrintMode.value || props.clicks >= i
</script>

<template>
  <div class="pc">
    <svg ref="svg" viewBox="0 0 520 336" role="img" aria-label="Return current of a trace over three planes. Over a solid plane it flows straight, 15 millivolts. A slot 1.5 inches long forces it around the slot, 75 millivolts. A row of separate holes lets it pass between the holes, 15 millivolts.">
      <g v-for="(r, i) in rows" :key="r.t" class="row" :class="{ on: on(i) }" :transform="`translate(0 ${r.y})`">
        <text x="6" y="16" class="t">{{ r.t }}</text>
        <rect x="4" y="24" width="420" height="80" rx="9" fill="rgb(242 210 92 / 24%)" stroke="var(--ink)" stroke-width="2.2" />
        <rect v-if="i === 1" x="207" y="36" width="14" height="50" rx="3" fill="var(--paper)" stroke="var(--ink)" stroke-width="2.2" />
        <template v-if="i === 2"><circle v-for="c in [36, 50, 76, 90]" :key="c" cx="214" :cy="c" r="5" fill="var(--paper)" stroke="var(--ink)" stroke-width="2" /></template>
        <path d="M28 52H400" stroke="var(--ink)" stroke-width="5" stroke-linecap="round" />
        <Flow v-if="on(i)" :d="r.d" color="var(--current)" :still="still" :dots="8" :dur="i === 1 ? 6 : 5" :r="4.6" :width="4.5" />
        <text x="516" y="72" text-anchor="end" class="v" :class="{ hot: i === 1 }">{{ r.v }}</text>
      </g>
    </svg>
    <MotionButton :playing="wanted" @toggle="toggle" />
  </div>
</template>

<style scoped>
.pc { position: relative; }
.pc svg { display: block; width: 100%; height: auto; }
.row { opacity: 0; transition: opacity 500ms var(--ease-smooth-out); }
.row.on { opacity: 1; }
.t { font-size: 15.5px; font-weight: 600; fill: var(--ink); }
.v { font-size: 24px; font-weight: 700; fill: var(--ink); }
.v.hot { font-size: 25px; fill: var(--accent-text); }
</style>

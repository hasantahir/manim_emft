<script setup lang="ts">
// A changing current sends out wavefronts that travel at c. The test antenna sees each one 10 ns later.
import { ref } from 'vue'
import { useMotion } from '../utils/motion'
import MotionButton from './MotionButton.vue'
const svg = ref<SVGSVGElement | null>(null)
const { wanted, still, toggle } = useMotion(svg)
const n = 6, dur = 6
</script>

<template>
  <div class="rg">
    <svg ref="svg" viewBox="0 0 520 320" role="img" aria-label="A short wire with a changing current sends out circular wavefronts. They become weaker with distance and reach an antenna 3 metres away 10 nanoseconds later.">
      <template v-if="!still">
        <circle v-for="i in n" :key="i" cx="130" cy="160" r="8" fill="none" stroke="var(--e-field)" stroke-width="3">
          <animate attributeName="r" from="8" to="400" :dur="`${dur}s`" :begin="`${-(i - 1) * dur / n}s`" repeatCount="indefinite" />
          <animate attributeName="stroke-opacity" values="0.95;0.4;0.2;0.12;0" :dur="`${dur}s`" :begin="`${-(i - 1) * dur / n}s`" repeatCount="indefinite" />
        </circle>
      </template>
      <template v-else><circle v-for="(r, i) in [40, 95, 150, 205, 260, 315]" :key="r" cx="130" cy="160" :r="r" fill="none" stroke="var(--e-field)" stroke-width="3" :stroke-opacity="0.9 / (i + 1)" /></template>
      <line x1="130" y1="112" x2="130" y2="208" stroke="var(--current)" stroke-width="8" stroke-linecap="round" />
      <text x="130" y="96" text-anchor="middle" class="t">changing current</text>
      <g stroke="var(--ink)" stroke-width="5" stroke-linecap="round"><path d="M430 118V152M430 168V202M430 152H458V168H430" fill="var(--paper)" /></g>
      <text x="436" y="104" text-anchor="middle" class="t">test antenna</text>
      <path d="M136 262H424" stroke="var(--ink)" stroke-width="2" /><path d="M136 254v16M424 254v16" stroke="var(--ink)" stroke-width="2" />
      <rect x="196" y="246" width="168" height="32" rx="8" fill="var(--paper)" /><text x="280" y="268" text-anchor="middle" class="t">3 m: 10 ns later</text>
    </svg>
    <MotionButton :playing="wanted" @toggle="toggle" />
  </div>
</template>

<style scoped>
.rg { position: relative; }
.rg svg { display: block; width: 100%; height: auto; }
.t { font-size: 17px; font-weight: 700; fill: var(--ink); paint-order: stroke; stroke: var(--paper); stroke-width: 5px; stroke-linejoin: round; }
</style>

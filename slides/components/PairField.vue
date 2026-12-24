<script setup lang="ts">
// The field at the antenna from the trace and from its return current. With `pair` the return appears,
// its field is opposite, and the sum (drawn to scale) is one thousandth of either.
import { computed } from 'vue'
import { useClock } from '../utils/motion'
import MotionButton from './MotionButton.vue'
const props = withDefaults(defineProps<{ pair?: boolean }>(), { pair: false })
const { t, wanted, toggle, isPrintMode } = useClock(0.35)
const two = computed(() => props.pair || isPrintMode.value)
const wave = (y: number, a: number) => Array.from({ length: 61 }, (_, i) => `${i ? 'L' : 'M'}${(230 + 5 * i).toFixed(1)} ${(y - a * Math.sin(2 * Math.PI * (i / 26 - t.value / 2.4))).toFixed(1)}`).join('')
const up = computed(() => Math.sin(2 * Math.PI * t.value / 2.4))
</script>

<template>
  <div class="pf">
    <svg viewBox="0 0 560 330" role="img" aria-label="The field at the antenna against time. The trace gives a sine wave. The return current, 1.6 millimetres away and in the opposite direction, gives the opposite sine wave. Their sum is almost zero.">
      <defs><marker id="pf-c" viewBox="0 0 10 10" refX="5" refY="5" markerUnits="userSpaceOnUse" markerWidth="20" markerHeight="20" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="var(--current)" /></marker></defs>
      <text x="62" y="30" text-anchor="middle" class="t">trace</text>
      <line x1="62" y1="160" x2="62" :y2="160 - 100 * up" stroke="var(--current)" stroke-width="7" marker-end="url(#pf-c)" />
      <g class="late" :class="{ on: two }">
        <text x="136" y="30" text-anchor="middle" class="t">return</text>
        <line x1="136" y1="160" x2="136" :y2="160 + 100 * up" stroke="var(--current)" stroke-width="7" marker-end="url(#pf-c)" />
        <path d="M66 292H132M66 284v16M132 284v16" stroke="var(--ink)" stroke-width="2" /><text x="99" y="322" text-anchor="middle" class="t">1.6 mm</text>
      </g>
      <g v-for="(r, i) in [{ y: 58, l: 'from the trace', a: 34, on: true }, { y: 158, l: 'from the return', a: -34, on: two }, { y: 262, l: two ? 'sum: 1000 times smaller' : 'sum', a: two ? 0.034 : 34, on: true }]" :key="i" class="late" :class="{ on: r.on }">
        <rect x="224" y="-0" width="312" height="78" :transform="`translate(0 ${r.y - 39})`" rx="8" fill="var(--ink)" opacity="0.05" />
        <path :d="wave(r.y, r.a)" fill="none" :stroke="i === 2 ? 'var(--ink)' : 'var(--e-field)'" :stroke-width="i === 2 ? 5 : 3.6" />
        <text x="528" :y="r.y - 45" text-anchor="end" class="t">{{ r.l }}</text>
      </g>
    </svg>
    <MotionButton :playing="wanted" @toggle="toggle" />
  </div>
</template>

<style scoped>
.pf { position: relative; }
.pf svg { display: block; width: 100%; height: auto; overflow: visible; }
.t { font-size: 16.5px; font-weight: 700; fill: var(--ink); }
.late { opacity: 0; transition: opacity 600ms var(--ease-smooth-out); }
.late.on { opacity: 1; }
</style>

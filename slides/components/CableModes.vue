<script setup lang="ts">
// The two wires of a cable and their fields at the antenna. Opposite currents (the signal) almost cancel: the sum is
// ks = 6.3e-4 of one field, for 1 mm at 30 MHz. With `common` both currents have the same direction and the fields add.
import { computed } from 'vue'
import { useNav } from '@slidev/client'
import { useClock } from '../utils/motion'
import MotionButton from './MotionButton.vue'
const props = withDefaults(defineProps<{ common?: boolean, ask?: boolean }>(), { common: false, ask: false })
const { t, wanted, toggle } = useClock(0.35)
const { isPrintMode } = useNav()
const s = computed(() => props.common ? 1 : -1)
const hide = computed(() => props.ask && !isPrintMode.value)
const dots = (dir: number) => Array.from({ length: 6 }, (_, i) => { const u = ((i / 6 + dir * t.value * 0.13) % 1 + 1) % 1; return 52 + 176 * u })
const wave = (y: number, a: number) => Array.from({ length: 61 }, (_, i) => `${i ? 'L' : 'M'}${(286 + 4.4 * i).toFixed(1)} ${(y - a * Math.sin(2 * Math.PI * (i / 26 - t.value / 2.4))).toFixed(1)}`).join('')
</script>

<template>
  <div class="cm">
    <svg viewBox="0 0 580 330" role="img" :aria-label="common ? `Two wires carry currents in the same direction. ${ask ? 'The sum of their fields is not shown yet.' : 'Their fields at the antenna are in phase and the sum is twice as large.'}` : 'Two wires carry equal and opposite currents. Their fields at the antenna are opposite, and the sum is 1600 times smaller than either.'">
      <text x="140" y="30" text-anchor="middle" class="h">{{ common ? 'same direction' : 'opposite directions' }}</text>
      <rect x="24" y="96" width="24" height="118" rx="5" fill="var(--ink)" opacity="0.16" />
      <g v-for="(w, i) in [{ y: 130, d: 1 }, { y: 180, d: s }]" :key="i">
        <path :d="`M44 ${w.y}H240`" stroke="var(--current)" stroke-width="6" stroke-opacity="0.45" stroke-linecap="round" />
        <circle v-for="(x, k) in dots(w.d)" :key="k" :cx="x" :cy="w.y" r="6.5" fill="var(--current)" />
        <path :d="w.d > 0 ? `M128 ${w.y + (i ? 24 : -24)}h28l-9 -7m9 7l-9 7` : `M156 ${w.y + 24}h-28l9 -7m-9 7l9 7`" fill="none" stroke="var(--current)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" />
      </g>
      <text x="140" y="262" text-anchor="middle" class="t">two wires of the cable</text>
      <g v-for="(r, i) in [{ y: 62, l: 'field of wire 1', a: 21 }, { y: 158, l: 'field of wire 2', a: 21 * s }, { y: 262, l: hide ? 'sum: ?' : common ? 'sum: twice as large' : 'sum: 1600 times smaller', a: common ? 42 : 0 }]" :key="i">
        <rect x="280" :y="r.y - (i === 2 ? 48 : 32)" width="276" :height="i === 2 ? 96 : 64" rx="8" fill="var(--ink)" opacity="0.05" />
        <path v-if="!(i === 2 && hide)" :d="wave(r.y, r.a)" fill="none" :stroke="i === 2 ? 'var(--ink)' : 'var(--e-field)'" :stroke-width="i === 2 ? 5 : 3.6" />
        <text x="550" :y="r.y - (i === 2 ? 55 : 39)" text-anchor="end" class="t">{{ r.l }}</text>
      </g>
    </svg>
    <MotionButton :playing="wanted" @toggle="toggle" />
  </div>
</template>

<style scoped>
.cm { position: relative; }
.cm svg { display: block; width: 100%; height: auto; overflow: visible; }
.h { font-size: 20px; font-weight: 700; fill: var(--ink); }
.t { font-size: 16.5px; font-weight: 700; fill: var(--ink); }
</style>

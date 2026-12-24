<script setup lang="ts">
// Voltage along a 15 cm board trace at three frequencies, V = cos(wt - 2 pi x / lambda), effective permittivity 3.2.
// The time scale is slowed so that all three have the same visible period; the lengths are to scale.
import { computed } from 'vue'
import { useClock } from '../utils/motion'
import MotionButton from './MotionButton.vue'
const props = withDefaults(defineProps<{ notes?: boolean }>(), { notes: false })
const { t, wanted, toggle } = useClock(0)
const rows = [
  { f: '10 kHz', lam: 0.0000089, note: 'one voltage' },
  { f: '30 MHz', lam: 0.0268, note: 'almost one voltage' },
  { f: '1 GHz', lam: 0.894, note: 'no single voltage' },
]
const X = (s: number) => 86 + 330 * s
const v = (lam: number, s: number) => Math.cos(2 * Math.PI * (t.value / 3.2 - lam * s))
const paths = computed(() => rows.map(r => Array.from({ length: 49 }, (_, i) => `${i ? 'L' : 'M'}${X(i / 48).toFixed(1)} ${(-34 * v(r.lam, i / 48)).toFixed(1)}`).join('')))
const ends = computed(() => rows.map(r => [v(r.lam, 0), v(r.lam, 1)]))
</script>

<template>
  <div class="tw">
    <svg viewBox="0 0 580 330" role="img" aria-label="Voltage along a 15 cm board trace. At 10 kilohertz it rises and falls everywhere together. At 30 megahertz it is almost the same everywhere. At 1 gigahertz it is a travelling wave with almost one wavelength on the trace.">
      <g v-for="(r, i) in rows" :key="r.f" :transform="`translate(0 ${52 + i * 98})`">
        <rect x="86" y="-42" width="330" height="84" rx="8" fill="var(--ink)" opacity="0.05" />
        <path :d="`M86 0H416`" stroke="var(--ink)" stroke-opacity="0.35" stroke-width="1.5" />
        <path :d="paths[i]" fill="none" stroke="var(--accent-text)" stroke-width="4.5" stroke-linecap="round" />
        <circle v-for="(e, k) in ends[i]" :key="k" :cx="X(k)" :cy="-34 * e" r="7" fill="var(--current)" />
        <text x="74" y="6" text-anchor="end" class="f">{{ r.f }}</text>
        <text x="430" y="6" class="n" :class="{ on: notes }">{{ r.note }}</text>
      </g>
      <text x="251" y="322" text-anchor="middle" class="l">15 cm of trace</text>
    </svg>
    <MotionButton :playing="wanted" @toggle="toggle" />
  </div>
</template>

<style scoped>
.tw { position: relative; }
.tw svg { display: block; width: 100%; height: auto; }
.f { font-size: 18px; font-weight: 700; fill: var(--ink); }
.n { font-size: 15.5px; font-weight: 600; fill: var(--ink); opacity: 0; transition: opacity 500ms ease; }
.n.on { opacity: 1; }
.l { font-size: 15px; font-weight: 600; fill: var(--ink); }
</style>

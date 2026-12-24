<script setup lang="ts">
// The same 2.4 GHz wave in air and in circuit board material, over 15 cm. Same period, half the speed, so half
// the wavelength (12.5 cm and 6.0 cm). The dot rides on one crest. Lengths are to scale.
import { computed } from 'vue'
import { useClock } from '../utils/motion'
import MotionButton from './MotionButton.vue'
const { t, wanted, toggle } = useClock(0.9)
const rows = [{ n: 'in air', lam: 12.5, y: 82 }, { n: 'in FR-4', lam: 5.96, y: 232 }]
const S = 460 / 15, x0 = 96, T = 3.4
const path = (lam: number) => Array.from({ length: 121 }, (_, i) => { const x = 15 * i / 120; return `${i ? 'L' : 'M'}${(x0 + x * S).toFixed(1)} ${(-42 * Math.cos(2 * Math.PI * (x / lam - t.value / T))).toFixed(1)}` }).join('')
const ride = (lam: number) => (t.value / T * lam) % 15
const view = computed(() => rows.map(r => ({ ...r, d: path(r.lam), x: x0 + ride(r.lam) * S })))
</script>

<template>
  <div class="wr">
    <svg viewBox="0 0 580 330" role="img" aria-label="A 2.4 gigahertz wave over a length of 15 centimetres. In air its wavelength is 12.5 centimetres. In FR-4 board material it travels at half the speed and its wavelength is 6.0 centimetres.">
      <g v-for="r in view" :key="r.n" :transform="`translate(0 ${r.y})`">
        <rect :x="x0" y="-54" width="460" height="108" rx="10" :fill="r.lam > 10 ? 'var(--ink)' : 'var(--glow)'" :opacity="r.lam > 10 ? 0.05 : 0.22" />
        <path :d="r.d" fill="none" stroke="var(--e-field)" stroke-width="5" stroke-linecap="round" />
        <circle :cx="r.x" cy="-42" r="9" fill="var(--accent-text)" stroke="var(--paper)" stroke-width="2.5" />
        <text x="84" y="6" text-anchor="end" class="n">{{ r.n }}</text>
        <path :d="`M${x0 + 2} 68H${x0 + r.lam * S - 2}M${x0 + 2} 61v14M${x0 + r.lam * S - 2} 61v14`" stroke="var(--ink)" stroke-width="2.2" />
        <text :x="x0 + r.lam * S + 12" y="74" class="l">{{ r.lam > 10 ? '12.5' : '6.0' }} cm</text>
      </g>
    </svg>
    <MotionButton :playing="wanted" @toggle="toggle" />
  </div>
</template>

<style scoped>
.wr { position: relative; }
.wr svg { display: block; width: 100%; height: auto; }
.n { font-size: 18px; font-weight: 700; fill: var(--ink); }
.l { font-size: 19px; font-weight: 700; fill: var(--ink); }
</style>

<script setup lang="ts">
// Motor current and the voltage it induces in the sensor lead, against time. The voltage exists only while the
// current changes (the drawn height is 54.7 nH x 40 A/us = 2.2 V, the result of the next slide). A cursor runs along both traces.
import { computed } from 'vue'
import { useClock } from '../utils/motion'
import MotionButton from './MotionButton.vue'
const { t, wanted, toggle, isPrintMode } = useClock(0)
const T = 4                                             // microseconds shown
const now = computed(() => isPrintMode.value ? T : (t.value * 0.62) % (T + 0.35))
const I = (s: number) => s < 0.6 ? 0 : s < 1.1 ? 40 * (s - 0.6) : s < 2.6 ? 20 : s < 3.1 ? 20 - 40 * (s - 2.6) : 0
const V = (s: number) => (s >= 0.6 && s < 1.1) ? 2.2 : (s >= 2.6 && s < 3.1) ? -2.2 : 0
const X = (s: number) => 96 + 440 * Math.min(s, T) / T
const yi = (a: number) => 122 - 4.2 * a, yv = (v: number) => 236 - 22 * v
const iPath = `M${X(0)} ${yi(0)}H${X(0.6)}L${X(1.1)} ${yi(20)}H${X(2.6)}L${X(3.1)} ${yi(0)}H${X(T)}`
const vPath = `M${X(0)} ${yv(0)}H${X(0.6)}V${yv(2.2)}H${X(1.1)}V${yv(0)}H${X(2.6)}V${yv(-2.2)}H${X(3.1)}V${yv(0)}H${X(T)}`
</script>

<template>
  <div class="pi">
    <svg viewBox="0 0 580 330" role="img" aria-label="Two graphs against time. The motor current rises from 0 to 20 amperes in half a microsecond, stays constant, and falls again. The voltage in the sensor lead is a positive pulse while the current rises, a negative pulse while it falls, and zero while the current is constant.">
      <defs><clipPath id="pi-c"><rect x="80" y="0" :width="X(now) - 80" height="330" /></clipPath></defs>
      <g v-for="s in [[0.6, 1.1], [2.6, 3.1]]" :key="s[0]"><rect :x="X(s[0])" y="22" :width="X(s[1]) - X(s[0])" height="268" fill="var(--glow)" opacity="0.28" /></g>
      <path :d="`M${X(0)} ${yi(0)}H${X(T)}M${X(0)} ${yv(0)}H${X(T)}`" stroke="var(--ink)" stroke-opacity="0.28" stroke-width="1.5" />
      <g fill="none" stroke-width="3" stroke-opacity="0.24" stroke-linejoin="round"><path :d="iPath" stroke="var(--current)" /><path :d="vPath" stroke="var(--e-field)" /></g>
      <g fill="none" stroke-width="5.5" stroke-linejoin="round" clip-path="url(#pi-c)"><path :d="iPath" stroke="var(--current)" /><path :d="vPath" stroke="var(--e-field)" /></g>
      <template v-if="!isPrintMode && now <= T"><circle :cx="X(now)" :cy="yi(I(now))" r="7.5" fill="var(--current)" /><circle :cx="X(now)" :cy="yv(V(now))" r="7.5" fill="var(--e-field)" /></template>
      <text x="84" :y="yi(20) + 6" text-anchor="end" class="n" fill="var(--current)">20 A</text><text x="84" :y="yi(0) + 6" text-anchor="end" class="a">0</text>
      <text x="84" :y="yv(2.2) + 6" text-anchor="end" class="n" fill="var(--e-field)">?</text><text x="84" :y="yv(0) + 6" text-anchor="end" class="a">0</text>
      <text :x="X(1.85)" :y="yi(20) - 12" text-anchor="middle" class="a">motor current</text>
      <text :x="X(1.85)" :y="yv(0) - 14" text-anchor="middle" class="a">sensor voltage</text>
      <text :x="X(0.85)" y="316" text-anchor="middle" class="a">0.5 µs</text>
    </svg>
    <MotionButton :playing="wanted" @toggle="toggle" />
  </div>
</template>

<style scoped>
.pi { position: relative; }
.pi svg { display: block; width: 100%; height: auto; }
.n { font-size: 20px; font-weight: 700; }
.a { font-size: 16.5px; font-weight: 600; fill: var(--ink); }
</style>

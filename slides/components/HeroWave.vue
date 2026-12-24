<script setup lang="ts">
// A travelling wave across a hero slide: the voltage along a trace that is about one wavelength long.
import { computed } from 'vue'
import { useClock } from '../utils/motion'
import MotionButton from './MotionButton.vue'
withDefaults(defineProps<{ label?: string }>(), { label: 'A wave travels along the trace, with a different voltage at every point.' })
const { t, wanted, toggle } = useClock(0.4)
const y = (x: number, a: number) => 90 - a * Math.cos(2 * Math.PI * (t.value / 4.2 - (x - 60) / 778))
const line = computed(() => Array.from({ length: 81 }, (_, i) => { const x = 60 + 740 * i / 80; return `${i ? 'L' : 'M'}${x.toFixed(1)} ${y(x, 58).toFixed(1)}` }).join(''))
const dots = computed(() => Array.from({ length: 11 }, (_, i) => { const x = 60 + 74 * i; return [x, y(x, 58)] }))
</script>

<template>
  <div class="hw">
    <svg viewBox="0 0 860 180" role="img" :aria-label="label">
      <path d="M60 90H800" stroke="#fff" stroke-opacity="0.35" stroke-width="2" />
      <path v-for="(p, i) in dots" :key="`s${i}`" :d="`M${p[0]} 90V${p[1].toFixed(1)}`" stroke="var(--glow-text)" stroke-opacity="0.55" stroke-width="2" />
      <path :d="line" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" />
      <circle v-for="(p, i) in dots" :key="i" :cx="p[0]" :cy="p[1]" r="7" fill="#F2D25C" />
    </svg>
    <MotionButton :playing="wanted" @toggle="toggle" />
  </div>
</template>

<style scoped>
.hw { position: relative; width: 100%; margin-bottom: 1.6rem; }
.hw svg { display: block; width: 100%; height: auto; }
</style>

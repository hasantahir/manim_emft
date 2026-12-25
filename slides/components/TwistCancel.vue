<script setup lang="ts">
// The sensor lead in the field of the motor lead. Straight: every part adds the same voltage. With `twist` the
// wires cross at every half-turn, neighbouring parts give opposite voltages, and the sum almost disappears.
import { computed } from 'vue'
import { useNav } from '@slidev/client'
import { useTween } from '../utils/motion'
const props = withDefaults(defineProps<{ twist?: boolean }>(), { twist: false })
const { isPrintMode } = useNav()
const on = computed(() => props.twist || isPrintMode.value)
const k = useTween(() => on.value ? 1 : 0, 1300)
const N = 6, W = 64, x0 = 46
const wire = (s: number) => {
  let d = ''
  for (let i = 0; i <= N * 24; i++) {
    const u = i / 24, flat = 1, tw = Math.cos(Math.PI * u)
    d += `${i ? 'L' : 'M'}${(x0 + u * W).toFixed(1)} ${(118 - 34 * s * (flat * (1 - k.value) + tw * k.value)).toFixed(1)}`
  }
  return d
}
const sign = (i: number) => i % 2 ? 1 - 2 * k.value : 1
</script>

<template>
  <svg class="tc" viewBox="0 0 580 330" role="img" :aria-label="on ? 'A twisted pair in a magnetic field. The wires cross at every half-turn. The voltages of neighbouring half-turns are opposite, and their sum is almost zero.' : 'A straight pair in a magnetic field. All parts of the loop give a voltage in the same direction, and their sum is 2.2 volts.'">
    <path d="M30 30H440" stroke="var(--ink)" stroke-width="7" stroke-linecap="round" /><text x="452" y="36" class="t">motor lead</text>
    <g v-for="i in N" :key="i" stroke="var(--h-field)" stroke-width="2.6" fill="none"><circle :cx="x0 + (i - 0.5 + 0.5 * k) * W" cy="118" r="10" :opacity="i === N ? 1 - k : 1" /><path :d="`M${x0 + (i - 0.5 + 0.5 * k) * W - 6} 112l12 12m0 -12l-12 12`" :opacity="i === N ? 1 - k : 1" /></g>
    <path :d="wire(1)" fill="none" stroke="var(--accent-text)" stroke-width="5" stroke-linecap="round" /><path :d="wire(-1)" fill="none" stroke="var(--ink)" stroke-width="5" stroke-linecap="round" />
    <text x="452" y="124" class="t">sensor lead</text>
    <path d="M30 236H440" stroke="var(--ink)" stroke-opacity="0.4" stroke-width="2" />
    <g v-for="i in N" :key="`b${i}`"><rect :x="x0 + (i - 1) * W + 10" :y="sign(i - 1) >= 0 ? 236 - 46 * sign(i - 1) : 236" width="44" :height="Math.max(1, 46 * Math.abs(sign(i - 1)))" rx="5" fill="var(--e-field)" :fill-opacity="sign(i - 1) >= 0 ? 0.9 : 0.5" /></g>
    <text x="235" y="314" text-anchor="middle" class="t">voltage from each part of the lead</text>
    <text x="452" y="216" class="t">together</text><text x="452" y="256" class="v">{{ on ? '≈ 0' : '2.2 V' }}</text>
  </svg>
</template>

<style scoped>
.tc { display: block; width: 100%; height: auto; }
.t { font-size: 17px; font-weight: 700; fill: var(--ink); }
.v { font-size: 36px; font-weight: 700; fill: var(--e-field); }
</style>

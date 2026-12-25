<script setup lang="ts">
// The loop of a small circuit. First click: the current. Second click: the flux it encloses, and the
// inductance that the circuit diagram leaves out.
import { computed, ref } from 'vue'
import { useMotion } from '../utils/motion'
import Flow from './Flow.vue'
import MotionButton from './MotionButton.vue'
const props = withDefaults(defineProps<{ clicks?: number }>(), { clicks: 0 })
const svg = ref<SVGSVGElement | null>(null)
const { wanted, still, toggle, isPrintMode } = useMotion(svg)
const on = (n: number) => isPrintMode.value || props.clicks >= n
const flux = computed(() => { const p: number[][] = []; for (const x of [150, 210, 270, 330, 390]) for (const y of [110, 155, 200]) p.push([x, y]); return p })
</script>

<template>
  <div class="hl">
    <svg ref="svg" viewBox="0 0 520 300" role="img" aria-label="A circuit loop with a source, a resistor and a capacitor. The current in the loop produces magnetic flux through the loop. This flux acts like an inductor in series, which the circuit diagram does not show.">
      <path d="M80 118V60H200M290 60H440V136M440 166V245H330M190 245H80V182" fill="none" stroke="var(--ink)" stroke-width="4" />
      <circle cx="80" cy="150" r="32" fill="var(--paper)" stroke="var(--ink)" stroke-width="4" /><path d="M62 150c6 -16 12 -16 18 0s12 16 18 0" fill="none" stroke="var(--ink)" stroke-width="3" />
      <rect x="200" y="44" width="90" height="32" rx="4" fill="var(--paper)" stroke="var(--ink)" stroke-width="4" />
      <path d="M412 138H468M412 164H468" stroke="var(--ink)" stroke-width="5" />
      <text x="30" y="156" text-anchor="middle" class="s">V</text><text x="245" y="34" text-anchor="middle" class="s">R</text><text x="488" y="158" text-anchor="middle" class="s">C</text>
      <path v-if="!on(2)" d="M190 245H330" stroke="var(--ink)" stroke-width="4" />
      <g class="late" :class="{ on: on(2) }">
        <g v-for="(p, i) in flux" :key="i" stroke="var(--h-field)" stroke-width="2.4"><circle :cx="p[0]" :cy="p[1]" r="9" fill="none" /><path :d="`M${p[0] - 5} ${p[1] - 5}l10 10m0 -10l-10 10`" /></g>
        <path d="M190 245c0 -26 35 -26 35 0c0 -26 35 -26 35 0c0 -26 35 -26 35 0c0 -26 35 -26 35 0" fill="none" stroke="var(--current)" stroke-width="4.5" />
        <text x="260" y="282" text-anchor="middle" class="d">L<tspan dy="4" style="font-size: 14px">s</tspan><tspan dy="-4"> is not on the diagram</tspan></text>
      </g>
      <Flow v-if="on(1)" d="M80 118V60H440V245H80V182" color="var(--current)" :line="false" :still="still" :dots="10" :dur="6" :r="5" />
    </svg>
    <MotionButton v-if="on(1)" :playing="wanted" @toggle="toggle" />
  </div>
</template>

<style scoped>
.hl { position: relative; }
.hl svg { display: block; width: 100%; height: auto; }
.s { font-size: 23px; font-weight: 700; font-style: italic; fill: var(--ink); }
.d { font-size: 19px; font-weight: 700; fill: var(--current); }
.late { opacity: 0; transition: opacity 700ms var(--ease-smooth-out); }
.late.on { opacity: 1; }
</style>

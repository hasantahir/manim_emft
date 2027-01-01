<script setup lang="ts">
// A small paddle wheel crosses a wire that carries current. The graph below stands on the same axis and shows
// H (blue) and what the wheel measures: the circulation of H round its rim, divided by its area.
import { useNav } from '@slidev/client'
import { computed, ref, watch } from 'vue'
import { meanCurl } from '../utils/field3d'
import { scenes } from '../utils/fieldScenes'
import FieldProbe from './FieldProbe.vue'
const props = withDefaults(defineProps<{ scan?: boolean, alt: string }>(), { scan: false })
const { isPrintMode } = useNav()
const tile = scenes.curl.tiles[0], W = 560, L = 3.7, r = tile.probes[0].size
const at = ref(-3.4), row = ref(0), seen = ref(-3.4), unit = ref(61.8)
const X = (x: number) => W / 2 + x * unit.value
const Y = (v: number) => 104 - 72 * v
const curl = (x: number, y = 0) => meanCurl(tile.field, x, y, r)
const path = (f: (x: number) => number, to: number) => { let d = ''; for (let x = -L; x <= to + 1e-6; x += 0.05) d += `${d ? 'L' : 'M'}${X(x).toFixed(1)} ${Y(f(x)).toFixed(1)}`; return d }
const full = computed(() => isPrintMode.value || seen.value > 3.35)
const c = computed(() => path(x => curl(x), full.value ? L : seen.value))
const h = computed(() => path(x => Math.hypot(...tile.field(x, 0)), L))
function moved(p: { x: number, y: number, value: number, unit: number }) { if (!Number.isFinite(p.unit)) return; at.value = p.x; row.value = p.y; unit.value = p.unit; seen.value = Math.max(seen.value, p.x); if (Math.abs(p.y) > 0.01) seen.value = L }
// Without a moving wheel (reduced motion, or no WebGL) the whole graph appears at once.
watch(() => props.scan, (s) => {
  if (!s) { seen.value = -3.4; return }
  const wait = window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 2500
  setTimeout(() => { if (props.scan && seen.value < -3) seen.value = L }, wait)
}, { immediate: true })
</script>

<template>
  <div class="cs">
    <FieldProbe scene="curl" drag reveal :scan="scan" :height="232" :alt="alt" @probe="moved" />
    <svg :viewBox="`0 0 ${W} 132`" role="img" aria-label="Graph on the same axis as the picture. The field H rises inside the wire, is largest at its edge and falls outside. The circulation per unit area is constant inside the wire and zero outside.">
      <rect :x="X(-1.25)" y="22" :width="2.5 * unit" height="82" fill="#E3B183" opacity="0.4" />
      <path :d="`M${X(-L)} 104H${X(L)}`" stroke="var(--ink)" stroke-width="2" />
      <path :d="h" fill="none" stroke="var(--h-field)" stroke-width="3.2" />
      <path :d="c" fill="none" stroke="var(--current)" stroke-width="4.5" stroke-linejoin="round" />
      <circle v-if="!isPrintMode" :cx="X(at)" :cy="Y(curl(at, row))" r="7" fill="var(--current)" stroke="var(--paper)" stroke-width="2" />
      <text :x="X(1.36)" y="28" class="t" fill="var(--current)">circulation per area</text>
      <text :x="X(-1.4)" y="54" text-anchor="end" class="t" fill="var(--h-field)">field H</text>
      <text :x="X(0)" y="126" text-anchor="middle" class="t" fill="var(--ink)">wire with current</text>
    </svg>
  </div>
</template>

<style scoped>
.cs { width: 560px; }
.cs svg { display: block; width: 100%; height: auto; margin-top: -4px; }
.t { font-size: 17px; font-weight: 700; }
</style>

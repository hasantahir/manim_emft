<script setup lang="ts">
// Stokes' theorem in three states: one loop, the same surface in small loops, and the shared edges cancelled.
import { computed } from 'vue'
import { useNav } from '@slidev/client'
const props = withDefaults(defineProps<{ clicks?: number }>(), { clicks: 0 })
const { isPrintMode } = useNav()
const state = computed(() => isPrintMode.value ? 2 : Math.min(2, props.clicks))
const nx = 4, ny = 3, w = 92, h = 82, g = 8
const edges = computed(() => {
  const e: { d: string, shared: boolean }[] = []
  for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) {
    const x0 = 20 + i * w + g, x1 = 20 + (i + 1) * w - g, y0 = 20 + j * h + g, y1 = 20 + (j + 1) * h - g
    e.push({ d: `M${x0} ${y1}H${x1}`, shared: j < ny - 1 }, { d: `M${x1} ${y1}V${y0}`, shared: i < nx - 1 }, { d: `M${x1} ${y0}H${x0}`, shared: j > 0 }, { d: `M${x0} ${y0}V${y1}`, shared: i > 0 })
  }
  return e
})
const text = ['one loop round the surface', 'the same surface in small loops', 'on shared edges the arrows cancel']
</script>

<template>
  <svg class="cc" viewBox="0 0 408 312" role="img" aria-label="A surface divided into twelve small loops with the same direction of circulation. On every shared edge two arrows point in opposite directions and cancel. Only the arrows along the outer edge remain.">
    <defs>
      <marker id="cc-a" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="13" markerHeight="13" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--accent-text)" /></marker>
    </defs>
    <rect x="20" y="20" width="368" height="246" rx="6" fill="var(--glow)" opacity="0.2" />
    <g class="big" :class="{ off: state === 1 }"><path d="M20 266H388V20H20V258" fill="none" stroke="var(--accent-text)" stroke-width="6" marker-end="url(#cc-a)" /></g>
    <g class="small" :class="{ on: state >= 1 }">
      <path v-for="(e, i) in edges" :key="i" :d="e.d" fill="none" stroke="var(--accent-text)" stroke-width="2.6" marker-end="url(#cc-a)" class="ed" :class="{ gone: state === 2 && e.shared }" />
    </g>
    <text x="204" y="300" text-anchor="middle" class="c">{{ text[state] }}</text>
  </svg>
</template>

<style scoped>
.cc { display: block; width: 100%; height: auto; }
.big, .small, .ed { transition: opacity 800ms var(--ease-smooth-out); }
.big.off, .small { opacity: 0; }
.small.on { opacity: 1; }
.ed.gone { opacity: 0.14; }
.c { font-size: 16.5px; font-weight: 700; fill: var(--ink); }
</style>

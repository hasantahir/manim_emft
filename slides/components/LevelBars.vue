<script setup lang="ts">
// Field levels in dBuV/m against the limit. One bar appears per click with `clicks`; without it all are shown.
import { computed } from 'vue'
import { useNav } from '@slidev/client'
const props = withDefaults(defineProps<{ items: { name: string, level: number }[], limit?: number, max?: number, clicks?: number, step?: boolean, title?: string }>(), { limit: 40, max: 90, clicks: 0, step: false })
const { isPrintMode } = useNav()
const on = (i: number) => !props.step || isPrintMode.value || props.clicks > i
const X = (v: number) => 14 + v / props.max * 500
// Just below the limit there is no room for the number between the bar and the limit line, so it goes inside the bar.
const tight = (v: number) => v < props.limit && X(props.limit) - X(v) < 62
const H = computed(() => 64 + props.items.length * 76)
const label = computed(() => `Field levels in decibel microvolts per metre against the limit of ${props.limit}: ${props.items.map(i => `${i.name} ${i.level}`).join(', ')}.`)
</script>

<template>
  <svg class="lb" :viewBox="`0 0 600 ${H}`" role="img" :aria-label="label">
    <g v-for="(it, i) in items" :key="it.name" :transform="`translate(0 ${44 + i * 76})`" class="row" :class="{ on: on(i) }">
      <text x="14" y="8" class="n">{{ it.name }}</text>
      <rect x="14" y="17" :width="X(it.level) - 14" height="30" rx="5" class="bar" :class="{ on: on(i), over: it.level > limit }" />
      <text :x="X(it.level) + (tight(it.level) ? -10 : 10)" y="40" :text-anchor="tight(it.level) ? 'end' : 'start'" class="v" :class="{ in: tight(it.level) }">{{ it.level }}</text>
    </g>
    <line :x1="X(limit)" y1="30" :x2="X(limit)" :y2="H - 8" stroke="var(--ink)" stroke-width="3" stroke-dasharray="7 6" />
    <text :x="X(limit)" y="20" text-anchor="middle" class="n">limit {{ limit }}</text>
  </svg>
</template>

<style scoped>
.lb { display: block; width: 100%; height: auto; }
.row { opacity: 0; transition: opacity 400ms ease; }
.row.on { opacity: 1; }
.bar { fill: var(--accent-text); transform: scaleX(0); transform-origin: 14px 0; transition: transform 1000ms var(--ease-smooth-out); }
.bar.on { transform: scaleX(1); }
.bar.over { fill: var(--e-field); }
.n { font-size: 17.5px; font-weight: 700; fill: var(--ink); }
.v { font-size: 24px; font-weight: 700; fill: var(--ink); }
.v.in { fill: var(--paper); }
@media (prefers-reduced-motion: reduce) { .bar { transition: none; } }
</style>

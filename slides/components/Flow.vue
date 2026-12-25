<script setup lang="ts">
// One path in an SVG figure with dots that move along it. When the figure stands still (print, reduced
// motion, paused) an arrow head at the middle of the path shows the direction instead.
const props = withDefaults(defineProps<{
  d: string
  color?: string
  dots?: number
  dur?: number      // seconds for one passage
  r?: number
  width?: number
  line?: boolean
  still?: boolean
  dash?: string
}>(), { color: 'var(--ink)', dots: 5, dur: 4, r: 4, width: 3, line: true, still: false })
const id = `f${Math.random().toString(36).slice(2, 9)}`
</script>

<template>
  <g>
    <defs>
      <marker :id="id" viewBox="0 0 10 10" refX="6" refY="5" markerUnits="userSpaceOnUse" :markerWidth="9 + width * 1.8" :markerHeight="9 + width * 1.8" orient="auto">
        <path d="M0 0L10 5L0 10z" :fill="color" />
      </marker>
    </defs>
    <path v-if="line" :d="d" fill="none" :stroke="color" :stroke-width="width" :stroke-opacity="still ? 1 : 0.42" :stroke-dasharray="dash" stroke-linecap="round" stroke-linejoin="round" :marker-end="still ? `url(#${id})` : undefined" />
    <template v-if="!still">
      <circle v-for="i in dots" :key="i" :r="r" :fill="color">
        <animateMotion :path="d" :dur="`${dur}s`" :begin="`${-(i - 1) * dur / dots}s`" repeatCount="indefinite" />
      </circle>
    </template>
  </g>
</template>

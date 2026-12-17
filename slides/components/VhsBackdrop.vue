<script setup lang="ts">
// Public-access VHS backdrop for the cover, section and end slides (skin: vhs).
// Everything here is background: teal-to-magenta sky, banded sun, a magenta
// grid floor, tape blotches, a tracking-error band, scanlines, film grain and
// the on-screen display (PLAY, SP, channel, timecode). Text sits above it on
// flat panels. Nothing moves, so it is safe on a projector and in the PDF.
import { computed } from 'vue'
import { configs, useNav } from '@slidev/client'

const props = withDefaults(defineProps<{ sun?: boolean, grid?: boolean }>(), { sun: true, grid: true })
const { currentPage } = useNav()

// "ENG3023 · Lecture 6" -> CH 06, "ENG3023 · Tutorial 1" -> CH T1
const channel = computed(() => {
  const tag: string = (configs as any).lectureTag ?? ''
  const m = tag.match(/(Lecture|Tutorial)\s*(\d+)/i)
  if (!m) return 'CH 03'
  return m[1].toLowerCase() === 'tutorial' ? `CH T${m[2]}` : `CH ${m[2].padStart(2, '0')}`
})
const timecode = computed(() => {
  const n = Number(currentPage.value) || 1
  const pad = (v: number) => String(v).padStart(2, '0')
  return `00:${pad(n)}:${pad((n * 17) % 60)}:${pad((n * 7) % 30)}`
})

const hz = 430
const gridLines = (() => {
  const v = Array.from({ length: 25 }, (_, k) => k - 12).map(i => ({ x1: 640 + i * 40, y1: hz, x2: 640 + i * 260, y2: 720 }))
  const h = Array.from({ length: 9 }, (_, k) => hz + 290 * (k / 8) ** 1.8).map(y => ({ x1: 0, y1: y, x2: 1280, y2: y }))
  return [...v, ...h]
})()
</script>

<template>
  <div class="vhs-bd" aria-hidden="true">
    <svg class="vhs-sky" viewBox="0 0 1280 720" preserveAspectRatio="none">
      <defs>
        <linearGradient id="vhs-sky" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#0B7F86" /><stop offset=".55" stop-color="#1A5F8F" /><stop offset="1" stop-color="#9C1474" />
        </linearGradient>
        <filter id="vhs-blotch"><feTurbulence type="fractalNoise" baseFrequency=".012 .2" numOctaves="2" seed="3" /><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.4 -.75" /></filter>
      </defs>
      <rect width="1280" height="720" fill="url(#vhs-sky)" />
      <g v-if="props.sun" transform="translate(1040 120)">
        <circle r="120" fill="#F2C230" opacity=".9" />
        <rect x="-130" y="20" width="260" height="10" fill="#1A5F8F" />
        <rect x="-130" y="48" width="260" height="14" fill="#1A5F8F" />
        <rect x="-130" y="80" width="260" height="20" fill="#1A5F8F" />
      </g>
      <g v-if="props.grid" stroke="#FF3FB0" stroke-width="2" opacity=".7">
        <line v-for="(l, i) in gridLines" :key="i" v-bind="l" />
      </g>
      <rect width="1280" height="720" filter="url(#vhs-blotch)" opacity=".35" />
      <rect y="636" width="1280" height="16" fill="#fff" opacity=".18" />
      <rect y="646" width="1280" height="3" fill="#fff" opacity=".45" />
    </svg>
    <div class="vhs-scan" />
    <div class="vhs-osd tl">PLAY ▶</div>
    <div class="vhs-osd tr">SP</div>
    <div class="vhs-osd bl">{{ channel }} &nbsp; ENG3023</div>
    <div class="vhs-osd br">{{ timecode }}</div>
  </div>
</template>

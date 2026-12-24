<script setup lang="ts">
// A short, silent 3D clip (rendered in Blender, notebooks/blender/clip_*.py) shown in place of
// a figure. It loops while its slide is on screen and pauses when the presenter moves on.
// The exported PDF shows the poster still (same name, .webp). Usage:
//   <Loop3D src="videos3d/lecture2/gauss-law.mp4" alt="..." :height="320" />
import { computed, ref, watch } from 'vue'
import { useIsSlideActive, useNav } from '@slidev/client'
import { asset } from '../utils/asset'

const props = withDefaults(defineProps<{ src: string, alt: string, height?: number }>(), { height: 320 })
const { isPrintMode } = useNav()
const isActive = useIsSlideActive()
const el = ref<HTMLVideoElement | null>(null)
const url = computed(() => asset(props.src))
const poster = computed(() => asset(props.src.replace(/\.mp4$/, '.webp')))

// WCAG 2.2.2: a clip that loops for more than five seconds needs a pause control, and must
// not start by itself for people who asked their system for reduced motion.
const reduced = typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches
const wanted = ref(!reduced)
function toggle(e: MouseEvent) {
  // After a mouse click, hand the keyboard back to the deck (Slidev ignores shortcuts while a button has focus).
  if (e.detail > 0) (e.currentTarget as HTMLElement).blur()
  wanted.value = !wanted.value
  wanted.value ? el.value?.play().catch(() => {}) : el.value?.pause()
}

watch(isActive, (active) => {
  if (!el.value) return
  if (active && wanted.value) el.value.play().catch(() => {})
  else el.value.pause()
}, { flush: 'post' })
</script>

<template>
  <img v-if="isPrintMode" :src="poster" :alt="alt" class="loop3d" :style="{ height: `${height}px` }">
  <div v-else class="loop3d-box">
  <video
    ref="el"
    class="loop3d"
    :src="url"
    :poster="poster"
    :style="{ height: `${height}px` }"
    :autoplay="isActive && wanted"
    loop
    muted
    playsinline
    preload="metadata"
    :aria-label="alt"
  />
  <button type="button" class="loop3d-btn" :aria-label="wanted ? 'Pause animation' : 'Play animation'" @click.stop="toggle">{{ wanted ? 'Pause' : 'Play' }}</button>
  </div>
</template>

<style scoped>
.loop3d {
  display: block; max-width: 100%; margin: 0 auto; object-fit: contain; background: var(--plate);
  border-radius: 6px; box-shadow: 0 0 0 1px rgb(var(--ink-rgb) / 16%), 0 8px 24px rgb(var(--ink-rgb) / 10%);
}
.loop3d-box { position: relative; }
.loop3d-btn {
  position: absolute; right: 0; bottom: 0; padding: 4px 10px; border: 1px solid currentColor; border-radius: 4px;
  background: var(--paper); color: var(--ink); font: inherit; font-size: 12px; font-weight: 600; cursor: pointer;
}
.loop3d-btn:focus-visible { outline: 3px solid var(--sky); outline-offset: 2px; }
</style>

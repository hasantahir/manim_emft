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
  <button type="button" class="loop3d-btn" :aria-label="wanted ? 'Pause animation' : 'Play animation'" @click.stop="toggle"><svg viewBox="0 0 16 16" aria-hidden="true"><path v-if="wanted" d="M5 3h2.2v10H5zM8.8 3H11v10H8.8z" /><path v-else d="M5 2.8 13 8l-8 5.2z" /></svg></button>
  </div>
</template>

<style scoped>
.loop3d {
  display: block; max-width: 100%; margin: 0 auto; object-fit: contain; background: var(--plate);
  border-radius: 18px; box-shadow: 0 0 0 1px rgb(var(--ink-rgb) / 10%), 0 18px 44px rgb(1 20 81 / 13%);
}
.loop3d-box { position: relative; }
.loop3d-btn {
  position: absolute; right: 8px; bottom: 8px; width: 28px; height: 28px; display: grid; place-items: center; padding: 0; border: 0; border-radius: 50%;
  background: color-mix(in srgb, var(--ink) 12%, var(--paper)); cursor: pointer;
}
.loop3d-btn svg { width: 14px; height: 14px; fill: var(--ink); }
.loop3d-btn:focus-visible { outline: 3px solid var(--sky); outline-offset: 2px; }
</style>

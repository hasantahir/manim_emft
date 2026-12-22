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

watch(isActive, (active) => {
  if (!el.value) return
  if (active) el.value.play().catch(() => {})
  else el.value.pause()
}, { flush: 'post' })
</script>

<template>
  <img v-if="isPrintMode" :src="poster" :alt="alt" class="loop3d" :style="{ height: `${height}px` }">
  <video
    v-else
    ref="el"
    class="loop3d"
    :src="url"
    :poster="poster"
    :style="{ height: `${height}px` }"
    :autoplay="isActive"
    loop
    muted
    playsinline
    preload="metadata"
    :aria-label="alt"
  />
</template>

<style scoped>
.loop3d {
  display: block; max-width: 100%; margin: 0 auto; object-fit: contain; background: #fff;
  border-radius: 6px; box-shadow: 0 0 0 1px rgb(9 56 103 / 16%), 0 8px 24px rgb(9 56 103 / 10%);
}
</style>

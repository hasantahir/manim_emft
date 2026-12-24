<script setup lang="ts">
// A lecture video (Manim or Blender MP4 from the manim_emft repository).
// Shows the video with its poster frame and optional WebVTT captions; in the
// exported PDF it shows the poster only. If the MP4 is missing on disk, it
// keeps the poster image with a subtle note rather than hiding it behind an
// empty placeholder; only when neither MP4 nor poster exists does it draw a
// dashed placeholder frame.
import { computed, ref, watch } from 'vue'
import { useIsSlideActive, useNav } from '@slidev/client'
import { asset, videoAsset } from '../utils/asset'

const props = withDefaults(defineProps<{
  src?: string
  poster?: string
  captions?: string
  title: string
  placeholder?: boolean
  autoplay?: boolean
  loop?: boolean
  width?: string
}>(), { placeholder: false, autoplay: false, loop: false, width: '100%' })

const { isPrintMode } = useNav()
const isActive = useIsSlideActive()
const videoEl = ref<HTMLVideoElement | null>(null)
const failed = ref(false)

const srcUrl = computed(() => videoAsset(props.src))
const posterUrl = computed(() => asset(props.poster))
const captionsUrl = computed(() => asset(props.captions))

watch(srcUrl, () => {
  failed.value = false
})

// Pause playback whenever the presenter leaves the slide. A short silent loop (loop: true,
// such as the Blender 3D clips) starts by itself when its slide is shown.
watch(isActive, (active) => {
  if (!active && videoEl.value && !videoEl.value.paused) {
    videoEl.value.pause()
  }
  if (active && props.loop && videoEl.value) {
    videoEl.value.play().catch(() => {})
  }
}, { flush: 'post' })
</script>

<template>
  <div class="vid" :style="{ width }">
    <template v-if="!placeholder && !failed && srcUrl">
      <img v-if="isPrintMode && posterUrl" :src="posterUrl" :alt="`Still from the video: ${title}`" class="vid-media">
      <video
        v-else
        ref="videoEl"
        class="vid-media"
        :src="srcUrl"
        :poster="posterUrl"
        controls
        preload="metadata"
        playsinline
        :autoplay="autoplay || (loop && isActive)"
        :loop="loop"
        :muted="loop"
        :aria-label="`Video: ${title}`"
        @error="failed = true"
      >
        <track v-if="captionsUrl" kind="captions" :src="captionsUrl" srclang="en" label="Captions">
      </video>
    </template>
    <div v-else-if="posterUrl" class="vid-fallback" role="img" :aria-label="`Still from the video: ${title}`">
      <img :src="posterUrl" :alt="`Still from the video: ${title}`" class="vid-media">
      <div class="vid-badge" aria-hidden="true">
        <span>▶ Video available in lecture / Moodle</span>
      </div>
    </div>
    <div v-else class="vid-ph" role="img" :aria-label="`Video placeholder: ${title}`">
      <div class="vid-play" aria-hidden="true" />
      <div class="vid-ph-title">{{ title }}</div>
      <div class="vid-ph-file">{{ src ? src.split('/').pop() : 'video to come' }}</div>
    </div>
    <div v-if="$slots.default" class="vid-cap"><slot /></div>
  </div>
</template>

<style scoped>
.vid { margin: 0; }
.vid-media {
  display: block;
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: contain;
  background: var(--plate);
  border-radius: 6px;
  box-shadow: 0 0 0 1px rgb(var(--ink-rgb) / 16%), 0 8px 24px rgb(var(--ink-rgb) / 10%);
}
.vid-fallback {
  position: relative;
  width: 100%;
}
.vid-badge {
  /* Below the still, never on it: Manim frames carry captions along the bottom. */
  margin-top: 6px;
  text-align: right;
  color: var(--ink-muted);
  font-size: 11.5px;
  font-weight: 600;
  letter-spacing: 0.02em;
}
.vid-ph {
  width: 100%;
  aspect-ratio: 16 / 9;
  border: 2px dashed rgb(var(--ink-rgb) / 45%);
  border-radius: 6px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 10px;
  background: rgb(255 255 255 / 55%);
}
.vid-play {
  width: 0;
  height: 0;
  border-left: 34px solid rgb(var(--ink-rgb) / 70%);
  border-top: 21px solid transparent;
  border-bottom: 21px solid transparent;
  margin-left: 8px;
}
.vid-ph-title { font-size: 1.05rem; font-weight: 700; color: var(--ink); text-align: center; padding: 0 1rem; }
.vid-ph-file { font-family: 'JetBrains Mono', monospace; font-size: 12px; color: rgb(var(--ink-rgb) / 80%); }
.vid-cap { margin-top: 0.5rem; font-size: 0.95rem; color: var(--ink); line-height: 1.4; }
</style>

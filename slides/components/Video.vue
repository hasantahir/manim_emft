<script setup lang="ts">
// A lecture video (Manim or Blender MP4 from the manim_emft repository).
// Shows the video with its poster frame; in the PDF it shows the poster only.
// If the file is missing, or `placeholder` is set, it draws a placeholder frame
// with the title and the file name, so a slide can be written before its video.
import { ref } from 'vue'
import { useNav } from '@slidev/client'

const props = withDefaults(defineProps<{
  src?: string
  poster?: string
  title: string
  placeholder?: boolean
  autoplay?: boolean
  width?: string
}>(), { placeholder: false, autoplay: false, width: '100%' })

const { isPrintMode } = useNav()
const failed = ref(false)
</script>

<template>
  <figure class="vid" :style="{ width }">
    <template v-if="!placeholder && !failed && src">
      <img v-if="isPrintMode && poster" :src="poster" :alt="`Still from the video: ${title}`" class="vid-media">
      <video
        v-else
        class="vid-media"
        :src="src"
        :poster="poster"
        controls
        preload="metadata"
        playsinline
        :autoplay="autoplay"
        :aria-label="`Video: ${title}`"
        @error="failed = true"
      />
    </template>
    <div v-else class="vid-ph" role="img" :aria-label="`Video placeholder: ${title}`">
      <div class="vid-play" aria-hidden="true" />
      <div class="vid-ph-title">{{ title }}</div>
      <div class="vid-ph-file">{{ src ? src.split('/').pop() : 'video to come' }}</div>
    </div>
    <figcaption v-if="$slots.default" class="vid-cap"><slot /></figcaption>
  </figure>
</template>

<style scoped>
.vid { margin: 0; }
.vid-media {
  display: block;
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: contain;
  background: #fff;
  border-radius: 6px;
  box-shadow: 0 0 0 1px rgb(9 56 103 / 16%), 0 8px 24px rgb(9 56 103 / 10%);
}
.vid-ph {
  width: 100%;
  aspect-ratio: 16 / 9;
  border: 2px dashed rgb(9 56 103 / 45%);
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
  border-left: 34px solid rgb(9 56 103 / 70%);
  border-top: 21px solid transparent;
  border-bottom: 21px solid transparent;
  margin-left: 8px;
}
.vid-ph-title { font-size: 1.05rem; font-weight: 700; color: #093867; text-align: center; padding: 0 1rem; }
.vid-ph-file { font-family: 'JetBrains Mono', monospace; font-size: 12px; color: rgb(9 56 103 / 80%); }
.vid-cap { margin-top: 0.5rem; font-size: 0.95rem; color: #093867; line-height: 1.4; }
</style>

<script setup lang="ts">
// A video slide: the default slot holds the eyebrow and the title; the video
// fills the left column and the `::right::` slot holds the idea, the learning
// outcome and a key equation. Frontmatter: video (path under public/), and
// optionally vtitle (accessible name), wide (video column share, default 1.6) and loop
// (a short silent clip that plays on a loop as soon as the slide is shown).
// Poster and WebVTT captions are taken from posters/ and captions/ next to the video.
import { computed } from 'vue'
import Video from '../components/Video.vue'

const props = defineProps<{ video?: string, vtitle?: string, wide?: number | string, loop?: boolean }>()
const poster = computed(() => props.video?.replace(/\/([^/]+)\.mp4$/, '/posters/$1.jpg'))
const captions = computed(() => props.video?.replace(/\/([^/]+)\.mp4$/, '/captions/$1.vtt'))
const cols = computed(() => `${props.wide ?? 1.6}fr 1fr`)
</script>

<template>
  <div class="slidev-layout default video-layout">
    <slot />
    <div class="vl-grid" :style="{ gridTemplateColumns: cols }">
      <Video :src="video" :poster="poster" :captions="captions" :title="vtitle ?? 'lecture video'" :loop="loop" />
      <div class="vl-right"><slot name="right" /></div>
    </div>
  </div>
</template>

<style scoped>
.vl-grid { display: grid; gap: 2rem; align-items: center; margin-top: 1rem; }
.vl-right :deep(p) { font-size: 1.05rem; line-height: 1.45; margin: 0.25rem 0 0.6rem; }
.vl-right :deep(.label) { margin-top: 0.4rem; }
.vl-right :deep(.katex-display) { margin: 0.5rem 0; }
</style>

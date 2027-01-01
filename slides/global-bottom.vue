<script setup lang="ts">
import { computed, watchEffect } from 'vue'
import { configs, useNav } from '@slidev/client'
import GlowLayer from './components/GlowLayer.vue'

// Content slides have the slide number in the corner and nothing else round the content.
// Slides opt out with `chrome: false` and choose a background glow with
// `glow: left | center | right`. The filter below turns white-background clips
// into University Blue ones in dark mode without changing which colours mean E and H.
const { currentSlideRoute, currentPage, total, isPrintMode } = useNav()

const fm = computed<Record<string, any>>(() => currentSlideRoute.value?.meta?.slide?.frontmatter ?? {})
const showChrome = computed(() => fm.value.chrome !== false)
// Course block, read by style.css: it sets the colour of the glow and of the accents.
if (typeof document !== 'undefined') {
  document.documentElement.dataset.block = String((configs as any).block ?? '')
  document.documentElement.dataset.text = String((configs as any).text ?? '')   // `text: large` for rebuilt decks
}
if (typeof document !== 'undefined') watchEffect(() => document.documentElement.toggleAttribute('data-still', isPrintMode.value))   // final states only
</script>

<template>
  <svg width="0" height="0" style="position:absolute" aria-hidden="true">
    <filter id="uog-dark" color-interpolation-filters="sRGB">
      <feColorMatrix type="matrix" values="0.5717 -1.4244 -0.1434 0 1.0000  -0.3926 -0.3963 -0.1327 0 1.0000  -0.2907 -0.9758 0.5841 0 1.0000  0 0 0 1 0" />
    </filter>
    <!-- White becomes transparent, so a clip or a still stands directly on the page and not on a white panel. -->
    <filter id="no-white" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
      <feColorMatrix type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  -4 -4 -4 0 12" result="cut" />
      <feComposite in="cut" in2="SourceAlpha" operator="in" />
    </filter>
  </svg>
  <Transition name="chrome">
    <GlowLayer v-if="showChrome" />
  </Transition>
  <Transition name="chrome">
    <div v-if="showChrome" class="lec-page" aria-hidden="true">{{ currentPage }} / {{ total }}</div>
  </Transition>
</template>

<style scoped>
.lec-page {
  position: absolute;
  right: 3.2rem;
  bottom: 14px;
  font-size: 11.5px;
  font-weight: 600;
  color: rgb(var(--ink-rgb) / 80%);
  pointer-events: none;
}

.chrome-enter-active,
.chrome-leave-active {
  transition: opacity 400ms cubic-bezier(0.22, 1, 0.36, 1);
}

.chrome-enter-from,
.chrome-leave-to {
  opacity: 0;
}
</style>

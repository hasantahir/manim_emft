<script setup lang="ts">
import { computed, watchEffect } from 'vue'
import { configs, useNav } from '@slidev/client'
import GlowLayer from './components/GlowLayer.vue'
import VhsGrain from './components/VhsGrain.vue'
import { isVhs } from './utils/skin'

// Footer for content slides: a thin gradient bar, the lecture tag, a four-step
// map of the lecture that lights the current part, and the slide number.
// Slides opt out with `chrome: false` and choose a background glow with
// `glow: left | center | right`. The filter below turns white-background clips
// into University Blue ones in dark mode without changing which colours mean E and H.
const { currentSlideRoute, currentPage, total, isPrintMode } = useNav()

const fm = computed<Record<string, any>>(() => currentSlideRoute.value?.meta?.slide?.frontmatter ?? {})
const showChrome = computed(() => fm.value.chrome !== false)
const part = computed<number>(() => Number(fm.value.part ?? 0))

// The lecture tag and the part names come from the deck's headmatter:
//   lectureTag: 'ENG3023 · Lecture 1'
//   parts: [Course, What Is EMC, Coupling, Spectra]
const parts = computed<string[]>(() => (configs as any).parts ?? [])
// Course block, read by style.css: it sets the colour of the glow and of the accents.
if (typeof document !== 'undefined') {
  document.documentElement.dataset.block = String((configs as any).block ?? '')
  document.documentElement.dataset.text = String((configs as any).text ?? '')   // `text: large` for rebuilt decks
}
if (typeof document !== 'undefined') watchEffect(() => document.documentElement.toggleAttribute('data-still', isPrintMode.value))   // final states only
const tag = computed<string>(() => (configs as any).lectureTag ?? '')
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
    <GlowLayer v-if="showChrome && !isVhs" />
  </Transition>
  <Transition name="chrome">
    <div v-if="showChrome && isVhs" class="vhs-content-bg" aria-hidden="true">
      <VhsGrain light />
    </div>
  </Transition>
  <div class="lec-chrome" aria-hidden="true">
    <Transition name="chrome">
      <div v-if="showChrome" class="lec-footer">
        <div class="lec-tag">{{ tag }}</div>
        <div v-if="part" class="lec-map">
          <span v-for="(p, i) in parts" :key="p" class="lec-step" :class="{ on: part === i + 1, done: part > i + 1 }">
            <i>{{ i + 1 }}</i>{{ p }}
          </span>
        </div>
        <div class="lec-page">{{ currentPage }} / {{ total }}</div>
      </div>
    </Transition>
    <div v-if="showChrome" class="lec-bar" />
  </div>
</template>

<style scoped>
.lec-chrome {
  position: absolute;
  inset: 0;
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

.lec-footer {
  position: absolute;
  left: 3.2rem;
  right: 3.2rem;
  bottom: 14px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 11.5px;
  font-weight: 600;
  color: rgb(var(--ink-rgb) / 80%);
}

.lec-badge {
  display: inline-block;
  margin-left: 12px;
  padding: 1px 9px;
  border-radius: 999px;
  font-size: 10.5px;
  font-weight: 700;
  letter-spacing: 0.01em;
  color: var(--ink);
}

.lec-badge.ass { background: #CFE5E5; border: 1.5px solid var(--accent-text); }
.lec-badge.pre { background: #F6E3B4; border: 1.5px dashed #8A6410; }

.lec-map {
  display: flex;
  gap: 14px;
}

.lec-step {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  color: rgb(var(--ink-rgb) / 80%);
  transition: color 300ms ease;
}

.lec-step i {
  font-style: normal;
  width: 16px;
  height: 16px;
  border-radius: 50%;
  border: 1.5px solid currentColor;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 9.5px;
  font-weight: 700;
}

.lec-step.done {
  color: rgb(var(--ink-rgb) / 80%);
}

.lec-step.on {
  color: var(--ink);
}

.lec-step.on i {
  background: var(--ink);
  color: var(--paper);
  border-color: var(--ink);
}

.lec-bar {
  position: absolute;
  inset: auto 0 0 0;
  height: 4px;
  background: var(--footer);
}
</style>

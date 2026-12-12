<script setup lang="ts">
// The EMC explorer (public/tools/emc-explorer.html) embedded live in a slide.
// `tab` picks the calculator, `q` presets controls by id (e.g. "s-t=675&s-f=556").
// The page is laid out at 1240 px and scaled to fit, so it keeps its desktop layout.
import { computed } from 'vue'

const props = withDefaults(defineProps<{
  tab: 'shielding' | 'smith' | 'antenna' | 'link'
  q?: string
  w?: number
  h?: number
}>(), { q: '', w: 880, h: 330 })

const base = `${import.meta.env.BASE_URL}tools/emc-explorer.html`
const s = computed(() => props.w / 1240)
const src = computed(() => `${base}?embed${props.q ? `&${props.q}` : ''}#${props.tab}`)
const full = computed(() => `${base}${props.q ? `?${props.q}` : ''}#${props.tab}`)
</script>

<template>
  <div class="ex" :style="{ width: `${w}px`, height: `${h}px` }">
    <iframe
      :src="src"
      :title="`EMC explorer, ${tab} calculator`"
      :style="{ width: '1240px', height: `${h / s}px`, transform: `scale(${s})` }"
    />
  </div>
  <a class="ex-link" :href="full" target="_blank" rel="noopener">Open full screen ↗</a>
</template>

<style scoped>
.ex {
  overflow: hidden;
  border: 1px solid #d9dfe8;
  border-radius: 12px;
  background: #fffcee;
}

.ex iframe {
  border: 0;
  transform-origin: 0 0;
  display: block;
}

.ex-link {
  display: inline-block;
  margin-top: 6px;
  font-size: 0.8rem;
  font-weight: 600;
  color: #19595b;
  border-bottom: none;
}
</style>

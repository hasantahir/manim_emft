<script setup lang="ts">
// A live marimo notebook embedded in a slide. Python runs in the browser
// (WebAssembly), so the controls work without a server.
//   <Notebook name="l5_lossy_wave" title="Plane wave in a lossy medium" />
//   <Notebook name="l8_smith_match" params="R=60&X=30" title="..." />
// The page comes from public/notebooks/<name>.html (built by notebooks/build.sh)
// and is opened with ?embed for the compact view. The iframe is created when
// the slide is mounted (one slide ahead if the deck preloads) and kept, so the
// controls keep their state; Python then starts in 10 to 20 s, faster once the
// browser has cached it. Until it is ready, and in the PDF export, the
// still image public/notebooks/posters/<name>.png (or <poster>.png) is shown instead.
// PageUp/PageDown (presentation clickers) and Escape still drive the deck while
// the notebook has focus.
import { computed, onBeforeUnmount, ref, watch } from 'vue'
import { useNav, useSlideContext } from '@slidev/client'
import { asset, offline } from '../utils/asset'

const props = withDefaults(defineProps<{
  name: string
  title: string
  params?: string
  poster?: string
  height?: number
}>(), { params: '', height: 400 })

const { isPrintMode, currentPage, next, prev } = useNav()
const { $page } = useSlideContext()

// The course site keeps one copy of the notebooks for all decks (scripts/build-site.sh sets
// VITE_NOTEBOOK_BASE to ../notebooks/); a deck built or served on its own uses public/notebooks/.
const page = (query: string) => {
  const base = import.meta.env.VITE_NOTEBOOK_BASE || asset('notebooks/')
  return `${base}${props.name}.html${query}`
}
const src = computed(() => page(`?embed${props.params ? `&${props.params}` : ''}`))
const fullSrc = computed(() => page(props.params ? `?${props.params}` : ''))
const poster = computed(() => asset(`notebooks/posters/${props.poster ?? props.name}.png`))

const mounted = ref(false)
const ready = ref(false)
const missing = ref(!!offline)      // the offline copy has only the still image: Python comes from the internet
const frame = ref<HTMLIFrameElement | null>(null)
const status = computed(() => offline ? 'The live notebook needs the internet: open it on Moodle'
  : missing.value ? 'Live notebook not built: run notebooks/build.sh' : 'Starting Python in the browser…')
let timer: ReturnType<typeof setInterval> | undefined

watch(
  () => currentPage.value >= $page.value - 1,
  (near) => { if (near && !isPrintMode.value) mounted.value = true },
  { immediate: true },
)

function onKey(e: KeyboardEvent) {
  if (e.key === 'PageDown') { e.preventDefault(); next() }
  else if (e.key === 'PageUp') { e.preventDefault(); prev() }
  else if (e.key === 'Escape') { (frame.value?.contentWindow?.document.activeElement as HTMLElement | null)?.blur(); frame.value?.blur(); window.focus() }
}

function onLoad() {
  const win = frame.value?.contentWindow
  if (!win) return
  try {
    win.addEventListener('keydown', onKey)
    // notebooks/build.sh has not been run: keep the still image.
    if (!win.document.querySelector('marimo-code')) { missing.value = true; return }
  } catch { /* cross-origin host: keys stay in the notebook */ }
  let tries = 0
  clearInterval(timer)
  timer = setInterval(() => {
    tries++
    try {
      const doc = win.document
      // Ready once the slide view (controls, plot and readouts) has rendered.
      if (doc.querySelector('marimo-slider, marimo-dropdown') && doc.querySelector('marimo-mime-renderer, marimo-stat, img[src*="public/"]')) {
        clearInterval(timer)
        setTimeout(() => { ready.value = true }, 400)
      }
    } catch { ready.value = true; clearInterval(timer) }
    if (tries > 240) { ready.value = true; clearInterval(timer) }
  }, 250)
}

onBeforeUnmount(() => clearInterval(timer))
</script>

<template>
  <div class="nb" :style="{ height: `${height}px` }">
    <img v-if="isPrintMode" :src="poster" :alt="`Interactive notebook: ${title}`" class="nb-poster">
    <template v-else>
      <img :src="poster" :alt="missing ? `Interactive notebook: ${title}` : ''" :aria-hidden="!missing" class="nb-poster nb-under" :class="{ gone: ready, still: missing }">
      <div v-if="!ready" class="nb-status" aria-live="polite">{{ status }}</div>
      <iframe
        v-if="mounted && !missing"
        ref="frame"
        :src="src"
        :title="`Interactive notebook: ${title}`"
        class="nb-frame"
        :class="{ shown: ready }"
        allow="fullscreen"
        @load="onLoad"
      />
    </template>
    <a v-if="!isPrintMode && !offline" :href="fullSrc" target="_blank" rel="noopener" class="nb-open">open full notebook ↗</a>
  </div>
</template>

<style scoped>
.nb {
  position: relative;
  width: 100%;
  margin-top: 0.4rem;
}
.nb-poster,
.nb-frame {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  border: 0;
  object-fit: contain;
  object-position: left top;
  background: var(--plate);
}
.nb-under { transition: opacity 0.4s ease; opacity: 0.45; }
.nb-under.gone { opacity: 0; }
.nb-under.still { opacity: 1; }
.nb-frame { opacity: 0; transition: opacity 0.4s ease; }
.nb-frame.shown { opacity: 1; }
.nb-status {
  position: absolute;
  left: 50%;
  top: 45%;
  transform: translate(-50%, -50%);
  padding: 0.35rem 0.9rem;
  border-radius: 999px;
  background: var(--surface);
  color: var(--ink);
  font-size: 0.85rem;
  font-weight: 600;
}
.nb-open {
  position: absolute;
  right: 0;
  top: -1.3rem;
  font-size: 11px;
  font-weight: 600;
  color: var(--ink-muted, #5b6b7c);
  text-decoration: none;
  border: 0 !important;
}
</style>

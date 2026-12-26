// The life of a live 3D picture (FieldProbe.vue, LoopToPoint.vue, LiveFigure.vue).
//   Phones have little graphics memory, and a browser that runs out of it shows an empty white box. So only the
//   open slide has a WebGL canvas: it is made when the slide opens and removed after the slide closes. Until the first
//   frame is drawn, after a loss of the graphics memory, and without WebGL, the still image of the same state shows.
import { useDarkMode, useIsSlideActive, useNav } from '@slidev/client'
import { nextTick, onMounted, onUnmounted, ref, watch } from 'vue'
import type { Stage } from './field3d'

export function useLiveStage(hooks: { build: (canvas: HTMLCanvasElement, light: boolean) => Promise<Stage>, ready: (s: Stage) => void, resize: (s: Stage) => void, stop: () => void }) {
  const active = useIsSlideActive()
  const { isPrintMode } = useNav()
  const { isDark } = useDarkMode()
  const canvas = ref<HTMLCanvasElement | null>(null)
  const on = ref(false)            // the canvas exists
  const live = ref(false)          // and shows a picture
  let stage: Stage | null = null, turn = 0, losses = 0, timer: ReturnType<typeof setTimeout> | undefined, size: ResizeObserver | null = null

  async function start() {
    clearTimeout(timer)
    if (isPrintMode.value || on.value || !active.value || losses > 2) return
    const mine = ++turn
    on.value = true
    await nextTick()
    const el = canvas.value
    if (mine !== turn || !el) return
    let s: Stage
    try { s = await hooks.build(el, losses > 0) }
    catch { if (mine === turn) { losses++; on.value = false } return }
    if (mine !== turn) { s.dispose(); return }
    stage = s
    el.addEventListener('webglcontextlost', () => lost(s))
    // The slide can be hidden when the canvas is made, and then the canvas has no size yet.
    size = new ResizeObserver(resize)
    size.observe(el)
    hooks.ready(s)
    s.render()
    if (s.renderer.getContext().isContextLost()) lost(s)
    else live.value = true
  }
  function stop() {
    clearTimeout(timer)
    turn++
    hooks.stop()
    size?.disconnect()
    const s = stage
    stage = null
    live.value = on.value = false
    nextTick(() => s?.dispose())      // first the canvas leaves the page, then its memory is released
  }
  function lost(s: Stage) {
    if (stage !== s) return
    losses++
    stop()
    timer = setTimeout(start, 500)    // again, with a smaller picture
  }
  function resize() { if (stage) { stage.frame(); hooks.resize(stage) } }
  function seen() { if (!document.hidden) { losses = 0; start() } }

  onMounted(() => { start(); window.addEventListener('resize', resize); document.addEventListener('visibilitychange', seen) })
  onUnmounted(() => { stop(); window.removeEventListener('resize', resize); document.removeEventListener('visibilitychange', seen) })
  watch(active, (a) => { clearTimeout(timer); if (a) { losses = 0; start() } else timer = setTimeout(stop, 700) }, { flush: 'post' })
  watch(isDark, () => { stop(); nextTick(start) }, { flush: 'post' })
  return { canvas, on, live, active, isDark, isPrintMode, stage: () => stage }
}

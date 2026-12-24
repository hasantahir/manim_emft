// Motion for figures that move for as long as the slide is open.
// They run only on the active slide, stand still for people who asked their system for reduced
// motion, and can be paused (WCAG 2.2.2). In print the figures show arrows instead of moving dots.
import { useIsSlideActive, useNav } from '@slidev/client'
import { computed, onMounted, onUnmounted, ref, watch } from 'vue'
import type { Ref } from 'vue'

export function useMotion(svg: Ref<SVGSVGElement | null>) {
  const active = useIsSlideActive()
  const { isPrintMode } = useNav()
  const wanted = ref(true)
  const still = computed(() => isPrintMode.value || !wanted.value)
  const apply = () => (active.value && !still.value) ? svg.value?.unpauseAnimations() : svg.value?.pauseAnimations()
  onMounted(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) wanted.value = false
    apply()
  })
  watch([active, still], apply, { flush: 'post' })
  function toggle(e: MouseEvent) {
    // After a mouse click, hand the keyboard back to the deck.
    if (e.detail > 0) (e.currentTarget as HTMLElement).blur()
    wanted.value = !wanted.value
  }
  return { wanted, still, toggle, isPrintMode }
}

// A clock in seconds for figures that are drawn from a formula. It runs only on the active slide and
// stands at `at` in print, for reduced motion and before the figure is started.
export function useClock(at = 0) {
  const active = useIsSlideActive()
  const { isPrintMode } = useNav()
  const wanted = ref(true)
  const t = ref(at)
  let raf = 0
  const still = computed(() => isPrintMode.value || !wanted.value)
  const run = () => {
    cancelAnimationFrame(raf)
    if (!active.value || still.value) return
    let last = performance.now()
    const step = (now: number) => { t.value += Math.max(0, Math.min(0.1, (now - last) / 1000)); last = now; raf = requestAnimationFrame(step) }
    raf = requestAnimationFrame(step)
  }
  onMounted(() => { if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) wanted.value = false; run() })
  onUnmounted(() => cancelAnimationFrame(raf))
  watch([active, still], run, { flush: 'post' })
  function toggle(e: MouseEvent) { if (e.detail > 0) (e.currentTarget as HTMLElement).blur(); wanted.value = !wanted.value }
  return { t, wanted, still, toggle, isPrintMode }
}

// A number that glides to its target whenever the target changes. It jumps in print and for reduced motion.
export function useTween(target: () => number, ms = 1100) {
  const { isPrintMode } = useNav()
  const v = ref(target())
  let raf = 0
  watch(target, (to) => {
    cancelAnimationFrame(raf)
    if (isPrintMode.value || window.matchMedia('(prefers-reduced-motion: reduce)').matches) { v.value = to; return }
    const from = v.value, t0 = performance.now()
    const step = (now: number) => {
      const p = Math.max(0, Math.min(1, (now - t0) / ms)) // the first frame can carry a time before t0
      v.value = from + (to - from) * (1 - (1 - p) ** 3)
      if (p < 1) raf = requestAnimationFrame(step)
    }
    raf = requestAnimationFrame(step)
  })
  onUnmounted(() => cancelAnimationFrame(raf))
  return v
}

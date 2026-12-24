// Motion for figures that move for as long as the slide is open.
// They run only on the active slide, stand still for people who asked their system for reduced
// motion, and can be paused (WCAG 2.2.2). In print the figures show arrows instead of moving dots.
import { useIsSlideActive, useNav } from '@slidev/client'
import { computed, onMounted, ref, watch } from 'vue'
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

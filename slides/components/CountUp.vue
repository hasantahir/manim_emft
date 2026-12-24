<script setup lang="ts">
// A headline number that counts up once when its slide opens (or when `on` turns true).
import { useIsSlideActive, useNav } from '@slidev/client'
import { computed, onUnmounted, ref, watch } from 'vue'
const props = withDefaults(defineProps<{ value: number, on?: boolean, ms?: number, digits?: number }>(), { on: true, ms: 1100, digits: 0 })
const active = useIsSlideActive()
const { isPrintMode } = useNav()
const shown = ref(props.value)
let raf = 0
watch([active, () => props.on], ([a, on]) => {
  cancelAnimationFrame(raf)
  if (!a || !on || isPrintMode.value || window.matchMedia('(prefers-reduced-motion: reduce)').matches) { shown.value = props.value; return }
  const t0 = performance.now()
  const step = (t: number) => { const k = Math.min(1, (t - t0) / props.ms); shown.value = props.value * (1 - (1 - k) ** 4); if (k < 1) raf = requestAnimationFrame(step) }
  shown.value = 0; raf = requestAnimationFrame(step)
}, { immediate: typeof window !== 'undefined' })
onUnmounted(() => cancelAnimationFrame(raf))
const text = computed(() => shown.value.toFixed(props.digits))
</script>

<template><span class="cu"><span class="sr">{{ value }}</span><span aria-hidden="true">{{ text }}</span></span></template>

<style scoped>
.cu { font-variant-numeric: tabular-nums; }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
</style>

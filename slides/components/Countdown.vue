<script setup lang="ts">
import { computed, onBeforeUnmount, ref } from 'vue'

// A small timer for "work in pairs" moments. Click (or press Space/Enter when
// focused) to start or pause; double-click or press R to reset.
const props = withDefaults(defineProps<{ seconds?: number, label?: string }>(), { seconds: 60, label: 'click to start' })

const left = ref(props.seconds)
const running = ref(false)
let handle: ReturnType<typeof setInterval> | undefined

function tick() {
  if (left.value <= 1) {
    left.value = 0
    stop()
    return
  }
  left.value -= 1
}

function start() {
  if (left.value <= 0) left.value = props.seconds
  running.value = true
  handle = setInterval(tick, 1000)
}

function stop() {
  running.value = false
  if (handle) clearInterval(handle)
  handle = undefined
}

function toggle() {
  running.value ? stop() : start()
}

function reset() {
  stop()
  left.value = props.seconds
}

onBeforeUnmount(stop)

const text = computed(() => {
  const m = Math.floor(left.value / 60)
  const s = left.value % 60
  return `${m}:${String(s).padStart(2, '0')}`
})
const frac = computed(() => 1 - left.value / props.seconds)
const ring = computed(() => `conic-gradient(#4DBBC6 ${frac.value * 360}deg, rgb(var(--ink-rgb) / 12%) 0)`)
const ariaLabel = computed(() => `Countdown timer ${text.value}, ${running.value ? 'running, press to pause' : 'paused, press to start'}, press R to reset`)
</script>

<template>
  <button
    type="button"
    class="cd"
    :class="{ done: left === 0, run: running }"
    :aria-label="ariaLabel"
    @click.stop="toggle"
    @dblclick.stop="reset"
    @keydown.r.stop.prevent="reset"
  >
    <span class="cd-ring" :style="{ background: ring }">
      <span class="cd-face">{{ text }}</span>
    </span>
    <span class="cd-label">{{ left === 0 ? 'time' : running ? 'running' : label }}</span>
  </button>
</template>

<style scoped>
.cd {
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  padding: 0;
  border: 0;
  background: transparent;
  font: inherit;
  cursor: pointer;
  user-select: none;
}

.cd:focus-visible {
  outline: 3px solid var(--ink);
  outline-offset: 4px;
  border-radius: 12px;
}

.cd-ring {
  width: 92px;
  height: 92px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.cd-face {
  width: 74px;
  height: 74px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--paper);
  font-family: 'JetBrains Mono', monospace;
  font-weight: 700;
  font-size: 20px;
  color: var(--ink);
  box-shadow: 0 6px 18px rgb(var(--ink-rgb) / 12%);
}

.cd-label {
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.01em;
  color: rgb(var(--ink-rgb) / 80%);
}

.cd.done .cd-face {
  background: rgb(var(--bad-rgb) / 30%);
}

@media screen {
  .cd-face {
    font-variant-numeric: tabular-nums;
  }
}
</style>

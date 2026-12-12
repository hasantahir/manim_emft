<script setup lang="ts">
import { computed, onBeforeUnmount, ref } from 'vue'

// A small timer for "work in pairs" moments. Click it to start or pause,
// double-click to reset. It beeps nothing and moves nothing else on the slide.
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
const ring = computed(() => `conic-gradient(#4FA3A5 ${frac.value * 360}deg, rgb(9 56 103 / 12%) 0)`)
</script>

<template>
  <div class="cd" aria-hidden="true" :class="{ done: left === 0, run: running }" @click.stop="toggle" @dblclick.stop="reset">
    <div class="cd-ring" :style="{ background: ring }">
      <div class="cd-face">{{ text }}</div>
    </div>
    <div class="cd-label">{{ left === 0 ? 'time' : running ? 'running' : label }}</div>
  </div>
</template>

<style scoped>
.cd {
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  cursor: pointer;
  user-select: none;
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
  background: #fffcee;
  font-family: 'JetBrains Mono', monospace;
  font-weight: 700;
  font-size: 20px;
  color: #093867;
  box-shadow: 0 6px 18px rgb(9 56 103 / 12%);
}

.cd-label {
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: rgb(9 56 103 / 80%);
}

.cd.done .cd-face {
  background: rgb(201 71 46 / 30%);
}
</style>

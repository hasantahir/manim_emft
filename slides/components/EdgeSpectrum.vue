<script setup lang="ts">
// One period of the 10 MHz clock and the envelope of its spectrum. With `slow` the edge goes from 5 ns to 20 ns,
// the second corner moves down and the level at 30 MHz falls by 5.5 dB. The slider sets any other rise time. Levels are calculated from the envelope.
import { computed, ref, watch } from 'vue'
import { useNav } from '@slidev/client'
import { useTween } from '../utils/motion'
const props = withDefaults(defineProps<{ slow?: boolean }>(), { slow: false })
const { isPrintMode } = useNav()
const own = ref<number | null>(null)                                               // the rise time from the slider, in ns
const auto = useTween(() => (props.slow || isPrintMode.value) ? 20 : 5, 1600)
const tr = computed(() => own.value ?? auto.value)
watch(() => props.slow, () => { own.value = null })
const f1 = 1000 / (Math.PI * 50)                                                   // MHz
const db = (f: number, t: number) => -20 * Math.log10(Math.max(1, f / f1)) - 20 * Math.log10(Math.max(1, f * Math.PI * t / 1000))
const X = (f: number) => 262 + 296 * Math.log10(f / 4) / Math.log10(500 / 4)
const Y = (d: number) => 52 - d * 3.4
const env = (t: number) => { const f2 = 1000 / (Math.PI * t); return [4, f1, f2, 500].map((f, i) => `${i ? 'L' : 'M'}${X(f).toFixed(1)} ${Y(db(f, t)).toFixed(1)}`).join('') }
const now = computed(() => env(tr.value))
const wave = computed(() => { const k = 1.72, w = tr.value * k, x = 22; return `M${x} 210H${x + 6}L${x + 6 + w} 92H${x + 6 + 50 * k}L${x + 6 + 50 * k + w} 210H${x + 178}` })
const drop = computed(() => db(30, 5) - db(30, tr.value))
</script>

<template>
  <div class="ew">
  <svg class="es" viewBox="0 0 580 330" role="img" aria-label="Left: one period of a 10 megahertz clock. Right: the envelope of its spectrum on a logarithmic frequency axis. With an edge of 20 nanoseconds in place of 5 nanoseconds the envelope bends earlier, and the level at 30 megahertz is 5.5 decibels lower.">
    <text x="112" y="24" text-anchor="middle" class="h">one period, 100 ns</text>
    <path d="M22 210H202" stroke="var(--ink)" stroke-opacity="0.3" stroke-width="1.5" />
    <path :d="wave" fill="none" stroke="var(--accent-text)" stroke-width="5" stroke-linejoin="round" />
    <text x="112" y="246" text-anchor="middle" class="t">edge: {{ tr.toFixed(0) }} ns</text>
    <text x="410" y="24" text-anchor="middle" class="h">envelope of the spectrum</text>
    <g stroke="var(--ink)" stroke-opacity="0.14" stroke-width="1.4"><path v-for="d in [0, -20, -40, -60]" :key="d" :d="`M262 ${Y(d)}H558`" /></g>
    <text v-for="d in [0, -20, -40, -60]" :key="d" x="254" :y="Y(d) + 6" text-anchor="end" class="a">{{ d }}</text>
    <text v-for="f in [10, 30, 100, 300]" :key="f" :x="X(f)" y="284" text-anchor="middle" class="a" :class="{ on: f === 30 }">{{ f }}</text>
    <text x="410" y="314" text-anchor="middle" class="a">frequency (MHz), level in dB</text>
    <path :d="env(5)" fill="none" stroke="var(--ink)" stroke-opacity="0.4" stroke-width="3" />
    <path :d="`M${X(30)} 40V264`" stroke="var(--e-field)" stroke-width="2.4" stroke-dasharray="6 6" />
    <path :d="now" fill="none" stroke="var(--accent-text)" stroke-width="5" stroke-linejoin="round" />
    <circle :cx="X(30)" :cy="Y(db(30, 5))" r="6" fill="var(--paper)" stroke="var(--ink)" stroke-width="2.5" />
    <circle :cx="X(30)" :cy="Y(db(30, tr))" r="8" fill="var(--e-field)" />
    <text v-if="drop > 0.2" :x="X(30) + 16" :y="Y(db(30, 5)) - 6" class="v">−{{ drop.toFixed(1) }} dB</text>
  </svg>
  <label v-if="!isPrintMode" class="ed"><span>rise time {{ tr.toFixed(0) }} ns</span>
    <input type="range" aria-label="Rise time in nanoseconds" min="1" max="40" step="0.5" :value="tr" @input="own = +($event.target as HTMLInputElement).value" @pointerup="($event.target as HTMLElement).blur()" @keydown.stop>
  </label>
  </div>
</template>

<style scoped>
/* the slider has the same form as in LiveFigure.vue */
.ed { display: flex; align-items: center; gap: 14px; margin-top: 4px; font-size: 16px; font-weight: 700; color: var(--ink); font-variant-numeric: tabular-nums; }
.ed span { flex: none; min-width: 9.5em; }
.ed input { flex: 1; min-width: 0; accent-color: var(--accent-text); }
.es { display: block; width: 100%; height: auto; }
.h { font-size: 17px; font-weight: 700; fill: var(--ink); }
.t { font-size: 20px; font-weight: 700; fill: var(--accent-text); }
.a { font-size: 15px; font-weight: 600; fill: var(--ink); }
.a.on { font-size: 18px; fill: var(--e-field); }
.v { font-size: 22px; font-weight: 700; fill: var(--e-field); paint-order: stroke; stroke: var(--paper); stroke-width: 6px; stroke-linejoin: round; }
</style>

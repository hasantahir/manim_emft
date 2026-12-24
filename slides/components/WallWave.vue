<script setup lang="ts">
// The field inside 1 mm of aluminium at three frequencies: amplitude exp(-z/delta) and the wave below it.
// One panel is answered per click; with `ask` the panels stay empty, also in print. Skin depths for 3.5e7 S/m: 12.0 mm, 0.269 mm and 15.5 um.
import { computed } from 'vue'
import { useNav } from '@slidev/client'
import { useClock } from '../utils/motion'
import MotionButton from './MotionButton.vue'
const props = withDefaults(defineProps<{ clicks?: number, ask?: boolean }>(), { clicks: 0, ask: false })
const { t, wanted, toggle } = useClock(0.2)
const { isPrintMode } = useNav()
const P = [{ f: '50 Hz', d: 12.03, left: '92% left', skin: 'skin depth 12 mm' }, { f: '100 kHz', d: 0.2689, left: '2.4% left', skin: 'skin depth 0.27 mm' }, { f: '30 MHz', d: 0.01552, left: 'nothing left', skin: 'skin depth 16 µm' }]
const W = 220, H = 88
const zs = (d: number) => Array.from({ length: 141 }, (_, i) => { const u = i / 140; return d < 0.1 ? u * u : u })
const env = (d: number, s: number) => zs(d).map((z, i) => `${i ? 'L' : 'M'}${(W * z).toFixed(1)} ${(-s * H * Math.exp(-z / d)).toFixed(1)}`).join('')
const wave = (d: number) => zs(d).map((z, i) => `${i ? 'L' : 'M'}${(W * z).toFixed(1)} ${(-H * Math.exp(-z / d) * Math.cos(2 * Math.PI * t.value / 3 - z / d)).toFixed(1)}`).join('')
const on = (i: number) => !props.ask && (isPrintMode.value || props.clicks > i)
const waves = computed(() => P.map(p => wave(p.d)))
</script>

<template>
  <div class="ww">
    <svg :viewBox="ask ? '0 14 880 236' : '0 0 880 330'" role="img" :aria-label="`Field amplitude in 1 millimetre of aluminium. ${P.map((p, i) => `At ${p.f}: ${on(i) ? `${p.left}, ${p.skin}` : 'not shown yet'}`).join('. ')}.`">
      <g v-for="(p, i) in P" :key="p.f" :transform="`translate(${46 + i * 286} 150)`">
        <text :x="W / 2" y="-114" text-anchor="middle" class="f">{{ p.f }}</text>
        <rect x="0" y="-96" :width="W" height="192" fill="var(--ink)" opacity="0.1" />
        <path :d="`M0 0H${W}`" stroke="var(--ink)" stroke-opacity="0.35" stroke-width="1.5" />
        <path :d="`M0 -96V96M${W} -96V96`" stroke="var(--ink)" stroke-width="3" />
        <text v-if="!on(i)" :x="W / 2" y="22" text-anchor="middle" class="q">?</text>
        <g class="ans" :class="{ on: on(i) }">
          <path :d="env(p.d, 1)" fill="none" stroke="var(--accent-text)" stroke-width="4.5" /><path :d="env(p.d, -1)" fill="none" stroke="var(--accent-text)" stroke-width="2.4" stroke-dasharray="6 6" />
          <path :d="waves[i]" fill="none" stroke="var(--e-field)" stroke-width="4" stroke-linejoin="round" />
          <text :x="W / 2" y="128" text-anchor="middle" class="v">{{ p.left }}</text><text :x="W / 2" y="156" text-anchor="middle" class="s">{{ p.skin }}</text>
        </g>
      </g>
    </svg>
    <MotionButton v-if="clicks > 0" :playing="wanted" @toggle="toggle" />
  </div>
</template>

<style scoped>
.ww { position: relative; }
.ww svg { display: block; width: 100%; height: auto; }
.f { font-size: 24px; font-weight: 700; fill: var(--ink); }
.v { font-size: 26px; font-weight: 700; fill: var(--ink); }
.s { font-size: 18px; font-weight: 600; fill: var(--ink); }
.q { font-size: 70px; font-weight: 700; fill: var(--accent-text); }
.ans { opacity: 0; transition: opacity 700ms ease; }
.ans.on { opacity: 1; }
</style>

<script setup lang="ts">
// Seawater in the same electric field at a frequency that the lecturer sets. Above: the two currents, to scale.
// Below: their size against frequency, on logarithmic axes. The slider lies on the frequency axis.
import { useNav } from '@slidev/client'
import { computed, ref } from 'vue'
import { EPS, FX, SIGMA, figures } from '../utils/live/lecture3'
import { hertz } from '../utils/live/kit'
import LiveFigure from './LiveFigure.vue'
withDefaults(defineProps<{ step?: number, alt: string }>(), { step: 0 })
const { isPrintMode } = useNav()
const d = figures.currents.dial!, dial = ref(d.min), fig = ref<InstanceType<typeof LiveFigure> | null>(null)
const W = 560, L = 14, R = 546
const X = (v: number) => L + (R - L) * (v - d.min) / (d.max - d.min)
const Y = (j: number) => 92 - 11.6 * (Math.log10(j) + 5)                 // 1e-5 to 1e2 A/m2, for 1 V/m
const Jd = (v: number) => 2 * Math.PI * 10 ** v * EPS
const ratio = computed(() => { const q = FX / 10 ** dial.value; return q >= 9.5 ? `conduction ${q >= 999.5 ? Math.round(q / 1000).toLocaleString('en').replace(',', '\u2009') + '\u2009000' : Math.round(q)} times larger` : q <= 1 / 9.5 ? `displacement ${Math.round(1 / q)} times larger` : q > 1.15 ? `conduction ${q.toFixed(1)} times larger` : q < 1 / 1.15 ? `displacement ${(1 / q).toFixed(1)} times larger` : 'equal' })
</script>

<template>
  <div class="sd">
    <div class="heads"><span>Conduction current <i>σE</i></span><span>Displacement current <i>∂D/∂t</i></span></div>
    <LiveFigure ref="fig" :set="figures" v-model:dial="dial" name="currents" bare :step="step" :height="196" :alt="alt" />
    <div class="now"><b>{{ hertz(10 ** dial) }}</b> {{ ratio }}</div>
    <svg :viewBox="`0 0 ${W} 100`" role="img" aria-label="Graph on logarithmic axes, for a field of 1 volt per metre. The conduction current does not depend on the frequency. The displacement current grows in proportion to it. The lines cross at 890 megahertz.">
      <path :d="`M${X(Math.log10(FX))} 12V92`" stroke="var(--ink)" stroke-width="1.5" stroke-dasharray="4 4" />
      <path :d="`M${L} 92H${R}`" stroke="var(--ink)" stroke-width="2" />
      <path :d="`M${L} ${Y(SIGMA)}H${R}`" stroke="var(--current)" stroke-width="4" />
      <path :d="`M${L} ${Y(Jd(d.min))}L${R} ${Y(Jd(d.max))}`" stroke="var(--current)" stroke-width="4" stroke-dasharray="9 5" />
      <circle :cx="X(dial)" :cy="Y(SIGMA)" r="6.5" fill="var(--current)" stroke="var(--paper)" stroke-width="2" /><circle :cx="X(dial)" :cy="Y(Jd(dial))" r="6.5" fill="var(--current)" stroke="var(--paper)" stroke-width="2" />
      <text :x="X(5.6)" :y="Y(SIGMA) - 9" class="t">conduction</text><text :x="X(6.25)" y="78" class="t">displacement</text>
      <text :x="X(Math.log10(FX)) + 7" y="86" class="t">890 MHz</text>
    </svg>
    <input v-if="!isPrintMode" type="range" aria-label="Frequency" :min="d.min" :max="d.max" :step="d.step" :value="dial" @input="fig?.set(+($event.target as HTMLInputElement).value)" @pointerup="($event.target as HTMLElement).blur()" @keydown.stop>
    <div class="ends"><span>20 kHz</span><span>10 GHz</span></div>
  </div>
</template>

<style scoped>
.sd { width: 560px; color: var(--ink); font-weight: 700; }
.heads { display: grid; grid-template-columns: 1fr 1fr; text-align: center; font-size: 17px; }
.heads i { font-family: KaTeX_Main, serif; font-weight: 400; }
.now { font-size: 17px; margin: 2px 0 0 14px; font-weight: 600; font-variant-numeric: tabular-nums; }
.now b { display: inline-block; min-width: 5.2em; }
.sd svg { display: block; width: 100%; height: auto; }
.t { font-size: 15px; font-weight: 700; fill: var(--ink); }
.sd input { display: block; width: 548px; margin: -2px 0 0 6px; accent-color: var(--current); }
.ends { display: flex; justify-content: space-between; font-size: 14px; padding: 0 8px; font-weight: 600; }
</style>

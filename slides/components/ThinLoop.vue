<script setup lang="ts">
// Two thin loops across a surface. The first click flattens the Faraday loop: its flux disappears.
// The second click flattens the Ampère loop: the surface current stays inside, however thin the loop is.
import { computed } from 'vue'
import { useNav } from '@slidev/client'
const props = withDefaults(defineProps<{ clicks?: number }>(), { clicks: 0 })
const { isPrintMode } = useNav()
const flat = (n: number) => !isPrintMode.value && props.clicks >= n
const a = computed(() => flat(1)); const b = computed(() => flat(2))
</script>

<template>
  <svg class="tl" viewBox="0 0 560 300" role="img" aria-label="Two thin rectangular loops across the surface between medium 1 and medium 2. The left loop, for Faraday's law, has the tangential electric fields E1t above and E2t below, and magnetic flux inside. The right loop, for Ampère's law, has the tangential magnetic fields H1t and H2t, and a surface current J s inside. When the height of the loops goes to zero, the flux disappears and the surface current stays.">
    <rect x="0" y="30" width="560" height="120" fill="var(--ink)" opacity="0.05" />
    <rect x="0" y="150" width="560" height="120" fill="var(--glow)" opacity="0.24" />
    <line x1="0" y1="150" x2="560" y2="150" stroke="var(--ink)" stroke-width="3" />
    <text x="8" y="50" class="m">medium 1</text><text x="8" y="262" class="m">medium 2</text>
    <text x="150" y="20" text-anchor="middle" class="h">Faraday’s law</text><text x="410" y="20" text-anchor="middle" class="h">Ampère’s law</text>
    <g class="loop" :class="{ flat: a }" style="transform-origin: 150px 150px">
      <rect x="70" y="96" width="160" height="108" fill="var(--h-field)" fill-opacity="0.14" stroke="var(--accent-text)" stroke-width="3" vector-effect="non-scaling-stroke" />
    </g>
    <text x="150" y="142" text-anchor="middle" class="phi" :class="{ gone: a }">Φ</text>
    <g class="loop" :class="{ flat: b }" style="transform-origin: 410px 150px">
      <rect x="330" y="96" width="160" height="108" fill="none" stroke="var(--accent-text)" stroke-width="3" vector-effect="non-scaling-stroke" />
    </g>
    <g v-for="x in [350, 380, 410, 440, 470]" :key="x" stroke="var(--current)" stroke-width="2.4">
      <circle :cx="x" cy="150" r="9" fill="var(--paper)" /><path :d="`M${x - 5} 145l10 10m0 -10l-10 10`" />
    </g>
    <text x="502" y="143" class="j">J<tspan dy="5" style="font-size: 15px">s</tspan></text>
    <defs>
      <marker id="tl-e" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--e-field)" /></marker>
      <marker id="tl-h" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--h-field)" /></marker>
    </defs>
    <g v-for="(f, i) in [{ x: 90, y: 80, n: '1', k: 'e', on: a, s: 1 }, { x: 90, y: 220, n: '2', k: 'e', on: a, s: -1 }, { x: 350, y: 80, n: '1', k: 'h', on: b, s: 1 }, { x: 350, y: 220, n: '2', k: 'h', on: b, s: -1 }]" :key="i" class="fld" :style="{ transform: f.on ? `translateY(${f.s * 44}px)` : 'none' }">
      <line :x1="f.x" :y1="f.y" :x2="f.x + 78" :y2="f.y" :stroke="`var(--${f.k}-field)`" stroke-width="4" :marker-end="`url(#tl-${f.k})`" />
      <text :x="f.x + 88" :y="f.y + 7" class="f" :fill="`var(--${f.k}-field)`">{{ f.k.toUpperCase() }}<tspan dy="5" style="font-size: 14px">{{ f.n }}t</tspan></text>
    </g>
    <text x="150" y="292" text-anchor="middle" class="c">{{ a ? 'no flux left inside' : 'magnetic flux inside the loop' }}</text>
    <text x="410" y="292" text-anchor="middle" class="c">{{ b ? 'the surface current stays' : 'surface current inside the loop' }}</text>
  </svg>
</template>

<style scoped>
.tl { display: block; width: 100%; height: auto; }
.loop { transition: transform 1100ms var(--ease-smooth-out); }
.loop.flat { transform: scaleY(0.12); }
.fld { transition: transform 1100ms var(--ease-smooth-out); }
.phi { font-size: 26px; font-weight: 700; fill: var(--h-field); transition: opacity 500ms ease; }
.phi.gone { opacity: 0; }
.m { font-size: 14.5px; font-weight: 500; fill: var(--ink); }
.h { font-size: 17px; font-weight: 700; fill: var(--accent-text); }
.f { font-size: 21px; font-weight: 700; }
.j { font-size: 22px; font-weight: 700; fill: var(--current); }
.c { font-size: 15px; font-weight: 600; fill: var(--ink); }
@media (prefers-reduced-motion: reduce) { .loop, .fld, .phi { transition: none; } }
</style>

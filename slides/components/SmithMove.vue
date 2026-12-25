<script setup lang="ts">
// A point that moves on the Smith chart. `start` is the normalised impedance [r, x]; each move is a series element
// (k: 'x', d: change of reactance), a shunt element (k: 'b', d: change of susceptance) or a length of line
// (k: 'd', d: length in wavelengths, clockwise towards the transmitter). `step` moves are drawn;
// when it changes, the point travels along the circle of constant r or constant g.
import { computed } from 'vue'
import { useNav } from '@slidev/client'
import { useTween } from '../utils/motion'
type Move = { k: 'x' | 'b' | 'd', d: number, t: string, inside?: boolean }
const props = withDefaults(defineProps<{ start: [number, number], moves: Move[], step?: number, label?: string, name?: string, below?: boolean }>(), { step: 0, name: 'antenna' })
const { isPrintMode } = useNav()
const R = 160, C = 180
const clip = `sm${Math.random().toString(36).slice(2, 9)}`
const div = (a: number, b: number, c: number, d: number) => { const m = c * c + d * d; return [(a * c + b * d) / m, (b * c - a * d) / m] }
const P = (z: number[]) => { const [u, v] = div(z[0] - 1, z[1], z[0] + 1, z[1]); return [C + R * u, C - R * v] }
const turn = (z: number[], a: number) => { const [u, v] = div(z[0] - 1, z[1], z[0] + 1, z[1]), c = Math.cos(a), n = Math.sin(a), p = u * c - v * n, q = u * n + v * c; return div(1 + p, q, 1 - p, -q) }
const at = (z: number[], m: Move, s: number) => { if (m.k === 'd') return turn(z, -4 * Math.PI * m.d * s); if (m.k === 'x') return [z[0], z[1] + s * m.d]; const y = div(1, 0, z[0], z[1]); return div(1, 0, y[0], y[1] + s * m.d) }
const nodes = computed(() => props.moves.reduce((a, m) => [...a, at(a[a.length - 1], m, 1)], [props.start as number[]]))
const pos = useTween(() => isPrintMode.value ? props.moves.length : Math.max(0, Math.min(props.step, props.moves.length)), 1500)
const seg = (i: number, s: number) => Array.from({ length: 41 }, (_, k) => P(at(nodes.value[i], props.moves[i], s * k / 40)).map(v => v.toFixed(1)).join(' ')).join('L')
const segs = computed(() => props.moves.map((m, i) => ({ m, s: Math.max(0, Math.min(1, pos.value - i)), d: `M${seg(i, Math.max(0.001, Math.min(1, pos.value - i)))}` })))
const dot = computed(() => { const i = Math.min(props.moves.length - 1, Math.floor(pos.value)); return P(at(nodes.value[i], props.moves[i], pos.value - i)) })
const guide = (i: number) => { const z = nodes.value[i], m = props.moves[i]; if (m.k === 'd') { const [u, v] = div(z[0] - 1, z[1], z[0] + 1, z[1]); return { cx: C, r: R * Math.hypot(u, v) } } if (m.k === 'x') return { cx: C + R * z[0] / (1 + z[0]), r: R / (1 + z[0]) }; const g = div(1, 0, z[0], z[1])[0]; return { cx: C - R * g / (1 + g), r: R / (1 + g) } }
const mid = (i: number) => { const p = P(at(nodes.value[i], props.moves[i], 0.5)); const g = guide(i); const dx = p[0] - g.cx, dy = p[1] - C, l = Math.hypot(dx, dy) || 1; const o = (props.moves[i].inside ? -1 : 1) * (props.moves[i].t.length > 1 ? 32 : 20); return [p[0] + o * dx / l, p[1] + o * dy / l] }
const rs = [0.2, 0.5, 1, 2, 5], xs = [0.2, 0.5, 1, 2, 5]
const color = (m: Move) => m.k === 'x' ? 'var(--accent-text)' : m.k === 'd' ? 'var(--h-field)' : 'var(--e-field)'
</script>

<template>
  <svg class="sm" viewBox="0 0 360 366" role="img" :aria-label="label ?? 'Smith chart with a point that moves along circles of constant resistance and constant conductance to the centre.'">
    <defs><clipPath :id="clip"><circle :cx="C" :cy="C" :r="R" /></clipPath></defs>
    <circle :cx="C" :cy="C" :r="R" fill="var(--paper)" />
    <g fill="none" stroke="var(--ink)" stroke-opacity="0.2" stroke-width="1.2" :clip-path="`url(#${clip})`">
      <circle v-for="r in rs" :key="`r${r}`" :cx="C + R * r / (1 + r)" :cy="C" :r="R / (1 + r)" />
      <template v-for="x in xs" :key="`x${x}`"><circle :cx="C + R" :cy="C - R / x" :r="R / x" /><circle :cx="C + R" :cy="C + R / x" :r="R / x" /></template>
      <path :d="`M${C - R} ${C}H${C + R}`" />
    </g>
    <circle :cx="C" :cy="C" :r="R" fill="none" stroke="var(--ink)" stroke-width="2.6" />
    <circle v-for="(s, i) in segs" v-show="s.s > 0" :key="`g${i}`" :cx="guide(i).cx" :cy="C" :r="guide(i).r" fill="none" :stroke="color(s.m)" stroke-opacity="0.55" stroke-width="2" stroke-dasharray="5 6" />
    <circle :cx="C" :cy="C" r="6.5" fill="none" stroke="var(--ink)" stroke-width="2.6" />
    <g v-for="(s, i) in segs" :key="i"><template v-if="s.s > 0">
      <path :d="s.d" fill="none" :stroke="color(s.m)" stroke-width="6" stroke-linecap="round" />
      <text v-if="s.s > 0.6" :x="mid(i)[0]" :y="mid(i)[1] + 6" text-anchor="middle" class="m" :fill="color(s.m)">{{ s.m.t }}</text>
    </template></g>
    <circle :cx="P(start)[0]" :cy="P(start)[1]" r="7" fill="var(--ink)" />
    <text :x="P(start)[0]" :y="P(start)[1] + (below ? 27 : -14)" text-anchor="middle" class="n">{{ name }}</text>
    <circle :cx="dot[0]" :cy="dot[1]" r="10" fill="var(--current)" stroke="var(--paper)" stroke-width="3" />
  </svg>
</template>

<style scoped>
.sm { display: block; width: 100%; height: auto; }
.m, .n { font-weight: 700; paint-order: stroke; stroke: var(--paper); stroke-width: 6px; stroke-linejoin: round; }
.m { font-size: 18px; }
.n { font-size: 17px; fill: var(--ink); }
</style>

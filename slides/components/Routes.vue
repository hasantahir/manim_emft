<script setup lang="ts">
// The case board of the course: the enclosure and the four routes by which the 30 MHz field could leave it.
// It returns in every lecture that closes a route. `states` gives the verdict per route:
//   ask      not discussed yet        out       ruled out
//   unlikely probably not the cause   now       today's route       open    still open
import { computed, ref } from 'vue'
import { useMotion } from '../utils/motion'
import Flow from './Flow.vue'
import MotionButton from './MotionButton.vue'

type State = 'ask' | 'out' | 'unlikely' | 'now' | 'open'
const props = withDefaults(defineProps<{
  states?: State[]            // wall, slot, board, cables
  notes?: string[]
  clicks?: number             // with `step`, one verdict appears per click
  step?: boolean
  list?: boolean
}>(), { states: () => ['ask', 'ask', 'ask', 'ask'], notes: () => ['', '', '', ''], clicks: 0, step: false, list: true })

const svg = ref<SVGSVGElement | null>(null)
const { wanted, still, toggle, isPrintMode } = useMotion(svg)
const names = ['Through the wall', 'Through the slot', 'Currents on the board', 'Currents on leads and cable']
const words: Record<State, string> = { ask: '?', out: 'Ruled out', unlikely: 'Unlikely', now: 'Today', open: 'Open' }
const state = computed(() => props.states.map((s, i) => (props.step && !isPrintMode.value && props.clicks <= i) ? 'ask' : s) as State[])
const live = (i: number) => state.value[i] !== 'out'
const label = computed(() => `The enclosure with its circuit board, and four routes for the 30 megahertz field: ${names.map((n, i) => `${n.toLowerCase()}, ${words[state.value[i]] === '?' ? 'not known yet' : words[state.value[i]].toLowerCase()}`).join('; ')}.`)
</script>

<template>
  <div class="routes" :class="{ solo: !list }">
    <div class="rt-fig">
      <svg ref="svg" viewBox="0 0 520 330" role="img" :aria-label="label">
        <!-- enclosure with a slot in the lid -->
        <path d="M95 60H300M368 60H430V262H95V60" fill="none" stroke="var(--ink)" stroke-width="10" stroke-linejoin="miter" />
        <rect x="150" y="196" width="225" height="12" rx="3" fill="var(--accent-text)" opacity="0.35" />
        <rect x="176" y="166" width="58" height="30" rx="6" fill="var(--paper)" stroke="var(--ink)" stroke-width="2.5" />
        <text x="205" y="186" text-anchor="middle" class="t">10 MHz</text>
        <text x="262" y="230" text-anchor="middle" class="t">circuit board</text>
        <!-- 1 wall -->
        <g class="route" :class="`s-${state[0]}`">
          <Flow d="M205 212V254" color="var(--e-field)" :still="still" :dots="3" :dur="1.5" :r="4.5" />
          <path v-if="live(0)" d="M205 270V316" stroke="var(--e-field)" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round" />
          <path v-else d="M194 284l22 22m0 -22l-22 22" stroke="var(--ink)" stroke-width="4.5" stroke-linecap="round" />
        </g>
        <!-- 2 slot -->
        <g class="route" :class="`s-${state[1]}`">
          <Flow d="M240 164C280 140 334 120 334 62" color="var(--e-field)" :still="still" :dots="5" :dur="2.4" :r="4.5" />
          <Flow d="M334 58V8" color="var(--e-field)" :still="still" :dots="2" :dur="2.4" :r="state[1] === 'unlikely' ? 2 : 4.5" :width="state[1] === 'unlikely' ? 1.2 : 3" />
        </g>
        <!-- 3 board -->
        <g class="route" :class="`s-${state[2]}`">
          <Flow d="M236 184H366V203H164" color="var(--current)" :still="still" :dots="6" :dur="3.4" :r="4.5" />
        </g>
        <!-- 4 leads and cable -->
        <g class="route" :class="`s-${state[3]}`">
          <Flow d="M150 150H12" color="var(--current)" :still="still" :dots="4" :dur="3.2" :r="4.5" />
          <Flow d="M376 202H440C474 202 470 246 512 246" color="var(--current)" :still="still" :dots="4" :dur="3.2" :r="4.5" />
        </g>
        <g class="nums" aria-hidden="true">
          <g v-for="(p, i) in [[236, 300], [362, 26], [392, 176], [38, 128]]" :key="i" :class="`s-${state[i]}`">
            <circle :cx="p[0]" :cy="p[1]" r="13" /><text :x="p[0]" :y="p[1] + 5.5" text-anchor="middle">{{ i + 1 }}</text>
          </g>
        </g>
      </svg>
      <MotionButton :playing="wanted" @toggle="toggle" />
    </div>
    <ol v-if="list" class="rt-list">
      <li v-for="(n, i) in names" :key="n" :class="`s-${state[i]}`">
        <span class="rt-no" aria-hidden="true">{{ i + 1 }}</span>
        <span class="rt-name">{{ n }}<small v-if="notes[i] && state[i] !== 'ask'">{{ notes[i] }}</small></span>
        <span class="rt-state">{{ words[state[i]] }}</span>
      </li>
    </ol>
  </div>
</template>

<style scoped>
.routes { display: grid; grid-template-columns: 1fr 1.05fr; gap: 2.4rem; align-items: center; }
.routes.solo { grid-template-columns: 1fr; }
.rt-fig { position: relative; }
.rt-fig svg { display: block; width: 100%; height: auto; }
.t { font-size: 13px; font-weight: 600; fill: var(--ink); }
.route { transition: opacity 500ms var(--ease-smooth-out); }
.route.s-out { opacity: 0.45; }
.nums circle { fill: var(--ink); transition: fill 400ms ease; }
.nums text { font-size: 15px; font-weight: 700; fill: var(--paper); }
.nums .s-now circle, .nums .s-open circle { fill: var(--accent-text); }
.rt-list { list-style: none; margin: 0; padding: 0; }
.rt-list li {
  display: grid; grid-template-columns: 1.9rem 1fr auto; gap: 0.7rem; align-items: center; margin: 0; padding: 0.5rem 0;
  border-bottom: 1px solid rgb(var(--ink-rgb) / 14%); line-height: 1.25;
}
.rt-list li::marker { content: ''; }
.rt-no { font-weight: 700; font-size: 1.25rem; color: var(--accent-text); }
.rt-name { font-size: 1.2rem; font-weight: 600; }
.rt-name small { display: block; margin-top: 2px; font-size: 1.12rem; font-weight: 500; color: var(--ink-muted); }
.rt-state {
  min-width: 5.4rem; text-align: center; padding: 3px 12px; border-radius: 999px; font-size: 1.05rem; font-weight: 700;
  background: var(--card); border: 1px solid rgb(var(--ink-rgb) / 16%); transition: background 400ms ease;
}
li.s-now .rt-state { background: rgb(var(--gold-rgb) / 70%); color: #011451; }
li.s-open .rt-state { background: var(--accent-text); color: var(--paper); border-color: transparent; }
li.s-out .rt-name { color: var(--ink-muted); }
</style>

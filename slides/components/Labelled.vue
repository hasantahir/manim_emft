<script setup lang="ts">
// A picture with text labels joined to points on it. Positions are in % of the picture,
// from its left and top edges, and may lie outside it (below 0 or above 100).
//   <Labelled src="figures3d/tutorial5/parts.webp" alt="..." :width="560"
//     :labels="[{ text: 'Chip', at: [76, 24], to: [90, 8] }]" />
// `at` is the point, `to` the label; leave out `to` to put the text on the point itself.
// `side` says where the text sits relative to that position.
import { asset } from '../utils/asset'

defineProps<{
  src: string
  alt: string
  width: number
  labels: { text: string; at: [number, number]; to?: [number, number]; side?: 'left' | 'right' | 'above' | 'below' | 'mid'; color?: string }[]
}>()

const shift = { left: 'translate(-100%, -50%)', right: 'translate(0, -50%)', above: 'translate(-50%, -100%)', below: 'translate(-50%, 0)', mid: 'translate(-50%, -50%)' }
</script>

<template>
  <div class="labelled" :style="{ width: `${width}px` }">
    <img :src="asset(`/${src}`)" :alt="alt">
    <svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
      <template v-for="l in labels" :key="l.text">
        <line v-if="l.to" :x1="l.at[0]" :y1="l.at[1]" :x2="l.to[0]" :y2="l.to[1]" />
      </template>
    </svg>
    <span
      v-for="l in labels" :key="l.text" class="tag"
      :style="{ left: `${(l.to ?? l.at)[0]}%`, top: `${(l.to ?? l.at)[1]}%`, transform: shift[l.side ?? 'mid'], color: l.color }"
    >{{ l.text }}</span>
  </div>
</template>

<style scoped>
.labelled { position: relative; margin: 0 auto; }
.labelled img { display: block; width: 100%; }
.labelled svg { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }
.labelled line { stroke: var(--ink); stroke-width: 1.2px; vector-effect: non-scaling-stroke; opacity: 0.75; }
.tag {
  position: absolute;
  padding: 0 5px;
  white-space: nowrap;
  font-size: 15px;
  font-weight: 600;
  line-height: 1.3;
  color: var(--ink);
}
</style>

<script setup lang="ts">
// Part divider: full panel in the block colour, a large outlined number and the part title.
// `no` comes from slide frontmatter.
import { asset } from '../utils/asset'

defineProps<{ no?: string | number }>()
</script>

<template>
  <div class="slidev-layout panel-slide tone-panel section-layout">
    <img :src="asset('/assets/UoG_logo_boxed.svg')" class="uog" alt="University of Glasgow">
    <div class="sec-no" aria-hidden="true">{{ String(no ?? '').padStart(2, '0') }}</div>
    <div class="sec-body"><slot /></div>
  </div>
</template>

<style scoped>
.sec-no {
  position: absolute; right: 5%; top: 50%; transform: translateY(-50%); font-size: 300px; font-weight: 700;
  line-height: 1; letter-spacing: -0.04em; color: transparent; -webkit-text-stroke: 3px var(--band);
}
.sec-body { position: absolute; left: 4.4%; top: 38%; z-index: 1; max-width: 62%; }
</style>

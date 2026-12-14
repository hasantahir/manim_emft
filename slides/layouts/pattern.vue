<script setup lang="ts">
// Opening slide: the Li brocade pattern alone, before the title slide.
// The image is rendered from brocade/li-brocade.tex (see brocade/README.md).
import { asset } from '../utils/asset'
</script>

<template>
  <div class="slidev-layout lec-dark pattern-layout">
    <h1 class="a11y-title">{{ $slidev.configs.title }}</h1>
    <img :src="asset('/assets/brocade-pattern.png')" class="bro" alt="A band of woven Li brocade in navy, cream, gold, red and teal. Its figures are a pointer shown as an arrow reaching a sun, a string of beads, a row of linked figures, linked fish and a chip.">
  </div>
</template>

<style scoped>
.pattern-layout { background: #093867 !important; }
.pattern-layout::after { display: none; }
.bro { position: absolute; inset: 0; width: 100%; height: 100%; z-index: 1; }
</style>

<script setup lang="ts">
// Opening pattern slide: full ENG3023 Li brocade showcase (spectrum, phasor,
// Smith chart, radiating mast) woven with librocade v3.4.
import { asset } from '../utils/asset'
</script>

<template>
  <div class="slidev-layout lec-brocade pattern-layout">
    <h1 class="a11y-title">{{ $slidev.configs.title }}</h1>
    <img :src="asset('/assets/brocade-pattern.png')" class="bro" alt="A woven panel of Li brocade on warm cream cotton in navy, red, blue, gold and teal, framed by FM and AM wave bands and showing four electromagnetic compatibility motifs: a line spectrum, a rotating phasor, a Smith chart and a radiating antenna mast.">
  </div>
</template>

<style scoped>
.bro {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  z-index: 1;
}
</style>

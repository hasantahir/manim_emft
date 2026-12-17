<script setup lang="ts">
// Closing slide: the same quiet paper and woven foot band as the cover.
// Overrides the built-in end layout, which sets user-select: none and leaves the
// heading out of the PDF structure tree.
import { asset } from '../utils/asset'
import { isVhs } from '../utils/skin'
import VhsBackdrop from '../components/VhsBackdrop.vue'
import VhsGrain from '../components/VhsGrain.vue'
</script>

<template>
  <div class="slidev-layout lec-brocade end-layout">
    <VhsBackdrop v-if="isVhs" />
    <div class="cover-body">
      <slot />
    </div>
    <img :src="asset('/assets/cover-band.png')" class="cover-band" alt="" role="presentation">
    <VhsGrain v-if="isVhs" />
  </div>
</template>

<style scoped>
.end-layout { user-select: text; }

.cover-body {
  position: absolute;
  left: 7%;
  top: 0;
  bottom: 0;
  width: 80%;
  display: flex;
  flex-direction: column;
  justify-content: center;
  user-select: text;
}

.cover-band {
  position: absolute;
  left: 7%;
  bottom: 7%;
  width: 86%;
  height: auto;
  opacity: 0.9;
  image-rendering: pixelated;
  user-select: none;
  pointer-events: none;
}
</style>

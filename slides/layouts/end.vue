<script setup lang="ts">
// Closing slide: the same quiet paper and woven foot band as the cover.
// Overrides the built-in end layout, which sets user-select: none and leaves the
// heading out of the PDF structure tree.
import { asset } from '../utils/asset'
</script>

<template>
  <div class="slidev-layout lec-brocade end-layout">
    <div class="cover-body">
      <slot />
    </div>
    <img :src="asset('/assets/cover-band.png')" class="cover-band" alt="" role="presentation">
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

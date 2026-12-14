<script setup lang="ts">
// Break slide: matching projector-proof light Li brocade borders with open pane.
import { asset } from '../utils/asset'
</script>

<template>
  <div class="slidev-layout lec-brocade rest-layout">
    <img :src="asset('/assets/brocade-break.png')" class="bro" alt="" role="presentation">
    <div class="cover-body">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.bro {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  user-select: none;
}

.cover-body {
  position: absolute;
  left: 6%;
  top: 25%;
  height: 50%;
  width: 84%;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
</style>

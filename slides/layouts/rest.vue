<script setup lang="ts">
// Break slide: matching projector-proof light Li brocade borders with open pane.
import { asset } from '../utils/asset'
import { isVhs } from '../utils/skin'
import VhsBackdrop from '../components/VhsBackdrop.vue'
import VhsGrain from '../components/VhsGrain.vue'
</script>

<template>
  <div class="slidev-layout lec-brocade rest-layout">
    <VhsBackdrop v-if="isVhs" />
    <img v-else :src="asset('/assets/brocade-break.png')" class="bro" alt="" role="presentation">
    <div class="cover-body">
      <slot />
    </div>
    <VhsGrain v-if="isVhs" />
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

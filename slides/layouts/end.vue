<script setup lang="ts">
// Closing slide: plain paper, matching the cover.
// Overrides the built-in end layout, which sets user-select: none and leaves the
// heading out of the PDF structure tree.
import { isVhs } from '../utils/skin'
import VhsBackdrop from '../components/VhsBackdrop.vue'
import VhsGrain from '../components/VhsGrain.vue'
</script>

<template>
  <div class="slidev-layout lec-plain end-layout">
    <VhsBackdrop v-if="isVhs" />
    <div class="cover-body">
      <slot />
    </div>
    <div class="cover-rule" />
    <VhsGrain v-if="isVhs" />
  </div>
</template>

<style scoped>
.end-layout { user-select: text; }

.cover-body {
  position: absolute;
  left: 6%;
  top: 20%;
  height: 60%;
  width: 84%;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.cover-rule {
  position: absolute;
  inset: auto 0 0 0;
  height: 6px;
  background: var(--ink);
}
</style>

<script setup lang="ts">
// Closing slide: University Blue lit from below, matching the cover.
// Overrides the built-in end layout, which sets user-select: none and leaves the
// heading out of the PDF structure tree.
import { isVhs } from '../utils/skin'
import VhsBackdrop from '../components/VhsBackdrop.vue'
import VhsGrain from '../components/VhsGrain.vue'
</script>

<template>
  <div class="slidev-layout lec-dark end-layout">
    <VhsBackdrop v-if="isVhs" />
    <div class="cover-body">
      <slot />
    </div>
    <VhsGrain v-if="isVhs" />
  </div>
</template>

<style scoped>
.end-layout { user-select: text; }
.end-layout :deep(.cv-title) { font-size: 44px !important; }
.end-layout :deep(.cv-sub) { margin-top: 18px; font-size: 24px; }
.end-layout :deep(.cv-by) { font-size: 18px; }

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

</style>

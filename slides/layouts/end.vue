<script setup lang="ts">
// Closing slide: Li brocade borders with the title in the central pane.
// Overrides the built-in layout, which sets user-select: none and so leaves
// the title out of the PDF structure tree (no heading).
import { asset } from '../utils/asset'
</script>

<template>
  <div class="slidev-layout lec-dark end-layout">
    <img :src="asset('/assets/brocade-break.png')" class="bro" alt="" role="presentation">
    <div class="cover-body">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.end-layout { background: #093867 !important; user-select: text; }
.end-layout::after { display: none; }
.bro { position: absolute; inset: 0; width: 100%; height: 100%; user-select: none; }
.cover-body { position: absolute; left: 6%; top: 34%; width: 82%; user-select: text; }
</style>

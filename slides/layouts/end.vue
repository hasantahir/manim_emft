<script setup lang="ts">
// Closing slide: full panel in the block colour, matching the cover.
// Overrides the built-in end layout, which sets user-select: none and leaves the
// heading out of the PDF structure tree.
import { asset } from '../utils/asset'
</script>

<template>
  <div class="slidev-layout panel-slide tone-panel end-layout">
    <img :src="asset('/assets/UoG_logo_boxed.svg')" class="uog" alt="University of Glasgow">
    <div class="cover-body"><slot /></div>
  </div>
</template>

<style scoped>
.end-layout { user-select: text; }
.cover-body { position: absolute; left: 4.4%; top: 34%; width: 84%; }
</style>

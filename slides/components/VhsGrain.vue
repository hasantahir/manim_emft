<script setup lang="ts">
// Film grain over the whole slide (skin: vhs): an overlay grain that shows on
// colour, a multiply speckle that also reaches white panels, and a vignette.
// `light` keeps it faint for content slides, so text stays crisp.
defineProps<{ light?: boolean }>()
</script>

<template>
  <div class="vhs-grain" :class="{ light }" aria-hidden="true">
    <div class="g-over" />
    <div class="g-speck" />
    <div v-if="!light" class="g-vign" />
  </div>
</template>

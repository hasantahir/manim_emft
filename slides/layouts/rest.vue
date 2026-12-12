<script setup lang="ts">
// Break slide: Li brocade borders with a short message in the central pane.
</script>

<template>
  <div class="slidev-layout lec-dark cover-layout">
    <img src="/assets/brocade-break.png" class="bro" alt="">
    <div class="cover-body">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.cover-layout { background: #093867 !important; }
.cover-layout::after { display: none; }
.bro { position: absolute; inset: 0; width: 100%; height: 100%; }
.cover-body { position: absolute; left: 6%; top: 34%; width: 82%; }
</style>

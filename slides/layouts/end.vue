<script setup lang="ts">
// Closing slide: the course page with its glow, matching the cover.
// Overrides the built-in end layout, which sets user-select: none and leaves the
// heading out of the PDF structure tree.
</script>

<template>
  <div class="slidev-layout lec-plain end-layout">
    <div class="cover-body">
      <slot />
    </div>
    <div class="cover-rule" />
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
  background: var(--footer);
}
</style>

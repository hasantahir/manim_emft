<script setup lang="ts">
// Part divider: a large outlined number and the part title. `no` comes from slide frontmatter.
defineProps<{ no?: string | number }>()
</script>

<template>
  <div class="slidev-layout lec-dark section-layout">
    <div class="sec-no" aria-hidden="true">{{ String(no ?? '').padStart(2, '0') }}</div>
    <div class="sec-body">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.section-layout {
  display: flex;
  align-items: center;
  padding: 0 5% !important;
}

.sec-no {
  position: absolute;
  right: 5%;
  inset-block: 0;
  display: flex;
  align-items: center;
  font-size: 300px;
  font-weight: 700;
  line-height: 1;
  letter-spacing: -0.04em;
  color: transparent;
  -webkit-text-stroke: 3px rgb(255 255 255 / 22%);
}

.sec-body {
  position: relative;
  z-index: 1;
  max-width: 64%;
}
</style>

<script setup lang="ts">
// Part divider: a large outlined number and the part title. `no` comes from slide frontmatter.
import { isVhs } from '../utils/skin'
import VhsBackdrop from '../components/VhsBackdrop.vue'
import VhsGrain from '../components/VhsGrain.vue'

defineProps<{ no?: string | number }>()
</script>

<template>
  <div class="slidev-layout lec-dark section-layout">
    <VhsBackdrop v-if="isVhs" :sun="false" />
    <div class="sec-no" aria-hidden="true">{{ String(no ?? '').padStart(2, '0') }}</div>
    <div class="sec-body">
      <slot />
    </div>
    <VhsGrain v-if="isVhs" />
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
  top: 50%;
  transform: translateY(-50%);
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

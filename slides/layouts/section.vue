<script setup lang="ts">
// Part divider: a large outlined number, the part title, and the current
// block's woven Li brocade EMC motif tile. `no` comes from slide frontmatter;
// `block` comes from slide frontmatter or deck headmatter.
import { computed } from 'vue'
import { configs } from '@slidev/client'
import { asset } from '../utils/asset'

const props = defineProps<{ no?: string | number, block?: number | string }>()
const blockNo = computed(() => props.block ?? (configs as any).block)
const motif = computed(() => blockNo.value ? asset(`/assets/motif-block${blockNo.value}.png`) : undefined)
</script>

<template>
  <div class="slidev-layout lec-dark section-layout">
    <div class="sec-no" aria-hidden="true">{{ String(no ?? '').padStart(2, '0') }}</div>
    <img v-if="motif" :src="motif" class="sec-motif" alt="" role="presentation">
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
  top: 50%;
  transform: translateY(-50%);
  font-size: 300px;
  font-weight: 700;
  line-height: 1;
  letter-spacing: -0.04em;
  color: transparent;
  -webkit-text-stroke: 3px rgb(255 255 255 / 22%);
}

.sec-motif {
  position: absolute;
  right: 5.5%;
  top: 8%;
  width: 108px;
  height: auto;
  border-radius: 10px;
  border: 1.5px solid rgb(255 252 238 / 22%);
  box-shadow: 0 10px 26px rgb(0 0 0 / 28%);
  pointer-events: none;
  user-select: none;
}

.sec-body {
  position: relative;
  z-index: 1;
  max-width: 64%;
}
</style>

<script setup lang="ts">
// Part divider: the part title and the current block's woven Li brocade EMC
// motif tile, nothing else (the eyebrow already says which part it is). `no` comes from slide frontmatter;
// `block` comes from slide frontmatter or deck headmatter.
import { computed } from 'vue'
import { configs } from '@slidev/client'
import { asset } from '../utils/asset'
import { isVhs } from '../utils/skin'
import VhsBackdrop from '../components/VhsBackdrop.vue'
import VhsGrain from '../components/VhsGrain.vue'

const props = defineProps<{ no?: string | number, block?: number | string }>()
const blockNo = computed(() => props.block ?? (configs as any).block)
const motif = computed(() => blockNo.value ? asset(`/assets/motif-block${blockNo.value}.png`) : undefined)
</script>

<template>
  <div class="slidev-layout lec-dark section-layout">
    <VhsBackdrop v-if="isVhs" :sun="false" />
    <img v-if="motif" :src="motif" class="sec-motif" alt="" role="presentation">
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

.sec-motif {
  position: absolute;
  right: 9%;
  top: 50%;
  transform: translateY(-50%);
  width: 170px;
  height: auto;
  border-radius: 12px;
  pointer-events: none;
  user-select: none;
}

.sec-body {
  position: relative;
  z-index: 1;
  max-width: 64%;
}
</style>

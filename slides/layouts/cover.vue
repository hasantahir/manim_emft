<script setup lang="ts">
// Title slide: projector-proof light Li brocade (v3.4) framing a clean warm-cream
// title pane with the block's woven EMC motif on the right.
import { computed } from 'vue'
import { configs } from '@slidev/client'
import { asset } from '../utils/asset'

const props = defineProps<{ block?: number | string }>()
const blockNo = computed(() => props.block ?? (configs as any).block)
const bg = computed(() => asset(blockNo.value ? `/assets/brocade-block${blockNo.value}.png` : '/assets/brocade-title.png'))
</script>

<template>
  <div class="slidev-layout lec-brocade cover-layout">
    <img :src="bg" class="bro" alt="" role="presentation">
    <div class="cover-body">
      <img :src="asset('/assets/UoG_keyline.svg')" class="cover-logo" alt="University of Glasgow">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.bro {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  user-select: none;
}

.cover-body {
  position: absolute;
  left: 6%;
  top: 24.5%;
  height: 51%;
  width: 72%;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.cover-logo {
  height: 34px;
  width: auto;
  align-self: flex-start;
  margin-bottom: 14px;
}
</style>

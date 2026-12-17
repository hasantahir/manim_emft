<script setup lang="ts">
// Title slide, kept deliberately quiet (coherence principle: nothing on the
// opening slide competes with the title). Plain course paper, one woven band
// along the foot, and the block's woven EMC motif as the single picture.
// The full Li brocade backgrounds stay in public/assets for the site and
// break slides; see brocade/README.md.
import { computed } from 'vue'
import { configs } from '@slidev/client'
import { asset } from '../utils/asset'
import { isVhs } from '../utils/skin'
import VhsBackdrop from '../components/VhsBackdrop.vue'
import VhsGrain from '../components/VhsGrain.vue'
import VhsClipArt from '../components/VhsClipArt.vue'

const props = defineProps<{ block?: number | string }>()
const blockNo = computed(() => props.block ?? (configs as any).block)
const motif = computed(() => blockNo.value ? asset(`/assets/cover-motif-block${blockNo.value}.png`) : undefined)
</script>

<template>
  <div class="slidev-layout lec-brocade cover-layout">
    <VhsBackdrop v-if="isVhs" />
    <img :src="asset('/assets/UoG_keyline.svg')" class="cover-logo" alt="University of Glasgow">
    <div class="cover-body">
      <slot />
    </div>
    <img v-if="motif" :src="motif" class="cover-motif" alt="" role="presentation">
    <img :src="asset('/assets/cover-band.png')" class="cover-band" alt="" role="presentation">
    <VhsClipArt v-if="isVhs" />
    <VhsGrain v-if="isVhs" />
  </div>
</template>

<style scoped>
.cover-logo {
  position: absolute;
  left: 7%;
  top: 9%;
  height: 40px;
  width: auto;
}

.cover-body {
  position: absolute;
  left: 7%;
  top: 0;
  bottom: 0;
  width: 60%;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.cover-motif {
  position: absolute;
  right: 8%;
  top: 50%;
  transform: translateY(-50%);
  width: 19%;
  height: auto;
  image-rendering: pixelated;
  user-select: none;
  pointer-events: none;
}

.cover-band {
  position: absolute;
  left: 7%;
  right: 7%;
  bottom: 7%;
  width: 86%;
  height: auto;
  opacity: 0.9;
  image-rendering: pixelated;
  user-select: none;
  pointer-events: none;
}
</style>

<script setup lang="ts">
// Title slide: University Blue lit from below, the University logo, and an optional line figure for the
// lecture. In the cover slide's frontmatter:  figure: figures/lecture6/cover.svg
import { asset } from '../utils/asset'
import { isVhs } from '../utils/skin'
import VhsBackdrop from '../components/VhsBackdrop.vue'
import VhsGrain from '../components/VhsGrain.vue'
import VhsClipArt from '../components/VhsClipArt.vue'

defineProps<{ figure?: string }>()
</script>

<template>
  <div class="slidev-layout lec-dark cover-layout">
    <VhsBackdrop v-if="isVhs" />
    <img :src="asset('/assets/UoG_logo_boxed.svg')" class="cover-logo" alt="University of Glasgow">
    <div class="cover-body" :class="{ narrow: figure }">
      <slot />
    </div>
    <img v-if="figure" :src="asset(`/${figure}`)" class="cover-figure" alt="" role="presentation">
    <VhsClipArt v-if="isVhs" />
    <VhsGrain v-if="isVhs" />
  </div>
</template>

<style scoped>
/* The artwork carries its own clear space, so the offset puts the shield on the text margin. */
.cover-logo {
  position: absolute;
  left: 2.6%;
  top: 5%;
  width: 21%;
  height: auto;
}

.cover-body {
  position: absolute;
  left: 6%;
  top: 24%;
  bottom: 14%;
  width: 84%;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.cover-body.narrow { width: 51%; }
.cover-body.narrow :deep(.cv-title) { font-size: 49px !important; }

.cover-figure {
  position: absolute;
  right: 5%;
  top: 50%;
  width: 36%;
  transform: translateY(-46%);
}

</style>

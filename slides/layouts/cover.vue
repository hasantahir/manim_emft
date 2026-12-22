<script setup lang="ts">
// Title slide: plain paper, the University logo, and an optional line figure for the
// lecture. In the cover slide's frontmatter:  figure: figures/lecture6/cover.svg
import { asset } from '../utils/asset'

defineProps<{ figure?: string }>()
</script>

<template>
  <div class="slidev-layout lec-plain cover-layout">
    <img :src="asset('/assets/UoG_keyline.svg')" class="cover-logo" alt="University of Glasgow">
    <div class="cover-body" :class="{ narrow: figure }">
      <slot />
    </div>
    <img v-if="figure" :src="asset(`/${figure}`)" class="cover-figure" alt="" role="presentation">
    <div class="cover-rule" />
  </div>
</template>

<style scoped>
.cover-logo {
  position: absolute;
  left: 6%;
  top: 9%;
  height: 40px;
  width: auto;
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

.cover-body.narrow { width: 50%; }

.cover-figure {
  position: absolute;
  right: 5%;
  top: 50%;
  width: 36%;
  transform: translateY(-46%);
}

.cover-rule {
  position: absolute;
  inset: auto 0 0 0;
  height: 6px;
  background: var(--ink);
}
</style>

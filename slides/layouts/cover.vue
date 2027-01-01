<script setup lang="ts">
// Title slide: University Blue lit from below, and an optional line figure for the lecture.
// In the cover slide's frontmatter:  figure: figures/lecture6/cover.svg
// The University logo is only for copies on the University's own servers (Moodle): it is off unless
// the deck is built with VITE_UOG_LOGO=1. See "Logo" in README.md.
import { asset } from '../utils/asset'

defineProps<{ figure?: string }>()
const logo = import.meta.env.VITE_UOG_LOGO === '1'
</script>

<template>
  <div class="slidev-layout lec-dark cover-layout">
    <img v-if="logo" :src="asset('/assets/UoG_logo_boxed.svg')" class="cover-logo" alt="University of Glasgow">
    <div class="cover-body" :class="{ narrow: figure }">
      <slot />
    </div>
    <img v-if="figure" :src="asset(`/${figure}`)" class="cover-figure" alt="" role="presentation">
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

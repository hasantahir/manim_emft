<script setup lang="ts">
// Title slide, after the University template's 50/50 layout: a panel in the block colour with the
// official logo, and an optional line figure on the page beside it. In the cover's frontmatter:
//   figure: figures/lecture6/cover.svg
import { asset } from '../utils/asset'

defineProps<{ figure?: string }>()
</script>

<template>
  <div class="slidev-layout panel-slide tone-panel cover-layout" :class="{ split: figure }">
    <img :src="asset('/assets/UoG_logo_boxed.svg')" class="uog" alt="University of Glasgow">
    <div class="cover-body">
      <slot />
    </div>
    <div v-if="figure" class="cover-half">
      <img :src="asset(`/${figure}`)" class="cover-figure" alt="" role="presentation">
    </div>
  </div>
</template>

<style scoped>
.cover-body { position: absolute; left: 4.4%; top: 27%; width: 78%; }
.split .cover-body { width: 43%; }
.cover-half {
  position: absolute; left: 50%; top: 0; right: 0; bottom: 0; background: #fff; color-scheme: light;
  display: flex; align-items: center; justify-content: center;
}
.cover-figure { width: 82%; max-height: 74%; object-fit: contain; }
</style>

<style>
html.dark .cover-half { background: #011451; color-scheme: dark; }
</style>

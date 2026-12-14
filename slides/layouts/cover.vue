<script setup lang="ts">
// Title slide: Li brocade borders above and below, title in the central pane.
import { asset } from '../utils/asset'
</script>

<template>
  <div class="slidev-layout lec-dark cover-layout">
    <img :src="asset('/assets/brocade-title.png')" class="bro" alt="" role="presentation">
    <img :src="asset('/assets/UoG_keyline_clear.svg')" class="cover-logo" alt="University of Glasgow">
    <div class="cover-body">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.cover-layout { background: #093867 !important; }
.cover-layout::after { display: none; }
.bro { position: absolute; inset: 0; width: 100%; height: 100%; }

.cover-logo {
  position: absolute;
  right: 6%;
  top: 40%;
  height: 52px;
}

.cover-body {
  position: absolute;
  left: 6%;
  top: 32.5%;
  width: 70%;
}
</style>

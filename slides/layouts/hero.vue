<script setup lang="ts">
// Hero slide: one number or one sentence on University Blue, as in a product keynote. Use it for the two or
// three results that a lecture is about, with `chrome: false`. The styles are in style.css (".hero-").
</script>

<template>
  <div class="slidev-layout lec-dark hero-layout">
    <div class="hero-body">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.hero-layout {
  background:
    radial-gradient(58% 60% at 50% 112%, color-mix(in srgb, var(--glow) 74%, transparent), transparent 74%),
    radial-gradient(44% 46% at 50% 42%, rgb(255 255 255 / 7%), transparent 72%),
    #011451 !important;
}
.hero-layout::after { display: none; }
.hero-body { position: absolute; inset: 0 7%; display: flex; flex-direction: column; justify-content: center; }
</style>

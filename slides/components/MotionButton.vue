<script setup lang="ts">
import { useNav } from '@slidev/client'
const { isPrintMode } = useNav()
defineProps<{ playing: boolean }>()
defineEmits<{ toggle: [MouseEvent] }>()
</script>

<template>
  <button v-if="!isPrintMode" type="button" class="mo-btn" :aria-label="playing ? 'Pause animation' : 'Play animation'" @click.stop="$emit('toggle', $event)">
    <svg viewBox="0 0 16 16" aria-hidden="true"><path v-if="playing" d="M5 3h2.2v10H5zM8.8 3H11v10H8.8z" /><path v-else d="M5 2.8 13 8l-8 5.2z" /></svg>
  </button>
</template>

<style scoped>
.mo-btn {
  position: absolute; right: 0; bottom: -6px; width: 28px; height: 28px; display: grid; place-items: center; padding: 0; border: 0; border-radius: 50%;
  background: rgb(var(--ink-rgb) / 10%); cursor: pointer; transition: background-color 200ms ease;
}
.mo-btn:hover { background: rgb(var(--ink-rgb) / 20%); }
.mo-btn svg { width: 14px; height: 14px; fill: var(--ink); }
.mo-btn:focus-visible { outline: 3px solid var(--glow); outline-offset: 2px; }
</style>

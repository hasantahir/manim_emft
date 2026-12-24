<script setup lang="ts">
import { useNav } from '@slidev/client'
const { isPrintMode } = useNav()
defineProps<{ playing: boolean }>()
defineEmits<{ toggle: [MouseEvent] }>()
</script>

<template>
  <button v-if="!isPrintMode" type="button" class="mo-btn" :aria-label="playing ? 'Pause animation' : 'Play animation'" @click.stop="$emit('toggle', $event)">
    {{ playing ? 'Pause' : 'Play' }}
  </button>
</template>

<style scoped>
.mo-btn {
  position: absolute; right: 0; bottom: -4px; padding: 2px 10px; border: 1px solid rgb(var(--ink-rgb) / 30%); border-radius: 999px;
  background: var(--card); color: var(--ink); font: inherit; font-size: 11.5px; font-weight: 600; cursor: pointer;
}
.mo-btn:focus-visible { outline: 3px solid var(--glow); outline-offset: 2px; }
</style>

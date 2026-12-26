<script setup lang="ts">
// The live 3D figures of Tutorial 2 (utils/live/tutorial2.ts), shown by LiveFigure.vue.
import { figures } from '../utils/live/tutorial2'
import LiveFigure from './LiveFigure.vue'
defineProps<{ name: string, alt: string }>()
</script>

<template>
  <LiveFigure :set="figures" :name="name" :alt="alt" />
</template>

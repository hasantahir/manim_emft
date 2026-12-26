<script setup lang="ts">
// The live 3D figures of Tutorial 1 (utils/live/tutorial1.ts), shown by LiveFigure.vue.
import { figures } from '../utils/live/tutorial1'
import LiveFigure from './LiveFigure.vue'
defineProps<{ name: string, alt: string }>()
</script>

<template>
  <LiveFigure :set="figures" :name="name" :alt="alt" />
</template>

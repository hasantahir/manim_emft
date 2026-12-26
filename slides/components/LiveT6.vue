<script setup lang="ts">
// The live 3D figures of Tutorial 6 (utils/live/tutorial6.ts), shown by LiveFigure.vue.
import { figures } from '../utils/live/tutorial6'
import LiveFigure from './LiveFigure.vue'
defineProps<{ name: string, alt: string }>()
</script>

<template>
  <LiveFigure :set="figures" :name="name" :alt="alt" />
</template>

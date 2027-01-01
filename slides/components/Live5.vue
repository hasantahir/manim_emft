<script setup lang="ts">
// The live 3D figures of Lecture 5 (utils/live/lecture5.ts), shown by LiveFigure.vue.
import { figures } from '../utils/live/lecture5'
import LiveFigure from './LiveFigure.vue'
defineProps<{ name: string, alt: string }>()
</script>

<template>
  <LiveFigure :set="figures" :name="name" :alt="alt" />
</template>

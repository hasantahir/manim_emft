<script setup lang="ts">
// The live 3D figures of Lecture 1 (utils/live/lecture1.ts), shown by LiveFigure.vue.
import { figures } from '../utils/live/lecture1'
import LiveFigure from './LiveFigure.vue'
defineProps<{ name: string, alt: string }>()
</script>

<template>
  <LiveFigure :set="figures" :name="name" :alt="alt" />
</template>

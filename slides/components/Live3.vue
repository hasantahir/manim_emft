<script setup lang="ts">
// The live 3D figures of Lecture 3 (utils/live/lecture3.ts), shown by LiveFigure.vue.
import { figures } from '../utils/live/lecture3'
import LiveFigure from './LiveFigure.vue'
defineProps<{ name: string, alt: string }>()
</script>

<template>
  <LiveFigure :set="figures" :name="name" :alt="alt" />
</template>

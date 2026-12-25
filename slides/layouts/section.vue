<script setup lang="ts">
import { computed } from 'vue'
import { configs } from '@slidev/client'

// Section slide: the number and the name of the part, and the topics in it.
// The markdown holds only the title. `part` comes from the frontmatter of the slide,
// and the topics come from `topics` in the headmatter of the deck, as on the outline slide.
const props = defineProps<{ part?: string | number }>()
const parts = computed<string[]>(() => (configs as any).parts ?? [])
const topics = computed<string[]>(() => ((configs as any).topics ?? [])[Number(props.part) - 1] ?? [])
</script>

<template>
  <div class="slidev-layout section-layout">
    <div class="eyebrow">Part {{ part }} of {{ parts.length }}</div>
    <slot />
    <ul class="section-topics">
      <li v-for="t in topics" :key="t">{{ (t.charAt(0).toUpperCase() + t.slice(1)).replace(/'/g, '’') }}</li>
    </ul>
  </div>
</template>

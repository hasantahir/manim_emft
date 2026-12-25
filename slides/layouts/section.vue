<script setup lang="ts">
import { computed } from 'vue'
import { configs } from '@slidev/client'

// Section slide: a full page in a University of Glasgow colour (light yellow for parts 1 and 3, light pink for
// parts 2 and 4; `--section-1` and `--section-2` in style.css), with the name of the part and its topics.
// The markdown holds only the title. `part` comes from the frontmatter of the slide,
// and the topics come from `topics` in the headmatter of the deck, as on the outline slide.
const props = defineProps<{ part?: string | number }>()
const parts = computed<string[]>(() => (configs as any).parts ?? [])
const topics = computed<string[]>(() => ((configs as any).topics ?? [])[Number(props.part) - 1] ?? [])
</script>

<template>
  <div class="slidev-layout section-layout" :class="Number(part) % 2 ? 'section-1' : 'section-2'">
    <div class="eyebrow">Part {{ part }} of {{ parts.length }}</div>
    <slot />
    <ul class="section-topics">
      <li v-for="t in topics" :key="t">{{ (t.charAt(0).toUpperCase() + t.slice(1)).replace(/'/g, '’') }}</li>
    </ul>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { configs } from '@slidev/client'
import { isVhs } from '../utils/skin'
import VhsBackdrop from '../components/VhsBackdrop.vue'
import VhsGrain from '../components/VhsGrain.vue'

// Section slide: a full page in a University of Glasgow colour, with the name of the part and its topics.
// `colour` in the frontmatter of the slide is yellow, pink, cyan or green (values in style.css).
// The markdown holds only the title. `part` comes from the frontmatter of the slide,
// and the topics come from `topics` in the headmatter of the deck, as on the outline slide.
const props = withDefaults(defineProps<{ part?: string | number, colour?: 'yellow' | 'pink' | 'cyan' | 'green' }>(), { colour: 'yellow' })
const parts = computed<string[]>(() => (configs as any).parts ?? [])
const topics = computed<string[]>(() => ((configs as any).topics ?? [])[Number(props.part) - 1] ?? [])
</script>

<template>
  <div class="slidev-layout section-layout" :class="`section-${colour}`">
    <VhsBackdrop v-if="isVhs" :sun="false" />
    <div class="eyebrow">Part {{ part }} of {{ parts.length }}</div>
    <slot />
    <ul class="section-topics">
      <li v-for="t in topics" :key="t">{{ (t.charAt(0).toUpperCase() + t.slice(1)).replace(/'/g, '’') }}</li>
    </ul>
    <VhsGrain v-if="isVhs" />
  </div>
</template>

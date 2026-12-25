<script setup lang="ts">
import { computed } from 'vue'
import { configs } from '@slidev/client'

// Outline of the lecture. Everything comes from the headmatter of the deck:
//   parts:  names of the parts
//   topics: one list of topics for each part (also shown on the section slides)
//   board:  the derivations that are written on the board, in one sentence
const parts = computed<string[]>(() => (configs as any).parts ?? [])
const topics = computed<string[][]>(() => (configs as any).topics ?? [])
const cap = (s: string) => (s.charAt(0).toUpperCase() + s.slice(1)).replace(/'/g, '’')
const board = computed<string>(() => (configs as any).board ?? '')
</script>

<template>
  <div>
    <ol class="lecture-outline">
      <li v-for="(p, i) in parts" :key="p"><b>{{ cap(p) }}</b><br>{{ cap((topics[i] ?? []).join('; ')) }}</li>
    </ol>
    <p v-if="board" class="lecture-board"><b>On the board:</b> {{ board.replace(/'/g, '’') }}</p>
  </div>
</template>

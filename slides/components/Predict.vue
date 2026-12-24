<script setup lang="ts">
// Predict, commit, reveal. The options are plain lines of text while the room
// votes by hand. When `reveal` is true the right one is marked and the others fade.
const props = withDefaults(defineProps<{
  options: string[]
  answer?: number
  reveal?: boolean
  mono?: boolean
}>(), { answer: -1, reveal: false, mono: true })

const letters = 'ABCDEFGH'
</script>

<template>
  <div class="pr" role="list" aria-label="Prediction options">
    <div
      v-for="(o, i) in options"
      :key="i"
      role="listitem"
      class="pr-row"
      :class="{ right: reveal && i === props.answer, dim: reveal && props.answer >= 0 && i !== props.answer }"
    >
      <span class="pr-letter">{{ letters[i] }}</span>
      <span class="pr-text" :class="{ mono }">{{ o }}</span>
      <span v-if="reveal && i === props.answer" class="pr-tick" aria-live="polite">correct</span>
    </div>
  </div>
</template>

<style scoped>
.pr {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.pr-row {
  display: flex;
  align-items: baseline;
  gap: 18px;
  padding: 4px 0;
  transition: opacity 400ms ease;
}

.pr-letter {
  width: 1.4em;
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--accent-text);
}

.pr-text {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--ink);
}

.pr-text.mono {
  font-family: 'JetBrains Mono', monospace;
}

.pr-tick {
  font-size: 1.12rem;
  font-weight: 700;
  letter-spacing: 0.01em;
  color: var(--accent-text);
}

.pr-row.right .pr-text,
.pr-row.right .pr-letter {
  color: var(--accent-text);
}

.pr-row.dim {
  opacity: 0.78;
}

@media (prefers-reduced-motion: reduce) {
  .pr-row {
    transition: none !important;
  }
}
</style>

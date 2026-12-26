<script setup lang="ts">
// Shows its content until click `at`, and from then on the slot `live`, for example a figure with a slider.
// The PDF shows the content. (`$nav.isPrintMode` in a slide does not work for this: it is not set in the PDF export.)
import { useNav, useSlideContext } from '@slidev/client'
defineProps<{ at: number }>()
const { isPrintMode } = useNav(), { $clicks } = useSlideContext()
</script>

<template>
  <slot v-if="isPrintMode || $clicks < at" />
  <slot v-else name="live" />
</template>

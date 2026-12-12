import { defineConfig } from 'vite'

// node_modules may be a link to a shared copy outside this folder; let the dev server
// (used by the PDF export) read the fonts from there.
export default defineConfig({
  server: { fs: { strict: false } },
})

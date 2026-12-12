// Slidev 53 prints the PDF with Playwright but does not ask Chromium for a tagged
// PDF. This adds `tagged: true` and `outline: true` to the one-piece export call
// (idempotent). Run it once after `npm install`; `npm run export:pdf` does so.
import { readdirSync, readFileSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'

const dir = 'node_modules/@slidev/cli/dist'
const file = readdirSync(dir).find(f => /^export-.*\.mjs$/.test(f) && readFileSync(join(dir, f), 'utf8').includes('genPagePdfOnePiece'))
if (!file) throw new Error('Slidev exporter not found; the version may have changed.')
const path = join(dir, file)
let s = readFileSync(path, 'utf8')
if (s.includes('tagged: true')) {
  console.log('Slidev exporter already patched.')
}
else {
  const needle = /(await go\("print"\);\s*await page\.pdf\(\{[\s\S]*?preferCSSPageSize: true)(\s*\}\);)/
  if (!needle.test(s)) throw new Error('Could not find the page.pdf call to patch.')
  s = s.replace(needle, '$1,\n\t\t\ttagged: true,\n\t\t\toutline: true$2')
  writeFileSync(path, s)
  console.log('Patched Slidev exporter: tagged PDF and outline enabled.')
}

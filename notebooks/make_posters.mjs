// Still images of each notebook's slide view, for the PDF export and as the
// placeholder while Python starts. Needs marimo and Playwright:
//   node notebooks/make_posters.mjs
// Writes slides/public/notebooks/posters/<name>.png at the size of the slide
// iframe (878 x 400 CSS px) and 2x pixel density.
import { spawn } from 'node:child_process'
import { mkdirSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'

const require = createRequire(import.meta.url)
const { chromium } = require('playwright')
const here = dirname(fileURLToPath(import.meta.url))
const out = join(here, '../slides/public/notebooks/posters')
mkdirSync(out, { recursive: true })

// Give poster names as arguments to redo only those, e.g. node make_posters.mjs l8_smith_match-l8
const only = process.argv.slice(2)
const jobs = [
  ['l4_fdtd_wave', ''],
  ['l5_lossy_wave', ''],
  ['l6_shielding_budget', ''],
  ['l6_shielding_budget', 't=1000&slot=100&f=1e9', 'l6_shielding_budget-t1'],
  ['l6_shielding_budget', 't=1000&slot=100&f=3e7', 'l6_shielding_budget-l6'],
  ['l7_laplace_relaxation', ''],
  ['l8_smith_match', ''],
  ['l8_smith_match', 'R=20&X=40&f0=2.4', 'l8_smith_match-l8'],
  ['l8_smith_match', 'R=60&X=30', 'l8_smith_match-t2'],
]

const browser = await chromium.launch()
let port = 2790
for (const [name, params, poster] of jobs) {
  if (only.length && !only.includes(poster ?? name)) continue
  port++
  const srv = spawn('marimo', ['run', join(here, `${name}.py`), '--headless', '--port', String(port), '--no-token'], { stdio: 'ignore' })
  await new Promise(r => setTimeout(r, 6000))
  const page = await browser.newPage({ viewport: { width: 878, height: 400 }, deviceScaleFactor: 2 })
  await page.goto(`http://localhost:${port}/?embed${params ? `&${params}` : ''}`, { waitUntil: 'networkidle' })
  await page.locator('marimo-slider').first().waitFor({ state: 'attached', timeout: 60000 })
  await page.waitForTimeout(6000)
  await page.screenshot({ path: join(out, `${poster ?? name}.png`) })
  await page.close()
  srv.kill()
  console.log('poster', poster ?? name)
}
await browser.close()

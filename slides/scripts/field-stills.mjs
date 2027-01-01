// Still images of the live 3D fields (FieldProbe.vue, LoopToPoint.vue, LiveFigure.vue), for the PDF, for browsers without WebGL and for
// the moment before the live picture is ready.
// Usage: serve a built deck, then   node scripts/field-stills.mjs http://localhost:4173/ public/figures3d/lecture3
// Files: <scene>-<state>.webp and <scene>-<state>-dark.webp, with transparent background. State n is the picture after
// n clicks. LiveFigure.vue says how many states a figure has. For the other fields, add a new scene to `stills` in
// utils/fieldScenes.ts, and to `states` here if it does not have two states. A figure on two slides is taken at its largest size.
// Names after the folder make only these figures:   ... public/figures3d/lecture3 meters trace
// Set CHROME=/path/to/chrome if Playwright's own Chromium is not installed.
import { mkdirSync, writeFileSync } from 'node:fs'
import { chromium } from 'playwright-chromium'

const [url = 'http://localhost:4173/', out = 'public/figures3d/lecture3', ...only] = process.argv.slice(2)
const states = { partials: 1, laws: 1, loop: 4 }
mkdirSync(out, { recursive: true })
const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] })
for (const scheme of ['light', 'dark']) {
  const page = await browser.newPage({ viewport: { width: 980, height: 552 }, deviceScaleFactor: 2, colorScheme: scheme, reducedMotion: 'reduce' })
  await page.goto(`${url}?print=true#/1`)                     // here all slides are in one document
  await page.locator('[data-still]').first().waitFor({ state: 'attached' })
  await page.waitForTimeout(1500)
  const slides = await page.evaluate(() => [...document.querySelectorAll('[data-slidev-no]')].flatMap((s) => { const f = s.querySelector('div[data-still]'); return f ? [[s.dataset.slidevNo, f.dataset.still, f.dataset.states, f.offsetWidth * f.offsetHeight]] : [] }))
  const largest = slides.filter(([n, name, , size]) => !slides.some(([m, same, , other]) => same === name && (other > size || (other === size && +m < +n))))
  if (!slides.length) throw new Error('no slide with a live field found')
  for (const [n, name, count] of largest.filter(([, name]) => !only.length || only.includes(name))) for (let k = 0; k < (count ?? states[name] ?? 2); k++) {
    await page.goto(`${url}?still=${name}&state=${k}#/${n}?clicks=${k}`)
    const box = page.locator(`[data-slidev-no="${n}"] [data-still][data-live]`)
    await box.waitFor()
    if (name === 'curl' && k) await box.locator('input').first().evaluate((e) => { e.value = '0.6'; e.dispatchEvent(new Event('input', { bubbles: true })) })      // the wheel stands inside the wire
    await page.waitForTimeout(1200)
    // `:is(#a#b#c, *)` matches everything and is stronger than every rule of the theme.
    await page.addStyleTag({ content: ':is(#a#b#c, *), :is(#a#b#c, *)::before, :is(#a#b#c, *)::after { background: transparent !important; box-shadow: none !important; } [data-still] button { visibility: hidden !important; }' })
    const png = await box.screenshot({ omitBackground: true })
    const webp = await page.evaluate(async (b64) => {
      const img = new Image()
      img.src = `data:image/png;base64,${b64}`
      await img.decode()
      const c = Object.assign(document.createElement('canvas'), { width: img.width, height: img.height })
      c.getContext('2d').drawImage(img, 0, 0)
      return c.toDataURL('image/webp', 0.82).split(',')[1]
    }, png.toString('base64'))
    const file = `${out}/${name}-${k}${scheme === 'dark' ? '-dark' : ''}.webp`
    writeFileSync(file, Buffer.from(webp, 'base64'))
    console.log(`${file}  ${Math.round(webp.length * 0.75 / 1024)} kB`)
  }
  await page.close()
}
await browser.close()

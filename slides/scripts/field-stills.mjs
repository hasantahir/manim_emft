// Still images of the live 3D fields (FieldProbe.vue, LoopToPoint.vue) for the PDF and for browsers without WebGL.
// Usage: serve a built deck, then   node scripts/field-stills.mjs http://localhost:4173/ public/figures3d/lecture3
// Every slide is opened at its last click (the loop at its first) with reduced motion. The background is transparent.
// Files: <scene>.webp and <scene>-dark.webp. Set CHROME=/path/to/chrome if Playwright's own Chromium is not installed.
import { mkdirSync, writeFileSync } from 'node:fs'
import { chromium } from 'playwright-chromium'

const [url = 'http://localhost:4173/', out = 'public/figures3d/lecture3'] = process.argv.slice(2)
mkdirSync(out, { recursive: true })
const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] })
for (const scheme of ['light', 'dark']) {
  const page = await browser.newPage({ viewport: { width: 980, height: 552 }, deviceScaleFactor: 2, colorScheme: scheme, reducedMotion: 'reduce' })
  await page.goto(`${url}?print=true#/1`)                     // here all slides are in one document
  await page.locator('.fp-still, .lp-still').first().waitFor({ state: 'attached' })
  await page.waitForTimeout(1500)
  const slides = await page.evaluate(() => [...document.querySelectorAll('[data-slidev-no]')].filter(s => s.querySelector('.fp-still, .lp-still')).map(s => s.dataset.slidevNo))
  if (!slides.length) throw new Error('no slide with a live field found')
  await page.goto(url)
  for (const n of slides) {
    await page.goto(`${url}#/${n}?clicks=4`)
    const box = page.locator(`[data-slidev-no="${n}"] [data-still]`)
    await box.locator('canvas').waitFor()
    await page.waitForTimeout(3500)
    const name = await box.getAttribute('data-still')
    if (name === 'loop') {                                   // the eight small loops tell more than the point
      await page.goto(`${url}#/${n}?clicks=1`)
      await page.waitForTimeout(1500)
    }
    if (name === 'curl') {                                   // the wheel stands inside the wire
      await box.locator('input').first().evaluate((e) => { e.value = '0.6'; e.dispatchEvent(new Event('input', { bubbles: true })) })
      await page.waitForTimeout(500)
    }
    await page.addStyleTag({ content: '*, *::before, *::after { background: transparent !important; box-shadow: none !important; } [data-still] button { visibility: hidden !important; }' })
    const png = await box.screenshot({ omitBackground: true })
    const webp = await page.evaluate(async (b64) => {
      const img = new Image()
      img.src = `data:image/png;base64,${b64}`
      await img.decode()
      const c = Object.assign(document.createElement('canvas'), { width: img.width, height: img.height })
      c.getContext('2d').drawImage(img, 0, 0)
      return c.toDataURL('image/webp', 0.86).split(',')[1]
    }, png.toString('base64'))
    const file = `${out}/${name}${scheme === 'dark' ? '-dark' : ''}.webp`
    writeFileSync(file, Buffer.from(webp, 'base64'))
    console.log(`${file}  ${Math.round(webp.length * 0.75 / 1024)} kB`)
    await page.reload()
  }
  await page.close()
}
await browser.close()

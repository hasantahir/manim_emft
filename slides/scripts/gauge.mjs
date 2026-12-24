// Gauge a built deck: accessibility (axe-core, WCAG 2.2 A and AA) and the design factors that can be counted.
//   node scripts/gauge.mjs dist/lecture6 [dist/lecture7 ...] [--json] [--slides]
// Set CHROME=/path/to/chrome if Playwright's own Chromium is not installed.
// Only slides up to the closing slide are counted, because what follows is for home study.
// It counts what is there. Whether a figure explains, or an alt text says the right thing, needs a person.
import { createServer } from 'node:http'
import { readFile } from 'node:fs/promises'
import { createRequire } from 'node:module'
import { extname, join, resolve } from 'node:path'
import { chromium } from 'playwright-chromium'

const args = process.argv.slice(2), decks = args.filter(a => !a.startsWith('--'))
const axeSource = await readFile(createRequire(import.meta.url).resolve('axe-core/axe.min.js'), 'utf8')
const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.json': 'application/json' }
const median = v => { const s = [...v].sort((a, b) => a - b); return s.length ? s[Math.floor(s.length / 2)] : 0 }
const share = (v, n) => `${Math.round(100 * v / n)}%`
const browser = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {})
const report = []
for (const deck of decks) {
  const root = resolve(deck)
  const server = createServer(async (q, r) => {
    const f = join(root, decodeURIComponent(new URL(q.url, 'http://x').pathname).replace(/\/$/, '/index.html'))
    try { const b = await readFile(f); r.writeHead(200, { 'content-type': types[extname(f)] ?? 'application/octet-stream' }); r.end(b) } catch { r.writeHead(404); r.end() }
  })
  await new Promise(r => server.listen(0, '127.0.0.1', r))
  const url = `http://127.0.0.1:${server.address().port}`
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, colorScheme: 'light' })
  await page.goto(`${url}/?print=true#/1`); await page.waitForTimeout(2500)
  const total = await page.evaluate(() => document.querySelectorAll('[data-slidev-no]').length)
  const slides = []
  for (let n = 1; n <= total; n++) {
    await page.goto(`${url}/?print=true#/${n}`); await page.waitForTimeout(450)
    const s = await page.evaluate((n) => {
      const root = document.querySelector(`.slidev-page-${n}`), lay = root?.querySelector('.slidev-layout'); if (!lay) return null
      const k = lay.getBoundingClientRect().width / 980                     // CSS pixels per slide pixel; the slide is 980 wide
      const w = document.createTreeWalker(lay, NodeFilter.SHOW_TEXT); let words = 0, node; const sizes = []
      while ((node = w.nextNode())) {
        const e = node.parentElement, t = node.textContent.trim()
        if (!t || e.closest('.katex, svg, style, script, [aria-hidden="true"], .sr, button') || !e.getClientRects().length) continue
        const c = t.split(/\s+/).filter(x => /[\p{L}\p{N}]/u.test(x)).length; words += c
        const h = parseFloat(getComputedStyle(e).fontSize)
        for (let i = 0; i < c; i++) sizes.push(h * 960 / 980)               // points on a 13.33 inch slide
      }
      const figs = [...lay.querySelectorAll('img, svg[role="img"], video, .vid-media')].filter(e => e.getBoundingClientRect().width > 120 * k && !/logo/i.test(e.className?.baseVal ?? e.className ?? ''))
      const alt = figs.filter(e => e.tagName === 'IMG' && !e.getAttribute('role')).map(e => (e.getAttribute('alt') ?? '').trim().split(/\s+/).filter(Boolean).length)
      return { title: root.querySelector('h1')?.innerText.replace(/\s+/g, ' ').trim() ?? '', words, sizes, figure: figs.length > 0, noAlt: alt.filter(x => !x).length,
        motion: !!lay.querySelector('animateMotion, .mo-btn, .tl, video, .vid-media, .loop3d'), step: !!lay.querySelector('.slidev-vclick-target'), task: !!lay.querySelector('.cues'), end: lay.classList.contains('end-layout') }
    }, n)
    if (!s) continue
    await page.evaluate(axeSource)
    const axe = await page.evaluate(n => window.axe.run(`.slidev-page-${n}`, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] }).then(r => r.violations.map(v => `${v.id} (${v.nodes.length})`)), n)
    slides.push({ n, ...s, axe }); if (s.end) break
  }
  const body = slides.filter(s => s.n > 1 && !s.end), sizes = body.flatMap(s => s.sizes), titles = slides.map(s => s.title)
  const r = {
    deck: deck.split('/').pop(), slides: slides.length,
    'axe violations': slides.reduce((a, s) => a + s.axe.length, 0), 'slides without a title': titles.filter(t => !t).length, 'repeated titles': titles.length - new Set(titles).size, 'figures without alt text': slides.reduce((a, s) => a + s.noAlt, 0),
    'words per slide, median': median(body.map(s => s.words)), 'words per slide, most': Math.max(...body.map(s => s.words)), 'text size, median (pt)': +median(sizes).toFixed(1), 'words at 18 pt or more': share(sizes.filter(x => x >= 18).length, sizes.length),
    'slides with a figure': share(body.filter(s => s.figure).length, body.length), 'slides with motion': share(body.filter(s => s.motion).length, body.length), 'slides built step by step': share(body.filter(s => s.step).length, body.length), 'slides with a student task': share(body.filter(s => s.task).length, body.length),
  }
  report.push({ r, slides }); await page.close(); server.close()
}
await browser.close()
if (args.includes('--json')) console.log(JSON.stringify(report.map(x => x.r)))
else for (const { r, slides } of report) {
  console.log(`\n${r.deck}`); for (const [k, v] of Object.entries(r).slice(1)) console.log(`  ${k.padEnd(28)} ${v}`)
  for (const s of slides) if (s.axe.length || args.includes('--slides')) console.log(`    ${String(s.n).padStart(2)} ${String(s.words).padStart(3)} words  ${s.title}${s.axe.length ? '  axe: ' + s.axe.join(', ') : ''}`)
}

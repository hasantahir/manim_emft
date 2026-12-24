// WCAG 2.1 AA contrast check for every piece of text on every slide.
// Usage: node scripts/check-contrast.mjs [url]   (default http://localhost:4173; serve dist/ first)
// Set CHROME=/path/to/chrome if Playwright's own Chromium is not installed.
// For each slide (final click state, as in the PDF) the script
//   1. records every text run, its computed colour and its box (for equations, the visible
//      KaTeX text, not the hidden MathML copy for screen readers),
//   2. hides all text and screenshots the slide, so the real background
//      (gradients, glow, boxes) is measured and not assumed,
//   3. composites the text colour over the median background pixel in the box
//      and compares: 4.5:1 for normal text, 3:1 for large text (24 px, or 18.7 px bold).
import { chromium } from 'playwright-chromium'
import { PNG } from 'pngjs'
const url = process.argv[2] || 'http://localhost:4173'
const scheme = process.argv[3] || 'light'

const lin = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4 }
const lum = ([r, g, b]) => 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)
const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05) }
const hex = c => '#' + c.map(v => Math.round(v).toString(16).padStart(2, '0')).join('')

;(async () => {
  const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {})
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, colorScheme: scheme })
  await p.goto(`${url}/?print=true#/1`)
  await p.waitForTimeout(2500)
  const n = await p.evaluate(() => document.querySelectorAll('[data-slidev-no]').length)
  const fails = []
  let checked = 0
  for (let i = 0; i < n; i++) {
    await p.goto(`${url}/?print=true#/${i + 1}`)
    await p.addStyleTag({ content: '*,*::before,*::after{transition:none!important;animation:none!important}' })
    await p.waitForTimeout(700)
    const slide = p.locator(`.slidev-page-${i + 1}`)
    const runs = await slide.evaluate((root) => {
      const out = []
      const rb = (document.querySelector('.slidev-slide-container') || root).getBoundingClientRect()
      const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT)
      let node
      while ((node = walker.nextNode())) {
        const t = node.textContent.trim()
        if (!t) continue
        const el = node.parentElement
        if (!el || el.closest('.katex-mathml') || (el.closest('[aria-hidden="true"]') && !el.closest('.katex-html')) || el.closest('.a11y-title')) continue
        const cs = getComputedStyle(el)
        if (cs.visibility === 'hidden' || cs.display === 'none') continue
        let op = 1
        for (let e = el; e && e !== root; e = e.parentElement) op *= parseFloat(getComputedStyle(e).opacity)
        if (op < 0.05) continue
        const isSvg = el instanceof SVGElement
        const color = isSvg ? cs.fill : cs.color
        const range = document.createRange()
        range.selectNodeContents(node)
        const r = range.getBoundingClientRect()
        if (r.width < 2 || r.height < 2) continue
                out.push({ t: t.slice(0, 40), color, op, size: parseFloat(cs.fontSize) * (isSvg ? (el.ownerSVGElement?.getBoundingClientRect().width / (el.ownerSVGElement?.viewBox?.baseVal?.width || 1) || 1) : 1), weight: parseInt(cs.fontWeight) || 400, x: r.left - rb.left, y: r.top - rb.top, w: r.width, h: r.height })
      }
      return out
    })
    // hide text, screenshot background
    await p.addStyleTag({ content: '.__nt text,.__nt tspan{fill:transparent!important}.__nt *{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;-webkit-text-stroke-color:transparent!important;caret-color:transparent!important}' })
    const cont = p.locator('.slidev-slide-container').first()
    await cont.evaluate(el => el.classList.add('__nt'))
    const png = await cont.screenshot()
    await cont.evaluate(el => el.classList.remove('__nt'))
    const img = PNG.sync.read(png)
    const sx = img.width / (await cont.evaluate(el => el.getBoundingClientRect().width))
    for (const r of runs) {
      const m = r.color.match(/rgba?\(([^)]+)\)/)
      if (!m) continue
      const [cr, cg, cb, ca = 1] = m[1].split(/[ ,\/]+/).map(Number)
      const alpha = ca * r.op
      const rs = [[], [], []]
      const x0 = Math.max(0, Math.floor(r.x * sx)), x1 = Math.min(img.width - 1, Math.ceil((r.x + r.w) * sx))
      const y0 = Math.max(0, Math.floor(r.y * sx)), y1 = Math.min(img.height - 1, Math.ceil((r.y + r.h) * sx))
      for (let y = y0; y <= y1; y += 2) for (let x = x0; x <= x1; x += 2) {
        const k = (y * img.width + x) * 4
        rs[0].push(img.data[k]); rs[1].push(img.data[k + 1]); rs[2].push(img.data[k + 2])
      }
      if (!rs[0].length) continue
      const med = rs.map(a => a.sort((p, q) => p - q)[Math.floor(a.length / 2)])
      const fg = [cr, cg, cb].map((v, j) => v * alpha + med[j] * (1 - alpha))
      const px = r.size
      const large = px >= 24 || (px >= 18.66 && r.weight >= 700)
      const need = large ? 3 : 4.5
      const got = ratio(fg, med)
      checked++
      if (got < need - 0.02) fails.push({ slide: i + 1, text: r.t, fg: hex(fg), bg: hex(med), got: got.toFixed(2), need, px: Math.round(px) })
    }
  }
  await b.close()
  const seen = new Map()
  for (const f of fails) {
    const key = `${f.fg} on ${f.bg}`
    if (!seen.has(key)) seen.set(key, { ...f, n: 0, slides: new Set() })
    const e = seen.get(key); e.n++; e.slides.add(f.slide)
  }
  console.log(`${checked} text runs checked on ${n} slides; ${fails.length} below WCAG AA`)
  for (const e of [...seen.values()].sort((a, b) => b.n - a.n).slice(0, 40)) {
    console.log(`${e.fg} on ${e.bg}  ratio ${e.got} (need ${e.need})  x${e.n}  e.g. slide ${[...e.slides][0]} "${e.text}" ${e.px}px  slides ${[...e.slides].slice(0, 8).join(',')}`)
  }
  process.exit(fails.length ? 1 : 0)
})()

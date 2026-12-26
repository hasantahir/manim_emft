#!/usr/bin/env node
// Turn a built deck into one HTML file that opens with a double click, without a server or the internet.
//
//   node scripts/build-offline.mjs dist/moodle-lecture3 out/slides.html [videos.json]
//
// A browser does not load the modules of a normal build from the disk (file://), so this joins them into
// one classic script and puts the styles, fonts, figures, captions and short loops inside the page.
// The lecture videos stay outside, in a folder next to the page: videos.json gives their new places,
// {"videos/part2/P2-15-Curl.mp4": "videos/15 Curl.mp4"}. utils/asset.ts finds everything through __OFFLINE__.
import { mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs'
import { dirname, extname, join, relative, resolve, sep } from 'node:path'
import { rolldown } from 'rolldown'
import { parseAst } from 'rolldown/parseAst'

const [deck, out, videosFile] = process.argv.slice(2)
if (!out) { console.error('Usage: node scripts/build-offline.mjs <built deck> <page.html> [videos.json]'); process.exit(1) }
const root = resolve(deck)
const videos = videosFile ? JSON.parse(readFileSync(videosFile, 'utf8')) : {}

const TYPES = {
  '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp',
  '.woff2': 'font/woff2', '.vtt': 'text/vtt', '.mp4': 'video/mp4',
}
// Not videos/external/: those are clips of third parties.
const MEDIA = /^(figures|figures3d|assets|notebooks\/posters|videos(?!\/external)|videos3d)\//
const MEDIA_IN_CODE = /[`"'](\.?\/)?(figures|figures3d|assets|videos|videos3d)\//
// Alphabets that the course does not use: leaving their fonts out saves about 0.3 MB.
const UNUSED_FONT = /-(cyrillic|cyrillic-ext|devanagari|vietnamese)-/

const files = readdirSync(root, { recursive: true, withFileTypes: true })
  .filter(f => f.isFile()).map(f => relative(root, join(f.parentPath, f.name)).split(sep).join('/')).sort()
const dataUrl = path => `data:${TYPES[extname(path)]};base64,${readFileSync(join(root, path)).toString('base64')}`

// ---- Media ----
const media = {}
for (const f of files) {
  if (!MEDIA.test(f) || !TYPES[extname(f)] || extname(f) === '.woff2') continue
  if (f.startsWith('videos/') && f.endsWith('.mp4')) media[f] = encodeURI(videos[f] ?? f)
  else media[f] = dataUrl(f)
}
const known = path => media[path.replace(/^\.?\//, '')] !== undefined

// ---- Script ----
// Components pass their paths through asset(), which asks __OFFLINE__. An <img src="figures/..."> in a slide
// does not, so put the look-up in the code of every src. Slidev's list of images to load ahead becomes empty.
function lookUpFigures(code) {
  const found = []
  const visit = (node) => {
    if (!node || typeof node !== 'object') return
    if (Array.isArray(node)) { node.forEach(visit); return }
    if (node.type === 'Property' && !node.computed) {
      const name = node.key.name ?? node.key.value, { value } = node
      const text = value.type === 'Literal' ? value.value
        : value.type === 'TemplateLiteral' && !value.expressions.length ? value.quasis[0].value.cooked : undefined
      if (name === 'src' && typeof text === 'string' && known(text)) { found.push([value, `__OFFLINE__(${JSON.stringify(text)})`]); return }
      if (name === 'images' && value.type === 'ArrayExpression') { found.push([value, '[]']); return }
    }
    for (const key in node) visit(node[key])
  }
  visit(parseAst(code))
  for (const [node, text] of found.sort((a, b) => b[0].start - a[0].start))
    code = code.slice(0, node.start) + text + code.slice(node.end)
  return code
}

const page = readFileSync(join(root, 'index.html'), 'utf8')
const entry = page.match(/<script type="module"[^>]*src="\.\/([^"]+)"/)[1]
const bundle = await rolldown({
  input: join(root, entry),
  logLevel: 'silent',
  plugins: [{
    name: 'offline-page',
    transform(code) {
      code = code
        .replace(/__vite__mapDeps\(\[[\d,]*\]\)/g, '[]')        // the styles are in the page
        .replace(/new URL\(([`"'])\.\.\/([\w.-]+)\1,\s*import\.meta\.url\)\.href/g, (all, _, name) =>
          files.includes(`assets/${name}`) ? JSON.stringify(dataUrl(`assets/${name}`)) : all)
        .replace(/import\.meta\.url/g, 'document.baseURI')
      return { code: MEDIA_IN_CODE.test(code) ? lookUpFigures(code) : code, map: null }
    },
  }],
})
const { output } = await bundle.generate({ format: 'iife', codeSplitting: false, minify: true })
if (output.length !== 1) throw new Error(`Expected one script, got ${output.map(o => o.fileName).join(', ')}`)

// ---- Styles: those of the page first, then those that a slide loads ----
const first = [...page.matchAll(/<link rel="stylesheet"[^>]*href="\.\/([^"]+)"/g)].map(m => m[1])
const css = [...first, ...files.filter(f => f.endsWith('.css') && !first.includes(f))].map(f => readFileSync(join(root, f), 'utf8')
  .replace(/@font-face\s*\{[^}]*\}/g, (face) => {
    const font = face.match(/url\(([^)]*\.woff2)\)/)?.[1]
    if (!font || UNUSED_FONT.test(font)) return ''
    return face.replace(/src:[^;}]*/, `src:url(${font}) format("woff2")`)
  })
  .replace(/url\((["']?)(?!data:|#|https?:)([^)"']+)\1\)/g, (all, _, url) => {
    const path = join(dirname(f), url).split(sep).join('/')
    if (!files.includes(path)) throw new Error(`${f} names ${url}, which is not in the deck`)
    return `url(${dataUrl(path)})`
  })).join('\n')

// ---- Page ----
const lookUp = `const media = JSON.parse(document.getElementById('offline-media').textContent), clips = {}
window.__OFFLINE__ = (path) => {
  const key = path.replace(/^\\.?\\//, ''), url = media[key]
  if (!url || !url.startsWith('data:video/')) return url
  // Safari plays a video from a blob, but not from a data address.
  return clips[key] ??= URL.createObjectURL(new Blob([Uint8Array.from(atob(url.slice(url.indexOf(',') + 1)), c => c.charCodeAt(0))], { type: 'video/mp4' }))
}`
const safe = js => js.replace(/<\/(script)/gi, '<\\/$1').replace(/<!--/g, '<\\!--')
const html = page
  .replace(/\s*<script type="module"[^>]*><\/script>/, '')
  .replace(/\s*<link rel="(modulepreload|preload|stylesheet|icon)"[^>]*>/g, '')
  .replace('</head>', () => `<style>\n${css}\n</style>\n</head>`)
  .replace('</body>', () => `<script type="application/json" id="offline-media">${JSON.stringify(media).replace(/</g, '\\u003c')}</script>
<script>{ ${lookUp} }</script>
<script>${safe(output[0].code)}</script>
</body>`)
mkdirSync(dirname(resolve(out)), { recursive: true })
writeFileSync(out, html)
console.log(`${out}: ${(Buffer.byteLength(html) / 1e6).toFixed(1)} MB`)

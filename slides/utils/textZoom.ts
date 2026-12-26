// Some phone apps show web pages in a view that enlarges all text by the font size of the system settings (Android WebView:
// "Font size: Large" is 115%). A slide is a picture of fixed size, so larger text leaves its place and runs over the footer.
// This measures the enlargement and divides it out of every absolute font size. Browsers do not need it, and there it does nothing.
export function fixTextZoom() {
  if (typeof document === 'undefined') return
  const root = document.documentElement
  root.style.fontSize = '16px'
  const probe = document.createElement('div')
  probe.id = 'text-zoom-probe'
  probe.style.cssText = 'position:absolute;top:0;left:0;visibility:hidden;pointer-events:none;font-size:100px;line-height:1;width:100rem'
  probe.textContent = 'x'
  document.body.append(probe)
  const box = probe.getBoundingClientRect()
  probe.remove()
  const text = box.height / 100, rem = box.width / 1600       // enlargement of text, and of lengths in rem
  if (Math.abs(text - 1) < 0.01 && Math.abs(rem - 1) < 0.01) return
  root.style.fontSize = `${16 / rem}px`
  document.body.style.fontSize = `${16 / text}px`
  const scaled = (v: string) => `calc((${v}) * ${/rem/.test(v) ? rem / text : 1 / text})`
  const absolute = /\d(px|rem|pt)|var\(/

  const done = new WeakSet<object>()
  function rules(list: CSSRuleList) {
    for (const r of list as unknown as any[]) {
      if (done.has(r)) continue
      done.add(r)
      const v = r.style?.getPropertyValue?.('font-size')
      if (v && absolute.test(v) && !/^(html|:root|body)$/.test(r.selectorText ?? '')) r.style.setProperty('font-size', scaled(v), r.style.getPropertyPriority('font-size'))
      if (r.cssRules?.length) rules(r.cssRules)
    }
  }
  function sheets() { for (const s of [...document.styleSheets, ...document.adoptedStyleSheets]) { try { rules(s.cssRules) } catch { /* a sheet of another site */ } } }
  function inline(el: Element) {
    for (const e of [el, ...el.querySelectorAll('[style*="font-size"], [font-size]')] as (HTMLElement | SVGElement)[]) {
      if (done.has(e)) continue
      const s = e.style?.fontSize, a = e.getAttribute?.('font-size')
      if (s && absolute.test(s)) { done.add(e); e.style.fontSize = scaled(s) }
      else if (!s && a) { done.add(e); e.style.fontSize = scaled(/[a-z%]/.test(a) ? a : `${a}px`) }
    }
  }
  sheets()
  inline(document.body)
  // The style and the elements of a slide arrive when the slide is loaded.
  new MutationObserver((list) => {
    sheets()
    for (const m of list) for (const n of m.addedNodes) if (n instanceof Element && root.contains(n)) inline(n)
  }).observe(root, { childList: true, subtree: true })
  document.addEventListener('load', (e) => { if ((e.target as Element)?.tagName === 'LINK') sheets() }, true)
}

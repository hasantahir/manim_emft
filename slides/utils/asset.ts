// Resolve public/ asset paths so they work both under `slidev dev` (base `/`)
// and subpath static builds (`slidev build --base ./` on GitHub Pages or Moodle).
export function asset(path?: string): string | undefined {
  if (!path) return undefined
  if (/^(https?:)?\/\//.test(path) || path.startsWith('data:')) return path
  const base = import.meta.env.BASE_URL || '/'
  if (path.startsWith('/')) return `${base}${path.slice(1)}`
  return `${base}${path}`
}

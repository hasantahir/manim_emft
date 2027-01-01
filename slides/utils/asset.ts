// The offline copy of a deck is one HTML file (scripts/build-offline.mjs). It holds the pictures and
// captions itself, and this function gives the address of each of them. Undefined in every other build.
export const offline = (globalThis as { __OFFLINE__?: (path: string) => string | undefined }).__OFFLINE__

// Resolve public/ asset paths so they work both under `slidev dev` (base `/`)
// and subpath static builds (`slidev build --base ./` on GitHub Pages or Moodle).
export function asset(path?: string): string | undefined {
  if (!path) return undefined
  if (offline) {
    const held = path.match(/^\/?((data|blob):.*)/s)     // already an address, perhaps from `/${src}`
    const inPage = held ? held[1] : offline(path)
    if (inPage) return inPage
  }
  if (/^(https?:)?\/\//.test(path) || path.startsWith('data:')) return path
  const base = import.meta.env.BASE_URL || '/'
  if (path.startsWith('/')) return `${base}${path.slice(1)}`
  return `${base}${path}`
}

// Resolve lecture video MP4 URLs.
// Locally (when VITE_VIDEO_BASE_URL is unset), videos load from public/videos/.
// When VITE_VIDEO_BASE_URL is set (e.g. a GitHub Release download URL, R2/S3
// bucket, or university media server), MP4s stream from that origin while
// posters and WebVTT captions stay local in public/videos/.
// Set VITE_VIDEO_FLAT=1 for flat hosts (auto-enabled for GitHub Releases).
export function videoAsset(path?: string): string | undefined {
  if (!path) return undefined
  if (/^(https?:)?\/\//.test(path) || path.startsWith('data:')) return path
  const remoteBase = (import.meta.env.VITE_VIDEO_BASE_URL || '').trim().replace(/\/+$/, '')
  // Only the big lecture videos under videos/ are hosted remotely; short clips kept in git
  // (videos3d/) always load locally.
  if (!remoteBase || !/^\/?videos\//.test(path)) return asset(path)

  const rel = path.replace(/^\/?videos\//, '').replace(/^\/+/, '')
  const isFlat = import.meta.env.VITE_VIDEO_FLAT === '1'
    || /github\.com\/[^/]+\/[^/]+\/releases\/download\//i.test(remoteBase)
  const target = isFlat ? (rel.split('/').pop() || rel) : rel
  return `${remoteBase}/${target}`
}

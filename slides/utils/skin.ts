import { configs } from '@slidev/client'

// The look of the decks. 'classic' is the course paper and Li brocade look;
// 'vhs' is the public-access VHS look (grain, scanlines, on-screen display).
// Choose it without touching the slides:
//   VITE_SKIN=vhs npx slidev lecture6.md      (one run, any deck)
//   skin: vhs                                  (one line in a deck's headmatter)
// The environment variable wins over the headmatter.
export type Skin = 'classic' | 'vhs'

export const skin: Skin = ((import.meta.env.VITE_SKIN as string | undefined)
  || (configs as any).skin
  || 'classic') as Skin

export const isVhs = skin === 'vhs'

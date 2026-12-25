// @ts-expect-error - Slidev ships its UnoCSS config without types
import config from '@slidev/client/uno.config'
import { mergeConfigs } from 'unocss'

// Noto Sans for text, JetBrains Mono for code. Both ship as npm packages so
// the deck builds and presents without a network connection.
const sans = '"Noto Sans Variable", "Noto Sans", "Noto Sans SC", ui-sans-serif, system-ui, sans-serif'
const mono = '"JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace'

// Course palette: the navy and cream of the UESTC(HN) 1005 decks, with the
// soft accent family used in the GOSIM talk.
export default mergeConfigs([
  config,
  {
    theme: {
      colors: {
        ink: 'var(--ink)',
        paper: 'var(--paper)',
        lec: {
          navy: '#0A2A4F',
          deep: '#093867',
          blue: '#3E7CB1',
          sky: '#7FB0DA',
          cyan: '#91D2DD',
          sand: '#F7DB8F',
          gold: '#CEAA5B',
          pink: '#F9C4DA',
          rose: '#E87AA4',
        },
      },
      fontFamily: {
        sans,
        mono,
      },
    },
  },
])

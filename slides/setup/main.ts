import { defineAppSetup } from '@slidev/types'
import { skin } from '../utils/skin'

// Tag the page with the chosen skin, so skins/<skin>.css can style it.
export default defineAppSetup(() => {
  if (typeof document !== 'undefined')
    document.documentElement.classList.add(`skin-${skin}`)
})

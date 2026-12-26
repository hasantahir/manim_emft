import { defineAppSetup } from '@slidev/types'
import { fixTextZoom } from '../utils/textZoom'

export default defineAppSetup(() => { fixTextZoom() })

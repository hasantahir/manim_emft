import { defineShikiSetup } from '@slidev/types'

// Code colours for the course palette, chosen for contrast: every token is at
// least 4.5:1 on the cream slide and on the pale glow behind it (WCAG AA).
// Navy text, dark red keywords, dark teal strings and types, dark gold numbers.
const navy = '#093867'
const light = {
  name: 'course-navy-light',
  type: 'light' as const,
  colors: { 'editor.foreground': navy, 'editor.background': '#00000000' },
  settings: [
    { settings: { foreground: navy } },
    { scope: ['comment', 'punctuation.definition.comment'], settings: { foreground: '#32506E', fontStyle: 'italic' } },
    { scope: ['keyword', 'storage', 'storage.type', 'storage.modifier', 'keyword.control'], settings: { foreground: '#8F3019' } },
    { scope: ['meta.preprocessor', 'keyword.control.directive', 'punctuation.definition.directive'], settings: { foreground: '#8F3019' } },
    { scope: ['string', 'punctuation.definition.string', 'constant.character.escape'], settings: { foreground: '#19595B' } },
    { scope: ['constant.numeric', 'constant.language', 'constant.other'], settings: { foreground: '#7A4F08' } },
    { scope: ['entity.name.function', 'support.function', 'meta.function-call'], settings: { foreground: '#0B5394' } },
    { scope: ['entity.name.type', 'support.type', 'storage.type.built-in', 'storage.type.primitive'], settings: { foreground: '#19595B' } },
    { scope: ['keyword.operator', 'punctuation', 'meta.brace'], settings: { foreground: navy } },
    { scope: ['variable', 'variable.other', 'variable.parameter'], settings: { foreground: navy } },
  ],
}

export default defineShikiSetup(() => ({
  themes: {
    dark: 'vitesse-dark',
    light: light as any,
  },
}))

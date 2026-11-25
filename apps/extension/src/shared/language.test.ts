import { describe, expect, it, vi } from 'vitest'
import { localeFor, parseLanguageSetting } from './language.ts'

describe('extension language setting', () => {
  it('keeps only "system" or a language Kamo speaks', () => {
    expect(parseLanguageSetting('system')).toBe('system')
    expect(parseLanguageSetting('ko')).toBe('ko')
    expect(parseLanguageSetting('pt-BR')).toBe('pt-BR')
    expect(parseLanguageSetting('xx')).toBeUndefined()
    expect(parseLanguageSetting(undefined)).toBeUndefined()
    expect(parseLanguageSetting(42)).toBeUndefined()
  })

  it("follows the browser unless a language is pinned, English when Kamo doesn't speak it", () => {
    vi.stubGlobal('navigator', { languages: ['fr-CA', 'en'] })
    expect(localeFor(undefined)).toBe('fr')
    expect(localeFor('system')).toBe('fr')
    expect(localeFor('ja')).toBe('ja')
    vi.stubGlobal('navigator', { languages: ['nl-NL'] })
    expect(localeFor('system')).toBe('en')
    vi.unstubAllGlobals()
  })
})

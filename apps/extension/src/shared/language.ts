// The extension's UI language (integrations.md → Languages): the browser's by default, or the one
// the user picked on the welcome page or the All projects page. Kept in chrome.storage.local
// like the other preferences (data-model.md "In the extension"); every open extension page follows a change at once.
import { isLocale, resolveLocale, type Locale } from '@kamo/i18n'

export const LANGUAGE_KEY = 'kamo.language'

/** Same shape as the desktop setting: 'system' follows the browser, a locale pins it. No
 * `@kamo/ui` import, so the service worker can use this file. */
export type LanguageSetting = 'system' | Locale

export function parseLanguageSetting(stored: unknown): LanguageSetting | undefined {
  return stored === 'system' || (typeof stored === 'string' && isLocale(stored))
    ? stored
    : undefined
}

/** The language a setting stands for: a pinned locale, else the browser's (English if none). */
export function localeFor(setting: LanguageSetting | undefined): Locale {
  return setting && setting !== 'system' ? setting : resolveLocale(navigator.languages)
}

/** Undefined until the user has chosen once (the welcome page then asks). */
export async function loadLanguageSetting(): Promise<LanguageSetting | undefined> {
  return parseLanguageSetting((await chrome.storage.local.get(LANGUAGE_KEY))[LANGUAGE_KEY])
}

export async function currentLocale(): Promise<Locale> {
  return localeFor(await loadLanguageSetting())
}

export async function saveLanguageSetting(setting: LanguageSetting): Promise<void> {
  await chrome.storage.local.set({ [LANGUAGE_KEY]: setting })
}

/** Calls `onChange` with the new language whenever the setting changes in any page. */
export function onLanguageChange(onChange: (locale: Locale) => void): void {
  chrome.storage.onChanged.addListener((changes, area) => {
    const change = changes[LANGUAGE_KEY]
    if (area === 'local' && change) onChange(localeFor(parseLanguageSetting(change.newValue)))
  })
}

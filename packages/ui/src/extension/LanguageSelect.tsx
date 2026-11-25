// The extension's language menu (integrations.md → Languages), on the All projects page and in
// the popup's settings: the
// browser's language, or any of Kamo's languages pinned. Each name is written in its own
// language, so anyone finds theirs. Knows nothing about Chrome (rule 1).
import { LOCALES, isLocale, type Locale } from '@kamo/i18n'
import { useId } from 'react'
import { useT } from '../i18n.tsx'
import type { LanguageSetting } from '../onboarding/language.ts'
import { FOCUS_RING } from '../primitives/controls.tsx'
import { localeName } from '../settings/Settings.tsx'

export interface LanguageSelectProps {
  value: LanguageSetting
  /** The browser's language when Kamo speaks it; undefined shows English on that row. */
  browser: Locale | undefined
  onChange(setting: LanguageSetting): void
  /** A full-width menu whose card already titles it (the popup's settings): the label is for screen readers only. */
  stacked?: boolean | undefined
}

export function LanguageSelect({ value, browser, onChange, stacked = false }: LanguageSelectProps) {
  const t = useT()
  const id = useId()
  return (
    <div className={stacked ? 'flex' : 'flex items-center gap-sm'}>
      <label htmlFor={id} className={stacked ? 'sr-only' : 'text-label text-on-surface-muted'}>
        {t('settings.language.title')}
      </label>
      <select
        id={id}
        data-testid="language-select"
        value={value}
        onChange={(event) => {
          const next = event.target.value
          onChange(next === 'system' || !isLocale(next) ? 'system' : next)
        }}
        className={`${stacked ? 'w-full' : ''} rounded-md border border-border bg-surface px-sm py-xs text-body ${FOCUS_RING}`}
      >
        <option value="system">
          {t('extension.language.browser', { language: localeName(browser ?? 'en') })}
        </option>
        {LOCALES.map((locale) => (
          <option key={locale} value={locale} lang={locale}>
            {localeName(locale)}
          </option>
        ))}
      </select>
    </div>
  )
}

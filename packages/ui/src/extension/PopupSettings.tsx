// The popup's settings view, behind the gear in its header (flows.md → Popup → Settings): the
// language, the stop shortcut, the desktop app and About. Everything that is not recording lives
// here, so the main view stays short. Knows nothing about Chrome (rule 1).
import type { ReactNode } from 'react'
import { useT } from '../i18n.tsx'
import { FOCUS_RING, IconButton } from '../primitives/controls.tsx'
import { ArrowBackIcon, ExternalIcon } from '../primitives/icons.tsx'
import { LanguageSelect, type LanguageSelectProps } from './LanguageSelect.tsx'

export interface PopupSettingsProps {
  language: LanguageSelectProps
  /** The extension's version, e.g. "0.2.0". */
  version: string
  /** The stop shortcut as the browser shows it; undefined when none is set. */
  stopShortcut?: string | undefined
  /** Opens the browser's own page for extension shortcuts. */
  onChangeShortcut(): void
  /** Where to get the desktop app; opened in a new tab by the user's click. */
  desktopAppUrl: string
  /** The project's source code. */
  sourceUrl: string
  /** Opens a new issue (the report form). */
  onReportProblem(): void
  onBack(): void
}

export function PopupSettings(props: PopupSettingsProps) {
  const t = useT()
  return (
    <div className="flex flex-col gap-md" data-testid="popup-settings">
      <header className="flex items-center gap-xs">
        <IconButton label={t('extension.settings.back')} onClick={props.onBack}>
          <ArrowBackIcon />
        </IconButton>
        <h1 className="text-title">{t('settings.title')}</h1>
      </header>

      <div className="grid grid-cols-2 items-start gap-md">
        <div className="flex min-w-0 flex-col gap-md">
          <Section>
            <LanguageSelect {...props.language} stacked />
          </Section>

          <Section title={t('settings.shortcuts.title')}>
            <div className="flex flex-col items-start gap-xs">
              <span className="text-body">{t('settings.shortcuts.stop')}</span>
              <span className="flex items-center gap-sm">
                <kbd className="rounded-sm bg-surface-raised px-xs font-mono text-label">
                  {props.stopShortcut ?? t('extension.settings.noShortcut')}
                </kbd>
                <button
                  type="button"
                  onClick={props.onChangeShortcut}
                  className={`rounded-sm text-label text-tertiary-strong underline-offset-2 hover:underline ${FOCUS_RING}`}
                >
                  {t('settings.shortcuts.change')}
                </button>
              </span>
            </div>
            <p className="text-label text-on-surface-muted">
              {t('extension.settings.shortcutHint')}
            </p>
          </Section>
        </div>

        <Section title={t('settings.about.title')}>
          <p className="text-body">{t('settings.about.version', { version: props.version })}</p>
          <p className="text-label text-on-surface-muted">{t('settings.about.license')}</p>
          <div className="flex flex-col items-start gap-xs pt-xs">
            <LinkOut href={props.desktopAppUrl}>{t('extension.desktopCard.action')}</LinkOut>
            <LinkOut href={props.sourceUrl}>{t('extension.settings.sourceCode')}</LinkOut>
            <button
              type="button"
              onClick={props.onReportProblem}
              className={`flex items-center gap-xs rounded-sm text-label text-tertiary-strong underline-offset-2 hover:underline ${FOCUS_RING}`}
            >
              {t('extension.settings.reportProblem')}
              <ExternalIcon />
            </button>
          </div>
        </Section>
      </div>
    </div>
  )
}

function Section({ title, children }: { title?: string; children: ReactNode }) {
  return (
    <section className="flex flex-col gap-sm rounded-lg bg-surface p-md">
      {title && <h2 className="text-label text-on-surface-muted">{title}</h2>}
      {children}
    </section>
  )
}

function LinkOut({ href, children }: { href: string; children: ReactNode }) {
  return (
    <a
      href={href}
      target="_blank"
      rel="noreferrer"
      className={`flex items-center gap-xs rounded-sm text-label text-tertiary-strong underline-offset-2 hover:underline ${FOCUS_RING}`}
    >
      {children}
      <ExternalIcon />
    </a>
  )
}

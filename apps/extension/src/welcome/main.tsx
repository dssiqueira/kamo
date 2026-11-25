// welcome.html (E-05): opened once on install by the service worker. A visible page, so it can
// ask for the microphone (the recorder can't) and for the optional "all sites" permission that
// keeps clicks captured when the recorded tab changes sites (E-02). Both are optional. On the
// first visit it starts with the language screen (the desktop's, flows.md §1): the page switches
// as the user picks, and the choice is saved on Continue.
import {
  ExtensionWelcome,
  LanguagePicker,
  languageSetting,
  systemLanguage,
  useT,
  type WelcomeAskStatus,
} from '@kamo/ui'
import { useEffect, useState } from 'react'
import { boot } from '../shared/boot.tsx'
import { loadLanguageSetting, saveLanguageSetting } from '../shared/language.ts'
import { DESKTOP_DOWNLOAD_URL } from '../shared/links.ts'
import { devicePermission, savePreferences } from '../shared/preferences.ts'

const ALL_SITES = { origins: ['<all_urls>'] }

function LanguageStep({ onDone }: { onDone(): void }) {
  const t = useT()
  const browser = systemLanguage(navigator.languages)
  return (
    <main className="flex min-h-screen items-center justify-center bg-background p-xl font-sans text-on-surface">
      <LanguagePicker
        system={browser}
        body={t('extension.language.body')}
        systemLabel={t('extension.language.sameAsBrowser')}
        onContinue={(choice) => {
          void saveLanguageSetting(languageSetting(choice, browser)).then(onDone)
        }}
      />
    </main>
  )
}

function WelcomePage() {
  // null while reading: nothing flashes before the right step.
  const [askLanguage, setAskLanguage] = useState<boolean | null>(null)
  const [microphone, setMicrophone] = useState<WelcomeAskStatus>('prompt')
  const [sites, setSites] = useState<WelcomeAskStatus>('prompt')

  useEffect(() => {
    void loadLanguageSetting().then((setting) => setAskLanguage(setting === undefined))
  }, [])

  useEffect(() => {
    void devicePermission('microphone').then(
      (state) => state === 'granted' && setMicrophone('granted'),
    )
    void chrome.permissions.contains(ALL_SITES).then((granted) => granted && setSites('granted'))
  }, [])

  const allowMicrophone = async () => {
    setMicrophone('asking')
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
      for (const track of stream.getTracks()) track.stop()
      await savePreferences({ microphone: true })
      setMicrophone('granted')
    } catch {
      setMicrophone('denied')
    }
  }

  const allowSites = async () => {
    setSites('asking')
    const granted = await chrome.permissions.request(ALL_SITES).catch(() => false)
    setSites(granted ? 'granted' : 'prompt')
  }

  if (askLanguage === null) return null
  if (askLanguage) return <LanguageStep onDone={() => setAskLanguage(false)} />
  return (
    <ExtensionWelcome
      desktopAppUrl={DESKTOP_DOWNLOAD_URL}
      microphone={microphone}
      onAllowMicrophone={() => void allowMicrophone()}
      sites={sites}
      onAllowSites={() => void allowSites()}
    />
  )
}

await boot(() => <WelcomePage />, 'extension.name')

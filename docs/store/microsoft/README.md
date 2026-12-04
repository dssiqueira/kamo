# Microsoft Store — Kamo desktop app (D-039)

The Store listing of the MSIX package, in the eight languages the package declares, kept next to
the code. Partner Center imports it as a folder: **Store listings → Import listings → Import
folder**, pick `kamo-store-listing/` (one `.csv` plus the screenshots it points to).

| File | What for |
|---|---|
| `kamo-store-listing/listing.csv` | The import file (UTF-8, Partner Center's export format: `Field`, `ID`, `Type`, `default`, one column per language) |
| `kamo-store-listing/screenshots/` | Six 1920×1080 PNGs: the site's app screenshots framed on Kamo's own wallpapers. No text in the images, so one set serves every language; the captions are translated in the CSV |
| `kamo-store-listing/logos/` | Poster art 9:16 (720×1080), box art 1:1 (1080×1080) and the 16:9 super hero (1920×1080, no title, as the Store asks), on the sage wallpaper with the paper-cut mascot |
| `listing.py` | The copy: short description, description, features, screenshot captions and search terms per language |
| `build.py` | Checks the Store limits (description ≤ 10,000, short description ≤ 270, features ≤ 200 each, ≤ 7 search terms, ≤ 30 characters each, ≤ 21 words in all, no URLs) and writes `listing.csv` |
| `logos.py` | Renders the logos: `python3 logos.py <kamo-site/public/> <folder with the Instrument Serif woff2>` |
| `shots.py` | Renders the screenshots from `kamo-site/public/media` (Playwright): `python3 shots.py <path to kamo-site/public/media/>` |

Regenerate after a change: `python3 build.py` (and `python3 shots.py …` for new pictures), from
this folder.

## Notes
- The language columns match `appx.languages` in `apps/desktop/electron-builder.yml`. A language
  added there needs a column here, or certification asks for its listing.
- `Title` is empty on purpose: every language has a package, so the Store uses the package's
  display name (a reserved name, see `STORE_DISPLAY_NAME` in `.github/workflows/store.yml`).
- `ReleaseNotes` stays empty on the first submission; fill it from `kamo-site/src/content/releases`
  on later ones (≤ 1,500 characters).
- The listing never mentions SmartScreen or self-updates: the Store package is updated by the Store
  (`process.windowsStore` turns electron-updater off).
- The zh-CN description says Hugging Face may be unreachable from mainland China, so transcription
  models may not download there; recording, editing and exporting work.
- Import with **Import folder** and pick the folder that holds `listing.csv` itself: every path in
  the CSV starts with `kamo-store-listing/`. Windows' "Extract all" nests it one level deeper.
- If an import fails on the format, export the listing from Partner Center (**Export listing**) and
  copy the cells into that file: the `Field`, `ID` and `Type` columns must stay as Partner Center
  wrote them.

## Submission checklist (besides the listing)
- [ ] Package: `.github/workflows/store.yml` → artifact `kamo-<version>-store` (`.appx`)
- [ ] Availability: all markets, free
- [ ] Properties: category Photo & video; privacy policy `https://trykamo.com/en/privacy`; website
  `https://trykamo.com`; support `https://github.com/dssiqueira/kamo/issues`
- [ ] Age ratings: IARC questionnaire (no violence, no shared user content, no purchases)
- [ ] Submission options → restricted capability `runFullTrust`, justification:
  > Kamo is a desktop screen recorder built with Electron. It needs runFullTrust to capture the
  > screen, windows and system audio through Windows Graphics Capture and WASAPI, to read the mouse
  > position and clicks (never the keyboard) for its automatic zoom, and to run its bundled local
  > transcription engine (whisper.cpp). Everything stays on the user's computer; the app has no
  > account and no telemetry.

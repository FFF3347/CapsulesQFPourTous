# RAPPORT DE COMPATIBILITÉ NAVIGATEURS — V2.2 RC2

## Exécuté localement (sandbox)
- **Chromium 158 (headless)** : suite e2e complète **141/141 PASS** (114 tests + 27 axe) — ouverture 27 pages file:// et HTTP, navigation, quiz, bilans, simulateurs, recherche, responsive 320–1440, hors ligne, ZIP.
- axe-core 4.14.1 sur **27/27 pages** : voir `docs/RAPPORT_ACCESSIBILITE.md`.
- **Firefox / WebKit** : binaires téléchargés mais **non exécutables dans le sandbox** (librairies système manquantes : libgtk-3, etc., sans droits root). Aucun contournement effectué.

## Prévu en CI (ubuntu-latest, dépendances système présentes)
`.github/workflows/e2e.yml` installe désormais `chromium firefox webkit` et exécute `tests/e2e/test_browsers.py` avec `BROWSERS="chromium firefox webkit"` (smoke : portail + navigation capsule 2, 0 erreur JS).

## Smartphone / tablette
Testé via Viewports 320/375 px (smartphones) et 768 px (tablette) sur les 27 pages : aucun débordement horizontal après correction CSS (`overflow-wrap`, `max-width:100%`).

## Limites résiduelles documentées
- Firefox/WebKit non testés localement (sandbox) — couverts par la CI.
- Tests réels sur terminaux physiques iOS/Android non effectués (hors périmètre sandbox).

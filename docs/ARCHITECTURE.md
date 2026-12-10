# ARCHITECTURE

Projet 100 % statique : HTML + CSS + JavaScript natif + SVG inline. Aucune dépendance externe requise à l'exécution, aucun serveur, aucun tracking.

## Arborescence
- `index.html` — portail (24 capsules, 6 familles, 4 modes : Tout / Découverte 1–8 / Approfondissement 9–24 / Parcours 1→24, recherche hors ligne sans réordonnancement du DOM).
- `bilan-avance.html` — bilan avancé (banque 64 questions, tirage aléatoire, score par famille).
- `diagnostic.html` — assistant d'orientation Diagnostic QF (11 situations).
- `QF_capsule1_*.html` … `QF_capsule24_*.html` — capsules autonomes (une page = plusieurs `<section hidden>` paginées par JS).
- `dist/CapsulesQFPourTous.zip` — archive hors ligne (générée, ne pas éditer à la main).
- `tests/run_tests.py` — tests de non-régression (nécessite `node`).
- `docs/` — audit, référentiel, validation, tests, maintenance.
- `src/data/qf-referentiel.json` — référentiel métier centralisé (règles, seuils, sources, statuts de validation).
- `tools/` — build.py (validation schéma + injection `var QF_REF`), check_referentiel.py (sync bloc par bloc), build_zip.py (build puis ZIP).
- `tests/e2e/` — tests Playwright (42 tests, voir docs/TESTS.md) + requirements.txt (dépendances de test uniquement).
- `.github/workflows/` — tests.yml (statiques + ZIP), e2e.yml (Playwright en CI).

## Anatomie d'une capsule
- `<head>` : meta charset utf-8, CSS inline (charte graphique commune).
- `<main>` : sections paginées (`<section hidden>`), navigation `Précédent/Suivant` via `go(n)`.
- Quiz : fonction `quiz(el, qs, done)` ; questions en clair dans `init()`.
- `<script>` en fin de body ; chaînes JS en UTF-8 avec apostrophes échappées (`\'`).

## Règles de modification
- Ne jamais laisser d'échappement `\uXXXX` littéral hors des blocs `<script>` (bug d'affichage des accents).
- Échapper les apostrophes dans les chaînes JS entre apostrophes.
- Après toute modification : `python3 tools/build.py` (injection référentiel), `python3 tests/run_tests.py`, `python3 tools/check_referentiel.py`, puis `python3 tools/build_zip.py` (build + ZIP + contrôle SHA-256 en e2e).
- Le référentiel métier est injecté à la compilation (`var QF_REF={...}` entre marqueurs `/*QF_REF_BEGIN*/`/`/*QF_REF_END*/`) : aucun chargement JSON à l'exécution, chaque HTML reste autonome en `file://`.

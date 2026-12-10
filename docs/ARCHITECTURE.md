# ARCHITECTURE

Projet 100 % statique : HTML + CSS + JavaScript natif + SVG inline. Aucune dépendance externe requise à l'exécution, aucun serveur, aucun tracking.

## Arborescence
- `index.html` — portail (24 capsules, parcours + approfondissements).
- `QF_capsule1_*.html` … `QF_capsule24_*.html` — capsules autonomes (une page = plusieurs `<section hidden>` paginées par JS).
- `dist/CapsulesQFPourTous.zip` — archive hors ligne (générée, ne pas éditer à la main).
- `tests/run_tests.py` — tests de non-régression (nécessite `node`).
- `docs/` — audit, référentiel, validation, tests, maintenance.
- `src/data/` — reserved for the centralized métier referential (JSON).

## Anatomie d'une capsule
- `<head>` : meta charset utf-8, CSS inline (charte graphique commune).
- `<main>` : sections paginées (`<section hidden>`), navigation `Précédent/Suivant` via `go(n)`.
- Quiz : fonction `quiz(el, qs, done)` ; questions en clair dans `init()`.
- `<script>` en fin de body ; chaînes JS en UTF-8 avec apostrophes échappées (`\'`).

## Règles de modification
- Ne jamais laisser d'échappement `\uXXXX` littéral hors des blocs `<script>` (bug d'affichage des accents).
- Échapper les apostrophes dans les chaînes JS entre apostrophes.
- Après toute modification : `python3 tests/run_tests.py` puis régénérer le ZIP.

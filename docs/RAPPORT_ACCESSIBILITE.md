# RAPPORT D'ACCESSIBILITÉ — V2.2 RC2

Outil : **axe-core 4.14.1** (vendorisé dans `tests/e2e/vendor/axe.min.js`, exécuté dans Chromium headless).

## Résultats (exécutés le 10/12/2026)
- **27/27 pages auditées** (portail, bilan, diagnostic, 24 capsules) : **0 violation** (critical, serious, moderate, minor).
- Rapports JSON détaillés : `tests/e2e/artifacts/axe-*.json` (artefact CI).
- Corrections effectuées en V2.2 RC1/RC2 pour y parvenir : hiérarchie de titres (h1 → h2, suppression des sauts h1→h3), règle CSS `overflow-wrap:break-word` / `max-width:100%` (débordements 320 px).

## Points contrôlés par axe
Contrastes, libellés de champs, ordre de tabulation, focus, textes alternatifs des SVG (`role="img"` + `aria-label`), annonces `aria-live` des résultats de quiz/simulateurs.

## Ce qui est aussi testé ailleurs
Navigation clavier réelle (focus + Entrée sur « Suivant », curseur au clavier sur les simulateurs) dans `tests/e2e/`.

## Limites — aucune conformité RGAA revendiquée
- axe-core couvre les règles automatisables ; les lecteurs d'écran (NVDA/VoiceOver) et la revue manuelle restent à faire par un référent a11y.
- Un seul navigateur (Chromium) testé localement ; Firefox/WebKit en CI uniquement.
- Aucune conformité RGAA 4.1 n'est revendiquée pour cette RC2.

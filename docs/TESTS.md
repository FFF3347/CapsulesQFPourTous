# TESTS

## Exécution
```bash
python3 tests/run_tests.py   # depuis la racine du dépôt (nécessite node)
```

## Couverture
- Syntaxe JavaScript de chaque fichier (`node --check` sur chaque bloc `<script>`).
- Présence des 24 capsules + portail.
- Liens internes relatifs (les liens externes « Sources » sont exclus du contrôle hors ligne).
- Absence de dépendances externes requises (`<script src>`, `fetch(`, `import(`) et de tracking.
- Absence d'échappements `\uXXXX` littéraux hors `<script>` (bug d'affichage des accents).
- Intégrité et contenu du ZIP (24 capsules, portail, LISEZMOI) + cohérence de version avec le dépôt.

## Résultats (10/12/2026, branche v2-fiabilisation-industrialisation)
Tous les tests passent (27 fichiers HTML + 2 outils). Couverture étendue : recherche portail, 3 modes, 6 familles,
banque 64 questions du bilan avancé, Diagnostic QF (consignes sécurité), 5 simulateurs, pieds de version,
cohérence référentiel (tools/check_referentiel.py), CI GitHub Actions (.github/workflows/tests.yml).

## Limites
- Pas de test navigateur automatisé (Playwright) dans ce dépôt autonome ; la navigation est testée par `node --check` + revue manuelle. Un test Playwright reste à mettre en place côté CI (GitHub Actions) si souhaité.
- La validité métier des contenus n'est pas testable automatiquement : voir docs/VALIDATION_METIER.md.

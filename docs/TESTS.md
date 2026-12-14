# TESTS

## Tests statiques (non-régression)
```bash
python3 tests/run_tests.py                 # depuis la racine (nécessite node)
python3 tools/check_referentiel.py         # cohérence référentiel injecté
python3 tools/build_zip.py                 # build (injection QF_REF) puis ZIP
```
Couverture : syntaxe JS (`node --check` sur chaque bloc `<script>`), 24 capsules + portail,
liens internes, aucune dépendance externe requise (`<script src>`, `fetch(`, `import(`), aucun tracking,
accents (pas de `\uXXXX` littéral hors `<script>`), présence de `QF_REF` dans chaque page,
ZIP : intégrité + SHA-256 membre par membre vs dépôt, bilan 64 questions, 5 simulateurs, pieds de version.

## Tests fonctionnels réels (Playwright / Chromium) — Mission V2.1 P4
```bash
pip install -r tests/e2e/requirements.txt && python3 -m playwright install --with-deps chromium
python3 tools/build_zip.py                 # le ZIP est généré AVANT son contrôle
python3 -m pytest tests/e2e/test_e2e.py -v
```
42 tests : ouverture des 27 fichiers HTML sans erreur JS en `file://` ET en HTTP local ;
navigation complète des 24 capsules (jusqu'à « Recommencer ») ; parcours quiz ; bilan avancé
(10 questions, score + liens capsules) ; recherche (10 mots-clés/acronymes/synonymes, vide, sans
résultat) ; les 5 simulateurs manipulés et vérifiés numériquement (simA ΔU = 5,625 V exact ;
simB THD 0/10/5 % ; simC 165 kW à cos φ 0,90 -> 183,3 kVA > 160 kVA dépassement ; simD
0,1 ms–5 h -> CTB/CB/CL ; simE pic 17 h -> 100 kW / 120 kWh, hors pic pic inchangé) ;
diagnostic 11 situations + consignes sécurité prioritaires ; fonctionnement hors ligne (requêtes
externes bloquées) ; liens internes ; responsive 320/375/768/1024/1440 px ; navigation clavier ;
ZIP : SHA-256 par membre vs dépôt + test après extraction. Captures d'écran dans `tests/e2e/artifacts/`.
CI : `.github/workflows/e2e.yml` (Chromium uniquement en CI ; Firefox/WebKit possibles en local).

## V2.2 RC2 — ajouts
- axe-core sur **27/27 pages** : 0 violation (rapports `tests/e2e/artifacts/axe-*.json`). Voir `docs/RAPPORT_ACCESSIBILITE.md` (aucune conformité RGAA revendiquée).
- `tests/e2e/test_browsers.py` : smoke multi-navigateurs (BROWSERS env) — Chromium exécuté localement ; Firefox/WebKit en CI (dépendances système manquantes dans le sandbox, documenté dans `docs/RAPPORT_COMPATIBILITE_NAVIGATEURS.md`).
- `tools/test_mutation.py` étendu à l'indemnisation (capsule 6) : PASS.

## V2.2 RC1 — ajouts
- `tools/test_mutation.py` : test de mutation du référentiel en copie isolée (simD/simA consomment `QF_REF.params` ; restore sans résidu ; dépôt réel intact par hash) — **PASS**.
- `tests/e2e/test_e2e_v22.py` (A29/A30) : quiz des 24 capsules, bilans 10/20/64 (score exact + familles + liens), cas limites des 5 simulateurs, interactions clavier/curseur, responsive 27 pages × 5 largeurs, ZIP extrait fonctionnel, hors ligne 27 pages, axe-core 4.14.1 (vendorisé dans `tests/e2e/vendor/`) sur 6 pages : **0 violation** après correction de la hiérarchie de titres. Fixtures navigateur/HTTP centralisées dans `tests/e2e/conftest.py`.
- axe : aucune conformité RGAA revendiquée ; rapports JSON dans `tests/e2e/artifacts/axe-*.json`. Chromium seul testé localement (Firefox/WebKit : CI/manuel).

## Résultats réels
- **Exécuté localement (sandbox, Chromium 158 headless)** : `tests/run_tests.py` TOUS LES TESTS PASSENT ;
  `tools/check_referentiel.py` 27/27 pages synchronisées ; **e2e Playwright 114/114 PASS** (65 s, 2 fichiers).
- **CI GitHub Actions** : `tests.yml` (statiques + ZIP) et `e2e.yml` (Playwright + artefacts rapport/captures/ZIP).

## Limites
- Les dépendances de test (playwright, pytest) ne sont PAS requises pour les utilisateurs finaux (pages 100 % statiques).
- En CI, seul Chromium est testé ; Firefox/WebKit restent possibles en local.
- La validité métier des contenus n'est pas testable automatiquement : voir docs/VALIDATION_METIER.md (V01–V12 conservés en V2.1).

## Bundle tout-en-un
- Génération : `python3 tools/build_single.py` → `dist/tout-en-un.html` (artefact non commité).
- Contrôles : `python3 tools/test_single.py` (templates/scripts embarqués, routeur hash, aucune ressource externe, liens #/ valides, taille, `node --check` du routeur).

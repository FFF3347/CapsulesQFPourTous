# Scan de cohérence — outil et dépôt

**Date** : 11/12/2026
**Branche** : `vibe/titre-capsules-9plus-6a39ed` (PR #5)
**Outil** : `tools/scan_coherence.py` (exit non nul si anomalie bloquante)
**Résultat global** : ✅ **12 contrôles OK, 0 anomalie, 1 note connue (non bloquante), exit = 0**

## 1. Contrôles effectués et résultats

| # | Contrôle | Résultat |
|---|----------|----------|
| 1 | Syntaxe JS (`node --check`) des 27 pages HTML | ✅ OK |
| 2 | Liens internes `href`/`src` → fichiers existants | ✅ OK |
| 3 | Liens générés en JS (CAPFILE, href construits) vers capsules | ✅ OK |
| 4 | 24 capsules, numéros cohérents (fichier = en-tête « Capsule N sur 24 ») | ✅ OK |
| 5 | Portail : 24 cartes, hrefs valides | ✅ OK |
| 6 | Pieds de version | ✅ homogènes (voir §3, dette cosmétique connue) |
| 7 | Référentiel : JSON valide + injection `var QF_REF=` vérifiée dans les 27 pages (`tools/check_referentiel.py`) | ✅ SYNCHRONISÉ |
| 8 | ZIP `dist/CapsulesQFPourTous.zip` : 29 fichiers, SHA-256 identiques au dépôt membre par membre | ✅ OK |
| 9 | Doublons d'ID HTML | ✅ aucun, hors cas connu documenté (§2) |
| 10 | Acronymes clés (CTB/CB/CL/CMA) | ✅ scan informatif OK |
| 11 | Références documentaires (docs → fichiers) résolues sous `docs/`, `tools/`, `tests/`, `src/data/`, `.github/` | ✅ OK |
| 12 | Git : working tree propre | ✅ OK |

## 2. Note connue non bloquante

- **Capsule 8 (`QF_capsule8_bilan.html`)** : ID dupliqués `nq`, `go1`, `go2` entre le méga-quiz et le cas fil rouge. Fonctionnellement sans impact (le quiz écrit dans le conteneur passé en paramètre), axe-core passe 0 violation, mais le HTML n'est pas strictement valide. Corrigé dans une prochaine itération si souhaité (passer le quiz sur une classe plutôt qu'un id).

## 3. Dettes cosmétiques connues (non bloquantes)

- Pieds de version des capsules : « Version 2.1 — 10/12/2026 » alors que le contenu est V2.2 RC2 ; `index.html` n'a pas de pied de version. Un bump vers « Version 2.2 RC2 — 11/12/2026 » a été proposé, en attente de décision.

## 4. Suites de tests complémentaires (même exécution)

- `python3 tests/run_tests.py` → **TOUS LES TESTS PASSENT** (exit 0)
- `python3 tools/check_referentiel.py` → **RÉFÉRENTIEL SYNCHRONISÉ**
- `python3 tools/test_mutation.py` → **TEST DE MUTATION OK** (mutations restaurées, dépôt réel intact, hashs identiques)

## 5. Points hors périmètre du scan (rappels)

- Validation humaine V01–V12 toujours en attente (1 fiche A / 6 B / 5 C) via `docs/tableau-de-bord-validation.html`.
- GitHub Pages publie la branche `main` publiquement — décision de restriction en attente (voir `docs/RAPPORT_CONFIDENTIALITE_DIFFUSION.md`).
- PR #5 : fusion à realizar manuellement via l'interface web (la fusion via CLI/API est bloquée côté serveur).

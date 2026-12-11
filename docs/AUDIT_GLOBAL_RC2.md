# AUDIT GLOBAL — V2.2 RC2 (branche v2-fiabilisation-industrialisation, PR #1)

Date : 10/12/2026. Périmètre : 27 pages HTML (portail + bilan + diagnostic + 24 capsules), ZIP 29 fichiers, branche V2 (commit d876542). Toutes les métriques sont mesurées, pas estimées.

## 1. Qualité — ✅ conforme aux exigences fixées
| Contrôle | Résultat |
|---|---|
| Tests statiques (`tests/run_tests.py`) | PASS (syntaxe JS 27/27, liens, offline, accents, ZIP SHA-256, 64 questions, simulateurs, versions) |
| e2e Playwright (Chromium headless, file:// + HTTP) | **137/137 PASS** |
| axe-core 4.14.1 | **27/27 pages, 0 violation** (critical/serious/moderate/minor) |
| Cohérence référentiel (`check_referentiel.py`) | 27/27 pages synchronisées |
| Test de mutation référentiel (`test_mutation.py`) | PASS (simD, simA, indemnisation consomment `QF_REF.params` ; restore sans résidu ; dépôt intact) |
| Erreurs JS sur les 27 pages (HTTP + file://) | **0** |
| Bugs corrigés en V2.1/V2.2 et régression-testés | quiz « Voir mon résultat », logo, ordre des capsules, hauteur des cartes, bouton Accueil persistant, débordements 320–375 px |

## 2. Rapidité — ✅ très bonne (statique pur)
Mesuré avec `tools/perf_audit.py` (Chromium, 27 pages) :
| Mode | Chargement moyen | min–max | Erreurs JS |
|---|---|---|---|
| HTTP local | **17 ms** | 11–35 ms | 0 |
| file:// (hors ligne) | **16 ms** | 11–35 ms | 0 |
- Taille totale des 27 pages : **1,38 Mo** (moy. ~51 kO/page, images base64 incluses).
- ZIP : **761 kO compressé, 29 fichiers**, intégrité SHA-256 membre par membre, testé après extraction.
- Aucune dépendance externe à l'exécution, aucun appel réseau (vérifié : 0 requête externe en file:// avec routes bloquées).

## 3. Exhaustivité — couverture fonctionnelle vs tests
| Fonctionnalité | Couverture testée |
|---|---|
| 24 capsules : navigation complète, quiz, liens, hors ligne | ✅ e2e (24/24) |
| 5 simulateurs (A chute tension, B THD, C kW/kVA VE, D qualification, E effacement) | ✅ valeurs exactes + cas limites |
| Bilan avancé 10/20/64 questions, scores global + par famille, liens capsules | ✅ 3 parcours |
| Diagnostic 11 situations, sécurité prioritaire | ✅ |
| Recherche portail (10 mots-clés, synonymes, aucun résultat, ordre stable) | ✅ |
| 4 modes de parcours (ordre croissant vérifié) | ✅ |
| Responsive 27 pages × 5 largeurs (320–1440) | ✅ 0 débordement |
| Bouton Accueil persistant (tous écrans, 24 capsules) | ✅ |
| ZIP : SHA-256, extraction, fonctionnement post-extraction | ✅ |
| axe-core 27/27 pages | ✅ 0 violation |
| Mutation référentiel (simD/simA/indemnisation) | ✅ |

## 4. Efficacité — le produit tient ses objectifs
- **Hors ligne total** : file:// natif, ZIP autonome, 0 requête externe, 0 tracking.
- **Simplicité** : zéro build, zéro dépendance runtime, vanilla JS — maintenable sans outillage.
- **Référentiel opérationnel** : injection build-time + preuve par mutation que simulateurs/quiz consomment les valeurs.
- **Prêt pour l'expérimentation** : kit `docs/kit-experimentation/`, tableau de bord de validation `docs/tableau-de-bord-validation.html` (hors ligne, décisions vides).

## Limites connues (documentées, non bloquantes)
- Firefox/WebKit : smoke en CI uniquement (dépendances système absentes du sandbox local).
- axe : règles automatisables uniquement ; revue lecteur d'écran (NVDA/VoiceOver) à faire par un référent a11y — aucune conformité RGAA revendiquée.
- 12 fiches V01–V12 en attente d'arbitrage humain (1 A, 6 B, 5 C — voir `docs/SYNTHESE_ARBITRAGES.md`).
- GitHub Pages public sur la branche V2 (alerte dans `docs/RAPPORT_CONFIDENTIALITE_DIFFUSION.md`).
- Merge de la PR #1 : impossible via l'accès utilisé (CLI/API refusés) — à faire via l'interface web.

## Verdict global
**RC2 techniquement stabilisée et qualifiée** : qualité ✅, rapidité ✅ (16–17 ms moy., 0 erreur), exhaustivité ✅ (137/137), efficacité ✅ (hors ligne, autonome, documentée). Reste : arbitrages métier V01–V12 + décision Pages + fusion manuelle via l'interface web.

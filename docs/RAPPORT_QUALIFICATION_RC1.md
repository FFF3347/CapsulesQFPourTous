# RAPPORT DE QUALIFICATION — V2.2 RC1

Date : 10/12/2026. Branche : `v2-fiabilisation-industrialisation` (commit de référence ac8ef03 + commit V2.2). PR #1 ouverte, **non fusionnée**. Dépôt public sur décision du propriétaire. **Ce rapport ne constitue pas une validation officielle par Enedis.**

## 1. Qualification technique — PASS (avec limites documentées)
- Tests statiques : PASS (`tests/run_tests.py`).
- Référentiel : 27/27 pages synchronisées (`tools/check_referentiel.py`) ; **test de mutation PASS** (`tools/test_mutation.py`) : simD/simA consomment réellement `QF_REF.params` ; restauration sans résidu ; dépôt réel intact (hashs).
- e2e Playwright **114/114 PASS** (Chromium headless, file:// + HTTP loopback) : 27 pages sans erreur JS, navigation 24 capsules, 24 quiz, bilans 10/20/64 avec scores et liens, 5 simulateurs (valeurs exactes : ΔU=5,625 V ; 183,3 kVA dépassement ; THD 0/10/5/40 % ; CTB/CB/CL ; pic 100 kW/120 kWh), recherche, 4 parcours, responsive 27×5 largeurs, hors ligne 27 pages, ZIP SHA-256 + extraction.
- axe-core 4.14.1 : **0 violation** (critical/serious/moderate) sur les 6 pages auditées après corrections (hiérarchie de titres). **Limites** : Chromium uniquement dans le sandbox (Firefox/WebKit non testés localement) ; pages auditées : 6/27 ; aucune conformité RGAA revendiquée.
- Correctifs V2.2 : A27 (CMA vs NF EN 50160 distingués dans capsules 5/12, diagnostic, bilan, JSON), bugs responsive (débordement 320 px, règle CSS globale).

## 2. Qualification pédagogique — PASS sous réserve de relecture humaine
- Matrice pédagogique produite (`docs/MATRICE_PEDAGOGIQUE.md`) : 24 capsules → objectifs/activités/évaluation.
- Audit éditorial V2.2 : acronymes/unités homogénéisés, quiz revus (dont item « 200 V ponctuel » corrigé), progression 1–8 → 9–24 respectée. Relecture humaine complète restant à faire (LOT 2).

## 3. Qualification métier — EN ATTENTE (12 fiches V01–V12)
- `docs/DOSSIER_VALIDATION_METIER.md` + version HTML imprimable (hors ZIP) : 12 fiches structurées, **aucune décision renseignée**.
- Points à arbitrer notamment : élagage/sécurité (V01–V02), prévenance (V03), barème/pondération (V08), directive 2024/2853 (V10), données Linky (V12).

## 4. Qualification juridique — EN ATTENTE
- V10 (transposition directive (UE) 2024/2853), V11 (droits de diffusion du support interne), responsabilité/dommages : formulations prudentes en place (« au cas par cas »), à valider par le référent juridique.

## 5. Qualification prévention — EN ATTENTE
- Consignes sécurité présentes et prioritaires (capsule 23, diagnostic « danger »), testées e2e. Distances officielles et responsabilités d'élagage : V01–V02 à valider.

## 6. Qualification SI — PASS (hors ligne)
- Aucune dépendance externe à l'exécution, aucun tracking, aucun chargement JSON à l'exécution (injection à la compilation), fonctionnement file:// vérifié sur les 27 pages, ZIP autonome vérifié après extraction.

## Anomalies connues restantes
- Aucune bloquante connue. axe-core non exécuté sur Firefox/WebKit ni sur les 21 pages non auditées (rapports partiels dans tests/e2e/artifacts/).

## Recommandation
RC1 apte à une **expérimentation interne** (kit dans `docs/kit-experimentation/`), sous réserve de l'arbitrage des 12 fiches métier. Ne pas présenter comme support officiellement validé.

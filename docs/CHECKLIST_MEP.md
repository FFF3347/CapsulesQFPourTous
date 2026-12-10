# CHECKLIST DE MISE EN PRODUCTION — V2.2 RC1 (expérimentation agents Enedis)

Statut à la livraison : ☐ = à cocher lors de la revue humaine. Aucun item « validé » sans preuve.

## Contenu
- ☐ 24 capsules présentes et navigables (test e2e : 24/24 navigation complète)
- ☐ 5 simulateurs fonctionnels et numériquement cohérents (simA–E, cas limites testés)
- ☐ Quiz historiques fonctionnels (bouton « Voir mon résultat » corrigé, score affiché)
- ☐ Bilan avancé 10/20/64 questions, scores global + par famille + liens capsules
- ☐ Diagnostic QF : 11 situations, consignes sécurité prioritaires
- ☐ Recherche portail : mots-clés/acronymes/synonymes, aucun résultat, ordre stable
- ☐ 4 parcours (Tout / 1–8 / 9–24 / 1→24) en ordre croissant
- ☐ Navigation clavier, focus, responsive 320–1440 px (27 pages testées)

## Technique
- ☐ Tests statiques `tests/run_tests.py` : PASS
- ☐ Cohérence référentiel `tools/check_referentiel.py` : 27/27 pages synchronisées
- ☐ Test de mutation `tools/test_mutation.py` : PASS (valeurs réelles jamais modifiées)
- ☐ Tests e2e Playwright : 114/114 PASS (Chromium ; Firefox/WebKit non exécutés dans le sandbox — CI Chromium uniquement)
- ☐ axe-core : 0 violation critical/serious sur les 6 pages auditées (rapports dans tests/e2e/artifacts/) — **aucune conformité RGAA revendiquée**
- ☐ ZIP : intégrité + SHA-256 membre par membre vs dépôt + test après extraction
- ☐ Fonctionnement hors ligne des 27 pages (file://, requêtes externes bloquées)

## Métier / juridique / prévention / SI
- ☐ Dossier de validation `docs/DOSSIER_VALIDATION_METIER.md` : 12 fiches V01–V12, décisions vides (à arbitrer)
- ☐ Aucun contenu présenté comme « validé par Enedis »
- ☐ Droits de diffusion du support interne (V11) à confirmer avant toute diffusion externe
- ☐ Confidentialité : pas de données personnelles collectées (questionnaire anonyme)
- ☐ Dépôt : visibilité inchangée (publique sur décision du propriétaire), branche V2, PR #1 non fusionnée

## Reste à faire avant production
- ☐ Arbitrage humain des 12 fiches V01–V12
- ☐ Exécution CI GitHub Actions (tests.yml + e2e.yml) sur la PR #1
- ☐ Revue de code humaine de la branche `v2-fiabilisation-industrialisation`
- ☐ Décision de fusion dans `main` (manuelle, côté web)

# CHANGELOG

## v2.1 — branche `v2-fiabilisation-industrialisation` (en cours, PR #1 à valider humainement)
- Mission V2.1 : correction des anomalies A17–A26 du contre-audit (note 87,2/100) — voir docs/AUDIT_QF.md.
- A17 bilan avancé : machine à états corrigée (écran `scr` / question `qi` / `answered`), blocage avant réponse, scores par famille + liens directs vers les capsules.
- A18 force majeure / indemnisation : formulations harmonisées (événement exceptionnel ≠ force majeure juridique), simulateur avec avertissement éligibilité vs montant simulé (capsules 6, 10, 24).
- A19 simD : plage 0,1 ms–6 h (log), saisie numérique, diagramme durée/profondeur, qualification CTB/CB/CL/creux.
- A20 simE : effacement fenêtré (P_après = max(0, P_avant − P_effacement) dans la fenêtre), énergie intégrée, nouveau pic réel, mode report.
- A21 simC : cos φ explicite, S = P / cos φ, kW/kVA affichés séparément, taux de pilotage réglable, courbe 24 h.
- A22 recherche : requête non mutée, synonymes en OU, mots entiers, accents normalisés, classement par pertinence, message « aucun résultat », compatibilité filtres de parcours.
- A23 simB : même amplitude de référence (30) pour fondamentale et harmoniques, 3 courbes simultanées.
- A24 simA : tension amont réglable, ρ documenté, mode avancé cos φ + réactance, SVG borné, mention mesure CMA (moyennes 10 min) dans capsule 12 et diagnostic.
- A25 référentiel réellement injecté : `tools/build.py` valide le schéma JSON et injecte `var QF_REF` (idempotent) dans les 27 pages ; `tools/check_referentiel.py` compare bloc par bloc (plus de recherche de mots-clés) ; `tools/build_zip.py` lance le build avant le ZIP.
- A26 nettoyage : tableaux morts SV/SIT/PH supprimés des 16 capsules générées et du diagnostic (conservés dans la capsule 7 qui les exploite).
- Bugs réels détectés par les tests e2e et corrigés : élément `#bar` manquant (18 pages), `<select id="sit">` laissé avec un `%s` non rendu (diagnostic), `</html>` placé avant la dernière section de la capsule 8.
- P4 tests fonctionnels réels : `tests/e2e/test_e2e.py` (Playwright, 42 tests — 27 pages en file:// et HTTP, navigation complète, quiz, bilan, recherche, 5 simulateurs en numérique, 11 situations diagnostic, hors ligne, liens, responsive 320–1440, clavier, ZIP SHA-256 + extraction) + workflow `.github/workflows/e2e.yml`. Exécutés localement : 42/42 OK.
- `tests/run_tests.py` étendu : présence de QF_REF dans chaque page, SHA-256 membre par membre du ZIP vs dépôt.
- Pieds de version des capsules : « Version 2.1 — 10/12/2026 ». ZIP régénéré (29 fichiers).
- Repo toujours privé, aucune fusion dans main, aucune publication.
- Bugs signales corrigés : bouton « Voir mon résultat » des quiz (done=null -> score affiche) et logo absent de la page d'accueil (base64 invalide remplace).
- Ordre des capsules : la recherche ne réordonne plus le DOM (ordre géré en CSS via `order`) ; modes Découverte (1–8), Approfondissement (9–24) et nouveau « Parcours numéroté (1→24) » strictement croissants. Tests e2e : 45/45.

## v2.0 — branche `v2-fiabilisation-industrialisation` (en cours, PR à valider)
- Phases 3–9 : portail refondu (6 familles, 3 modes, recherche hors ligne), bilan avancé (64 questions), Diagnostic QF, 5 simulateurs + SVG, sections Expert, pieds de version, référentiel JSON + CI GitHub Actions + génération auto du ZIP.
- Correction des 16 anomalies du cahier des charges (voir docs/AUDIT_QF.md).
- Fix bug d'affichage des accents (`\uXXXX` littéraux hors scripts).
- Tests automatisés : `tests/run_tests.py` (syntaxe JS, liens, offline, tracking, accents, ZIP).
- Documentation : docs/AUDIT_QF.md, REFERENTIEL_METIER.md, VALIDATION_METIER.md, ARCHITECTURE.md, TESTS.md, MAINTENANCE.md.
- ZIP régénéré (27 fichiers).

## v1.1 — main (10/12/2026)
- 16 capsules d'approfondissement (9–24), portail et README mis à jour, ZIP.

## v1.0 — main (09/12/2026)
- Publication initiale : 8 capsules + index + README.
- Corrections relecture expert (BT/HTA, Uc, CTB/creux, sympathie, facteurs externes, engagements, indemnisation, contacts, bilan) + fix apostrophes JS.

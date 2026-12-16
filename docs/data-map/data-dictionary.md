# Dictionnaire des données — La QF pour tous — CapsulesQFPourTous

Analyse du 2026-12-14 — version 2.2 — commit `43c95b0`

Légende : 🟢 exploitee · 🟠 sous-exploitée · 🔴 non-exploitée · 🟣 manquante · ⚪ à qualifier


## Référentiel métier

### 🟢 ⭐ — `18 règles réglementaires/métier` regles-qf
- **Description** : Seuils CMA, critère B, barème indemnisation, directive 2024/2853, etc. — cœur du produit
- **Source** : `src/data/qf-referentiel.json (regles)` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/src/data/qf-referentiel.json (regles)))
- **Type/format** : JSON
- **Exploitation** : exploitee | **Criticité** : stratégique | **Sensibilité** : interne (publié via Pages)
- **Consommateurs** : tools/build.py; 27 pages (QF_REF); tools/check_referentiel.py
- **Transformations** : Sérialisé en JSON, injecté tel quel dans QF_REF
- **Qualité** : Haute — statuts de validation explicites, sources cliquables
- **Potentiel** : Élevée : base de tous les quiz/simulateurs
- **Recommandation** : Maintenir la validation humaine V01–V12

### 🟢 ⭐ — `14 paramètres numériques` params-qf
- **Description** : Plages tension, durées coupures, barème indemnisation (indem_*)
- **Source** : `src/data/qf-referentiel.json (params)` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/src/data/qf-referentiel.json (params)))
- **Type/format** : JSON (nombres)
- **Exploitation** : exploitee | **Criticité** : stratégique | **Sensibilité** : interne
- **Consommateurs** : —
- **Transformations** : Lus par simA/simD/ind() avec repli ||
- **Qualité** : Haute — test de mutation prouve leur usage réel
- **Potentiel** : Très élevée : pilotent les 5 simulateurs
- **Recommandation** : Documenter chaque unité ; versionner les changements

### 🟢  — `20 sources publiques avec URL` sources-officielles
- **Description** : Légifrance, CRE, EUR-Lex, Sénat, CNIL, Enedis, AFNOR
- **Source** : `src/data/qf-referentiel.json (sources_officielles)` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/src/data/qf-referentiel.json (sources_officielles)))
- **Type/format** : JSON (url)
- **Exploitation** : exploitee | **Criticité** : haute | **Sensibilité** : publique
- **Consommateurs** : —
- **Transformations** : Aucune (références)
- **Qualité** : Haute — vérifiées le 13/12/2026
- **Potentiel** : Élevée : base de confiance réglementaire
- **Recommandation** : Ajouter date de péremption + contrôle périodique des liens (e2e)

### 🟠 ⭐ — `Copie QF_REF dans les 27 pages` qf-ref-embarque
- **Description** : Bloc /*QF_REF_BEGIN*/ injecté par build.py entre les marqueurs
- **Source** : `QF_capsule*.html, index.html, bilan-avance.html, diagnostic.html` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/QF_capsule*.html, index.html, bilan-avance.html, diagnostic.html))
- **Type/format** : JS embarqué
- **Exploitation** : sous-exploitée | **Criticité** : haute | **Sensibilité** : interne (publié)
- **Consommateurs** : quiz; simulateurs simA–E; ind()
- **Transformations** : Copie sérialisée (redondance maîtrisée par build idempotent)
- **Qualité** : Haute si build exécuté ; risque de désynchro si édition manuelle
- **Potentiel** : Moyenne : redondance nécessaire pour file://
- **Recommandation** : check_referentiel en CI (déjà en place)

## Contenu pédagogique

### 🟢 ⭐ — `24 capsules HTML autonomes` pages-capsules
- **Description** : Textes, quiz, simulateurs, sommaires
- **Source** : `QF_capsule1..24_*.html` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/QF_capsule1..24_*.html))
- **Type/format** : HTML+CSS+JS inline
- **Exploitation** : exploitee | **Criticité** : stratégique | **Sensibilité** : publique (Pages)
- **Consommateurs** : portail; bundle; zip
- **Transformations** : Aucune
- **Qualité** : Haute — 137 tests e2e + axe 27/27
- **Potentiel** : Très élevée : cœur de la formation
- **Recommandation** : Poursuivre les validations métier

### 🟢  — `index.html — accueil, recherche, modes, nouveautés` portail
- **Description** : Grille 24 cartes, 4 modes, recherche sans mutation DOM
- **Source** : `index.html` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/index.html))
- **Type/format** : HTML+CSS+JS
- **Exploitation** : exploitee | **Criticité** : haute | **Sensibilité** : publique
- **Consommateurs** : —
- **Transformations** : Aucune
- **Qualité** : Haute
- **Potentiel** : Élevée
- **Recommandation** : Ajouter stats d'usage si un jour en ligne

### 🟢  — `bilan-avance.html (64 questions) + diagnostic.html (11 situations)` outils
- **Description** : Auto-évaluation et orientation
- **Source** : `bilan-avance.html, diagnostic.html` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/bilan-avance.html, diagnostic.html))
- **Type/format** : HTML+JS
- **Exploitation** : exploitee | **Criticité** : haute | **Sensibilité** : publique
- **Consommateurs** : —
- **Transformations** : Aucune
- **Qualité** : Haute
- **Potentiel** : Élevée
- **Recommandation** : Export PDF du bilan (ajouté PR#8)

### 🟢  — `44 images PNG en base64` images-base64
- **Description** : Illustrations des capsules (autonomie file://)
- **Source** : `QF_capsule*.html (data: URI)` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/QF_capsule*.html (data: URI)))
- **Type/format** : PNG base64 inline
- **Exploitation** : exploitee | **Criticité** : moyenne | **Sensibilité** : publique
- **Consommateurs** : —
- **Transformations** : Aucune (embarquées)
- **Qualité** : Haute
- **Potentiel** : Moyenne (poids ~1,5 Mo)
- **Recommandation** : Compresser/optimiser si le poids devient gênant

## Validation métier

### 🟢 ⭐ — `12 fiches de validation (A/B/C)` fiches-v01-v12
- **Description** : Questions, formulations, sources, risques, validateurs
- **Source** : `docs/DOSSIER_VALIDATION_METIER.md + docs/dossier-validation-metier.html + docs/tableau-de-bord-validation.html (var FICHES)` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/docs/DOSSIER_VALIDATION_METIER.md + docs/dossier-validation-metier.html + docs/tableau-de-bord-validation.html (var FICHES)))
- **Type/format** : Markdown/HTML/JS
- **Exploitation** : exploitee | **Criticité** : stratégique | **Sensibilité** : confidentielle (réservée responsables)
- **Consommateurs** : tableau-de-bord
- **Transformations** : Aucune
- **Qualité** : Haute
- **Potentiel** : Très élevée : bloque la libération juridique
- **Recommandation** : Finaliser les 12 décisions humaines

### 🟠 ⭐ — `Champs décision/commentaire/date dans le tableau de bord` decisions-validation
- **Description** : Actuellement vides ; stockées en localStorage + export/import JSON
- **Source** : `docs/tableau-de-bord-validation.html` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/docs/tableau-de-bord-validation.html))
- **Type/format** : JSON (localStorage)
- **Exploitation** : sous-exploitée | **Criticité** : haute | **Sensibilité** : confidentielle
- **Consommateurs** : —
- **Transformations** : Export/import JSON manuel
- **Qualité** : Nulle aujourd'hui (aucune décision saisie)
- **Potentiel** : Élevée : c'est le point bloquant
- **Recommandation** : Persistance centralisée (fichier JSON commité ou SI interne)

## Distribution

### 🟢  — `dist/CapsulesQFPourTous.zip — 898 Ko, 30 fichiers` zip
- **Description** : Package hors ligne pédagogique (inclut le bundle)
- **Source** : `dist/CapsulesQFPourTous.zip` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/dist/CapsulesQFPourTous.zip))
- **Type/format** : ZIP
- **Exploitation** : exploitee | **Criticité** : haute | **Sensibilité** : publique
- **Consommateurs** : —
- **Transformations** : Généré par tools/build_zip.py (SHA-256 vérifié)
- **Qualité** : Haute — hash vérifié fichier par fichier
- **Potentiel** : Élevée
- **Recommandation** : Vérifier le hash à chaque release

### 🟢  — `dist/tout-en-un.html — 2,3 Mo, 26 pages` bundle
- **Description** : Bundle standalone, routage par hash, recherche transversale
- **Source** : `dist/tout-en-un.html` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/dist/tout-en-un.html))
- **Type/format** : HTML unique
- **Exploitation** : exploitee | **Criticité** : moyenne | **Sensibilité** : publique
- **Consommateurs** : —
- **Transformations** : Généré par tools/build_single.py (templates + scripts réexécutés)
- **Qualité** : Haute — test_single.py + CI
- **Potentiel** : Élevée
- **Recommandation** : Ajouter test navigateur e2e du bundle

## Tests & qualité

### 🟢  — `137 tests Playwright (3 fichiers) + axe-core vendored 638 Ko` tests-e2e
- **Description** : Fonctionnels, a11y 27 pages, multi-navigateurs (CI)
- **Source** : `tests/e2e/test_e2e.py, test_e2e_v22.py, test_browsers.py` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/tests/e2e/test_e2e.py, test_e2e_v22.py, test_browsers.py))
- **Type/format** : Python (Playwright)
- **Exploitation** : exploitee | **Criticité** : haute | **Sensibilité** : interne
- **Consommateurs** : —
- **Transformations** : Exécutés en CI (chromium+firefox+webkit)
- **Qualité** : Haute
- **Potentiel** : Élevée
- **Recommandation** : Étendre au bundle tout-en-un

### 🔴  — `Rapports axe JSON + screenshots (générés, non commités)` artifacts-rapports
- **Description** : Preuves a11y générées à chaque run e2e
- **Source** : `tests/e2e/artifacts/ (gitignore)` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/tests/e2e/artifacts/ (gitignore)))
- **Type/format** : JSON/PNG
- **Exploitation** : non-exploitée | **Criticité** : moyenne | **Sensibilité** : interne
- **Consommateurs** : —
- **Transformations** : Générés par pytest
- **Qualité** : Éphémère (pas versionné)
- **Potentiel** : Faible en l'état
- **Recommandation** : Conserver les rapports axe comme preuves de conformité

### 🟢  — `tools/scan_coherence.py — 12 contrôles` scan-coherence
- **Description** : Liens, versions, QF_REF, git propre, etc.
- **Source** : `tools/scan_coherence.py` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/tools/scan_coherence.py))
- **Type/format** : Python
- **Exploitation** : exploitee | **Criticité** : haute | **Sensibilité** : interne
- **Consommateurs** : —
- **Transformations** : Exécuté localement + manuellement
- **Qualité** : Haute
- **Potentiel** : Élevée
- **Recommandation** : L'intégrer au workflow tests.yml

### 🟢  — `tools/test_mutation.py` test-mutation
- **Description** : Prouve que params pilotent vraiment les simulateurs
- **Source** : `tools/test_mutation.py` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/tools/test_mutation.py))
- **Type/format** : Python
- **Exploitation** : exploitee | **Criticité** : moyenne | **Sensibilité** : interne
- **Consommateurs** : —
- **Transformations** : Exécuté localement
- **Qualité** : Haute
- **Potentiel** : Moyenne
- **Recommandation** : Ajouter au CI

## CI/CD

### 🟢  — `3 workflows : tests, e2e, security (semgrep non bloquant)` workflows
- **Description** : Actions épinglées par SHA
- **Source** : `.github/workflows/tests.yml, e2e.yml, security.yml` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/.github/workflows/tests.yml, e2e.yml, security.yml))
- **Type/format** : YAML
- **Exploitation** : exploitee | **Criticité** : haute | **Sensibilité** : interne
- **Consommateurs** : —
- **Transformations** : Déclenchés sur push/PR
- **Qualité** : Haute
- **Potentiel** : Élevée
- **Recommandation** : Ajouter test_data_map + test_single (fait PR#8 pour single)

## Documentation

### 🟢  — `17 rapports Markdown (audit, validation, rapports RC, confidentialité...)` docs-md
- **Description** : Mémoire du projet
- **Source** : `docs/*.md` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/docs/*.md))
- **Type/format** : Markdown
- **Exploitation** : exploitee | **Criticité** : haute | **Sensibilité** : confidentielle (publiés via Pages — décision en attente)
- **Consommateurs** : —
- **Transformations** : Aucune
- **Qualité** : Haute
- **Potentiel** : Élevée
- **Recommandation** : Décision visibilité Pages (prio 1)

### 🟠  — `3 guides (animateur, participant, évaluation)` kit-experimentation
- **Description** : Atelier de validation terrain
- **Source** : `docs/kit-experimentation/` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/docs/kit-experimentation/))
- **Type/format** : Markdown
- **Exploitation** : sous-exploitée | **Criticité** : moyenne | **Sensibilité** : interne
- **Consommateurs** : —
- **Transformations** : Aucune
- **Qualité** : Haute
- **Potentiel** : Moyenne — lien portail ajouté (PR#8)
- **Recommandation** : Lancer un atelier et capitaliser les retours

### 🟢  — `Historique des versions` changelog
- **Description** : Historique textuel des changements de version
- **Source** : `CHANGELOG.md` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/CHANGELOG.md))
- **Type/format** : Markdown
- **Exploitation** : exploitee | **Criticité** : moyenne | **Sensibilité** : publique
- **Consommateurs** : portail (section Nouveautés)
- **Transformations** : Aucune
- **Qualité** : Haute
- **Potentiel** : Moyenne
- **Recommandation** : Automatiser depuis les commits

## Données manquantes

### 🟣  — `Résultats réels du critère B (2025…) à intégrer annuellement` resultats-cre-annuels
- **Description** : CRE (délibérations, rapports qualité Enedis)
- **Source** : `externe (CRE/Enedis)` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/externe (CRE/Enedis)))
- **Type/format** : —
- **Exploitation** : manquante | **Criticité** : haute | **Sensibilité** : publique
- **Consommateurs** : —
- **Transformations** : Manuelle (copie depuis source officielle)
- **Qualité** : —
- **Potentiel** : Bloque l'actualisation annuelle du critère B
- **Recommandation** : Automatiser la récupération + alerte annuelle

### 🟣 ⭐ — `Stockage centralisé des décisions V01–V12 (aujourd’hui localStorage local)` persistance-decisions
- **Description** : Persistance fiable et partageable des décisions de validation
- **Source** : `—` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/—))
- **Type/format** : —
- **Exploitation** : manquante | **Criticité** : stratégique | **Sensibilité** : confidentielle
- **Consommateurs** : —
- **Transformations** : —
- **Qualité** : —
- **Potentiel** : Bloque la clôture de la validation métier
- **Recommandation** : Fichier JSON versionné ou outil interne

### 🟣  — `Évolution des règles/params dans le temps` historique-referentiel
- **Description** : Détectable via git log sur le JSON, mais jamais exploité
- **Source** : `Git (local)` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/Git (local)))
- **Type/format** : —
- **Exploitation** : manquante | **Criticité** : moyenne | **Sensibilité** : interne
- **Consommateurs** : —
- **Transformations** : git log sur src/data/qf-referentiel.json
- **Qualité** : —
- **Potentiel** : Moyenne
- **Recommandation** : Générer un diff annuel automatique

### 🟣  — `Liste des zones et seuils associés (fiche V07)` zones-emeraude
- **Description** : Donnée interne requise pour finaliser V07
- **Source** : `Référentiel interne Enedis` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/Référentiel interne Enedis))
- **Type/format** : —
- **Exploitation** : manquante | **Criticité** : haute | **Sensibilité** : confidentielle
- **Consommateurs** : —
- **Transformations** : —
- **Qualité** : —
- **Potentiel** : Bloque V07
- **Recommandation** : Référent QF à fournir

## À qualifier

### ⚪  — `Définition opérationnelle (dénivelé) — fiche V08` definition-ponderation
- **Description** : Notion de pondération utilisée dans le barème > 36 kVA/HTA
- **Source** : `Référentiel interne` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/Référentiel interne))
- **Type/format** : —
- **Exploitation** : à qualifier | **Criticité** : haute | **Sensibilité** : interne
- **Consommateurs** : —
- **Transformations** : —
- **Qualité** : —
- **Potentiel** : Bloque V08
- **Recommandation** : Document interne à produire

### ⚪  — `ACIS, AARC, MOAD, COACH… pour DR 40/64/65 — fiche V05` equipes-dr
- **Description** : Noms et périmètres à confirmer auprès de l’annuaire
- **Source** : `Annuaire interne` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/Annuaire interne))
- **Type/format** : —
- **Exploitation** : à qualifier | **Criticité** : moyenne | **Sensibilité** : interne
- **Consommateurs** : —
- **Transformations** : —
- **Qualité** : —
- **Potentiel** : Moyenne
- **Recommandation** : Valider avec l’annuaire

## Données manquantes

### 🟣  — `Aucune collecte (choix hors ligne volontaire)` logs-usage
- **Description** : Zéro collecte aujourd’hui ; à documenter comme décision produit
- **Source** : `—` ([GitHub](https://github.com/FFF3347/CapsulesQFPourTous/blob/main/—))
- **Type/format** : —
- **Exploitation** : manquante | **Criticité** : faible | **Sensibilité** : publique (anonymisée si un jour)
- **Consommateurs** : —
- **Transformations** : Volontaire : aucune
- **Qualité** : —
- **Potentiel** : Faible
- **Recommandation** : Documenter le choix « zéro collecte »

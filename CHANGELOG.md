## Illustrations lot 1 — capsules 11, 12, 13, 19, 22 (25/12/2026)
- Cinq illustrations SVG maison (zéro licence, hors ligne), charte unique cohérente avec les capsules 1 à 5 : recherche de défaut HTA (11), courbe de tension BT 207–253 V (12), sinusoïdes harmoniques/flicker et spectre (13), chaîne des acteurs (19), qualification par la tension résiduelle Ur, la durée ne distinguant ensuite que CTB/CB/CL (22).
- Textes alternatifs descriptifs, légendes, lisibilité mobile et impression noir et blanc (libellés et motifs en plus des couleurs).
- Capsule 22 corrigée après validation de Fred (28/12/2026) : le creux est qualifié par la tension résiduelle Ur, pas par la durée ; capsules 11, 12, 13, 19 validées, inchangées.
- Seuils capsule 22, convention métier 10 % arbitrée par Fred (28/12/2026) : coupure Ur < 10 % de Uc, creux 10 % ≤ Ur < 90 % (10 ms–3 min), CTB < 1 s / CB 1 s–3 min / CL > 3 min. Quiz et « Ce qu'il faut retenir » de la capsule 22, référentiel QF_REF (valeur + paramètre creux_ur_min_pct) et reprises de la même grille (capsules 2 et 8, bilan avancé, diagnostic) alignés sur 10–90 % ; contenu éditorial des capsules 11, 12, 13, 19 inchangé (seul le bloc QF_REF régénéré y est réinjecté).
- Traçabilité du seuil 10 % corrigée après relecture indépendante (28/12/2026) : note du simulateur capsule 22 et métadonnées `creux_tension` du référentiel QF_REF (référence, date d'effet, statut) attribuent le seuil bas 10 % à la convention métier arbitrée le 28/12/2026, les sources officielles (CRE, arrêté du 24/12/2007, NF EN 50160) restant citées pour ce qu'elles définissent réellement ; statut « convention métier » reconnu par `tools/build.py`. Bornes de durée homogénéisées à 10 ms ≤ t ≤ 3 min (capsules 2 et 8). QF_REF régénéré (27 pages), tout-en-un et ZIP régénérés par les outils du dépôt.
- Illustration PNG embarquée « Les creux de tension » de la capsule 2 corrigée (28/12/2026) : « 1 %Uc < Ur < 90 %Uc » et « 10 ms < t < 3 min » remplacés par « 10 %Uc ≤ Ur < 90 %Uc » et « 10 ms ≤ t ≤ 3 min », même style visuel, vérification visuelle du rendu ; tout-en-un et ZIP régénérés par les outils du dépôt.
- Validation visuelle par Fred avant merge (PR en brouillon, aucun merge).

## [2.2 RC2+] — 14/12/2026 — Nettoyage/compression du dépôt + doc
- `.git` local : 45 Mo → **20 Mo** (`git gc --aggressive --prune=now` ; 0 objet loose, 1 pack 19,6 Mo). Artefacts locaux régénérables supprimés (`.pytest_cache/`, `tests/e2e/artifacts/`). Aucun contenu tracké supprimé, aucun historique réécrit — le dépôt distant est inchangé.
- Contenu tracké : 5,6 Mo (vérifié : 0 `node_modules`, 0 artefacts trackés).
- `docs/MAINTENANCE.md` : nouvelle procédure « Nettoyage et compression du dépôt » (commandes, exclusions `.gitignore`, mesures avant/après, règles).
## [2.2 RC2+] — 14/12/2026 — Audit global V2.2 + documentation
- `docs/AUDIT_GLOBAL_V22.md` : audit global en lecture seule — cohérence 12/12 OK, 71 liens externes testés (0 mort ; 403 Légifrance/CNIL = anti-bot, pas des liens morts), 0 ressource externe au runtime (hors ligne confirmé), axe 27/27 = 0 violation, 6,0 Mo hors .git, 0 secret, CI verte sur main et PR #9 ; suggestions priorisées.
- `README.md` : nouvelles sections Documentation (`docs/`), Outils (`tools/`), Tests & CI, Cartographie des données (PR #9).
- `docs/MAINTENANCE.md` : procédure de veille mensuelle manuelle des liens externes.
- Aucune fonctionnalité modifiée ; aucun merge effectué.
## [2.2 RC2+] — 14/12/2026 — Cartographie du patrimoine de données (docs/data-map/)
- `docs/data-map/` : espace documentaire dédié — `data-map.json` (27 nœuds, 13 relations, métadonnées : commit 43c95b0, règles de comptage, code couleur 🟢🟠🔴🟣⚪ + ⭐ stratégique), `index.html` (carte mentale interactive 100 % hors ligne : zoom/pan, repli des branches, recherche, filtres, infobulles, panneau de détail, isolation de famille, export SVG/PNG, plein écran), `data-dictionary.md`/`.csv`, `data-flows.md` (diagrammes Mermaid + ruptures F1–F7), `data-audit.md` (tableau de bord avec règles de comptage explicites, anomalies vérifiées A1–A6 vs risques), `data-roadmap.md` (quick wins + feuille de route), `README.md`.
- `tools/inventory_data.py` : inventaire automatique (33 fichiers data détectés, 0 non cartographié, 0 source déclarée manquante) — ne modifie jamais `data-map.json` (annotations métier préservées).
- `tools/test_data_map.py` : contrôles de cohérence de la cartographie (16 OK) + intégration CI (workflow `tests`).
- Aucun secret ni donnée personnelle dans les livrables (vérifié). Aucune fonctionnalité existante modifiée.
## [2.2] — 14/12/2026 — Mise à jour globale (accueil, doc, nettoyage)
- Pieds de version uniformisés « Version 2.2 — 14/12/2026 » (26 pages + portail).
- Capsule 8 : ID dupliqués nq/go1/go2 remplacés par des classes (HTML valide, note de scan retirée).
- Sommaire cliquable injecté dans les 26 pages ; bouton « Imprimer / PDF » sur le bilan avancé (CSS print : toutes les sections visibles).
- Portail : section « Nouveautés », liens « Version tout-en-un » et « Kit d'expérimentation ».
- Bundle tout-en-un : recherche transversale (pages contenant le terme), inclus dans le ZIP, testé en CI (build_single + test_single).
- Nettoyage : branches fusionnées supprimées côté distant.

## [2.2 RC2+] — 13/12/2026 — Bundle tout-en-un (prototype)
- `tools/build_single.py` : génère `dist/tout-en-un.html` (2,3 Mo, 26 pages embarquées en <template> + scripts réexécutés à la navigation, routage par hash `#/page.html`, hors ligne file://, zéro dépendance runtime).
- `tools/test_single.py` : contrôles du bundle (templates, scripts, routeur, hors ligne, cibles des liens #/, taille, syntaxe JS) — tous OK.
- Artefact généré non commité (.gitignore) ; la version multi-pages reste la référence.

## [2.2 RC2+] — 13/12/2026 — Fiche V10 : corrections réglementaires (directive (UE) 2024/2853)
- Distinction systématique : échéance européenne 09/12/2026 (art. 22) / dispositions transitoires (art. 2 champ temporel, art. 21 abrogation 85/374/CEE avec maintien pour produits antérieurs) / application effective en droit français à confirmer / PJL Sénat nº 192 déposé le 25/11/2026 (projet, non adopté), art. 25 : habilitation à transposer par ordonnance dans les 9 mois suivant la promulgation (habilitation ≠ transposition).
- Capsules 1 et 24 : nouvelle formulation pédagogique (art. 1245-2 Code civil « l'électricité est considérée comme un produit ») ; quiz capsule 1 actualisé ; sources mises à jour (EUR-Lex ELI, Sénat, Code civil) dans les 27 pages.
- JSON `directive_produits` : value/reference/effectiveDate/checkedDate/notes selon spec ; statut « à valider » conservé ; 3 sources officielles ajoutées (Sénat ×2, Code civil).
- Docs synchronisées (dossier MD + HTML, synthèse — V10 reste catégorie B, risque Élevé, référent juridique, aucune décision renseignée, rapports, tableau de bord, README). QF_REF resynchronisé (27 pages) ; ZIP régénéré.

## [2.2 RC2+] — 11/12/2026 — Sources cliquables A/B
- Contrôle web final des fiches A/B (V03, V04, V07, V08, V09, V10, V12) sur sources publiques officielles (Légifrance, CRE, EUR-Lex, CNIL, Enedis).
- `src/data/qf-referentiel.json` : URL profonde par règle + nouveau bloc `sources_officielles` (17 liens vérifiés) ; réinjection QF_REF dans les 27 pages.
- Produit : bloc « Sources officielles » (12 liens cliquables) ajouté dans les 26 pages capsules/bilan/diagnostic + section dédiée sur le portail.
- Docs : liens directs ajoutés dans DOSSIER_VALIDATION_METIER.md (fiches A/B), SYNTHESE_ARBITRAGES.md, README.md.
- Aucune décision humaine préremplie ; normes payantes (NF EN 50160) citées, non contournées.

# CHANGELOG

## V2.2 RC2+ — finition visuelle « glamour » (branche vibe/titre-capsules-9plus-6a39ed)
- Portail : bandeau d'en-tête en dégradé bleu, cartes avec hover (lift + ombre), focus visible (outline ambre), `prefers-reduced-motion` respecté. Capsules/bilan/diagnostic : en-tête en dégradé subtil, hover cartes, focus visible. 100 % CSS inline (hors ligne, aucune police externe). Vérifié en captures : sobre/pro, axe 27/27 pages = 0 violation (contraste OK), e2e 137/137 PASS.

## V2.2 RC2+ — sécurité CI (branche vibe/titre-capsules-9plus-6a39ed)
- Scan Semgrep `auto` exécuté localement : 7 warnings (tags d'actions flottants `@v4` dans les workflows) → **corrigés** (actions épinglées par SHA complet) ; rescan : 0 finding. Aucun problème XSS/JS détecté dans les 27 pages HTML.
- Nouveau workflow `.github/workflows/security.yml` (semgrep auto, non bloquant, artefact JSON) sur PR et push.

## V2.2 RC2+ — en-tête persistant sur tous les écrans (branche vibe/titre-capsules-9plus-6a39ed)
- Le `<header>` (logo + Accueil + sous-titre) était à l'intérieur de la 1re section : invisible dès l'écran 2. Sorti hors des sections dans les 18 pages concernées (capsules 8–24, bilan, diagnostic). Vérifié : header visible sur **tous les écrans des 26 pages**, 0 erreur JS, e2e 137/137 PASS.

## V2.2 RC2+ — sous-titre d'en-tête des capsules 8–24 (branche vibe/titre-capsules-9plus-6a39ed)
- Les capsules 8–24 avaient le sous-titre dans un `<p class="lead">` séparé (avec « · » parasite) : déplacé dans le `<small>` de l'en-tête, comme les capsules 1–7 → « ← Accueil · La QF pour tous · Capsule N sur 24 · environ X min » sur les 24 capsules. Capsule 8 : « Capsule 8 sur 24 (bilan) ». Vérifié en navigateur (24/24, capture), e2e 137/137 PASS. Logo inline de l'en-tête (comme capsule 7) ajouté aux capsules 8–24 : en-tête identique « logo · ← Accueil · La QF pour tous · Capsule N sur 24 · environ X min » sur les 24 capsules.

## V2.2 RC2+ — carte portail : éclair à gauche (branche V2, PR #1)
- Dans les 24 cartes du portail, l'icône éclair est déplacée **avant le numéro** (plus compacte, 24 px) : le bloc texte récupère toute la largeur restante (mesuré : 186–259 px de texte contre ~108 px avant). `flex:1` restreint au bloc texte. Vérifié en capture d'écran, 0 erreur JS, e2e 137/137 PASS.

## V2.2 RC2+ — audit global (branche V2, PR #1)
- `docs/AUDIT_GLOBAL_RC2.md` + `tools/perf_audit.py` : qualité (137/137 e2e, axe 27/27 = 0 violation, mutation PASS, référentiel 27/27), rapidité (16–17 ms moy. HTTP/file://, 0 erreur JS, 1,38 Mo/27 pages, ZIP 761 kO), exhaustivité (matrice fonctionnalité × tests), efficacité (hors ligne 0 requête externe). Verdict : RC2 qualifiée techniquement ; reste arbitrages V01–V12 + merge manuel via l'interface web (CLI/API refusés côté serveur).

## V2.2 RC2+ — bouton Accueil persistant (branche V2, PR #1)
- Dans les capsules 9–24 (et bilan/diagnostic), le lien « ← Accueil » de l'en-tête était à l'intérieur de la 1re section : invisible dès le 2e écran. Ajout d'un bouton **« ← Accueil » permanent dans la barre de navigation** des 26 pages. Vérifié : visible sur tous les écrans des 24 capsules, clic ramène à index.html. Test e2e `test_bouton_accueil_persistant` : 137/137 PASS.

## V2.2 RC2+ — hauteur des cartes du portail (branche V2, PR #1)
- Cartes : `align-self:start` (hauteur = contenu, plus d'étirement forcé par rangée) + `minmax(280px,1fr)` → 1/1/2/3/4 colonnes à 320/375/768/1024/1290+ px, hauteurs mesurées 154–326 px (contre 473–719 px à 7 colonnes étroites). Vérifié en capture d'écran + navigateur. Tests : 136/136 PASS.

## V2.2 RC2+ — POC variante React (branche V2, PR #1)
- `react/` : POC React 18 + Vite du portail, buildé en **site statique autonome** (`dist-react/index.html` unique, JS/CSS inlinés, script classique compatible file://). Données : 24 capsules (`react/src/capsules.js`). Fonctions : 4 modes (défaut Découverte), recherche acronymes/synonymes, familles, liens relatifs. Vérifié hors ligne en file:// : 0 requête externe, 0 erreur JS, navigation vers capsules OK. Test : `tests/e2e/test_react_poc.py` (137/137 PASS). Hors ZIP pédagogique ; portail vanilla = référence.

## V2.2 RC2+ — affichage portail (branche V2, PR #1)
- Portail : grille des capsules plus dense (`minmax(150px,1fr)`, conteneur élargi à 1280 px) → 1/2/4/6/7 colonnes selon 320/375/768/1024/1440+ px ; titres de familles masqués dans les modes filtrés ; `overflow-wrap:anywhere` + `min-width:0` sur les cartes (plus de débordement à 320–375 px).
- Mode par défaut à l'ouverture : **Découverte (1–8)**.
- Tests : statiques PASS, e2e **136/136 PASS** (Chromium), ZIP 29 fichiers SHA-256.

## v2.2 RC2 — branche `v2-fiabilisation-industrialisation` (PR #1, non fusionnée)
- LOT 1 : `docs/RAPPORT_VERIFICATION_DOCUMENTAIRE.md` — références publiques vérifiées (Légifrance, CRE 2025-78, EUR-Lex 2024/2853, CNIL 2012-404, Enedis/AFNOR publics) pour V01–V12 ; normes payantes citées sans contournement ; vérification documentaire ≠ approbation métier.
- LOT 2 : `docs/SYNTHESE_ARBITRAGES.md` — classement A/B/C (1 A, 6 B, 5 C) + propositions de décision argumentées ; cohérence V06 vérifiée.
- LOT 3 : `docs/RAPPORT_CONFIDENTIALITE_DIFFUSION.md` — **GitHub Pages actif et public** sur la branche V2 (fff3347.github.io/CapsulesQFPourTous/) ; contenus internes exposés listés (équipes, DR 40/64/65, exemple industriel, docs/) ; recommandations sans action (visibilité inchangée).
- LOT 4 : axe-core 27/27 pages 0 violation (`docs/RAPPORT_ACCESSIBILITE.md`) ; smoke multi-navigateurs Chromium/Firefox/WebKit en CI (`tests/e2e/test_browsers.py`, `docs/RAPPORT_COMPATIBILITE_NAVIGATEURS.md`) ; mutation étendue à l'indemnisation (capsule 6 `ind()` lit `QF_REF.params`) — PASS.
- LOT 5 : `docs/tableau-de-bord-validation.html` — outil hors ligne (filtres domaine/risque/catégorie/décision, décisions+commentaire+date, avancement, export/import JSON, impression) ; testé en navigateur, aucune décision pré-remplie.
- CI : `e2e.yml` installe chromium+firefox+webkit et lance le smoke multi-navigateurs.

## v2.2 RC1 — branche `v2-fiabilisation-industrialisation` (PR #1, non fusionnée)
- **A27** : distinction explicite CMA réglementaire (1 sortie de plage/an) vs NF EN 50160 (95 % des moyennes 10 min/semaine) dans capsules 5/12, diagnostic, quiz bilan et référentiel JSON (params ajoutés).
- **A28** : simulateurs simD/simA consomment `QF_REF.params` ; `tools/test_mutation.py` (copie isolée, restore, hash dépôt) : PASS.
- **A29** : e2e élargi — quiz des 24 capsules, bilans 10/20/64, cas limites sim, interactions clavier, responsive 27×5, ZIP extrait, hors ligne 27 pages. **114/114 PASS**.
- **A30** : axe-core 4.14.1 vendorisé + tests a11y : 0 violation sur 6 pages après correction hiérarchie de titres (h1→h2) ; aucune conformité RGAA revendiquée.
- Bug responsive 320 px corrigé (règle CSS globale `overflow-wrap`).
- LOT 2 : `docs/MATRICE_PEDAGOGIQUE.md`. LOT 3 : `docs/DOSSIER_VALIDATION_METIER.md` (12 fiches V01–V12) + `docs/dossier-validation-metier.html` (imprimable, hors ZIP). LOT 4 : kit expérimentation (`docs/kit-experimentation/` : guides participant/animateur + questionnaire avant/après, anonyme, hors ligne). LOT 5 : `docs/CHECKLIST_MEP.md` + `docs/RAPPORT_QUALIFICATION_RC1.md`.
- CI : `tests.yml` exécute aussi le test de mutation ; `e2e.yml` inchangé (114 tests).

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

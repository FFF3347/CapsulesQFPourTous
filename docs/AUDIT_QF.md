# AUDIT QF — Suivi des anomalies (mission V2.0)

Branche : `v2-fiabilisation-industrialisation` — commit de référence audité : `1e5a457` (10/12/2026).
Statuts : `corrigé` / `à valider` (validation humaine requise).

| ID | Anomalie | Fichiers | Ancienne formulation | Nouvelle formulation | Source | Statut |
|---|---|---|---|---|---|---|
| 01 | Unités indemnisation (kW vs kVA) + puissance pondérée | 6, 8 | « 3,5 € par kW (HTA) », puissance souscrite | « 3,5 € par kVA de puissance souscrite pondérée » (BT > 36 kVA et HTA) ; C5 : pondérée = souscrite ; exclusions 20 % ajoutées | Délibération CRE n° 2025-78 (TURPE 7), § 10.2 | corrigé |
| 02 | Sympathie : distinguer défaut / creux propagé / déclenchement / régime de neutre | 3 | description fusionnée | 4 éléments distingués ; « un creux n'entraîne pas systématiquement un déclenchement » | pratique exploitation HTA | corrigé |
| 03 | Responsabilité : formulations catégoriques | 6, 10, 14, 19, 24 | « c'est Enedis qui indemnise » / « l'assurance du client prend le relais » | « responsabilité appréciée au cas par cas », « généralement » selon garanties | Code civil, délibération CRE 2021-13 | corrigé |
| 04 | Directive 85/374/CEE vs (UE) 2024/2853 | 1 | remplacement implicite | Échéance européenne 09/12/2026 (art. 22) ; champ temporel art. 2 (après le 09/12/2026) ; transitoire art. 21 (avant cette date) ; application FR à confirmer (PJL 192 art. 25, projet non adopté) | EUR-Lex, Sénat, Code civil art. 1245-2 | corrigé le 13/12/2026 |
| 05 | CTB / creux : seuils et frontières | 2, 3, 8, 22 | « CTB assimilée à un creux » | CTB = interruption (continuité) pouvant masquer un creux ; quiz 400 ms corrigé | CRE (page réseaux), arrêté 24/12/2007 | corrigé |
| 06 | Corrélation ≠ causalité (irrigation) | 4, 8 | « on a trouvé la source » | « indice fort de corrélation temporelle, à confirmer par faisceau d'indices » | méthode d'enquête | corrigé |
| 07 | Spécificités régionales présentées comme nationales | 7 | « Toute la DR (40, 64, 65) » sans nuance | note : exemple local, organisations variables, privilégier les fonctions | — | corrigé |
| 08 | 100 000 clients = force majeure automatique | 10 | « la force majeure est caractérisée » | événement exceptionnel (indicateurs) ≠ force majeure juridique (appréciée au cas par cas) | textes TURPE | corrigé |
| 09 | Élagage toujours à charge du propriétaire + consignes sécurité | 23 | « obligation légale du propriétaire » | responsabilités selon la configuration de l'ouvrage ; messages de prévention renforcés | à valider référent prévention | **à valider** |
| 10 | Dommages induits exclus systématiquement | 24 | « pas du GRD » catégorique | prise en charge dépend des circonstances, contrats, garanties ; délais variables | Code civil | corrigé |
| 11 | Linky : granularité courbe de charge | 21 | courbe = diagnostic universel | une courbe à la demi-heure ne détecte pas nécessairement un démarrage moteur ou un creux bref | doc Linky / CNIL | corrigé |
| 12 | Obligation d'achat : fournisseur = acheteur | 15, 19 | « c'est le fournisseur qui achète » | l'acheteur obligé achète, pas forcément le fournisseur du client | Code de l'énergie, art. L. 314-1 s. | corrigé |
| 13 | Surtension transitoire définie par 110 % seul | 14 | « pic > 110 % de Uc » | distinction transitoire / impulsionnelle / temporaire à 50 Hz | NF EN 50160 | corrigé |
| 14 | Décompte coupures généralisé | 11 | règle CARD présentée comme universelle | règle CARD précisée (fenêtres 2 min / 1 h) ; ne pas généraliser aux autres indicateurs | contrat CARD | corrigé |
| 15 | Délais de prévenance travaux non chiffrés | 9 | délais annoncés sans valeur | statut « à valider métier » | — | **à valider** |
| 16 | Seuil 20 % : formulation exacte | 6, 10, 20, 24 | « 20 % des clients du territoire » | « plus de 20 % de l'ensemble des consommateurs finals alimentés par le réseau public de transport (métropole continentale) » | TURPE 7, § 10.2 | corrigé |

## Nouvelles anomalies détectées (V2)
- N01 : bug d'affichage des accents (`\uXXXX` littéraux hors `<script>`) dans les textes ajoutés — corrigé (décodage UTF-8) + test de non-régression ajouté.
- N02 : apostrophes non échappées dans des chaînes JS insérées — corrigé + `node --check` automatisé.

- N03 : portail n'annonçait que 8 capsules + pas de recherche → refonte portail (6 familles, 3 modes, recherche hors ligne avec synonymes/acronymes).
- N04 : capsules 9–24 moins riches (pas d'illustration/interactivité) → 1 schéma SVG par capsule + 5 simulateurs (A chute de tension, B THD, C VE, D qualification événement, E effacement) + sections « Pour aller plus loin ».
- N05 : pas de bilan avancé ni d'assistant d'orientation → bilan-avance.html (64 questions, tirage aléatoire, score par famille) + diagnostic.html (11 situations, consignes sécurité prioritaires).
- N06 : pas de référentiel centralisé ni de versionnage → src/data/qf-referentiel.json + tools/check_referentiel.py + pied de version 2.0 sur chaque capsule.
- N07 : pas de CI ni de génération auto du ZIP → .github/workflows/tests.yml + tools/build_zip.py.

## Mission V2.1 — anomalies A17 à A26 (contre-audit, note 87,2/100)

Statuts : `corrigé` (test exécuté, résultat réel indiqué) / `à valider` (validation humaine requise).

| ID | Anomalie | Cause racine | Correction | Fichier / fonction | Test de non-régression | Résultat réel | Statut |
|---|---|---|---|---|---|---|---|
| A17 | Bilan avancé : `cur` utilisé comme index écran et question | états confondus | variables distinctes `scr` / `qi` / `answered`, `#qnext` désactivé avant réponse, redémarrage propre, liens capsules (CAPFILE) | bilan-avance.html `init/start/showQ/nextQ/showRes` | parcours 10/20/64 questions (node + e2e Playwright) | 10/20/64 questions -> score N/N, blocage OK | corrigé |
| A18 | Quiz indemnisation contredit l'audit (force majeure) | formulation obsolète | événement exceptionnel (indicateurs) ≠ force majeure juridique ; simulateur : avertissement éligibilité vs montant simulé | capsules 6, 10, 24 ; quiz 6 | revue + e2e (ouverture sans erreur) | conforme AUDIT | corrigé |
| A19 | simD : plage max ~5 s, unité ms/s incohérente | formule log bornée | unité interne ms unique, plage 0,1 ms–6 h, saisie numérique, diagramme durée×profondeur, Ur | capsule 22 `simD` | e2e : 0,1 ms/400 ms -> CTB, 1 s/3 min -> CB, 5 h -> CL | conforme | corrigé |
| A20 | simE : réduction appliquée à toute la journée | pas de fenêtre horaire | `P_apres(t)=max(0,P_avant(t)-P_effacement(t))` fenêtré, énergie intégrée, pic réel, mode report | capsule 17 `simE` | e2e : pic 17 h P=40 D=3 -> 100 kW / 120 kWh ; hors pic 10 h -> pic inchangé 140 kW ; effacement nul -> 0 kWh ; pas de conso négative | conforme | corrigé |
| A21 | simC : kW comparés à des kVA | pas de cos phi | cos phi explicite, S=P/cos phi, kW et kVA séparés, taux de pilotage réglable, courbe 24 h | capsule 16 `simC` | e2e : 15 VE x 11 kW, cos phi 0,90 -> 165,0 kW = 183,3 kVA > 160 kVA -> DÉPASSEMENT | conforme | corrigé |
| A22 | Recherche : requête mutée en boucle, synonymes en ET | mutation de `q` dans la boucle | requête normalisée une fois, synonymes en OU, mots entiers, accents, pertinence, message aucun résultat, filtres compatibles | index.html `run()` | e2e + stub node : CMA, CTB, MALTEN, TURPE, Linky, IRVE, élagage, indemnisation, harmoniques, force majeure, vide (24), sans résultat | conforme | corrigé |
| A23 | simB : amplitudes 30 vs 20 incohérentes | deux références | amplitude unique 30, 3 courbes (fondamentale, harmoniques, résultante) | capsule 13 `simB` | e2e : THD 0 % / 10,0 % (h3=10) / 5,0 % (h3=3,h5=4) | conforme | corrigé |
| A24 | CMA depuis une mesure ponctuelle ; simA débordements | modèle simplifié non documenté | note mesure CMA (moyennes 10 min, 95 %/semaine) ; tension amont réglable, rho documenté, mode avancé cos phi+réactance, SVG borné | capsule 12 `simA`, diagnostic.html | e2e : L=100 m, I=20 A, S=16 mm2, rho=0,0225 -> ΔU = 5,625 V exact | conforme | corrigé |
| A25 | Référentiel non réellement injecté | duplication manuelle | `tools/build.py` : schéma JSON (ids uniques, statuts), injection idempotente `var QF_REF` dans 27 pages, `check_referentiel.py` compare bloc JSON par page, build avant ZIP | tools/build.py, tools/check_referentiel.py, tools/build_zip.py | `check_referentiel.py` : 27/27 pages synchronisées ; idempotence (2e build = md5 identique) | conforme | corrigé |
| A26 | Code mort (SV, SIT, PH) | copier-coller du générateur | supprimés des 16 capsules 9–24 et de diagnostic.html (capsule 7 les exploite : conservés) | capsules 9–24, diagnostic.html | `node --check` 27/27 OK + e2e 42/42 | conforme | corrigé |

### Bugs supplémentaires détectés par les tests e2e (hors A17–A26)
- Élément `#bar` absent de 18 pages (16 capsules générées + bilan-avance + diagnostic) -> erreur JS au chargement (`$('#bar').style`) : élément `<div id="track"><div id="bar"></div></div>` ajouté. Test : ouverture des 27 pages sans erreur JS (file:// et HTTP).
- `diagnostic.html` : `<select id="sit">%s</select>` (placeholder non rendu, liste vide) -> options générées depuis `DIAG` dans `init()`. Test : 11 situations, consignes sécurité prioritaires.
- `QF_capsule8_bilan.html` : `</html>` placé avant la dernière `<section>` (section non paginée, `S.length` incohérent) -> section déplacée avant le `<script>`. Test : navigation complète, « Recommencer » atteint.
- `index.html` : logo absent (base64 invalide, 1557 cars non multiple de 4) -> remplace par le logo PNG valide de la capsule 1. Test e2e : `naturalWidth > 0`.
- Bouton « Voir mon résultat » des quiz multi-questions : `quiz(...,null)` appelait `done(sc)` sur `null` -> TypeError. Correction : affichage « Score : N / M » par defaut. Test e2e : 44/44 (16 quiz multi-questions verifies, 0 erreur JS).
- Ordre d'affichage des capsules sur le portail : la recherche réordonnait le DOM de façon permanente (appendChild) -> désordre après une recherche. Correction : aucun déplacement de nœud, ordre purement visuel (CSS `order`) ; modes Découverte/Approfondissement/Parcours numéroté en ordre croissant. Test e2e `test_ordre_capsules` : 45/45.

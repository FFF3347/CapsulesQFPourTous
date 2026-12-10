# AUDIT QF — Suivi des anomalies (mission V2.0)

Branche : `v2-fiabilisation-industrialisation` — commit de référence audité : `1e5a457` (10/12/2026).
Statuts : `corrigé` / `à valider` (validation humaine requise).

| ID | Anomalie | Fichiers | Ancienne formulation | Nouvelle formulation | Source | Statut |
|---|---|---|---|---|---|---|
| 01 | Unités indemnisation (kW vs kVA) + puissance pondérée | 6, 8 | « 3,5 € par kW (HTA) », puissance souscrite | « 3,5 € par kVA de puissance souscrite pondérée » (BT > 36 kVA et HTA) ; C5 : pondérée = souscrite ; exclusions 20 % ajoutées | Délibération CRE n° 2025-78 (TURPE 7), § 10.2 | corrigé |
| 02 | Sympathie : distinguer défaut / creux propagé / déclenchement / régime de neutre | 3 | description fusionnée | 4 éléments distingués ; « un creux n'entraîne pas systématiquement un déclenchement » | pratique exploitation HTA | corrigé |
| 03 | Responsabilité : formulations catégoriques | 6, 10, 14, 19, 24 | « c'est Enedis qui indemnise » / « l'assurance du client prend le relais » | « responsabilité appréciée au cas par cas », « généralement » selon garanties | Code civil, délibération CRE 2021-13 | corrigé |
| 04 | Directive 85/374/CEE vs (UE) 2024/2853 | 1 | remplacement implicite | 85/374/CEE jusqu'au 08/12/2026 ; (UE) 2024/2853 à partir du 09/12/2026 | EUR-Lex, directive (UE) 2024/2853 | corrigé |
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

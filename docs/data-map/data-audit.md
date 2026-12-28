# Audit qualité & gouvernance — La QF pour tous — CapsulesQFPourTous

Analyse du 2026-12-14 — version 2.2 — commit `43c95b0`.

## Tableau de bord (règles de calcul explicites)

- **Granularité de comptage** : 1 nœud = 1 donnée ou groupe homogène (fichier, bloc fonctionnel ou concept métier). Les nœuds « manquantes » sont comptés dans le patrimoine *cible*, pas dans l'existant.
- **Taux d'exploitation** = nœuds 🟢 ÷ (total − 🟣) × 100.

| Indicateur | Valeur | Règle de calcul |
|---|---|---|
| Données recensées (total) | **27** | tous les nœuds de data-map.json |
| Patrimoine existant | **22** | total − manquantes |
| 🟢 Exploitées | **16** | exploitation = exploitee |
| 🟠 Sous-exploitées | **3** | sous-exploitée |
| 🔴 Non exploitées | **1** | non-exploitée |
| 🟣 Manquantes | **5** | manquante |
| ⚪ À qualifier | **2** | à qualifier |
| ⭐ Données stratégiques | **7** | flag stratégique = oui |
| **Taux d'exploitation** | **72.7 %** | 16 ÷ 22 |
| Par sensibilité | confidentielle: 5, interne: 12, publique: 10 | regroupement champ sensibilité |

## Anomalies AVÉRIFIÉES (constatées dans le dépôt)
| # | Anomalie | Preuve | Statut |
|---|---|---|---|
| A1 | Aucun secret/clé API dans le dépôt | grep motifs (AKIA, BEGIN, api_key…) → 0 hit | ✅ conforme |
| A2 | QF_REF dupliqué ×27 (risque désynchro) | check_referentiel OK ; build idempotent | 🟠 mitigé, CI à renforcer |
| A3 | Artefacts de test non versionnés | `tests/e2e/artifacts/` dans .gitignore | 🟠 faible |
| A4 | 20 liens externes sans contrôle périodique | e2e ne teste que les liens internes (404 sénat déjà arrivé, corrigé PR#6) | 🟠 |
| A5 | Décisions de validation en localStorage uniquement | tableau-de-bord-validation.html | 🔴 bloque clôture V01–V12 |
| A6 | 6 règles au statut « à valider » | champ validation.status du JSON | ⚪ documenté, en attente humains |

## Risques POTENTIELS (non avérés)
- Perte de localStorage (changement de poste/navigateur) → perte des décisions.
- Liens externes cassants (déjà arrivé une fois).
- Croissance du bundle (2,3 Mo) / ZIP (898 Ko) si médias ajoutés.
- Exposition publique de `docs/` via Pages (décision de visibilité en attente — prio 1).

## Forces
- Source de vérité unique (JSON) + injection contrôlée + tests de synchro et de mutation.
- Zéro dépendance runtime, 100 % hors ligne, zéro collecte de données personnelles.
- CI verte (tests, e2e multi-navigateurs, semgrep), actions épinglées par SHA.

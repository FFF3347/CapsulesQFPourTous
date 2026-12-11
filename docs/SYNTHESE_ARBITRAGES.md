# SYNTHÈSE DES ARBITRAGES — V2.2 RC2

Pour le responsable du projet. **Aucune décision ci-dessous n'est présentée comme acquise** : ce sont des propositions argumentées, à arbitrer humainement (tableau de bord : `docs/tableau-de-bord-validation.html`).

## Classement des 12 fiches
- **Catégorie A — vérifiable intégralement par sources publiques** : V09 (chiffres TURPE 7 publics).
- **Catégorie B — partiellement vérifiable, complément métier nécessaire** : V03 (prévenance : 5 jours ouvrés documenté publiquement, mais délais par segment/exceptions = contrat), V04 (fenêtre CARD 2 min/1 h), V07 (seuils CMA publics ; zones EMERAUDE internes), V08 (barème TURPE public ; « puissance pondérée »/dénivelé = interne), V10 (texte UE public ; transposition FR à confirmer), V12 (CNIL/Enedis publics ; durées SI internes).
- **Catégorie C — validation interne impérative** : V01 (responsabilités élagage : règle du tronc publique, distances normatives payantes + arrêtés locaux), V02 (consignes officielles prévention), V05 (noms d'équipes DR), V06 (séquences de ré-enclenchement conduite HTA), V11 (droits de diffusion du support interne).

## Propositions de décision argumentées (à arbitrer)
| Fiche | Proposition | Argument |
|---|---|---|
| V01 | **À compléter** — formuler « responsabilité selon position du tronc et domaine » (vérifié publiquement) + distances NFC 11-201/UTE C17-510 (normes payantes, à valider en interne) | Enedis.fr public + C. énergie L. 323-4/L. 51 |
| V02 | **À compléter** — consignes publiques Enedis (ne jamais toucher, 5 m, 09 72 67 50 XX) + consignes officielles internes | enedis.fr public |
| V03 | **Validable avec complément** — « au moins 5 jours ouvrés, sauf dispositions contractuelles plus protectrices » | pratique documentée publiquement ; C. énergie D. 322-10 |
| V04 | **Validable avec complément** — fenêtre CARD 2 min/1 h, propre au contrat CARD | contrat CARD |
| V05 | **Validation interne requise** | aucun référentiel public |
| V06 | **Validation interne requise** (cohérence fiche/capsule 3 vérifiée : séquence identique) | procédure conduite HTA interne |
| V07 | **Validable** pour les seuils publics (arrêté 24/12/2007 modifié, D. 322-1 s.) ; EMERAUDE à valider en interne | Légifrance |
| V08 | **Validable** pour le barème (TURPE 7 § 10.2, dél. 2025-78) ; pondérée/dénivelé à valider en interne | Légifrance/CRE |
| V09 | **Validable** — 61,61 min (2025) → 60,45 min (2028) ; à actualiser chaque année | CRE 2025-78 |
| V10 | **Validable pour le texte UE** (abrogation 85/374/CEE au 09/12/2026, transitoire produits avant cette date) ; transposition FR à confirmer par le juridique | EUR-Lex |
| V11 | **Validation interne requise** (propriétaire du support) | — |
| V12 | **Validable avec complément DPO** — consentement exprès courbe de charge (CNIL 2012-404, art. L. 111-75), stockage local ~5 mois–1 an | CNIL/Enedis publics |

## Charge de validation restante estimée
- 1 fiche A (V09) directement validable.
- 6 fiches B : validables dès complément métier ciblé (contrat, interne, DPO, juridique).
- 5 fiches C : nécessitent impérativement un référent interne (prévention ×2, annuaire, conduite HTA, droits de diffusion).

## Cohérence vérifiée
- V06 : la séquence de ré-enclenchement est identique dans la fiche et la capsule 3 (pas de contradiction).
- A27 : les formulations CMA/NF EN 50160 sont désormais cohérentes entre capsules, diagnostic, bilan et référentiel JSON.

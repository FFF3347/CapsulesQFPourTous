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
| V10 | **Validable pour le texte UE** (art. 2, 4, 21 et 22 : échéance 09/12/2026, abrogation 85/374/CEE effet 09/12/2026, transitoire produits mis sur le marché/mis en service avant cette date) ; application française à confirmer : PJL Sénat n° 192 (25/11/2026, non adopté) art. 25 = habilitation à transposer par ordonnance dans les 9 mois suivant la promulgation (habilitation ≠ transposition) ; Code civil art. 1245-2 en vigueur | EUR-Lex, Sénat, Légifrance |
| V11 | **Validation interne requise** (propriétaire du support) | — |
| V12 | **Validable avec complément DPO** — consentement exprès courbe de charge (CNIL 2012-404, art. L. 111-75), stockage local ~5 mois–1 an | CNIL/Enedis publics |

## Charge de validation restante estimée
- 1 fiche A (V09) directement validable.
- 6 fiches B : validables dès complément métier ciblé (contrat, interne, DPO, juridique).
- 5 fiches C : nécessitent impérativement un référent interne (prévention ×2, annuaire, conduite HTA, droits de diffusion).

## Cohérence vérifiée
- V06 : la séquence de ré-enclenchement est identique dans la fiche et la capsule 3 (pas de contradiction).
- A27 : les formulations CMA/NF EN 50160 sont désormais cohérentes entre capsules, diagnostic, bilan et référentiel JSON.

## Sources officielles cliquables (vérifiées le 13/12/2026)
- Code de l'énergie D. 322-1 à D. 322-10 : https://www.legifrance.gouv.fr/codes/id/LEGISCTA000031748521
- Décret n° 2007-1826 (niveaux de qualité) : https://www.legifrance.gouv.fr/loda/id/JORFTEXT000017754536/2020-11-16/
- Arrêté du 24/12/2007 (prescriptions techniques, seuils CMA) : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000017755016
- Arrêté du 07/01/2013 (art. 7 : 6 CL / 35 CB / 780 min) : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000026952055
- Arrêté du 18/02/2010 (définitions CTB/CB/CL ; coupures secondaires < 1 h) : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000021867732
- Délibération CRE n° 2025-78 (TURPE 7 HTA-BT : critère B 61,61→60,45 min ; §10.2 indemnisation) : https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf
- Délibération CRE n° 2026-33 (modif. TURPE 7, indicateurs qualité) : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000053653688
- Modèle de contrat CARD Enedis (décompte coupures 2 min / 1 h) : https://www.enedis.fr/media/1895/download
- Annexe CG CARD-I HTA (CRE n° 2025-94) : https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250327_2025-94_CARD-I_HTA_Enedis_Annexe_CG.pdf
- Directive (UE) 2024/2853 (EUR-Lex, texte intégral ELI) : https://eur-lex.europa.eu/eli/dir/2024/2853/oj — JOUE L 2024/2853 (Légifrance) : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000050712681
- PJL Sénat n° 192 (déposé le 25/11/2026, non adopté), art. 25 : https://www.senat.fr/leg/pjl26-192.html — dossier législatif : https://www.senat.fr/dossier-legislatif/pjl26-192.html
- Code civil art. 1245-2 (« l’électricité est considérée comme un produit ») : https://www.legifrance.gouv.fr/codes/id/LEGISCTA000032021490/
- CNIL délibération n° 2012-404 (Linky, consentement courbe de charge) : https://www.legifrance.gouv.fr/affichCnil.do?id=CNILTEXT000026958542 — position CNIL stockage local : https://www.cnil.fr/fr/compteurs-communicants-linky-la-position-de-la-cnil-sur-le-stockage-local-de-la-courbe-de-charge-0
- Art. L. 111-75 code de l'énergie (données de comptage) : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000023985440
- Enedis, coupure de courant / indemnisation > 5 h : https://www.enedis.fr/reagir-coupure-de-courant
- NF EN 50160 (norme payante AFNOR, citée sans contournement) : https://www.afnor.org/

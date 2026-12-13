# DOSSIER DE VALIDATION MÉTIER — V2.2 RC1

**Réservé aux responsables du projet. Ne pas diffuser avec le ZIP pédagogique.**
Aucune validation humaine n'est renseignée ici : les champs décision/commentaire/date sont laissés vides à dessein.
Version HTML imprimable autonome : `docs/dossier-validation-metier.html` (hors ZIP).

Légende des risques : **Élevé** = engage la responsabilité juridique/sécurité du GRD ou une obligation réglementaire chiffrée ; **Moyen** = impact client/réglementaire significatif ; **Faible** = précision interne.

---

## Fiche V01 — Responsabilités d'élagage
- **Question à arbitrer** : quelles sont les responsabilités d'élagage selon la configuration de l'ouvrage (lignes HTA/BT, domaine public/privé) ?
- **Capsules/sections** : capsule 23 (élagage), capsule 4 (végétation)
- **Formulation actuelle** : « responsabilités selon la configuration de l'ouvrage et la réglementation applicable »
- **Formulation alternative proposée** : à définir par le référent prévention (ex. seuils de distance, périodicité, qui mandate)
- **Source documentaire** : réglementation applicable (à citer précisément) + référentiel interne prévention
- **Référence exacte** : à compléter
- **Niveau de risque** : Élevé (sécurité des personnes)
- **Validateur pressenti** : référent prévention/sécurité
- **Décision** : ☐ validé ☐ rejeté ☐ à compléter
- **Commentaire** :
- **Date de validation** :

## Fiche V02 — Distances de sécurité et consignes officielles
- **Question à arbitrer** : quelles distances de sécurité et consignes officielles intégrer (fil tombé, arc, incendie) ?
- **Capsules/sections** : capsule 23 (consignes « ne jamais toucher/arroser »), diagnostic (situation « danger »)
- **Formulation actuelle** : consignes de bon sens (s'éloigner, signaler, ne jamais arroser/toucher)
- **Formulation alternative proposée** : intégrer les consignes officielles exactes du référentiel sécurité
- **Source documentaire** : référentiel prévention/sécurité Enedis
- **Référence exacte** : à compléter
- **Niveau de risque** : Élevé
- **Validateur pressenti** : référent prévention/sécurité
- **Décision** : ☐ validé ☐ rejeté ☐ à compléter
- **Commentaire** :
- **Date de validation** :

## Fiche V03 — Délais de prévenance des coupures programmées
- **Question à arbitrer** : quels délais de prévenance selon le type de client, les modalités et les exceptions ?
- **Capsules/sections** : capsule 9 (coupures programmées), référentiel JSON `prevenance_travaux`
- **Formulation actuelle** : « non chiffré ici — à valider métier »
- **Formulation alternative proposée** : chiffrer par segment client (C5/C4/C2/C1) et type de travaux
- **Source documentaire** : contrats CARD/CART, TURPE, procédure interne
- **Référence exacte** : à compléter
- **Lien direct (vérifié le 11/12/2026)** : Enedis — coupure de courant (prévenance pratiquée ≥ 5 jours ouvrés) : https://www.enedis.fr/reagir-coupure-de-courant ; Code de l’énergie D. 322-10 : https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000023983208/LEGISCTA000031748541/2019-10-11 (article exact à compléter par le référent)
- **Niveau de risque** : Moyen
- **Validateur pressenti** : référent qualité de service
- **Décision** : ☐ validé ☐ rejeté ☐ à compléter
- **Commentaire** :
- **Date de validation** :

## Fiche V04 — Règle de décompte des coupures (fenêtres temporelles)
- **Question à arbitrer** : quelles fenêtres temporelles de décompte par contrat et par indicateur (CARD : 2 min avant / 1 h après) ?
- **Capsules/sections** : capsule 11 (recherche de défaut), capsule 20 (cadre réglementaire)
- **Formulation actuelle** : « règle CARD précisée (fenêtres 2 min / 1 h) ; ne pas généraliser aux autres indicateurs »
- **Formulation alternative proposée** : lister les règles par contrat/indicateur si elles diffèrent
- **Source documentaire** : contrat CARD, textes TURPE/CRE
- **Référence exacte** : à compléter
- **Lien direct (vérifié le 11/12/2026)** : Modèle de contrat CARD (Enedis) : https://www.enedis.fr/media/1895/download ; annexe CG CARD-I HTA (CRE 2025-94) : https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250327_2025-94_CARD-I_HTA_Enedis_Annexe_CG.pdf ; arrêté du 18/02/2010 (coupures secondaires < 1 h) : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000021867732
- **Niveau de risque** : Moyen
- **Validateur pressenti** : référent QF / juridique
- **Décision** : ☐ validé ☐ rejeté ☐ à compléter
- **Commentaire** :
- **Date de validation** :

## Fiche V05 — Noms d'équipes internes et organisations DR
- **Question à arbitrer** : ACIS, AARC, MOAD, COACH, IP, Agence végétation, Hypervision, Bases AI — noms et périmètres exacts pour la DR 40/64/65 ?
- **Capsules/sections** : capsules 7, 3, 22 (tableaux « qui contacter »)
- **Formulation actuelle** : noms internes + « Toute la DR (40, 64, 65) » avec note « exemple local, organisations variables »
- **Formulation alternative proposée** : valider ou corriger chaque nom/périmètre dans l'annuaire interne
- **Source documentaire** : annuaire interne / RH
- **Référence exacte** : à compléter
- **Niveau de risque** : Faible à Moyen (opérationnel)
- **Validateur pressenti** : annuaire interne / RH
- **Décision** : ☐ validé ☐ rejeté ☐ à compléter
- **Commentaire** :
- **Date de validation** :

## Fiche V06 — Cycles de ré-enclenchement selon le taux de souterrain
- **Question à arbitrer** : règle exacte des cycles (R + L1/L2) selon le taux de souterrain (95 % / 70 %) ?
- **Capsules/sections** : capsule 3 (« rapides »)
- **Formulation actuelle** : « plus de 95 % de souterrain : déclenchement définitif direct ; entre 70 et 95 % : un cycle lent L1 puis définitif ; moins de 70 % : cycle complet R + L1 »
- **Formulation alternative proposée** : confirmer les seuils et la séquence auprès de la conduite HTA
- **Source documentaire** : procédure conduite HTA
- **Référence exacte** : à compléter
- **Niveau de risque** : Moyen
- **Validateur pressenti** : conduite HTA
- **Décision** : ☐ validé ☐ rejeté ☐ à compléter
- **Commentaire** :
- **Date de validation** :

## Fiche V07 — Seuils CMA et zones EMERAUDE
- **Question à arbitrer** : seuils CMA exacts (6 CL / 35 CB / 780 min / 1 sortie de plage ; 5 % continuité → PEIM ; 3 % tension) et périmètre des zones EMERAUDE ?
- **Capsules/sections** : capsules 5, 8, 12, référentiel JSON `cma_seuils`, `cma_pourcentages`
- **Formulation actuelle** : seuils tels que listés, source décret 2007-1826 → Code de l'énergie D. 322-1 à D. 322-10 + arrêté 24/12/2007
- **Formulation alternative proposée** : à confirmer, notamment la distinction CMA tension (1 sortie/an) vs NF EN 50160 (95 %/semaine) — clarifiée en V2.2 (A27)
- **Source documentaire** : Code de l'énergie D. 322-1 à D. 322-10, arrêté du 24/12/2007 modifié
- **Référence exacte** : D. 322-1 s. ; arrêté 24/12/2007 (version consolidée)
- **Lien direct (vérifié le 11/12/2026)** : Code de l’énergie D. 322-1 à D. 322-10 : https://www.legifrance.gouv.fr/codes/id/LEGISCTA000031748521 ; décret n° 2007-1826 : https://www.legifrance.gouv.fr/loda/id/JORFTEXT000017754536/2020-11-16/ ; arrêté du 24/12/2007 : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000017755016 ; arrêté modificatif du 07/01/2013 (art. 7 : 6 CL / 35 CB / 780 min) : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000026952055
- **Niveau de risque** : Élevé (obligation réglementaire)
- **Validateur pressenti** : CRE / référent QF
- **Décision** : ☐ validé ☐ rejeté ☐ à compléter
- **Commentaire** :
- **Date de validation** :

## Fiche V08 — Barème d'indemnisation et puissance souscrite pondérée
- **Question à arbitrer** : barème exact (2 € HT/kVA ≤ 36 kVA ; 3,5 € HT/kVA pondérée > 36 kVA et HTA) et définition opérationnelle de la puissance pondérée (dénivelé marché d'affaires) ?
- **Capsules/sections** : capsules 6, 8, 24, simulateur indemnisation, référentiel JSON `indemnisation_bareme`
- **Formulation actuelle** : « BT ≤ 36 kVA : 2 € HT/kVA (puissance souscrite) ; BT > 36 kVA et HTA : 3,5 € HT/kVA de puissance souscrite pondérée ; C5 : pondérée = souscrite »
- **Formulation alternative proposée** : préciser le calcul de la pondération pour les clients en dénivelé (ex. irriguants)
- **Source documentaire** : délibération CRE n° 2025-78 (TURPE 7) § 10.2 + référentiel interne dénivelé
- **Référence exacte** : TURPE 7 § 10.2 (01/08/2025)
- **Lien direct (vérifié le 11/12/2026)** : Délibération CRE n° 2025-78 du 13/03/2025 (TURPE 7 HTA-BT, § 10.2) : https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf ; page Enedis indemnisation > 5 h : https://www.enedis.fr/reagir-coupure-de-courant
- **Niveau de risque** : Élevé (montants versés aux clients)
- **Validateur pressenti** : délibération CRE + référentiel interne
- **Décision** : ☐ validé ☐ rejeté ☐ à compléter
- **Commentaire** :
- **Date de validation** :

## Fiche V09 — Chiffres TURPE 7 (critère B, résultats annuels)
- **Question à arbitrer** : objectifs à jour (critère B 61,61 min en 2025, 60,45 min en 2028) et résultats 2025 à intégrer ?
- **Capsules/sections** : capsule 5, référentiel JSON `critere_b`
- **Formulation actuelle** : « objectif TURPE 7 : 61,61 min (2025), 60,45 min (2028) — à actualiser chaque année »
- **Formulation alternative proposée** : mise à jour annuelle systématique
- **Source documentaire** : délibérations CRE TURPE
- **Référence exacte** : CRE n° 2025-78
- **Lien direct (vérifié le 11/12/2026)** : Délibération CRE n° 2025-78 du 13/03/2025 (TURPE 7 HTA-BT, critère B : 61,61 min en 2025 → 60,45 min en 2028) : https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf ; modification 2026-33 : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000053653688
- **Niveau de risque** : Faible
- **Validateur pressenti** : CRE
- **Décision** : ☐ validé ☐ rejeté ☐ à compléter
- **Commentaire** :
- **Date de validation** :

## Fiche V10 — Directive (UE) 2024/2853 (responsabilité produits défectueux)
- **Question à arbitrer** : distinguer (1) l’échéance européenne de transposition du 09/12/2026 (art. 22), (2) les dispositions transitoires européennes (art. 2 (champ temporel) et art. 21 : 85/374/CEE abrogée avec effet au 09/12/2026 mais continue de s’appliquer aux produits mis sur le marché ou mis en service avant cette date), (3) l’application effective du nouveau régime en droit français — à confirmer, et (4) l’état du projet de loi n° 192 déposé au Sénat le 25/11/2026 (projet, non adopté), dont l’article 25 prévoit une habilitation à transposer par ordonnance dans les neuf mois suivant la promulgation (l’habilitation n’est pas une transposition effective).
- **Capsules/sections** : capsule 1, capsule 24, référentiel JSON `directive_produits`
- **Formulation actuelle** : « Échéance européenne : 09/12/2026 ; application française à confirmer »
- **Formulation alternative proposée** : « En droit français, l’électricité est considérée comme un produit (article 1245-2 du Code civil). La directive (UE) 2024/2853 maintient cette qualification. Son échéance européenne de transposition est fixée au 9 décembre 2026. Les modalités d’application du nouveau régime en France restent à confirmer par le référent juridique. »
- **Source documentaire** : EUR-Lex JOUE L 2024/2853 (art. 2, 4, 21 et 22) + PJL Sénat n° 192 art. 25 + Code civil art. 1245-2
- **Référence exacte** : Directive (UE) 2024/2853, art. 2 (champ temporel), art. 4 (définitions), art. 21 (abrogation et disposition transitoire), art. 22 (transposition) ; PJL Sénat n° 192, art. 25
- **Lien direct (vérifié le 13/12/2026)** : Directive (UE) 2024/2853 (texte intégral) : https://eur-lex.europa.eu/eli/dir/2024/2853/oj ; JOUE L 2024/2853 (Légifrance) : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000050712681 ; PJL Sénat n° 192 (déposé le 25/11/2026, non adopté), art. 25 : https://www.senat.fr/leg/pjl26-192.html et https://www.senat.fr/dossier-legislatif/pjl26-192.html ; Code civil art. 1245-2 : https://www.legifrance.gouv.fr/codes/id/LEGISCTA000032021490/ (vérifié le 13/12/2026)
- **Niveau de risque** : Élevé (responsabilité juridique)
- **Validateur pressenti** : référent juridique
- **Décision** : ☐ validé ☐ rejeté ☐ à compléter
- **Commentaire** :
- **Date de validation** :

## Fiche V11 — Droit de diffusion des logos/illustrations du support interne 03/2025
- **Question à arbitrer** : le support « La QF pour tous » (03/2025) et ses illustrations peuvent-ils être diffusés tels quels ?
- **Capsules/sections** : toutes (pied « Illustrations et formulations : support “La QF pour tous”. Liens à contrôler avant diffusion. »)
- **Formulation actuelle** : mentions de source + avertissement de contrôle avant diffusion
- **Formulation alternative proposée** : après validation, retirer/reformuler la mention
- **Source documentaire** : propriétaire du support interne
- **Référence exacte** : à compléter
- **Niveau de risque** : Moyen (droits de diffusion)
- **Validateur pressenti** : propriétaire du support
- **Décision** : ☐ validé ☐ rejeté ☐ à compléter
- **Commentaire** :
- **Date de validation** :

## Fiche V12 — Données Linky : granularités, accès, durées de conservation
- **Question à arbitrer** : quelles granularités de courbes, quels accès (client/GRD/tiers) et quelles durées de conservation (RGPD) ?
- **Capsules/sections** : capsule 21, diagnostic (flicker)
- **Formulation actuelle** : « courbe à la demi-heure ; données personnelles (RGPD) ; accès via l'espace client ; la courbe 30 min ne détecte pas nécessairement un creux bref »
- **Formulation alternative proposée** : compléter avec les durées de conservation et les droits d'accès détaillés
- **Source documentaire** : CNIL / DPO, contrat d'accès aux données
- **Référence exacte** : à compléter
- **Lien direct (vérifié le 11/12/2026)** : CNIL, délibération n° 2012-404 du 15/11/2012 (consentement exprès pour la collecte de la courbe de charge) : https://www.legifrance.gouv.fr/affichCnil.do?id=CNILTEXT000026958542 ; position CNIL stockage local Linky : https://www.cnil.fr/fr/compteurs-communicants-linky-la-position-de-la-cnil-sur-le-stockage-local-de-la-courbe-de-charge-0 ; art. L. 111-75 du code de l’énergie : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000023985440
- **Niveau de risque** : Moyen (données personnelles)
- **Validateur pressenti** : CNIL / DPO
- **Décision** : ☐ validé ☐ rejeté ☐ à compléter
- **Commentaire** :
- **Date de validation** :

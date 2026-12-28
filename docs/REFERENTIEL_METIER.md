# RÉFÉRENTIEL MÉTIER — règles, seuils et sources

Chaque règle : intitulé, valeur, unité, périmètre, source (titre, référence, date d'application, vérification), statut de validation.
Statuts : `vérifié sur source officielle` / `à valider` (voir docs/VALIDATION_METIER.md).

## Tension
- Plage BT monophasé : 230 V ±10 % → 207–253 V (valeurs moyennées sur 10 min, 95 % du temps ; 100 % dans +10 %/−15 %). Source : NF EN 50160 (clause BT) + arrêté du 24/12/2007. Statut : vérifié.
- Triphasé BT nominal : 400 V. Statut : vérifié.
- HTA : tension contractuelle Uc (souvent 20 kV), plage contractuelle ±10 %. Source : arrêté 24/12/2007, contrats. Statut : vérifié.

## Coupures (classement)
- CTB : < 1 s. CB : 1 s à 3 min. CL : > 3 min. Source des durées : arrêté du 24/12/2007 ; CRE. Statut : vérifié. Seuil Ur < 10 % Uc (coupure) : convention métier arbitrée le 28/12/2026, non attribuable à ces sources.
- Creux de tension : 10 % ≤ Ur < 90 % de Uc, 10 ms ≤ t ≤ 3 min. Seuil bas 10 % : convention métier arbitrée le 28/12/2026 (coupure : Ur < 10 % Uc) ; NF EN 50160 / arrêté du 24/12/2007 / CRE cités pour ce qu'ils définissent réellement (plage BT ; durées CTB/CB/CL), sans fixer ce seuil. Statut : convention métier arbitrée le 28/12/2026.

## Engagements (décret Qualité → Code de l'énergie D. 322-1 à D. 322-10)
- Client mal alimenté : > 6 CL, ou > 35 CB, ou > 780 min cumulées de CL, ou une sortie de plage de tension dans l'année.
- Seuils concession : 5 % de CMA (continuité) → PEIM ; 3 % (tension). Statut : vérifié.
- Critère B : durée moyenne de coupure par client BT (CL uniquement), objectif TURPE 7 : 61,61 min (2025), 60,45 min (2028). Statut : vérifié, à actualiser annuellement.

## Indemnisation forfaitaire (coupures longues)
- Déclenchement : > 5 h imputables au réseau public ; tranches de 5 h agrégées par incident ; plafond 40 tranches (200 h).
- Barème : BT ≤ 36 kVA : 2 € HT/kVA (puissance souscrite) ; BT > 36 kVA et HTA : 3,5 € HT/kVA de puissance souscrite pondérée (C5 : pondérée = souscrite).
- Exclusion : pas de pénalité si > 20 % des consommateurs finals alimentés par le réseau public de transport (métropole continentale) sont coupés.
- Source : délibération CRE n° 2025-78 (TURPE 7 HTA-BT), § 10.2 ; mécanisme issu de la délibération du 21/01/2021. Statut : vérifié sur source officielle.

## Événement exceptionnel
- > 100 000 clients coupés : qualifié d'exceptionnel pour les indicateurs. Force majeure juridique : appréciation au cas par cas. Statut : corrigé (anomalie 08).

## Divers
- Directive produits défectueux : échéance européenne 09/12/2026 (art. 22) ; abrogation 85/374/CEE effet 09/12/2026 champ temporel art. 2 (après le 09/12/2026) avec transitoire art. 21 (produits avant cette date) ; droit français : art. 1245-2 Code civil en vigueur, application du nouveau régime à confirmer (PJL Sénat n° 192 art. 25, projet non adopté). Statut : vérifié EUR-Lex/Sénat/Légifrance le 13/12/2026 ; transposition à valider (V10).
- Catégories clients : C5 ≤ 36 kVA (tarif Bleu, seul TRV subsistant) ; C4 36–250 kVA (historique) ; C3 n'existe plus (HTA sur index non autorisé) ; C2 = sites HTA en contrat unique ; C1 = contrat CARD. Statut : vérifié côté terminologie ; à valider métier (V07).

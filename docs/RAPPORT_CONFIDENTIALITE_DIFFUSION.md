# RAPPORT DE CONFIDENTIALITÉ ET DE DIFFUSION — V2.2 RC2

Date : 10/12/2026. Dépôt **public** (décision du propriétaire). Ce rapport documente les risques ; **aucune modification de visibilité, de contenu ou d'historique n'a été effectuée sans autorisation**.

## 1. Constat principal — GitHub Pages actif et public
L'API GitHub indique un site Pages **public et déployé** :
- URL : https://fff3347.github.io/CapsulesQFPourTous/
- Branche déployée : `v2-fiabilisation-industrialisation`, racine `/` (donc **tout le dépôt**, y compris `docs/`, est servi publiquement).

Conséquence : le portail, les 24 capsules, `docs/` (dossier de validation, rapports, kit), `dist/` (ZIP) et l'historique sont accessibles publiquement sur le web, en plus du dépôt.

## 2. Contenus sensibles exposés (scan du dépôt)
| Élément | Où | Niveau |
|---|---|---|
| Noms d'équipes internes (ACIS, AARC, MOAD, COACH, Hypervision, IP, Agence végétation, Bases AI) | capsules 3, 7, 8, 22, bilan-avance | Interne |
| Organisation régionale DR (40, 64, 65 — Pyrénées Landes) | capsule 7, bilan-avance, docs | Interne |
| Exemple site industriel interne (« laminoir des Landes, 3,9 MW ») | capsule 6 | Interne |
| Mentions « Enedis » et marque | capsules, docs, README | Marque — vérifier autorisation |
| Logo/illustrations issus du support interne 03/2025 (V11) | toutes les capsules (pied « Illustrations et formulations : support… ») | Droits de diffusion à confirmer |
| Dossier de validation, rapports internes, kit d'expérimentation | `docs/` (servi aussi par Pages) | Réservé aux responsables |
| Historique Git complet (29 commits, messages internes) | dépôt public | Traçabilité interne |
| Archive ZIP téléchargeable | `dist/` + lien portail | Même contenu que le dépôt |
| Statuts « à valider métier » (V01–V12) | pieds des capsules, docs | Non validé = ne pas présenter comme officiel |

## 3. Ce qui est acceptable en public vs interne
- **Public acceptable** (après validation V11 et arbitrage V01–V12) : contenus pédagogiques génériques sur la QF, cadres réglementaires publics (Légifrance/CRE/EUR-Lex/CNIL).
- **À restreindre** : noms d'équipes/DR, exemples de sites industriels internes, dossier de validation avec décisions, rapports internes, tout contenu « à valider » non arbitré.

## 4. Recommandations (sans action effectuée)
1. **Désactiver GitHub Pages** ou le restreindre (visibilité interne) jusqu'à validation — action réservée au propriétaire.
2. **Séparation version publique / version interne** : créer un dépôt public ne contenant que `index.html`, les 24 capsules (version « générique », sans noms d'équipes/DR/exemples internes) et le ZIP ; garder la version interne (docs/, référentiel complet, historique) dans un dépôt privé. Ne pas réécrire l'historique du dépôt public sans accord.
3. Ne pas publier dans le dépôt public de décisions de validation, noms de validateurs ou documents non autorisés — le tableau de bord (`docs/tableau-de-bord-validation.html`) est un outil vierge, sans décisions préremplies.
4. Ne pas confondre « fonctionne hors ligne » et « validé SI Enedis » — la qualification SI du RC1 porte sur l'autonomie technique uniquement.
5. Le dossier de validation (`docs/dossier-validation-metier.html`) est **hors ZIP pédagogique** mais **présent dans le dépôt public** : il ne doit pas être considéré comme confidentiel tant qu'il reste dans ce dépôt — d'où la recommandation n° 1/2.

## 5. Actions réalisées dans ce rapport
Aucune. Visibilité du dépôt inchangée (public, sur instruction du propriétaire). Aucun contenu supprimé, aucun historique réécrit.

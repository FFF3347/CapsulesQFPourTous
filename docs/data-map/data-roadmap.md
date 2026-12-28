# Feuille de route — patrimoine de données (2026-12-14, commit `43c95b0`)

## Quick Wins (forte valeur / faible effort)
1. **Persister les décisions V01–V12** dans un JSON versionné (`docs/decisions-validation.json`) + import auto dans le tableau de bord → débloque la clôture métier. (nœud `persistance-decisions`)
2. **Contrôle périodique des 20 liens externes** en CI (HEAD/GET) → évite les 404 (ex. sénat.fr). (nœud `sources-officielles`)
3. **Intégrer scan_coherence + test_mutation + test_single au workflow tests.yml** → cohérence garantie à chaque PR. (déjà partiellement fait PR#8)
4. **Test e2e navigateur du bundle tout-en-un** → sécurise la distribution monofichier.

## Court terme (1–2 semaines)
5. Finaliser les validations humaines V01–V12 (humain requis — hors automatisable).
6. Diff annuel automatique du référentiel (`git log -p src/data/qf-referentiel.json` → rapport).
7. Donnée manquante `zones-emeraude` + `definition-ponderation` : à fournir par les référents (V07/V08).

## Moyen terme
8. **Historisation du référentiel** : snapshots semestriels + changelog machine du JSON.
9. **Dashboard de maturité** : ce tableau de bord rendu automatiquement par `tools/inventory_data.py` à chaque release.
10. **Alerte annuelle** résultats CRE (critère B) — rappel + procédure de mise à jour documentée.

## Long terme
11. Si le produit passe un jour en ligne : logs d'usage anonymisés (opt-in) — aujourd'hui **zéro collecte**, choix à documenter.
12. Décision visibilité Pages (prio 1) : restreindre le dépôt ou déplacer `docs/` hors du public.

## Synthèse
- **Forces** : source de vérité unique, hors ligne total, CI verte, zéro secret, zéro donnée perso.
- **Données les plus stratégiques** ⭐ : `regles-qf`, `params-qf`, `qf-ref-embarque`, `pages-capsules`, `fiches-v01-v12`, `persistance-decisions`.
- **Sous-exploitées** 🟠 : QF_REF embarqué (redondance), décisions de validation (localStorage), kit d'expérimentation, rapports de test.
- **Manquantes à forte valeur** 🟣 : persistance des décisions, résultats annuels CRE, zones EMERAUDE, historique du référentiel.
- **Top 5 opportunités** : 1) persistance décisions, 2) contrôle liens externes, 3) e2e du bundle, 4) CI des contrôles qualité, 5) historisation du référentiel.

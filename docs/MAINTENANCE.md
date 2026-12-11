# MAINTENANCE

## Modifier une règle métier
1. Mettre à jour la valeur dans `docs/REFERENTIEL_METIER.md` (source + date de vérification + statut).
2. Reporter la modification dans la/les capsule(s) concernée(s).
3. Mettre à jour le quiz associé si la question porte sur cette règle.
4. `python3 tests/run_tests.py` + `python3 tools/check_referentiel.py`.
5. Régénérer le ZIP (`python3 tools/build_zip.py`). Commit explicite.

## Régénérer le ZIP (build + contrôle)
```bash
python3 tools/build_zip.py    # lance d'abord tools/build.py (validation + injection QF_REF), puis zippe
```
Le contrôle SHA-256 membre par membre (ZIP vs dépôt) est fait par `tests/run_tests.py` et par les tests e2e.

## Modifier une question de quiz
Les questions sont dans `init()` à la fin de chaque capsule, format :
`{q:'Question',o:['rep1','rep2'],a:index_bonne_reponse,e:'explication'}`.
Échapper les apostrophes (`\'`) dans les chaînes entre apostrophes.

## Enrichir une capsule
Conserver le format : sections paginées, quiz, « Ce qu'il faut retenir », sources. Ne pas introduire de dépendance externe requise à l'exécution.

## Versionnage
Chaque capsule doit afficher version/date/statut de validation (phase 7 en cours). Statuts : Brouillon / À valider / Vérifié sur source officielle / Validé métier (après confirmation humaine).

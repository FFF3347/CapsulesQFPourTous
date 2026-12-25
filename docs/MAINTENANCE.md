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

## Veille des liens externes (mensuelle, manuelle)
1. Lister les URLs externes du dépôt (pages HTML + `docs/`) : grep récursif de `https?://`.
2. Les tester **depuis un navigateur** (ou curl avec un en-tête navigateur complet). Légifrance et cnil.fr renvoient `403` aux robots : ce n'est **pas** un lien mort, ne pas le « corriger ».
3. Signes à surveiller : `404/410` réels, redirections en chaîne, pages déplacées (ex. la page CNIL Linky a migré vers le suffixe `-0` — déjà appliqué dans le dépôt).
4. Consigner la date de vérification dans le CHANGELOG ou `docs/RAPPORT_VERIFICATION_DOCUMENTAIRE.md`.
Un contrôle HTTP automatisé en CI serait bruyant à cause des 403 anti-bot : la veille manuelle documentée ici est volontairement retenue.

## Nettoyage et compression du dépôt

Le contenu tracké est volontairement minimal (5,6 Mo) : aucune dépendance embarquée, artefacts de test et caches ignorés.

**Ce qui est exclu du dépôt** (`.gitignore`) : `node_modules/`, `dist-react/`, `__pycache__/`, `*.pyc`, `.pytest_cache/`, `tests/e2e/artifacts/` (screenshots + rapports axe régénérés par les e2e), `dist/tout-en-un.html` en version non trackée (la version trackée est générée par `tools/build_single.py`).

**Nettoyage local** (effet local uniquement — le dépôt distant n'est pas réécrit) :
```bash
rm -rf .pytest_cache tests/e2e/artifacts      # artefacts régénérables
git remote prune origin                      # refs distantes obsolètes
git gc --aggressive --prune=now              # repack complet, objets détachés supprimés
```
Dernier nettoyage (14/12/2026) : `.git` local 45 Mo → **20 Mo** (0 objet loose, 1 pack de 19,6 Mo). Le contenu distant côté GitHub reflète les fichiers trackés, pas les objets locaux.

**Règles** : ne jamais réécrire l'historique ni supprimer de contenu tracké sans accord explicite ; préférer `.gitignore` + suppression des artefacts régénérables ; mesurer avant/après avec `git count-objects -vH` et `du -sh .git`.

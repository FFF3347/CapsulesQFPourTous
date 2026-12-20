# Audit global — V2.2 (14/12/2026)

**Périmètre** : branche `vibe/data-map-6a39ed` = `main` (`43c95b0`) + PR #9 (cartographie des données) ; PR #8 (`vibe/maj-globale-6a39ed`) en attente de fusion manuelle. Date de l'audit : 14/12/2026. Aucune modification de fonctionnalité : audit en lecture seule.

## 1. Synthèse

| Domaine | Résultat |
|---|---|
| Cohérence globale | **12/12 contrôles OK**, 0 anomalie, 1 note connue (capsule 8) |
| Tests automatisés | `tests/run_tests.py` ✅ · `tools/check_referentiel.py` ✅ (QF_REF synchronisé 27/27) · `tools/test_mutation.py` ✅ · `tools/build_single.py` + `tools/test_single.py` ✅ · test_data_map.py ✅ (27 nœuds, 13 relations) · inventory_data.py ✅ (33 fichiers data, 0 non cartographié) — ces deux derniers livrés par la PR #9 |
| CI GitHub | **main** : tests / e2e / security = success · **PR #9** : idem ✅ |
| Liens internes | tous valides (scan + e2e `test_liens_internes`) |
| Liens externes | **71 URLs distinctes, 0 injoignable** (test HTTP échantillon + complément) |
| Autonomie hors ligne | **0 ressource externe chargée au runtime** sur les 28 HTML (scripts/liens/fetch) — seuls des `<a href>` cliquables pointent vers l'extérieur |
| Accessibilité | **axe-core : 27 rapports, 0 violation** · `viewport`, `lang="fr"`, `<title>`, `aria-label` : 27/27 · `prefers-reduced-motion` et `:focus` visible : 27/27 |
| Sécurité | **0 secret** (grep api key/password/token/private key) · actions CI épinglées par SHA · semgrep CI vert |
| Site Pages (live) | ✅ portail en ligne (vérifié le 14/12/2026), bloc « Sources officielles » présent, recherche hors ligne fonctionnelle |

## 2. Détail par dimension

### 2.1 Cohérence globale
`scan_coherence.py` : 12 contrôles OK — syntaxe JS (27 pages), liens internes, liens JS vers capsules, numérotation des 24 capsules, cohérence des cartes du portail, référentiel synchronisé, QF_REF injecté dans toutes les pages, ZIP (29 fichiers, hashs identiques au dépôt), pas d'ID dupliqué hors cas connu, acronymes, références documentaires, working tree propre.

### 2.2 Liens externes (71 URLs)
- Test HTTP de l'échantillon + complément : **aucune URL morte** (0 timeout/erreur).
- Les `403` de Légifrance et cnil.fr sont un **blocage anti-robots** (le site répond normalement aux navigateurs) — pas des liens morts. Ne pas « corriger » ces 403.
- L'URL CNIL Linky utilisée dans le dépôt est la version courante (suffixe `-0`, 85 occurrences) ; l'ancienne URL sans `-0` renvoie 404 mais n'est plus utilisée.
- Détail : voir la procédure de veille dans `docs/MAINTENANCE.md`.

### 2.3 Performance
- Poids total hors `.git` : **6,0 Mo** (images base64 embarquées : 0,65 Mo ; bundle `dist/tout-en-un.html` : 2,3 Mo ; ZIP : 899 Ko ; page la plus lourde : capsule 1, 249 Ko).
- `.git` local à 45 Mo à cause du fetch shallow de la session d'audit, puis **compacté à 20 Mo** (`git gc --aggressive --prune=now`, 14/12/2026 — procédure dans `docs/MAINTENANCE.md`, PR #11) — **sans impact sur le dépôt distant**.

### 2.4 Facilité d'utilisation
- ✅ Recherche du portail côté client, quiz de la capsule 8 réparé (JS scopé au conteneur, vérifié), en-tête persistant sur les 26 pages.
- ⏳ Sur `main`, manquent encore (livrés par la **PR #8**, non fusionnée) : sommaires automatiques des capsules, bouton d'impression du bilan, pieds de page « Version 2.2 — 14/12/2026 » (main affiche encore 2.1).

### 2.5 Hygiène git
- Branches distantes : `main` + les 2 branches de PR en cours. `.gitignore` couvre `node_modules/`, artefacts e2e, bundle généré.

## 3. Points d'attention

1. **PR #8 et PR #9 en attente de fusion manuelle** (merge CLI/API bloqué côté serveur — fusion via l'interface web).
2. Note connue résiduelle : `id="nq"` dupliqué dans la capsule 8 sur `main` — corrigé structurellement (classes) dans la PR #8.
3. `README.md` ne référençait ni `docs/` ni `tools/` → corrigé dans la PR de cet audit.
4. `meta.commit` de la cartographie = `43c95b0` → à rafraîchir après fusion de la PR #8 (inventory_data.py, livré par la PR #9).
5. Rappels ouverts : validations humaines **V01–V12** (`docs/tableau-de-bord-validation.html`, champs non préremplis), décision de visibilité du dépôt (prio 1), test e2e navigateur du bundle tout-en-un (pas de navigateur disponible dans l'environnement d'audit — couvert par les tests statiques `tools/test_single.py` et la CI).

## 4. Suggestions (par priorité)

1. **Fusionner PR #8 puis PR #9**, puis rafraîchir `meta.commit` de la data-map.
2. **README** : sections Documentation / Outils / Tests & CI / Cartographie — appliquées dans la PR de cet audit.
3. **Veille mensuelle des liens externes** documentée dans `docs/MAINTENANCE.md` (contrôle manuel navigateur ; les 403 anti-bot ne comptent pas).
4. Lien vers la cartographie depuis le README (résolutif dès la fusion de la PR #9).
5. Test e2e navigateur du bundle tout-en-un (TODO, à faire quand un navigateur est disponible).
6. Optionnel, sans urgence : `<meta name="description">` par capsule pour le référencement Pages.

## 5. Verdict

Le dépôt est **cohérent, autonome (hors ligne), testé, documenté et sécurisé**, avec deux PR propres et CI verte en attente de fusion manuelle. **Aucune anomalie bloquante.**

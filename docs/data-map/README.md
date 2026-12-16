# 🗺️ Cartographie du patrimoine de données — La QF pour tous

Outil de pilotage du patrimoine de données du projet. **Hors ligne, autonome (`file://`), zéro dépendance.**

- Analyse du 2026-12-14 — version 2.2 — commit `43c95b0` — branche `vibe/data-map-6a39ed`.

## Contenu
| Fichier | Rôle |
|---|---|
| `index.html` | 🖥️ Carte mentale interactive (ouvrir dans un navigateur, même hors ligne) |
| `data-map.json` | 📦 Référentiel structuré (27 nœuds, 13 relations) — source unique |
| `data-dictionary.md` / `.csv` | 📖 Dictionnaire des données (humain / tableur) |
| `data-flows.md` | 🔄 Flux de données (Mermaid) + ruptures identifiées |
| `data-audit.md` | 📊 Tableau de bord + audit qualité/gouvernance |
| `data-roadmap.md` | 🧭 Synthèse + feuille de route priorisée |

## Utilisation de la carte (index.html)
Glisser = déplacer · molette = zoom · clic sur une branche = replier/déplier · clic sur une donnée = panneau de détail · recherche + filtres (exploitation/criticité/stratégique/famille) · isoler une famille · export SVG/PNG · plein écran. Légende permanente en bas à gauche.

## Code couleur
🟢 exploitées · 🟠 sous-exploitées · 🔴 non exploitées · 🟣 manquantes · ⚪ à qualifier — ⭐ = donnée stratégique (bordure tiretée).

## Régénération / pérennisation
```bash
python3 tools/inventory_data.py   # inventaire auto + rapport de cohérence vs data-map.json
python3 tools/test_data_map.py    # tests de validité de la cartographie (aussi en CI)
```
`inventory_data.py` détecte les nouveaux fichiers de données (JSON/HTML/YAML/CSV) non cartographiés (signalés ⚪ « à qualifier ») et vérifie que les sources déclarées existent encore. **Les annotations métier de `data-map.json` sont préservées** (le JSON reste la source éditée à la main ; le script ne fait que vérifier/alerter).

## Confidentialité
La cartographie ne contient **aucune donnée personnelle, aucun secret** (audit A1). Attention : `docs/` est publié via GitHub Pages (repo public) — décision de visibilité en attente (prio 1). Ne pas publier cette cartographie ailleurs sans validation.

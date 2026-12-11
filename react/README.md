# POC — variante React du portail (`react/` → `dist-react/`)

**Preuve de concept** : le portail peut être reproduit en React et buildé en **site 100 % statique et autonome** (un seul `index.html` auto-suffisant, script classique + CSS inlinés), donc ouvrable en `file://`, dans un ZIP, ou sur GitHub Pages — sans aucune requête externe à l'exécution.

## Pourquoi un script classique (pas `type="module"`)
Les modules ES sont bloqués par CORS sur `file://`. `scripts/inline_offline.py` inline le bundle JS (placé en fin de `<body>`, après `#root`) et le CSS dans `dist-react/index.html`.

## Commandes
```bash
cd react
npm install
npm run build        # vite build + inline -> ../dist-react/
```

## Vérification hors ligne
- Ouvrir `dist-react/index.html` en double-cliquant (file://) : 8 capsules (mode Découverte par défaut), 24 en « Tout voir », recherche fonctionnelle, liens vers les capsules (`../QF_capsule*.html`).
- Test automatisé : `tests/e2e/test_react_poc.py` (0 requête externe, 0 erreur JS).

## Portée du POC
- Données : `src/capsules.js` (24 capsules, extrait du portail vanilla).
- Fonctions couvertes : 4 modes, recherche avec synonymes/acronymes, regroupement par famille, liens relatifs.
- **Non couvert (volontairement)** : quiz, simulateurs, bilan, diagnostic — la variante React ne remplace pas le portail vanilla sans un chantier dédié (mission V2.2 : pas de fonctionnalité majeure sans feu vert).

Le portail vanilla (`index.html` à la racine) reste la **référence** ; `dist-react/` n'est pas inclus dans le ZIP pédagogique.

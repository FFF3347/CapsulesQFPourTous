> **Licence tranchée — voir [`../LICENSE`](../LICENSE) et [`../LICENSE-CONTENTS.md`](../LICENSE-CONTENTS.md) à la racine de ce dépôt.**
> Décision de Fred : code sous PolyForm Noncommercial 1.0.0, contenus sous CC BY-NC-SA 4.0, © 2026-2027 Frédéric LALANNE ; tout usage commercial est interdit sans autorisation écrite préalable de Frédéric LALANNE. Les propositions et mentions contraires ci-dessous (absence de licence, options MIT / EUPL-1.2 / GPL, licence « à choisir / à valider ») sont **périmées et ne font pas foi** ; ce document est conservé pour trace. Non-rétroactivité : voir la section « Licence » du [`README.md`](../README.md).

---

# Checklist sensibilité + politique licence — proposition P1/P3 (2027-01-02)

> **Proposition à valider par Fred — rien n'est appliqué.** Aucune licence
> définitive n'est posée par ce document, aucun dépôt n'est repassé en privé,
> rien n'est supprimé. Périmètre groupe C : `CapsulesQFPourTous`,
> `Conversion-Chantiers` (publics assumés). Le sort de CartoBase relève de
> Fred seul : aucun geste ici.

## 1. Checklist sensibilité avant passage public (ou avant tout nouvel ajout public)

À cocher, dépôt par dépôt, avant publication / avant merge d'un lot public :

- [ ] **Données** : aucun export réel, aucun modèle rempli, aucun chiffre de
  dossier, aucun nom de client/agent, aucune capture d'outil interne.
  Modèles embarqués vérifiés vides (titres/en-têtes seulement).
- [ ] **Processus** : le processus métier décrit est assumé public par Fred
  (règles de transformation, seuils réglementaires publics, conventions
  métier arbitrées — ex. convention 10 % Capsules, datée et attribuée comme
  convention, pas comme source officielle).
- [ ] **Docs internes** : chaque document `docs/` est classé : public /
  à anonymiser / à retirer du public (décision Fred, suppression jamais
  automatique). Audits, arbitrages et validations métier non tranchées sont
  signalés comme tels, pas présentés comme validés.
- [ ] **Visuels et marques** : logos/illustrations d'origine interne :
  droit de diffusion confirmé (cf. V11 Capsules) ou remplacés par des
  visuels originaux. Pas de charte officielle reproduite sans accord.
- [ ] **Secrets et accès** : aucun jeton, mot de passe, lien interne
  (Teams/SharePoint/intranet), nom de serveur ou d'annuaire interne.
  Recherche plein texte avant merge.
- [ ] **Historique git** : le passage public expose tout l'historique,
  pas seulement l'état courant ; vérifier les anciens commits, pas
  seulement la tête de branche.
- [ ] **Artefacts** : zip/dist/tout-en-un régénérés depuis les sources
  publiques du moment (un artefact ancien peut contenir ce que les
  sources ne contiennent plus).
- [ ] **Licence** : licence choisie par Fred (voir §2), fichier `LICENSE`
  posé seulement après son choix, mentions tierces conservées
  (bibliothèques embarquées, données géographiques, etc.).
- [ ] **Mentions** : « outil d'aide non officiel » / « à valider métier »
  visibles là où le contenu n'est pas validé ; date et version affichées.

## 2. Politique licence unique — comparatif proposé (à trancher par Fred)

Constat 2027-01-02 : aucun fichier `LICENSE` à la racine des deux dépôts.
Sans licence, le droit d'auteur par défaut s'applique : visible et
consultable, mais réutilisation non autorisée par défaut.

| Option | Effet | Adapté si… | Point de vigilance |
|---|---|---|---|
| **A. Aucune licence (statu quo explicite)** + mention README « consultation, réutilisation sur demande » | Réutilisation non autorisée par défaut | Diffusion interne élargie, pas d'open source revendiqué | Ambiguïté pour les collègues qui forment/partagent |
| **B. MIT** (code) | Réutilisation libre, attribution, sans garantie | Outil à essaimer tel quel | Couvre mal les contenus pédagogiques/textes |
| **C. EUPL-1.2** | Licence européenne, copyleft compatible, pensée secteur public | Contexte service public / collectivité | Moins connue des contributeurs occasionnels |
| **D. Double : code MIT ou EUPL + contenus CC BY-NC-SA 4.0** | Code libre, textes pédagogiques partageables non commerciaux avec attribution et partage à l'identique | Capsules (contenu dominant) | Deux régimes à expliquer dans le README |
| **E. Licence Ouverte 2.0 (Etalab)** pour données/docs | Réutilisation libre avec mention de source | Données publiques, référentiels | Pas une licence logicielle |

**Proposition du constructeur (à valider, pas appliquée) :**
- Politique unique = **D adaptée** : code sous EUPL-1.2 (ou MIT si Fred
  préfère la simplicité), contenus pédagogiques et documentation sous
  CC BY-NC-SA 4.0, données géographiques tierces sous leur licence
  d'origine (déjà Licence Ouverte côté Conversion).
- Conversion-Chantiers : code seul concerné (EUPL-1.2 ou MIT), doc sous
  CC BY-NC-SA 4.0 si Fred veut l'uniformité.
- Capsules : contenus = cœur de valeur → CC BY-NC-SA 4.0 ; scripts
  `tools/` sous la licence code choisie.
- Dans tous les cas : conserver les mentions des bibliothèques
  embarquées (ex. JSZip MIT/GPLv3, pako MIT dans Conversion) et ne poser
  le(s) fichier(s) `LICENSE` qu'après choix écrit de Fred, dans un lot
  séparé relisible.

## 3. P3 transversal proposé (allègement, sans suppression automatique)

- **Releases plutôt que copies git** : zip et tout-en-un publiés en
  assets de Release GitHub versionnée ; le dépôt garde les sources et un
  lien « dernière version ». Retrait des artefacts du dépôt seulement
  après décision Fred et vérification des liens du portail.
- **Fichiers uniques** : gardés comme livrable hors ligne (c'est leur
  fonction), mais générés par script depuis les sources, jamais édités
  à la main ; taille suivie dans le changelog.
- **Doc stratifiée** : niveau 1 utilisateur (README, modop, flyer),
  niveau 2 métier (référentiel, validations), niveau 3 interne
  (audits, arbitrages) — classement explicite, décision Fred sur le
  niveau 3 public.
- **Historisation** : référentiels datés (version + date d'application
  + source) plutôt qu'écrasés ; changelog tenu à chaque lot.

## Décisions demandées à Fred

1. Licence : A / B / C / D / E (par dépôt ou politique unique) ?
2. Docs niveau 3 (audits/arbitrages/validations) : restent publiques,
   anonymisées, ou sorties du public ?
3. Artefacts dist/zip : migration vers Releases, oui/non, et à quel lot ?
4. Checklist §1 : adoptée comme passage obligé avant tout lot public ?

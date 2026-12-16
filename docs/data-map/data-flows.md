# Cartographie des flux de données — La QF pour tous — CapsulesQFPourTous

Analyse du 2026-12-14 — version 2.2 — commit `43c95b0`.

## Flux principal (référentiel → produit)

```mermaid
flowchart LR
  A[src/data/qf-referentiel.json<br/>18 règles · 14 params · 20 sources] -->|build.py| B[Bloc QF_REF injecté<br/>dans les 27 pages HTML]
  B -->|lecture runtime file://| C[Quiz, simulateurs simA–E, ind()]
  B -->|build_single.py| D[dist/tout-en-un.html<br/>bundle 26 pages]
  B -->|build_zip.py| E[dist/CapsulesQFPourTous.zip<br/>30 fichiers, SHA-256]
  C --> F[Utilisateur hors ligne]
  D --> F
  E --> F
  G[docs/DOSSIER_VALIDATION_METIER.md<br/>12 fiches V01–V12] --> H[docs/tableau-de-bord-validation.html<br/>décisions en localStorage + export JSON]
  H -.->|à persister| I[(Stockage centralisé — MANQUANT 🟣)]
```

## Flux qualité / CI

```mermaid
flowchart LR
  P[27 pages + JSON] -->|tests/run_tests.py| T1[Tests statiques]
  P -->|tests/e2e Playwright + axe| T2[137 tests e2e, a11y 27 pages]
  P -->|tools/scan_coherence.py| T3[Scan cohérence 12 contrôles]
  JSON[src/data/qf-referentiel.json] -->|tools/check_referentiel.py| T4[Synchro QF_REF]
  JSON -->|tools/test_mutation.py| T5[Test de mutation params]
  P -->|.github/workflows| CI[GitHub Actions: tests, e2e, semgrep]
  T2 --> AR[tests/e2e/artifacts/ 🔴 non versionnés]
```

## Ruptures et points de vigilance identifiés

| # | Type | Description | Gravité |
|---|---|---|---|
| F1 | Rupture | Décisions de validation stockées en **localStorage** uniquement → jamais persistées/centralisées (nœud `persistance-decisions` 🟣) | 🔴 haute |
| F2 | Risque de désynchro | QF_REF dupliqué dans 27 pages (mitigé : `build.py` idempotent + `check_referentiel` en local, **pas encore en CI**) | 🟠 moyenne |
| F3 | Donnée collectée non consommée | Rapports axe/screenshots générés (`tests/e2e/artifacts/`) mais non versionnés | 🟠 faible |
| F4 | Source externe fragile | 20 liens externes (Légifrance, CRE, Sénat…) sans contrôle périodique systématique (e2e ne teste que les liens internes + *.html) | 🟠 moyenne |
| F5 | Transformation manuelle | Résultats annuels CRE (critère B) copiés à la main, pas de source machine | 🟠 moyenne |
| F6 | Point de défaillance | `file://` + localStorage : perte des décisions si changement de navigateur/poste | 🟠 moyenne |
| F7 | Redondance | Sommaire injecté dans 26 pages par copie (pas de composant partagé) — acceptable en vanilla | ⚪ faible |

## Sources de vérité
- **Référentiel métier** : `src/data/qf-referentiel.json` (unique source, injecté partout ailleurs).
- **Validation** : `docs/DOSSIER_VALIDATION_METIER.md` + `docs/tableau-de-bord-validation.html`.
- **Historique** : Git (non exploité pour le référentiel — nœud `historique-referentiel` 🟣).

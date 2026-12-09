---
name: tyranide
description: Skill d'INFRASTRUCTURE (pas une frégate de production). Fournit le test CI smoke CPU, la réparation automatique de dépendances via vaccins.json, le registre d'incidents cicatrices.json, et un sync Notion optionnel. Utiliser quand on touche au CI, aux dépendances ou au monitoring de la flotte SANCTORUM.
---

# TYRANIDE — Système immunitaire (infrastructure)

> ⚠️ **Skill d'infrastructure**, pas de sortie métier (`IN→OUT`). Ne transforme aucune
> donnée de production ; soutient la flotte (CI, deps, monitoring).

## Ce que fait ce skill
- **CI smoke CPU** (`ci_smoke.py`) : vérifie que le projet ne casse pas sur CPU (imports,
  configs) — lancé par GitHub Actions à chaque push. Ne teste pas le GPU.
- **Réparation de dépendances** (`vaccin_loader.py`) : lit `vaccins.json` et applique des
  `pip install` correctifs (workaround de libs cassées).
- **Registre d'incidents** (`cicatrices.json`) : mémoire des bugs/dette connus.
- **Sync Notion** (`notion_memory.py`) : dashboard humain optionnel — no-op silencieux sans
  `NOTION_TOKEN`.

## Quand l'utiliser
- Avant de merger : lancer `ci_smoke.py` pour ne pas casser la CI.
- Quand une dépendance est cassée/instable : ajouter un « vaccin ».
- Pour synchroniser l'état de la flotte vers Notion (optionnel).

## Entrées / Sorties
Pas d'`IN/OUT` métier. Dossier `SHARED/tyranide/` avec données internes
(`vaccins.json`, `cicatrices.json`).

## Dépendances
Standard library + `urllib` (aucune dépendance lourde). Notion optionnel via variables
d'environnement.

## Détails techniques
Voir `REFERENCE.md`.

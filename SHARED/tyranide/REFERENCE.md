# TYRANIDE — Référence technique (infrastructure)

## Modules
| Fichier | Rôle |
|---|---|
| `ci_smoke.py` | Test CI CPU : vérifie imports/configs, écrit `/tmp/smoke_error.txt` en cas d'échec. |
| `vaccin_loader.py` | Lit `vaccins.json` (via URL raw GitHub) et applique les `pip install` de secours. Utilisé par la cellule C0 du notebook. |
| `notion_memory.py` | Sync bidirectionnel GitHub JSON ↔ Notion DB (no-op sans token). |
| `vaccins.json` | Liste des vaccins (commandes pip correctives). |
| `cicatrices.json` | Registre des incidents/dette. |

## Variables d'environnement (Notion, optionnel)
- `NOTION_TOKEN`
- `NOTION_DB_CICATRICES`, `NOTION_DB_VACCINS`, `NOTION_DB_INCIDENTS`, `NOTION_DB_FLOTTE`

## Points d'entrée
- `python SHARED/tyranide/ci_smoke.py` (CI).
- `vaccin_loader.LOADER` importé par le notebook (cellule C0).
- `notion_memory` appelé pour le dashboard.

## Contrat
N'altère pas `liber_sanctorum.json` directement (seul `SR_CUSTOS.py` le peut).
`cicatrices.json` / `vaccins.json` = données internes versionnées.

## Dette (Rite IV)
- URLs raw pointent vers `kioka8877-ux/SANCTORUM` (ancien namespace) → mettre à jour vers
  `gyutedy/SANCTORUM-2026-07-16`.
- `ci_smoke.py` ne couvre que CPU ; documenter la limite.

## Statut CODEX
`SKILL.md` ✓ · `REFERENCE.md` ✓ · infrastructure (pas `IN/OUT/CODEBASE` — normal pour ce skill).

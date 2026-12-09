# Commandes du bot de contrôle — SANCTORUM (Gemini)

## Commandes de production
| Commande | Workflow | Champs | Exemple |
|---|---|---|---|
| `/dominion <project_id>` | `dominion-render.yml` | `project_id` | `/dominion 004` |
| `/celestian <project_id>` | `celestian-purify.yml` | `project_id` | `/celestian 004` |
| `/seraphim <project_id> <music_file>` | `seraphim-analyze.yml` | `project_id`, `music_file` | `/seraphim 004 music_004.mp3` |
| `/mix <project_id> <music_file>` | `seraphim-mix.yml` | `project_id`, `music_file` | `/mix 004 music_004.mp3` |

## Commandes de contrôle
| Commande | Effet |
|---|---|
| `/statut` | dernier état (`fleet_status`, dernière tâche) |
| `/budget` | coût Modal cumulé (dict `murus-spend`-équivalent) |
| `/deploy` | redéploie la flotte sur Modal via GitHub Actions |
| `/aide` | liste des commandes |

## Règles
- `project_id` = identifiant du projet (ex. `004`) ; ne jamais l'inventer.
- `music_file` = nom du fichier dans `F03_SERAPHIM/IN/` (ex. `music_004.mp3`).
- Ordre typique d'un projet : `dominion` → `celestian` → `seraphim` → `mix`.

## Flags Gemini
- `MISSING_ARGS` — argument requis absent, demander à l'opérateur.
- `UNKNOWN_INTENT` — intention non mappable à une commande.

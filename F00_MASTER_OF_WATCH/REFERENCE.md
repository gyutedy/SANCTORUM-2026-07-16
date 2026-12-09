# F00 · MASTER OF WATCH — Référence technique

## Origine du code
Le bot de contrôle est **copié de MURUS** (`modal_bot_web.py`, `telegram_transcribe.py`,
`bot_state.py`, `deploy_all.py`). Seule la **table de commandes** change :
`CODEBASE/master_commands.py` (adaptée aux frégates SANCTORUM).

## Fichiers (`CODEBASE/`)
| Fichier | Origine | Rôle |
|---|---|---|
| `master_commands.py` | **spécifique SANCTORUM** | table `/dominion`, `/celestian`, `/seraphim`, `/mix` → workflow + champs |
| `modal_bot_web.py` | copié MURUS | endpoint webhook Telegram (ASGI Modal) |
| `telegram_transcribe.py` | copié MURUS | routage messages → dispatch GitHub |
| `bot_state.py` | copié MURUS | état persistant (Modal Dict) |
| `deploy_all.py` | copié MURUS | déploiement complet de la flotte |

## Bot PROPRE à ce projet
Ce bot est **dédié à SANCTORUM** : son propre `TELEGRAM_BOT_TOKEN`, son `@pseudo`, son
secret Modal nommé (`sanctorum-telegram`). **Jamais** partagé avec MURUS ni un autre projet
(deux projets sur le même token = conflit HTTP 409).

## Déploiement
1. `python deploy_all.py` (déploie bot web + services + pose le webhook Telegram).
2. Secrets : secret Modal nommé (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_ALLOWED_USER_ID`,
   `GITHUB_TOKEN`, `GITHUB_REPO`) ; secrets GitHub Actions (`MODAL_TOKEN_ID/SECRET`).

## 24/7 sans coût fixe
Webhook Telegram : Telegram appelle l'endpoint Modal seulement à chaque message → 0 conteneur
au repos. Pas de watchdog nécessaire.

## Contrat `liber_sanctorum.json`
La frégate de contrôle est la seule (avec `SR_CUSTOS.py`) autorisée à lire l'état `fleet_status`
pour afficher `/statut`.

## Statut CODEX
Version DEV + sous-frégate Gemini (`f00-master-of-watch-gemini/`) présentes.

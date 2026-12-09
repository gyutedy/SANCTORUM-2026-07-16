---
name: f00-master-of-watch
description: Frégate de contrôle du projet SANCTORUM. Bot Telegram (webhook Modal) qui pilote les frégates F01_DOMINION, F02_CELESTIAN, F03_SERAPHIM une par une via GitHub Actions, avec statut, budget et redéploiement. Utiliser pour lancer/contrôler tout le pipeline depuis le téléphone, 24/7, sans coût fixe.
---

# F00 · MASTER OF WATCH — Pilotage 24/7 (contrôle)

## Rôle
Tour de commandement : un **bot Telegram** (webhook Modal) qui **pilote les frégates du
projet une par une**. C'est la seule frégate d'orchestration ; elle ne produit aucune donnée
métier, elle **déclenche et surveille**.

## Commandes (adaptées à SANCTORUM)
| Commande | Action |
|---|---|
| `/dominion <project_id>` | lance F01 DOMINION (synthèse vocale) |
| `/celestian <project_id>` | lance F02 CELESTIAN (purification DSP) |
| `/seraphim <project_id> <music_file>` | lance F03A SERAPHIM (analyse → directives) |
| `/mix <project_id> <music_file>` | lance F03B SERAPHIM (mix voix+musique) |
| `/statut` | état de la dernière tâche |
| `/budget` | coût Modal cumulé |
| `/deploy` | redéploie la flotte (GitHub Actions) |
| `/aide` | liste des commandes |

> Les commandes sont **définies dans `CODEBASE/master_commands.py`** — c'est le SEUL fichier
> qui change d'un projet à l'autre (le reste du bot est copié de MURUS).

## Architecture (héritée de MURUS)
Telegram → **webhook** Modal (0 conteneur au repos) → dispatch **GitHub Actions** du workflow
de la frégate → résultat renvoyé sur Telegram. Secrets hors du code (secret Modal nommé +
secrets GitHub Actions). Voir `REFERENCE.md` et `CODEBASE/`.

## Sous-frégate Gemini
Voir `f00-master-of-watch-gemini/` (comment choisir quelle commande lancer).

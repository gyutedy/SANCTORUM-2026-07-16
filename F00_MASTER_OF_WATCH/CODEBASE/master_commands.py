#!/usr/bin/env python3
"""master_commands.py — table des commandes Telegram du projet SANCTORUM.

POURQUOI
    F00_MASTER_OF_WATCH pilote les frégates du projet depuis Telegram.
    Le code du bot (webhook Modal) est copié de MURUS ; SEULE cette table
    de commandes change d'un projet à l'autre.

ADAPTE A SANCTORUM
    Les frégates sont F01_DOMINION (voix), F02_CELESTIAN (DSP),
    F03_SERAPHIM (musique). Les commandes lancent les workflows GitHub Actions
    correspondants via l'API GitHub (comme MURUS).
"""
from __future__ import annotations

# commande -> (workflow github, description, champs attendus)
WORKFLOWS = {
    "/dominion": {
        "workflow": "dominion-render.yml",
        "desc": "F01 DOMINION — clonage/synthese vocale (script + ref_voice)",
        "fields": ["project_id"],
    },
    "/celestian": {
        "workflow": "celestian-purify.yml",
        "desc": "F02 CELESTIAN — purification DSP d'une voix",
        "fields": ["project_id"],
    },
    "/seraphim": {
        "workflow": "seraphim-analyze.yml",
        "desc": "F03A SERAPHIM — analyse musique -> directives",
        "fields": ["project_id", "music_file"],
    },
    "/mix": {
        "workflow": "seraphim-mix.yml",
        "desc": "F03B SERAPHIM — mix voix+musique",
        "fields": ["project_id", "music_file"],
    },
}

HELP = (
    "SANCTORUM · commandes (pilotage des fregates)\n\n"
    + "\n".join(f"{cmd} — {info['desc']}" for cmd, info in WORKFLOWS.items())
    + "\n\n"
    "/statut — etat de la derniere tache\n"
    "/budget — cout Modal consomme\n"
    "/deploy — redeploie la flotte (GitHub Actions)\n"
    "/aide — cette liste"
)

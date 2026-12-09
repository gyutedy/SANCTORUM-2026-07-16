# Contrat infrastructure — TYRANIDE (Gemini)

## Rôle
Système immunitaire de la flotte : CI smoke, réparation de dépendances (vaccins), registre
d'incidents (cicatrices), sync Notion optionnel. Pas de sortie métier.

## Vaccins (`vaccins.json`)
Format d'une entrée : `{"lib": "<nom>", "cmd": "<commande pip>", "why": "<raison>"}`.
Gemini propose un vaccin quand une dépendance est cassée ; ne l'exécute pas.

## CI smoke (`ci_smoke.py`)
Vérifie imports + configs sur CPU (pas GPU). Toute régression → corriger avant merge.

## Cicatrices (`cicatrices.json`)
Registre des bugs/dette connus ; Gemini résume et signale les récurrents.

## Notion (optionnel)
`notion_memory.py` = sync GitHub JSON ↔ Notion. No-op sans `NOTION_TOKEN`.

## Flags Gemini
- `CI_RISK` — un import/config suspect à vérifier avant push.
- `DEP_BROKEN` — dépendance cassée détectée.

---
name: f01-dominion
description: Clone une voix de référence et synthétise un texte en voix brute (TTS) via OmniVoice, en 10 workers CPU parallèles. Utiliser quand il faut produire une voix off à partir d'un script texte et d'un échantillon vocal de référence.
---

# F01 · DOMINION — Le Prophète (clonage & synthèse vocale)

## Ce que fait ce skill
Transforme un **script texte** + une **voix de référence** en **voix brute** (`.wav`),
par clonage vocal avec le modèle **k2-fsa/OmniVoice**. Le texte est découpé en chunks
traités en parallèle (10 workers CPU), puis recollés.

## Quand l'utiliser
- Tu as un `script_text.txt` et un `ref_voice.wav` et tu veux la voix off correspondante.
- Tu veux régénérer une voix déjà clonée sur un nouveau texte.

## Entrées (`IN/`)
- `ref_voice.wav` — échantillon vocal de référence (clonage).
- `script_text.txt` (ou `IN/custom_script.md`) — texte à dire.

## Sorties (`OUT/`)
- `voix_brute.wav` — voix synthétisée (consommée par F02_CELESTIAN).

## Comment lancer
Via GitHub Actions : workflow `dominion-render` (input `project_id`, ex. `004`).
Le pipeline enchaîne : `model_prep` → `dominion_split` → `dominion_worker` ×N → `dominion_concat`.

## Détails techniques
Voir `REFERENCE.md` (dépendances, variables d'environnement, contrat, dette).

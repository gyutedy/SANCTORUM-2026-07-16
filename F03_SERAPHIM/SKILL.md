---
name: f03-seraphim
description: Analyse une musique (BPM, structure), produit un JSON de directives et le viewer HTML, puis découpe/assemble un mix voix+musique (micro-jets synchronisés) et peut le pousser vers ANGRON. Utiliser quand il faut caler une voix sur une musique de trend et générer les clips.
---

# F03 · SERAPHIM — L'Architecte & la Machine à micro-jets

## Ce que fait ce skill
Deux phases réunies dans une seule frégate :
- **A · Architecte** (`seraphim_a.py`) : analyse la musique (BPM, structure), génère un
  **JSON de directives** (`directives.json`) et un **viewer HTML**.
- **B · Micro-jets** (`seraphim_b.py`) : selon les directives, **découpe et assemble** un mix
  voix + musique (timeline de segments), puis peut **pousser le résultat** vers ANGRON.

## Quand l'utiliser
- Tu as une musique de trend + une voix purifiée (F02) et tu veux le mix final synchronisé.
- Tu veux d'abord analyser une musique (BPM/segments) et produire les directives.

## Entrées (`IN/`)
- Musique `.mp3` (ex. `music_004.mp3`).
- Voix purifiée (sortie F02) pour la phase mix.

## Sorties (`OUT/`)
- `analysis_004.json` — analyse BPM/segments.
- `directives_004.json` — timeline (queue/loop/climax… avec volumes, fades, speed).
- `viewer_004.html` — visualisation.
- Mix final `.wav`/`.mp3` + backbone musique.

## Comment lancer
Via GitHub Actions :
- `seraphim-analyze` (phase A) — inputs `project_id`, `music_file`.
- `seraphim-mix` (phase B) — inputs `project_id`, `music_file`.
En CLI : `python seraphim_a.py --phase analyze|oracle ...` et `python seraphim_b.py ... --push`.

## Détails techniques
Voir `REFERENCE.md` (schéma `directives.json`, phases, push ANGRON).

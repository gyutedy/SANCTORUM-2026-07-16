---
name: f02-celestian
description: Purifie une voix brute avec du traitement DSP (compression, reverb, EQ, normalisation LUFS) selon un preset personnage. Utiliser quand il faut nettoyer/masteriser une voix off produite par F01 ou toute voix brute.
---

# F02 · CELESTIAN — La Montre (purification DSP)

## Ce que fait ce skill
Prend une **voix brute** et applique une **chaîne DSP** (compression, réverbération,
égalisation, normalisation LUFS) définie par un **preset personnage**. Produit une voix
purifiée prête à mixer.

## Quand l'utiliser
- Après F01 : nettoyer et « sacraliser » la voix brute.
- Pour changer l'ambiance d'une voix via un preset (écho, micro-aéroport, voix de dieu…).

## Presets disponibles
- `standard_voix_purifiee` — voix purifiée standard (défaut).
- `voix_de_dieu` — grave et souveraine.
- `echo_chamber` — écho spatial.
- `micro_aeroport` — annonce publique, bande filtrée.

## Entrées (`IN/`)
- Voix brute `.wav` (sortie F01).

## Sorties (`OUT/`)
- Voix purifiée `.wav`.

## Comment lancer
Via GitHub Actions : workflow `celestian-purify` (input `project_id`).

## Détails techniques
Voir `REFERENCE.md` (presets et leurs paramètres, `liber_sanctorum.f02_celestian`).

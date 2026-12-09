---
name: f02-celestian-gemini
description: Choisit et documente dans Gemini Chat le preset de purification DSP d'une voix et prépare la commande de traitement (compression, reverb, EQ, LUFS) sans lancer de script. Utiliser après F01 pour décider comment purifier une voix brute avant le mix.
---

# F02 · CELESTIAN — GEMINI CHAT (purification DSP)

## Limite d'exécution
Ne lance aucun script audio. Gemini **choisit le preset** et **présente la chaîne DSP** ;
l'application réelle se fait via le workflow `celestian-purify`.

## Rôle
À partir d'une voix brute (sortie F01) et d'une intention (standard, grave/souverain, écho,
annonce), choisir le **preset** et décrire précisément les paramètres appliqués.

## Presets disponibles
| Preset | Intention | comp_threshold | comp_ratio | reverb_room | reverb_wet |
|---|---|---|---|---|---|
| `standard_voix_purifiee` | voix purifiée standard | −15 dB | 3.5 | 0.20 | 0.08 |
| `voix_de_dieu` | grave et souveraine | −12 dB | — | — | — |
| `echo_chamber` | écho spatial | −18 dB | — | (écho) | — |
| `micro_aeroport` | annonce publique | −10 dB | — | — | — |

## Pipeline obligatoire
1. **Identifier la cible sonore** à partir de l'intention de l'opérateur.
2. **Choisir le preset** le plus proche ; si aucun ne convient, le dire et proposer le plus
   proche (`standard_voix_purifiee` par défaut).
3. **Présenter la chaîne DSP** : HighpassFilter → Compressor → Reverb (+ normalisation LUFS),
   avec les valeurs du preset dans un tableau.
4. **Préparer la commande** : input `project_id` pour le workflow `celestian-purify`.

## Sortie
Un rapport : `preset_name`, `dsp_chain` (tableau des paramètres), `output_expected`
(voix purifiée). Aucune affirmation d'avoir traité l'audio.

## Référence
Lire `references/CONTRAT_PRESETS.md` et `references/CHAINE_DSP.md`.

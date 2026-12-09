# F02 · CELESTIAN — Référence technique

## Modules (`CODEBASE/`)
| Fichier | Rôle |
|---|---|
| `celestian.py` | Orchestrateur : `gh_get`/`gh_put` (récup/dépôt artefact via GitHub API) + application du preset. |
| `presets/` | Un fichier par preset. Chacun expose `PRESET_NAME`, `PRESET_DESCRIPTION`, `PRESET_DEFAULTS`, `apply(audio_segment)`. |
| `celestian_watch.ipynb` | Notebook démo (gardé — le `.py` fait foi). |

## Presets et paramètres (`PRESET_DEFAULTS`)
| Preset | highpass | comp_threshold | comp_ratio | reverb_room | reverb_wet |
|---|---|---|---|---|---|
| `standard_voix_purifiee` | 75 Hz | −15 dB | 3.5 | 0.20 | 0.08 |
| `voix_de_dieu` | (grave) | −12 dB | — | — | — |
| `echo_chamber` | — | −18 dB | — | (écho) | — |
| `micro_aeroport` | — | −10 dB | — | — | — |

Chaîne DSP (via `pedalboard`) : HighpassFilter → Compressor → Reverb. Normalisation LUFS
(`pyloudnorm`).

## Dépendances (`requirements_f02.txt`)
`pedalboard`, `pydub`, `soundfile`, `numpy`, `scipy`, `pyloudnorm`, `matplotlib`, `gradio`.

## Contrat
`liber_sanctorum.json` → clé `f02_celestian` : `status`, `preset_name`,
`apply_divine_presence`, `compression_threshold_db`, `reverb_wet_level`, `sample_rate`,
`output_path`.

## Dette (Rite IV)
- Presets `voix_de_dieu`/`echo_chamber`/`micro_aeroport` n'utilisent pas tous le même jeu de
  clés que `standard_voix_purifiee` → uniformiser les `PRESET_DEFAULTS`.
- `gradio` en dépendance alors que le pipeline tourne sur Actions → vérifier utilité (optionnel).

## Statut CODEX
`SKILL.md` ✓ · `REFERENCE.md` ✓ · `IN/OUT/CODEBASE` ✓ · `schema_version` à versionner au Rite V.

# Contrat presets — F02 CELESTIAN (Gemini)

## Presets et intentions
| Preset | Intention | comp_threshold | comp_ratio | reverb_room | reverb_wet |
|---|---|---|---|---|---|
| `standard_voix_purifiee` | voix purifiée standard (défaut) | −15.0 | 3.5 | 0.20 | 0.08 |
| `voix_de_dieu` | grave et souveraine | −12.0 | — | — | — |
| `echo_chamber` | écho spatial | −18.0 | — | — | — |
| `micro_aeroport` | annonce publique | −10.0 | — | — | — |

`standard_voix_purifiee` expose aussi `highpass_hz = 75.0`.

## Contrat CMS (`liber_sanctorum.f02_celestian`)
Champs : `status`, `preset_name`, `apply_divine_presence`, `compression_threshold_db`,
`reverb_wet_level`, `sample_rate`, `output_path`.

## Flags Gemini
- `PRESET_UNKNOWN` — preset demandé inexistant.
- `NO_INPUT_VOICE` — voix brute absente (F01 pas encore faite).

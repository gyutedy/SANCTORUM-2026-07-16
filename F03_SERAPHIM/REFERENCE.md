# F03 · SERAPHIM — Référence technique

## Modules (`CODEBASE/`)
| Fichier | Rôle |
|---|---|
| `seraphim_a.py` | Phase A (Architecte). `analyze_bpm` → JSON+HTML ; `oracle_enrich` → directives. CLI `--phase analyze\|oracle`. |
| `seraphim_b.py` | Phase B (Micro-jets). `assemble_mix` → mix ; `push_to_angron` → push GitHub. CLI `--directives --music --voice --output --project-id [--push]`. |
| `directives_template.json` | Modèle de `directives.json` (ne pas remplir à la main). |
| `seraphim_a_architect.ipynb`, `seraphim_b_microjets.ipynb` | Notebooks démos (gardés — le `.py` fait foi). |

## CLI phase A (`seraphim_a.py`)
```
--phase analyze   → analyse une musique
  --music <mp3> --output-json <json> --output-html <html>
--phase oracle    → enrichit en directives
  --analysis-json <json> --segments <str> [--script] [--whisper] --output-directives <json>
```

## CLI phase B (`seraphim_b.py`)
```
--directives <json> --music <mp3> --voice <wav> --output <path> --project-id <id> [--push]
```
`--push` requiert `GH_PAT` et pousse mix + backbone vers `ANGRON-V2`.

## Schéma `directives.json` (extrait, contrat de données)
```json
{
  "source_music": "music_004.mp3",
  "bpm": 128.0,
  "total_duration_sec": 0.0,
  "audio_timeline": [
    {"role": "queue", "start": 0.0, "end": 9.0, "loops": 1, "speed": 1.0,
     "reverse": false, "volume_pct": 100, "fade_in_ms": 0, "fade_out_ms": 15},
    {"role": "loop", "start": 9.0, "end": 24.0, "loops": 3, "volume_pct": 80}
  ]
}
```
Rôles possibles : `queue`, `loop`, `climax`, etc. Un `schema_version` est à ajouter au
Rite V (ex. `sanctorum.directives.v1`).

## Dépendances (`requirements_f03.txt`)
`librosa`, `soundfile`, `numpy`, `scipy`, `matplotlib`, `pydub`, `anthropic`.

## Contrat
`liber_sanctorum.json` → clé `f03_seraphim` : `status`, `music_canvas`,
`directives_path`, `output_path`.

## Dette (Rite IV)
- Nombreux workflows `seraphim-*` → garder `analyze` + `mix` canoniques.
- Ajouter `schema_version` à `directives.json`.

## Statut CODEX
`SKILL.md` ✓ · `REFERENCE.md` ✓ · `IN/OUT/CODEBASE` ✓ · `schema_version` à ajouter au Rite V.

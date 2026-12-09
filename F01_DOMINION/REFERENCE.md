# F01 · DOMINION — Référence technique

## Modules (`CODEBASE/`)
| Fichier | Rôle |
|---|---|
| `model_prep.py` | Clone `k2-fsa/OmniVoice` (git+lfs) vers `/tmp/omnivoice_model`. Variable : `GH_PAT`. |
| `dominion_split.py` | `fetch_script` / `extract_spoken` / `split_chunks` : récupère le script, extrait la parole, découpe en N chunks. |
| `dominion_worker.py` | Worker par chunk : lit `CHUNK_ID`, `OMNIVOICE_MODEL_PATH`, `chunks.json`, produit `chunk_<id>.wav`. |
| `dominion_concat.py` | Recolle les chunks en `voix_brute.wav`. |
| `bench_cpu.py` | Benchmark CPU (RTF, temps d'inférence). |
| `dominion_prophet.ipynb` | Notebook démo (gardé — **le `.py` fait foi**). |

## Variables d'environnement
- `CHUNK_ID` — index du chunk (worker).
- `OMNIVOICE_MODEL_PATH` — défaut `/tmp/omnivoice_model`.
- `GH_PAT` — token GitHub (model_prep, push).

## Dépendances (`requirements_f01.txt`)
`omnivoice>=0.1.0`, `huggingface_hub>=0.26.0`, `pydub>=0.25.1`.

## Contrat
Participe à `liber_sanctorum.json` (clé `f01_dominion`). Champs : `status`,
`script_text`, `voice_reference`, `output_path`, `benchmark`.

## Dette (Rite IV)
- **Doublons** : `dominion_worker_custom.py`, `dominion_split_custom.py`,
  `dominion_concat_custom.py` ≈ versions `_custom` quasi-identiques → à fusionner
  en une version paramétrée.
- Ancien modèle noté dans le benchmark : `k2-fsa/OmniVoice` (RTF 62.32, 10 workers).

## Statut CODEX
`SKILL.md` ✓ · `REFERENCE.md` ✓ · `IN/OUT/CODEBASE` ✓ · `schema_version` via CMS (à versionner au Rite V).

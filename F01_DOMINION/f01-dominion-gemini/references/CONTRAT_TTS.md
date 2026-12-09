# Contrat TTS — F01 DOMINION (Gemini)

## Entrées
- `script_text.txt` (ou `IN/custom_script.md`) — texte à dire.
- `ref_voice.wav` — échantillon de référence pour le clonage.

## Découpage en chunks
- Chunks de longueur **équilibrée** (viser ~egales), numérotés `1..N`.
- Le worker lit `chunks.json` : clé = `chunk_id` (str), valeur = texte.
- Un chunk vide = silence 0.1 s (pas d'erreur).

## Plan worker (par chunk)
| Champ | Valeur |
|---|---|
| `CHUNK_ID` | index du chunk |
| `OMNIVOICE_MODEL_PATH` | `/tmp/omnivoice_model` (défaut) |
| entrée | `chunks.json` |
| sortie | `/tmp/chunk_<id>.wav` |

## Assemblage
Concaténer `chunk_1.wav` … `chunk_N.wav` → `voix_brute.wav` (mono, 22050 Hz).

## Contrat CMS (`liber_sanctorum.f01_dominion`)
Champs utiles : `status`, `script_text`, `voice_reference`, `output_path`.

## Flags Gemini
- `NO_REF_VOICE` — échantillon de référence absent.
- `EMPTY_SCRIPT` — aucun texte exploitable après nettoyage.

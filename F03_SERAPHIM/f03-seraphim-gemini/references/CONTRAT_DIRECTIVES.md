# Contrat directives — F03 SERAPHIM (Gemini)

## Schéma `directives.json`
```json
{
  "schema_version": "sanctorum.directives.v1",
  "source_music": "music_004.mp3",
  "bpm": 128.0,
  "total_duration_sec": 0.0,
  "audio_timeline": [
    {
      "role": "queue",
      "start": 0.0,
      "end": 9.0,
      "loops": 1,
      "speed": 1.0,
      "reverse": false,
      "volume_pct": 100,
      "fade_in_ms": 0,
      "fade_out_ms": 15
    }
  ]
}
```

## Règles de validation
- `start >= 0`, `end > start`.
- Segments ordonnés et contigus (ou trou justifié).
- `volume_pct` ∈ [0, 100] ; `speed` > 0.
- `loops >= 1` ; `reverse` booléen.
- `Over+Under≈1` non applicable ici (audio) ; vérifier cohérence des volumes.

## Contrat CMS (`liber_sanctorum.f03_seraphim`)
Champs : `status`, `music_canvas`, `directives_path`, `output_path`.

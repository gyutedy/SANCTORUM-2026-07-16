# Chaîne DSP — F02 CELESTIAN (Gemini)

## Ordre des effets
1. **HighpassFilter** — `cutoff_frequency_hz` (défaut 75 Hz) : retire le bruit grave.
2. **Compressor** — `threshold_db`, `ratio`, `attack_ms≈5`, `release_ms≈100` : homogénéise.
3. **Reverb** — `room_size`, `wet_level`, `dry_level`, `damping` : profondeur.
4. **Normalisation LUFS** (`pyloudnorm`) : niveau de diffusion constant.

## Extraction des échantillons
Le preset lit l'audio en `float32`, normalise `/32768`, traite mono ou stéréo (reshape),
puis ré-applique à l'`AudioSegment`.

## À vérifier
- `wet_level` faible (0.08) = voix nette ; élevé = noyée.
- LUFS cible cohérent avec la plateforme de diffusion.

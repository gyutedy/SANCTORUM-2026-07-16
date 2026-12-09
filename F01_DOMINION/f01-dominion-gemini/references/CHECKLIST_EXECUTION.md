# Checklist d'exécution — F01 DOMINION (Gemini → GitHub Actions)

Avant de déclencher le workflow `dominion-render`, Gemini vérifie et présente :

- [ ] Script nettoyé non vide (sinon `EMPTY_SCRIPT`, refus).
- [ ] Découpage en chunks : tableau `chunk_id → texte` complet, aucun chunk vide oublié.
- [ ] Échantillon de référence présent (`ref_voice.wav`, ou `SHARED/IN/ref_voice.mp3`).
- [ ] Nom de sortie attendu : `voix_brute.wav`.
- [ ] Input workflow à fournir : `project_id` (ex. `004`).

Après le run, contrôler que `F01_DOMINION/OUT/voix_brute.wav` existe et est non vide.
Si absent : signaler `TTS_OUTPUT_MISSING`, ne pas inventer de résultat.

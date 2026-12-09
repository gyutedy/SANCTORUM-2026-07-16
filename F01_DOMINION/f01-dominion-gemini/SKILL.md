---
name: f01-dominion-gemini
description: Prépare dans Gemini Chat un plan de synthèse vocale (clonage OmniVoice) à partir d'un script texte et d'une voix de référence : découpe en chunks, contrôle du script, ordre des workers et assemblage. Utiliser quand on veut produire une voix off clonée sans lancer de script, en préparant les données et la checklist exécutables sur GitHub Actions.
---

# F01 · DOMINION — GEMINI CHAT (clonage vocal)

## Limite d'exécution
Ne lance aucun script et ne prétends pas avoir synthétisé l'audio. Gemini **prépare** les
données (script nettoyé, chunks, plan worker) et la **checklist** ; l'exécution réelle se fait
via le workflow `dominion-render`. Montre chaque étape dans la conversation.

## Rôle
À partir d'un `script_text.txt` et d'un `ref_voice.wav`, produire :
1. le **script nettoyé** (parole seule, sans indications de mise en scène),
2. la **liste des chunks** (découpage équilibré du texte),
3. la **checklist worker** (CHUNK_ID, référence, ordre),
4. le **nom de sortie** `voix_brute.wav`.

## Pipeline obligatoire
1. **Nettoyer le script** : retirer les tags `[music]`, `(pause)`, indications de jeu ; garder
   la ponctuation de phrase. Vérifier qu'il reste du texte (sinon refus).
2. **Découper en chunks** : répartir le texte en blocs équilibrés (viser ~egale longueur),
   numéroter `chunk_id` = 1..N. Fournir un tableau `chunk_id → texte`.
3. **Contrôle de référence vocale** : vérifier présence d'un échantillon `ref_voice.wav` ;
   s'il manque → flag `NO_REF_VOICE` (clonage impossible, signaler sans inventer).
4. **Plan worker** : pour chaque chunk, indiquer `CHUNK_ID`, la source (`chunks.json`), le
   modèle (`k2-fsa/OmniVoice`), la sortie (`chunk_<id>.wav`).
5. **Assemblage** : décrire l'ordre de concaténation → `voix_brute.wav`.

## Sortie
Un rapport de préparation contenant : `script_clean` (bool), `chunks[]` (id, texte),
`ref_voice_ok` (bool), `plan_workers[]`, `output_name: voix_brute.wav`, `flags[]`.
Aucune donnée audio inventée.

## Référence
Lire `references/CONTRAT_TTS.md` (entrées, chunks, contrat `liber_sanctorum.f01_dominion`)
et `references/CHECKLIST_EXECUTION.md`.

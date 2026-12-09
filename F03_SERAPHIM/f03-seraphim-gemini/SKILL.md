---
name: f03-seraphim-gemini
description: Analyse et prépare dans Gemini Chat une découpe voix+musique : structure BPM, timeline de segments (queue/loop/climax), volumes et fades, puis plan de mix. Utiliser quand il faut caler une voix sur une musique de trend et préparer les directives sans lancer de script.
---

# F03 · SERAPHIM — GEMINI CHAT (analyse + directives de mix)

## Limite d'exécution
Ne lance aucun script audio. Gemini **analyse conceptuellement**, produit une **timeline de
directives** et un **plan de mix** ; l'exécution réelle se fait via les workflows
`seraphim-analyze` puis `seraphim-mix`.

## Rôle
Deux phases préparées dans le chat :
- **A · Architecte** : estimer le BPM/la structure et écrire une timeline de segments.
- **B · Micro-jets** : décrire le plan de découpe/assemblage voix+musique.

## Pipeline obligatoire
1. **Analyse structure** : à partir des infos fournies (BPM connu ou estimé, durée), décrire
   la structure (intro/queue, loop, climax, outro).
2. **Construire `audio_timeline[]`** : pour chaque segment — `role`, `start`, `end`,
   `loops`, `speed`, `reverse`, `volume_pct`, `fade_in_ms`, `fade_out_ms`. Cohérence
   temporelle obligatoire (`start < end`, segments contigus ou justifiés).
3. **Cohérence voix/musique** : vérifier que la durée voix tient dans la timeline ; signaler
   `VOICE_TOO_LONG` sinon.
4. **Plan de mix** : décrire l'assemblage (musique découpée selon timeline + voix alignée) et
   la sortie (`mix` + `backbone`).

## Sortie
Un rapport : `bpm`, `audio_timeline[]`, `voice_fit` (ok/flag), `plan_mix`, `flags[]`.
Respecter le schéma `directives.json` (voir référence). Ne pas inventer de BPM exact si non
fourni → marquer « estimé ».

## Référence
Lire `references/CONTRAT_DIRECTIVES.md` et `references/ROLES_TIMELINE.md`.

---
name: tyranide-gemini
description: Skill d'INFRASTRUCTURE en Gemini Chat : prépare la checklist CI smoke, la liste des vaccins (pip de secours) et l'état des incidents de la flotte SANCTORUM. Utiliser quand on prépare un push (vérifier CI), qu'une dépendance casse, ou qu'on veut l'état de la dette.
---

# TYRANIDE — GEMINI CHAT (infrastructure)

> ⚠️ Skill d'**infrastructure** : ne produit aucune donnée métier, ne remplace pas les
> frégates F01/F02/F03.

## Limite d'exécution
Ne lance aucun test. Gemini **prépare** la checklist CI, propose des vaccins, et résume la
dette ; l'exécution (CI, pip) se fait via GitHub Actions.

## Ce que fait ce skill (dans le chat)
1. **Checklist CI smoke** : lister les imports/configs à vérifier avant un push (le vrai
   `ci_smoke.py` tourne en CI CPU, sans GPU).
2. **Vaccins** : à partir d'une dépendance cassée, proposer une commande pip de secours
   (format `vaccins.json`).
3. **Incidents** : résumer `cicatrices.json` (dette connue) et signaler les récurrents.

## Pipeline obligatoire
1. Si l'opérateur prépare un push → présenter la checklist CI (points à vérifier).
2. Si une dépendance casse → proposer un vaccin (`{"lib": ..., "cmd": ...}`), sans l'exécuter.
3. Si demandé → lister les cicatrices connues et leur statut.

## Sortie
Rapport : `ci_checklist[]`, `vaccin_propose` (optionnel), `incidents_resume[]`.

## Référence
Lire `references/INFRA_CONTRAT.md`.

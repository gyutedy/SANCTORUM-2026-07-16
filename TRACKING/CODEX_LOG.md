# CODEX LOG — SANCTORUM

> Journal des transformations appliquées par le CODEX. Chaque passage = une entrée datée.

---

## 2026-12-09 — Transformation en version light (Codex)

- **Branche** : `codex/light-sanctorum`
- **Rites exécutés** : I (Recensement), II (Découpe), III (Extraction), IV (Allègement prudent), VI (Consécration)
- **Décisions opérateur** :
  - F03 conservée en **une seule** frégate (A+B réunis dans `f03-seraphim`).
  - **Notebooks gardés** comme démos — le `.py` reste la source de vérité.
  - **tyranide** documentée comme **skill d'infrastructure** (pas frégate de production).
  - Rite IV **prudent** : aucune suppression de code/workflow, dette seulement documentée.

### Livrables du Rite III (Extraction)
- `F01_DOMINION/SKILL.md` + `REFERENCE.md`
- `F02_CELESTIAN/SKILL.md` + `REFERENCE.md`
- `F03_SERAPHIM/SKILL.md` + `REFERENCE.md`
- `SHARED/tyranide/SKILL.md` + `REFERENCE.md`

### Rite IV (Allègement)
- Ajout `schema_version: sanctorum.cms.v1` dans `liber_sanctorum.json`.
- Dette documentée dans chaque `REFERENCE.md` (doublons `_custom`, workflows à fusionner,
  URLs `kioka8877-ux` → `gyutedy`, notebooks = démos).

### Dette restante (non supprimée volontairement)
1. Doublons `_custom` dans F01 (`worker/split/concat`) → à fusionner en une version paramétrée.
2. 12 workflows GitHub → réduire à ~4 canoniques (render, custom, cpu-test, ci).
3. `schema_version` à ajouter aussi au `directives.json` de F03 (`sanctorum.directives.v1`).
4. URLs raw de `tyranide` pointent encore vers l'ancien namespace.

### Verdict
`check_codex.py` → voir sortie du Rite VI. Objectif : PASS total sur F01/F02/F03.

---

## 2026-12-09 (bis) — Ajout sous-frégates Gemini + frégate de contrôle

Suite à revue opérateur : chaque frégate porte désormais **deux versions** du skill, et le
projet a une frégate de contrôle 24/7.

### Sous-frégates Gemini (format Gemini Chat)
- `F01_DOMINION/f01-dominion-gemini/` (SKILL.md + references/CONTRAT_TTS.md, CHECKLIST_EXECUTION.md)
- `F02_CELESTIAN/f02-celestian-gemini/` (SKILL.md + references/CONTRAT_PRESETS.md, CHAINE_DSP.md)
- `F03_SERAPHIM/f03-seraphim-gemini/` (SKILL.md + references/CONTRAT_DIRECTIVES.md, ROLES_TIMELINE.md)
- `SHARED/tyranide/tyranide-gemini/` (SKILL.md + references/INFRA_CONTRAT.md)

### Frégate de contrôle
- `F00_MASTER_OF_WATCH/` : SKILL.md + REFERENCE.md + CODEBASE/master_commands.py
  (commandes `/dominion`, `/celestian`, `/seraphim`, `/mix` adaptées à SANCTORUM) +
  `f00-master-of-watch-gemini/`. Code bot copié de MURUS, commandes adaptées au projet.

### Verdict
`check_codex.py` (durci : exige sous-frégate Gemini + F00_MASTER_OF_WATCH) → **PASS total**.

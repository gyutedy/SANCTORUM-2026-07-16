# RITE I · RECENSEMENT — SANCTORUM-2026-07-16

> Produit par le CODEX, Rite I. **Arrêt pour validation.** Ne pas passer au Rite II
> (Découpe) avant approbation humaine.
> Date : 2026-12-09 · Dépôt : github.com/gyutedy/SANCTORUM-2026-07-16

---

## 1 · Nature du projet

Pipeline **audio automatisé** (clonage vocal, purification DSP, découpe musicale).
Écosystème « Adepta Sororitas ». Tourne sur **GitHub Actions** (+ Colab). 30 Mo, 67 fichiers.

Dernière mise à jour architecturale : frégates déjà en place (structure conforme au Codex).

## 2 · Frégates existantes (déjà découpées)

| Frégate | Nom de code | Rôle | CODEBASE |
|---|---|---|---|
| F01_DOMINION | Le Prophète | Clonage & synthèse vocale (OmniVoice) | 8 fichiers `.py` + 1 notebook |
| F02_CELESTIAN | La Montre | Purification DSP + presets | 1 `.py` + 4 presets + 1 notebook |
| F03_SERAPHIM | L'Architecte / Machine à micro-jets | Analyse BPM → JSON → découpe | 4 `.py` + 2 notebooks |
| SHARED/tyranide | — | Mémoire Notion, vaccins, CI smoke | 4 `.py` |
| SR_CUSTOS.py | Gardien | Valide `IN → OUT` par frégate | 235 lignes |

**Conforme au Codex :** les frégates ont bien `IN/ OUT/ CODEBASE/`, un gardien existe,
transit via `liber_sanctorum.json` (CMS central).

## 3 · Inventaire du code (par taille)

```
736  F01_DOMINION/CODEBASE/dominion_prophet.ipynb
548  F03_SERAPHIM/CODEBASE/seraphim_a_architect.ipynb
264  F03_SERAPHIM/CODEBASE/seraphim_a.py
255  F03_SERAPHIM/CODEBASE/seraphim_b_microjets.ipynb
249  F02_CELESTIAN/CODEBASE/celestian_watch.ipynb
235  SR_CUSTOS.py
194  SHARED/tyranide/notion_memory.py
180  F03_SERAPHIM/CODEBASE/seraphim_b.py
114  SHARED/tyranide/ci_smoke.py
112  SHARED/tyranide/vaccin_loader.py
102  F02_CELESTIAN/CODEBASE/celestian.py
 96  F01_DOMINION/CODEBASE/model_prep.py
 84  F01_DOMINION/CODEBASE/dominion_split.py
 66  F01_DOMINION/CODEBASE/dominion_worker.py (+ _custom identique)
 61  F01_DOMINION/CODEBASE/dominion_concat.py (+ _custom)
 ...  + presets F02, petits modules
```

## 4 · DETTE DÉTECTÉE (à traiter au Rite IV · Allègement)

### 4.1 Doublons `_custom` dans F01 (dette majeure)
`dominion_worker.py` ↔ `dominion_worker_custom.py`,
`dominion_split.py` ↔ `dominion_split_custom.py`,
`dominion_concat.py` ↔ `dominion_concat_custom.py`.
→ Quasi-identiques. **Candidats à fusion** (garder une version paramétrée).

### 4.2 Notebooks vs `.py` (double maintenance)
4 notebooks `.ipynb` doublonnent en partie les `.py`.
Ex. `seraphim_a_architect.ipynb` (548 l.) vs `seraphim_a.py` (264 l.).
→ Décider : le `.py` est la **source de vérité**, le notebook = démo.

### 4.3 Prolifération de workflows (12 !)
Dont plusieurs « fix/stormist/custom » qui sentent le correctif jetable :
`dominion-fix-chunk3.yml`, `dominion-stormist-fix5.yml`,
`dominion-stormist-render.yml`, `dominion-custom-render.yml`,
`dominion-concat-only.yml`, `dominion-cpu-test.yml`.
→ **Fusionner** en 3-4 workflows canoniques (render, custom, cpu-test, ci).

### 4.4 Dépendances
3 `requirements_f0X.txt` séparés (propres, commentés). RAS, sauf
`dominion_prophet.ipynb` qui peut embarquer des `!pip install` non tracés (à vérifier).

## 5 · Sécurité

✅ **Aucun secret en clair** détecté (scan `ghp_/ghs_/sk-/ak-/as-` : 0 hit).
✅ `.gitignore` exclut `credentials.json`, `token.json`, audio lourd.
✅ Le gardien `SR_CUSTOS.py` porte la logique de validation du transit.

## 6 · Conformité CODEX (état actuel)

| Point Definition of Done | État |
|---|---|
| 1. dossiers `F0X_NOM` | ✅ |
| 2. `SKILL.md` + frontmatter | ❌ **absents (aucune frégate)** |
| 3. `REFERENCE.md` | ❌ **absents** |
| 4. `IN/OUT/CODEBASE` | ✅ |
| 5. `schema_version` | ⚠️ partiel (CMS `liber_sanctorum.json` non versionné) |
| 6. aucun secret | ✅ |
| 7. `TRACKING/CODEX_LOG.md` | ❌ absent |

→ **Le projet est bien découpé mais n'est pas encore « light/documenté »** au sens du Codex :
il manque les `SKILL.md` + `REFERENCE.md` pour chaque frégate.

## 7 · Proposition pour le Rite II (Découpe) — à valider

Le découpage en frégates existe déjà et est **sain**. Le Rite II proposerait donc :

**F01_DOMINION** → skill `f01-dominion` (clonage vocal)
**F02_CELESTIAN** → skill `f02-celestian` (purification DSP)
**F03_SERAPHIM** → skill `f03-seraphim` (analyse + découpe) — ou scinder A (architecte) / B (micro-jets) ?
**SHARED/tyranide** → skill `tyranide` (outillage transverse)

Et au Rite III (Extraction) : écrire les 4×2 fichiers `SKILL.md` + `REFERENCE.md`.

---

## DÉCISION DEMANDÉE

Le recensement te convient-il ? Deux questions avant le Rite II :
1. **F03** : on la garde en **une** frégate `f03-seraphim`, ou on **scinde** A/B ?
2. **Notebooks** : on les garde comme démos, ou on les supprime au Rite IV (le `.py` fait foi) ?

**Réponds « validé » (+ tes choix) et je passe au Rite II · Découpe.**

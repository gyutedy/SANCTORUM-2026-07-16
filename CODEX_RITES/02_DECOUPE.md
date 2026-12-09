# RITE II · DÉCOUPE — SANCTORUM-2026-07-16

> Produit par le CODEX, Rite II. **Arrêt pour validation.**
> Branche : `codex/light-sanctorum` · Date : 2026-12-09
> Décisions opérateur : F03 = **une seule** frégate · notebooks **gardés**.

---

## 1 · Frontières retenues (déjà validées par le Rite I)

Le découpage existant est sain. On le **confirme** (pas de re-découpe), on formalise
chaque frégate comme **skill** avec `SKILL.md` + `REFERENCE.md`.

| Frégate | Skill (`name`) | Responsabilité | Entrées (`IN/`) | Sorties (`OUT/`) |
|---|---|---|---|---|
| **F01_DOMINION** | `f01-dominion` | Clonage & synthèse vocale (OmniVoice, 10 workers CPU) | `ref_voice.wav`, `script_text.txt` | `voix_brute.wav` |
| **F02_CELESTIAN** | `f02-celestian` | Purification DSP + presets personnages | `voix_brute.wav` | voix purifiée `.wav` |
| **F03_SERAPHIM** | `f03-seraphim` | Analyse BPM → directives JSON → découpe micro-jets (A+B réunis) | musique `.mp3` | `analysis.json`, `directives.json`, `viewer.html`, clips `.wav` |
| **SHARED/tyranide** | `tyranide` | Outillage transverse (mémoire Notion, vaccins, CI smoke) | — | (lib interne) |

> **Décision F03** : A (Architecte) et B (Micro-jets) restent dans **une** frégate
> `f03-seraphim`. Les deux modules `seraphim_a.py` et `seraphim_b.py` cohabitent dans son
> `CODEBASE/`, avec `seraphim_a_architect.ipynb` / `seraphim_b_microjets.ipynb` comme démos.

## 2 · Justification des frontières (test d'étanchéité)

- **F01** produit une voix brute à partir d'un texte + référence vocale → sortie nette,
  consommée par F02. ✅ frontière valide.
- **F02** transforme une voix brute en voix purifiée → entrée = sortie F01, sortie = voix
  finale. ✅
- **F03** part d'une musique, produit des directives puis des clips → autonome. ✅
- **tyranide** = outillage sans sortie métier → lib partagée, pas une frégate de production
  (mais traitée comme skill pour la doc).

Le transit respecte `IN/ → CODEBASE/ → OUT/` avec `SR_CUSTOS.py` comme gardien.
Chaque frégate ne lit QUE son `IN/` et n'écrit QUE son `OUT/`. ✅ conforme.

## 3 · Ce que le Rite III (Extraction) va créer

Pour chaque frégate, **2 fichiers** :

| Fichier | Contenu |
|---|---|
| `SKILL.md` | frontmatter `name`+`description`, quoi/pourquoi, entrées/sorties, comment lancer (workflow GitHub Actions / Colab) |
| `REFERENCE.md` | contrats de données (`liber_sanctorum.json`), schémas JSON, presets, dépendances, dette |

## 4 · Dette à traiter au Rite IV (rappel du Rite I)

1. **Doublons `_custom`** (F01) : `worker/split/concat` ↔ `_custom` → fusionner.
2. **Workflows** : 12 → réduire à ~4 canoniques (render, custom, cpu-test, ci).
3. **`schema_version`** : versionner `liber_sanctorum.json` (ex. `sanctorum.cms.v1`).
4. **Notebooks** : **GARDÉS** (décision opérateur) comme démos ; le `.py` reste la source
   de vérité. Documenter ce rôle dans chaque `REFERENCE.md`.

## 5 · Plan de conformité CODEX (après Rites III–VI)

| Point DoD | Action |
|---|---|
| `SKILL.md` ×4 | créer au Rite III |
| `REFERENCE.md` ×4 | créer au Rite III |
| `schema_version` | ajouter au Rite V (CMS) |
| `CODEX_LOG.md` | créer au Rite VI |
| `check_codex.py` | lancer au Rite VI → viser PASS |

---

## DÉCISION DEMANDÉE

La découpe (4 skill : f01-dominion, f02-celestian, f03-seraphim, tyranide) te convient-elle ?

> Note : `tyranide` est optionnel comme skill (c'est de l'outillage). On peut soit lui faire
> un `SKILL.md`+`REFERENCE.md` aussi, soit le laisser en lib. **Ton choix ?**

**Réponds « validé » (+ tyranide : doc ou pas) et je passe au Rite III · Extraction.**

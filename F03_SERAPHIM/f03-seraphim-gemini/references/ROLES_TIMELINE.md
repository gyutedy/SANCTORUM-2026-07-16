# Rôles de timeline — F03 SERAPHIM (Gemini)

| role | Sens | Exemple d'usage |
|---|---|---|
| `queue` | intro / amorce | 0–9 s, volume 100 %, fade-in court |
| `loop` | boucle rythmique | 9–24 s, loops 3, volume ~80 % |
| `climax` | pic d'intensité | volume haut, accélération |
| `outro` | sortie | fade-out long |

## Fades
- `fade_in_ms` / `fade_out_ms` en millisecondes (0 = pas de fondu).
- Un fade-out plus long en `outro` évite une coupure sèche.

## Vitesse / reverse
- `speed` multiplicateur (1.0 = normal) ; éviter > 1.5 (artefacts).
- `reverse: true` = segment joué à l'envers (transitions).

## Contrôle final
Cohérence durée : `Σ(end-start) × loops` doit rester proche de `total_duration_sec`.
Toute incohérence → flag dans le rapport.

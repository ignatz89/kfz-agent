# 0001 – Haiku 5.5 mit Effort high
- **Status:** akzeptiert
- **Datum:** 2026-12-26

## Kontext
Die Haiku-5.5-Aufrufe liefen ohne Effort-Angabe (Standard: medium).

## Entscheidung
`output_config.effort = "high"` für die Haiku-Aufrufe; `max_tokens` angehoben, weil Denken mitzählt.

## Betrachtete Alternativen
- medium (bisher) – schneller und günstiger.
- Wechsel auf Sonnet 5.6 – teurer.

## Konsequenzen
Mehr Denk-Tokens, höhere Kosten und Latenz. Die Qualitätswirkung ist nicht gemessen.

## Wann überdenken?
Bei spürbarer Latenz, abgeschnittenen Antworten oder Modellwechsel.

## Betroffen
database.py

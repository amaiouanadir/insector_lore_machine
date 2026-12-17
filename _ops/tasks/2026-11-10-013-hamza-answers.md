# 013 — Hamza's answers: scorpion, spider, mosquito, no passives

- **Date:** 2026-11-10
- **Status:** done, awaiting the next team meeting (review v0.5)
- **Approved by user:** 2026-11-10 ("Oui validé, araignée foudre et moustique vent. Proceed"), plan of 7 points

## Inputs
- `reponse_hamza.xlsx` (answers to review v0.4: A9, B6, B7, C3, E1, E2, E4, E8, E14) and WhatsApp messages (Arenatom = scorpion, its model to Termitom, new Bombardotom model proposal, add a spider and a mosquito; mosquito = lifesteal, spider threads force targets to move with her, scorpion = king of counters and poison).
- The user sent Hamza the answers to A9 (cards) and C3 (Tome lines).

## Who did what
| Step | Who (model) | Result |
|------|-------------|--------|
| 1 | Operator (Opus) | Snapshots `_design/insects/_snapshots/2026-11-10-pre-013/` (5 sheets EN/FR + docs) |
| 2 | Operator (Opus) | New sheets EN/FR: **Filatom** (spider, *Erigone atra*, LIGHTNING controller, the Deep) and **Sanguitom** (mosquito, *Culex pipiens*, WIND physical, the Wetlands): story, hidden truth, evolution, brief, kit [PROPOSAL] without passive |
| 3 | Operator (Opus) | **Arenatom** rewritten as a fat-tailed scorpion (*Androctonus*), TO GUIDE, new brief; attacks kept as data with an on-hold note |
| 4 | Operator (Opus) | **Bombardotom** brief v2 (no worn objects), TO GUIDE; **Geotom** "to be redone" note; **Termitom** "gets Arenatom's current model" note; B6/B7 on hold in Bombardotom and Noctutom |
| 5 | Operator (Opus) | Roster v0.5 (27; 19 DONE / 8 TO GUIDE; passives note), covers v0.5, bible + lore exports v0.2.3 (factions, "the eight-legged", glossary), synergies, regions (the Pit = scorpion), README, `_current-kits.md` note |
| 6 | Operator (Opus) | Review **v0.5** (`exports/revue-equipe-v0.5-fr.md`): Hamza's answers in the Decision column, new section F1–F10; v0.4 kept as sent |
| 7 | Operator (Opus) | `scratchpad/validate013.py` (27 insects, new ones not in data, REDO = Arenatom, Bombardotom): only historical mentions left. `build_sheets.py` ORDER + 2. PDFs: sheets EN 61 p. / FR 72 p., review v0.5 5 p., lore EN 9 p. / FR 10 p.; Filatom page and review page 5 checked |

No agents launched.

## Decisions taken here (proposals for the team)
- Elements (user): spider LIGHTNING, mosquito WIND → LIGHTNING 4, WIND 4, ICE 3.
- Factions: Filatom in the Deep (smallest faction; forced movement fits push/walls), Sanguitom in the Wetlands (aquatic larvae).
- Arenatom and Bombardotom are TO GUIDE although their views are in `tripo_export/`: the team asked for new models (user-approved exception to the rule).

## Open
- Team meeting: passives → items (F5), new states "Tied" and lifesteal (F10), kit rework (B6, B7, Arenatom), B10 (Tectotom species) still unanswered.
- Tectotom lore (bible still says driver ant) waits for B10.
- Editor asset import after the e560678 merge.

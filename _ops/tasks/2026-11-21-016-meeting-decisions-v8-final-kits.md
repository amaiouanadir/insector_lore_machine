# 016 — Meeting decisions, V8 pull (final kits), no evolution, brood lore

- **Date:** 2026-11-21
- **Status:** done
- **Approved by user:** 2026-11-21 (plan A–I, "Approuvé proceed")

## Inputs
- Meeting answers (M1–M10, N1–N2, K6, Q): Ambersong validated; insectom definition and the eight-legged's first page validated; concepts kept as they are (heels read as armour); leech Sanguitom only; skill-0 names wanted; workshops: skills this week, then cards, then synergies; Spinotom; map follows the game.
- Added before approval: **no evolution** (insectoms level up, no form change, no ‑tomex); **brood eggs** need a lore reason (already in spec 12.10).
- Pull: `analysis` fast-forwarded 2a83951 → 57e180b (167 commits; V8 fully in main). Final kits (Fable's proposal), Urticant, marks without passive, pushes capped at 1, carapace/Repli, Queen quests, brood and locked strikes, Canicule, STS2 starter deck, map of the Tome, Filatom and Sanguitom in game.

## Who did what
| Step | Who (model) | Result |
|------|-------------|--------|
| 0 | Operator (Opus) | Snapshot `_design/insects/_snapshots/2026-11-21-pre-016/` (sheets, bible, roster, fragments, exports md) |
| B, C, H | Operator (Opus) | 54 sheets: title without ‑tomex, Evolution sections removed (the "After the Turning" line kept as **If the Year turns** under the hidden truth), evolved columns/rows removed, skills tables regenerated from the final kits (`scratchpad/kitdesc2.py`, `sheets016.py`), 20 skill-0 names; old kit proposals removed; verbs of Geotom, Termitom, Arenatom, Filatom fitted to the final kits; Givrotom/Vespatom notes |
| — | Operator (Opus) | Filatom and Sanguitom: Model sections from their views (DONE), thumbnails; roster v0.8 (22 DONE / 5 TO GUIDE, "If the Year turns" column); `_current-kits.md` regenerated |
| A, D, E, I | Operator (Opus) | Bible v0.4 + lore exports EN/FR v0.4: Ambersong, insectom, *the page keeps the form*, rushed molts → monsters, eight-legged's first page, origin (3 readings), Filatom's story, the brood, the map (Empty City at the centre); fragments P-43–P-46, D-06; regions README |
| A, F | Operator (Opus) | Review v0.7 « Décisions » PDF (4 p.: decisions, what V8 settled, 20 names, lore, note for the team, open points); Briefs DA v1.2 PDF (9 p.); covers v0.8; sheets EN 57 p. / FR 58 p.; lore EN 11 p. / FR 12 p. |

No agents launched. No tracked file changed (only the pull).

## For the team (review v0.7 §5)
Skill 3 to unlock at level 20 without evolved forms; 20 skill-0 names into the data; Geotom's quest lore line (pill beetle); Filatom has no poison in her final kit; rename `spinatom/`.

## Open
- Choice of the origin reading; brood lore and the black-pond secret to validate.
- Official name check (EUIPO, INPI, USPTO, domain) before any filing.
- Editor asset import after the pull (approval).

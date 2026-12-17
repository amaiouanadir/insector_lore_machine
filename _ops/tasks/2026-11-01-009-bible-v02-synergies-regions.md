# 009 — Bible v0.2, team review page, synergies, regions and fragments

- **Date:** 2026-11-01
- **Status:** done, awaiting the group review
- **Approved by user:** 2026-11-01 ("Tu peux faire tous les points de 1 à 4")

## Goal
Use the time while Hamza makes the 13 missing models: bring the lore bible to V6, prepare the group review, and start Phase 3 (synergies) and Phase 5 (regions and fragments).

## Approved plan
1. Lore bible v0.2 with the 8 planned points + V6 names and hidden truths; EN/FR exports and PDFs with a "What changed" box.
2. One review page for the team: every decision to settle, with a default.
3. Phase 3: synergies, built on V6 kits; no numbers changed.
4. Phase 5: regions and fragments, in parallel with 3.

## Who did what
| Step | Who (model) | Result |
|------|-------------|--------|
| 1 | Operator (Opus) | Bible v0.2 (§0 changes; WIND matrix from `combat_config.json` with a "why" column; Scribe; Spires of the Song; run rules as lore; 24-insect factions; hidden threads; Marsh Dragonfly tied to Pelagotom's deep cold; EN/FR glossary; open question 8). EN export by a scratchpad script, FR by hand. PDFs: EN 9 p., FR 9 p. |
| 2 | Operator (Opus) | Team review page FR (A world, B sheets, C synergies, D regions, E for Hamza), PDF 2 p. |
| 3 | Operator (Opus) | `04-synergies.md`: 11 kit families (checked in `combat_rules.gd`, `rage.gd`), element relays (spec 16.4, +25 %), 12 bonds, faction resonance [PROPOSAL], Phase 4 inputs |
| 4 | Operator (Opus) | `regions/README.md` (4 Spires; Prairie reread on V6 data: acts, monsters, 10 events, lightning hazard) and `07-fragments.md` (52 fragments EN/FR + 12 bond lines) |
| — | Operator (Opus) | Typo fix in `insects/arenatom.md` ("and the pit-BAM and still strikes"); ROSTER row 11 closed |

No agents launched.

## Files changed
- `_design/01-lore-bible.md` (v0.2); `_design/_snapshots-bible/01-lore-bible-v0.1.md` (copy of v0.1)
- `_design/exports/lore-proposal-{en,fr}.md`, `Insector_Lore_Proposal_EN.pdf`, `Insector_Proposition_Lore_FR.pdf`
- `_design/exports/revue-equipe-v0.2-fr.md`, `Insector_Revue_Equipe_v0.2_FR.pdf` (new)
- `_design/04-synergies.md`, `_design/regions/README.md`, `_design/07-fragments.md` (new)
- `_design/README.md` (index), `_design/insects/arenatom.md` (typo)

## Validation
- PDFs rendered and page 1 checked visually (pypdfium2).
- Export EN: no [PROPOSAL] tags or links left. FR species names aligned with the FR sheets.
- Synergy claims checked against the code: Rage (`rage.gd`: +50 %, forced action, friendly fire), marks (`places_mark`, `mark_match_multiplier_at`), Fragile/Weak (`combat_config.json`).
- Fragment counts computed by script (52: L1 9, L2 25, L3 8, L4 4, L5 6).

## Open
- Group review (the review PDF). Decisions there feed the sheets and the bible.
- Phase 3 rest: `05-roster-proposal.md`, `06-cards-proposal.md` (need approval).
- Phase 4: the inputs listed in `04-synergies.md` §5 (simulations).
- Fragments not yet covering: the 17-year sleep, Royal Jelly, the Spires' repeating day, "the ink isn't dry". F-11 (the late-born egg's keeper) is open canon.
- The review page is in French only (team language); say if an EN copy is needed.

# Insector — PvE World & Roster Design (private)

> Private working folder (excluded from Git). Not shared with the team until the user says so.
> Everything here is a **proposal for discussion**, never an imposed change.

## Vision
Give Insector a unified world. A Souls-style lore, never told directly and found in fragments, ties together
the world's origin, the 4 regions, the personality of every insect, the BAMs (elites and mini-bosses) and the bosses.
Each insect's kit, evolution and cards express its personality. Different insect combinations create distinct synergies,
and balance holds across insects and cards.

## Ground rules
- **Chosen direction (2026-10-25): B + C.** "The Endless Summer" and "The Kind Guest": the Guest taught the cicada Chorus to stop winter, because the Guest dies in the cold.
- **Resolve locally, cycle globally.** The PvE story resolves the tragedy, but the world keeps turning. After the story, players must still have reasons
  to level up, capture, run endgame dungeons and fight in PvP. No ending may destroy, end or delegitimize any of those.
- **PvP = Colony Tournaments:** ritualized, non-lethal contests between colonies (real biology: honeypot-ant tournaments, stag beetles wrestling). KO is not death.
- **Capture = an insect choosing to follow you** (earning its trust). It stays positive forever.
- **The Tome = the bestiary**, the colony's memory. An insect's "‑tom" name is the name it receives when written into the Tome.
- **The Queen** replaces "King" in lore (the colony's heart; any insect can hold the title). The game rename is a later team proposal.
- **Prairie bosses may be revisited** (the user is open to new bosses that fit the story better).
- **Tone:** bright surface, hidden tragedy.
- **Language:** English first, French later. Every fragment gets both before shipping.
- **Not Hollow Knight:** check every premise, theme and structure against it (see `_ops/research/lore-craft.md`).
- **Biology first:** each personality is rooted in real behavior of the insect's species.
- **Lore sets the theme, balance sets the numbers.** Each insect has one mechanical "verb".
- **Proposals only:** gameplay changes go to the team through the `AGENTS.md` spec workflow.

## Documents
| Doc | Content | Status |
|-----|---------|--------|
| `01-lore-pitches.md` | 3 world pitches (A Herbarium, B Endless Summer, C Kind Guest) + mixes | ✅ **B + C chosen** (2026-10-25) |
| `01-lore-bible.md` | Hidden canon: origin, the tragedy, timeline, factions, the Scribe, the Spires, run rules as lore | ✅ v0.3 (2026-11-15, game V8: the Tome visible in the game, mana as ink, no healing in combat, orbs, 3 champions + a Second, matrix V5.5) |
| `regions/README.md` | The four Spires: places, bosses, BAMs, hazards, what each reveals; Prairie reread on V6 data | ✅ v0.1 (2026-11-01, nodes added 2026-11-04) |
| `02-roster.md` | The 27 insects at a glance (species, faction, verb, model status) | ✅ v0.6 (2026-11-15, V8 titles and roles; 21 DONE / 6 TO GUIDE) |
| `insects/_TEMPLATE.md` | Character sheet template (with DA v0.3 identity + anatomy) | ✅ |
| `insects/<insect>.md`, `insects/fr/` | One sheet per insect, EN + FR | ✅ 27 sheets (21 MODEL DONE, 6 TO GUIDE; skills in the V8 format; 2 new: Filatom, Sanguitom; DONE = views in `nadir/tripo_export/`), awaiting group review |
| `concept-art/` | Concept board, Phyllotom views, Hamza's DA v0.3 | reference |
| `04-synergies.md` | Kit combos (11 families), element relays, bonds, faction resonance [PROPOSAL] | ⚠️ v0.3 (2026-11-15): light V8 fixes only; to be rethought with the cards |
| `05-roster-proposal.md` | Keep / rework / merge / cut / add | not started (Phase 3) |
| `06-cards-proposal.md` | Cards to add / remove / change | not started (Phase 3) |
| `07-fragments.md` | Registry: ID, EN/FR text, carrier, what it reveals (54 + 13 bond lines) | ✅ v0.2 drafts (2026-11-04) |

## Exports (for team discussion)
- `exports/Insector_Lore_Proposal_EN.pdf` and `exports/Insector_Proposition_Lore_FR.pdf`, generated from `exports/lore-proposal-{en,fr}.md`,
  which are cleaned copies of the bible (no internal header, no §14, no [PROPOSAL] tags; v0.2 adds a "What changed" box).
- `exports/Insector_Briefs_DA_v1_FR.pdf` (from `exports/briefs-da-v1-fr.md`, built by the task-014 script): DA rules in one page, the state of the 27 models, the 6 briefs to guide. For Hamza.
- `exports/Insector_Questions_v1.xlsx` (built by `exports/build_questions.py`): the same 36 questions for everyone, one tab per theme, a dropdown answer and a free comment. `exports/merge_questions.py <folder>` merges the answered copies into one synthesis sheet.
- `exports/Insector_Revue_Equipe_v0.5_FR.pdf` (from `revue-equipe-v0.5-fr.md`): the team's answers of 2026-11-10 and the new points. v0.2 to v0.4 kept as sent.
- `exports/Insector_Insect_Sheets_EN.pdf` and `exports/Insector_Fiches_Insectes_FR.pdf`: run `python build_sheets.py en|fr` (cuts internal notes, boxes the secret).
- **Regenerate after bible changes:** update both `.md` exports, then run `md2pdf.py` (the operator's renderer; reportlab is in env `insector`).
  The French text must be updated by hand: it is a translation, not generated.

## Inputs
- Current data snapshot: `_ops/research/current-state.md` (20 insects + forms, 10 monsters, 81 cards)
- Game overview: `_ops/research/game-overview.md`
- Insect biology: `_ops/research/insect-biology.md` (Phase 0)
- Lore craft and Hollow Knight differentiation: `_ops/research/lore-craft.md` (Phase 0)

## Phases
0 Inputs → 1 Lore pitch and bible → 2 Character sheets → 3 Roster, synergies, cards → 4 Balance check → 5 Regions and fragments → 6 Team proposal + FR.
Each phase ends with the user's review.

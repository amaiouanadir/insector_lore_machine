# 006 — PvE world & roster design: setup + Phase 0 inputs

- **Date:** 2026-10-25
- **Status:** done
- **Approved by user:** 2026-10-25 (steps 1–3)

## Goal
Set up the private design space and gather inputs for the lore and roster redesign (see `_design/README.md`).

## User decisions (2026-10-25)
- BAM = "big ass monster": elites and mini-bosses.
- Tone: bright surface, hidden tragedy.
- English first, French later.
- Proposals first: the user may decide, but wants discussion with the team.
- No deadline; plan without one.
- Lore bible in Markdown, private for now.

## Who did what
| Step | Who (model) | Result |
|------|-------------|--------|
| 1 `_design/` + README + insect template, excluded locally | Operator (Opus) | Done |
| 2 CLAUDE.md: `_design/` rules, `graphify-out/` + `production/` exclusions, agent-profile note | Operator (Opus) | Done |
| 3a Data extraction script → `_ops/research/current-state.md` | Operator (Opus) | Done: 20 insects (+20 forms), 10 monsters, 81 cards |
| 3b Insect biology research | researcher-bio (general-purpose, Sonnet) | Done → `research/insect-biology.md` (thin sourcing; verify before player text) |
| 3c Lore craft + Hollow Knight differentiation | researcher-lore (general-purpose, Sonnet) | Done → `research/lore-craft.md` (thin sourcing) |

**Lesson:** the Sonnet researchers fetched very little (4 tool calls each). Future research briefs should require a minimum number of fetched sources per claim group.

## Notes
- The custom `researcher` profile isn't loaded until a session restart, so general-purpose + Sonnet was used with the same rules (same approved scope).
- Extraction script: scratchpad `extract_state.py` (can be re-run after data changes).

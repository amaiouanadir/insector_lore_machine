# 005 — Game overview (what is Insector?)

- **Date:** 2026-10-25
- **Status:** done
- **Approved by user:** 2026-10-25 (3 Haiku scouts)

## Goal
Understand what the game is and how it is built, cheaply, as a base for testing and analysis.

## Who did what
| Step | Who (model) | Result |
|------|-------------|--------|
| Rules summary | scout-rules (Haiku) | Spec summarized, 106k tokens |
| Modes and design | scout-modes (Haiku) | Design docs summarized, 102k tokens |
| Code architecture | scout-code (Haiku) | Code mapped, 88k tokens |
| Merge + spot-checks | Operator (Opus) | 4 claims verified, 1 corrected (roster count) |

## Output
[`_ops/research/game-overview.md`](../research/game-overview.md): overview, rules, modes, code map, 10 inconsistencies.

## Cost note
About 296k tokens on Haiku for about 76k words of docs plus code mapping. The operator only read about 3k words of reports.

## Open
- Inconsistencies 4–10 are scout-reported, not yet verified.
- Operator hygiene: a grep scanned `graphify-out/cache` by mistake. Proposed CLAUDE.md rule pending approval.

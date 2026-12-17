# 004 — Pull V5 merge, re-import, new baseline

- **Date:** 2026-10-25
- **Status:** done
- **Approved by user:** 2026-10-25 (pull; steps 1–4)

## Goal
Bring `main` up to date after the team lead merged `V5`, refresh the asset cache, and re-baseline the tests.

## Who did what
| Step | Who (model) | Result |
|------|-------------|--------|
| Fetch + `pull --ff-only` | Operator (Opus) | `main` 32abc0a → 56598d9 (+394 commits, 2,579 files) |
| 1 Editor re-import | Operator (Opus) + User | Done. Reverted 39 texture `.import` VRAM switches (verified line by line) + `project.godot` (Blender setting + timestamp) |
| 2 Test baseline | Operator (Opus) | See below |
| 3 Deny `production/assets_src`, `production/exports` | User (manual edit) | Instructions given; confirmation pending |
| 4 CLAUDE.md: editor-import routine, git `--no-progress` | Operator (Opus) | Done |

## Test baseline — `main` @ 56598d9, Godot 4.7.2
| Suite | Result | Duration |
|-------|--------|----------|
| `tests/test_ai.gd` | PASS: 226 checks, 0 failures | 168s |
| `tests/run_combat_suite.gd` | PASS: 356 passed, 0 failed | 11s |
| `tests/test_deployment.gd -- --regressions` | PASS: 479 checks + fiche_ui 41 checks, 0 failures | 76s |

## Notes
- Merge changes relevant to setup: team `.gitignore` now ignores `.claude/` and `CLAUDE.md`; spec docs are now V5.0; 76 new test files; `production/` +1,443 files.
- Editor auto-change grew from 13 to 39 texture `.import` files. Worth committing once, on purpose, on the team side.
- Branch decision: [D002](../decisions/002-unmerged-branches.md).

## Files changed
- Local only: `CLAUDE.md`, `_ops/*`
- Tracked: none (final `git status` clean)

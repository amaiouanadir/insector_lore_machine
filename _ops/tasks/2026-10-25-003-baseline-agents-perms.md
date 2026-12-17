# 003 — Test baseline, Graphify graph, agent profiles, permissions

- **Date:** 2026-10-25
- **Status:** done
- **Approved by user:** 2026-10-25 ("all approved": A, B, D, E, F)

## Who did what
| Step | Who (model) | Result |
|------|-------------|--------|
| D1 Headless project import | Operator (Opus) | OK. 51 error lines, all phantom_camera editor icons not yet cached on first import (harmless) |
| D2 Test baseline | Operator (Opus) | See table below |
| E Graphify graph | Operator (Opus) | 1,987 nodes / 2,424 edges / 152 communities, no LLM calls. **Does not cover GDScript** |
| F Tools section in CLAUDE.md | Operator (Opus) | Done |
| A Agent profiles `.claude/agents/` | Operator (Opus) | `scout` (Haiku), `godot-dev` (Sonnet), `researcher` (Sonnet), `validator` (Haiku) |
| B Read-deny rules `.claude/settings.local.json` | Operator (Opus) | Heavy asset folders + binary extensions |

## Test baseline — `main` @ 32abc0a, Godot 4.7.2
| Suite | Result | Duration |
|-------|--------|----------|
| `tests/test_ai.gd` | PASS: 217 checks, 0 failures | 67s |
| `tests/run_combat_suite.gd` | PASS: 185 passed, 0 failed | 7s |
| `tests/test_deployment.gd -- --regressions` | PASS: 474 checks, 0 failures (after editor import; first runs hung, see below) | 42s |

### Deployment failure (likely environment, not code)
- `res://assets/fonts/LilitaOne-Regular.ttf` and `Cinzel.ttf` could not load: their `.godot/imported/*.fontdata` was never produced.
- So `unit_hud.gd:6`, `fiche_theme.gd:6` and `vfx/attack_vfx.gd:9` fail to compile, and `insector_sheet.gd` / `insector_showcase.gd` fail as dependents.
- Then come null errors at `test_deployment.gd:320-321` (via `run_attack_preview_runtime.gd:33`) and a hang.
- Most likely cause: the first headless `--import` was incomplete (fonts not imported). Proposed fix: re-run the import and retest (awaiting approval).
- **Retry (approved 2026-10-25):** second `--import` + deployment rerun → same failure, timeout at 900s.
  - Both import logs show only scan phases (`first_scan_filesystem`, `update_scripts_classes`, 798 `_update_scan_actions`). There is **no actual reimport phase**. Godot finds the 798 pending assets but quits before importing them.
  - So the problem is headless `--import` not importing on this setup, not the game code. AI and combat suites pass because they don't load assets.
  - The temporary `.godot/` read exception was not applied: Claude Code blocked the operator from editing its own permission rules. It wasn't needed for the diagnosis.
  - Next step proposed: one full import through the Godot editor (GUI), then retest.
- **Editor import (approved, option b):** operator launched the editor and the user closed it.
  - Blender is not installed. The user clicked "Disable '.blend' Import" (15 `.blend` files, all source art, none used by game scenes).
  - Side effects, all reverted with approval: `project.godot` (Blender setting + timestamp, reverted twice); 13 `.import` files (6 `assets/`, 7 `production/exports/`) where Godot auto-switched 3D textures to VRAM compression (`compress/mode` 0→2).
  - Godot Git plugin temp file `~libgit_plugin…dll` excluded locally (`~*.dll` in `.git/info/exclude`).
  - **For the team:** opening the editor on a clean clone produces those 13 `.import` changes, so the auto-switch was never committed. Someone should commit it once on purpose.
  - Deployment rerun while the editor was still open: same failure (cache in use).
  - **Clean rerun, editor closed: PASS: T39 deployment 474 checks, 0 failures, 42s.** Only end-of-run RID/ObjectDB leak warnings (headless teardown noise, exit code 0).
- **Lesson:** a fresh clone needs one full import through the editor GUI. Headless `--import` alone doesn't import assets here. Run tests only while the editor is closed.

## Findings
- **Side effect:** every Godot run (editor or headless) rewrites `[tripo_bridge] last_cleanup` in the tracked `project.godot` (Tripo Bridge plugin). I restored it. CLAUDE.md and the agent profiles now tell everyone to restore it when that's the only change. Colleagues likely commit this noise by accident.
- **Graphify** parses md / py / cs / json / yaml only. Useful for the spec and tooling. Use Grep for game code.
- `addons/` is not deny-listed, because the test runner lives in `addons/godot_ai/testing/`. CLAUDE.md still says not to browse it.

## Files changed
- Local only: `CLAUDE.md` (Tools section), `.claude/agents/*.md`, `.claude/settings.local.json`, `.git/info/exclude` (+ `.claude/`)
- Generated, git-ignored: `.godot/`, `graphify-out/`
- Tracked files: none (`project.godot` timestamp restored)

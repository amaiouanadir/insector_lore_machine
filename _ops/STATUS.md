# Insector — Operator Status

_Last updated: 2026-11-29 by Operator (Opus)_

## Current focus
**Last sent to the team (2026-11-22, user: "envoyé"):** revue v0.7, lore v0.4, briefs DA v1.2, fiches v0.8, récit « Le Long Été » v0.1, questionnaire v1 (copies in each `archives/`). **2026-11-25:** compétences v0.1 sent (archived in `competences/archives/`, copy in `_pour-equipe/`); open for Hamza: line push order, collision rounding, allies in zones / charge vs ally. **Next versions, started only when work begins:** revue v0.8, lore v0.5, briefs DA v1.3, fiches v0.9, récit v0.2, compétences v0.2 (ready 2026-11-29, copy in _pour-equipe/, unsent: fixed numbers, Électrisé, marks; open: HP scale and marks per element, to fix at a meeting). All team PDFs now use a dark theme.


**PvE world & roster design** (this week's focus): lore, insect personalities, roster, synergies, balance. Private workspace: `_design/README.md`. Phase 0 done. Phase 1: direction chosen, B + C, with the bestiary called "the Tome" ([D004](decisions/004-lore-direction.md)). Lore bible v0.1 written and shared as PDFs. Team feedback logged in [D005](decisions/005-team-feedback-v0.1.md).

**Phase 2 done, synced with V6 (2026-11-01, [task 008](tasks/2026-11-01-008-sheets-v6-sync.md), [D006](decisions/006-models-and-v6-roster.md)):** 24 insect sheets EN + FR (11 MODEL DONE, 13 TO GUIDE), with PDFs for the team (`_design/exports/Insector_Insect_Sheets_EN.pdf`, `Insector_Fiches_Insectes_FR.pdf`). Coccimage (Cindertom) is our name proposal for `cocci_mage`. Waiting on the group review of the defaults listed on the PDF cover ([task 007](tasks/2026-11-01-007-insect-sheets.md)).

**Phase 1 v0.2, Phase 3 (synergies) and Phase 5 (regions, fragments) drafted (2026-11-01, [task 009](tasks/2026-11-01-009-bible-v02-synergies-regions.md)):** lore bible v0.2 (Scribe, Spires of the Song, run rules as lore, WIND matrix, V6 factions) with EN/FR PDFs; `_design/04-synergies.md`; `_design/regions/README.md`; `_design/07-fragments.md`. Team review page: `_design/exports/Insector_Revue_Equipe_v0.2_FR.pdf`. Hamza is making the 13 missing models.

**Lore v0.6 (2026-11-22, [task 019](tasks/2026-11-22-019-lore-v06-edit-pass.md)):** rule of awakening, Queen first name, edit pass on the 27 FR sheets. Send `_design/exports/_pour-equipe/` (review v0.7).

**French only (2026-11-22, [task 018](tasks/2026-11-22-018-french-only-team-folder.md)):** English lore and sheets archived in `_design/_archives/2026-11-22-anglais/`. **To send: `_design/exports/_pour-equipe/`** (refresh with `outils/collect_equipe.py`).

**Lore reviews (2026-11-22, [task 017](tasks/2026-11-22-017-lore-reviews-and-exports.md)):** bible v0.5 (origin: the Song wakes, the Tome keeps; one clutch kept by the Last Scribe; Out-of-Season). Send `exports/revues/Insector_Revue_Equipe_v0.8_FR.pdf`. `exports/` now in subfolders. **EN sheets frozen** until dev is stable.

**Meeting decisions (2026-11-21, [task 016](tasks/2026-11-21-016-meeting-decisions-v8-final-kits.md)):** Ambersong, no evolution, final kits in the sheets, 22 DONE / 5 TO GUIDE. Send `Insector_Revue_Equipe_v0.7_FR.pdf` (its §5 lists what the team must change in data/spec) and `Insector_Briefs_DA_v1.2_FR.pdf`.

**Hamza's answers (2026-11-21, [task 015](tasks/2026-11-21-015-hamza-questionnaire.md)):** 29/36 validated; Geotom becomes a dung beetle, Tectotom a mole cricket; 20 DONE / 7 TO GUIDE. Bring `Insector_Revue_Equipe_v0.6_FR.pdf` (M1–M9: game name Ambersong, proportions, kits, skill-0 names).

**V8 sync (2026-11-15, [task 014](tasks/2026-11-15-014-v8-design-sync.md)):** design docs follow the game V8 (skills 0–3, no healing, orbs, 3+1). 21 DONE / 6 TO GUIDE. New: `Insector_Briefs_DA_v1_FR.pdf` for Hamza and `Insector_Questions_v1.xlsx` for the whole team.

**Hamza's answers (2026-11-10, [task 013](tasks/2026-11-10-013-hamza-answers.md)):** 27 insects (Filatom spider LIGHTNING, Sanguitom mosquito WIND, proposals). Arenatom is a scorpion; its model goes to Termitom. Bombardotom brief v2. No more passives (items instead). 19 DONE / 8 TO GUIDE. Review v0.5 to bring to the next meeting.

**Tripo views (2026-11-08, [task 012](tasks/2026-11-08-012-tripo-views.md)):** `analysis` @ e560678. 21 models DONE / 4 TO GUIDE (Vespatom, Fulgitom, Capacitom, Termitom). Tectotom's views show a mole cricket (review B10); Lignotom's shield is not in `tripo_export/`. All done sheets checked on every view.

**Model sheets (2026-11-07, [task 011](tasks/2026-11-07-011-model-sheets.md)):** 19 models DONE / 6 TO GUIDE (DONE = views in `tripo_export/`; Tectotom waits for Hamza); review **v0.4** (`_design/exports/Insector_Revue_Equipe_v0.4_FR.pdf`) adds B9 (Givrotom evolution), A11 update, E11–E14; lore v0.2.2 (capture rules). Pending: editor asset import after the 5619e81 merge.

**Team update synced (2026-11-04, [task 010](tasks/2026-11-04-010-team-update-sync.md)):** `analysis` fast-forwarded to `origin/main` @ 4ba23e9. Roster 25 (Cindertom back, Bombardotom controller, Vespatom new WIND tank); synergies v0.2 on the new mark rule (same element +25 %, 7 reactions); kit proposals for Bombardotom and Noctutom; Vespatom sheet; review page **v0.3** (`_design/exports/Insector_Revue_Equipe_v0.3_FR.pdf`). Spec §16.4 text/code mismatch flagged (C5).

## Game overview
See [research/game-overview.md](research/game-overview.md): what the game is, the code map, and 10 doc/code inconsistencies.

## Active agents
None running. Sheet agents 10–13 (Sonnet) finished; can be resumed for sheet fixes. Tasks 009 and 010 used no agents. Profiles ready: `scout` (Haiku), `godot-dev` (Sonnet), `researcher` (Sonnet), `validator` (Haiku).

## Waiting on you
- Validate with the team: rule of awakening, Queen first name, Last Scribe (keeper, hand of the Tome); editor asset import after the pull (approval); next questionnaires.
- Next meeting: bring `Insector_Revue_Equipe_v0.5_FR.pdf` (F1–F10, B10); Hamza explains the passives → items rework.
- Group review: send `Insector_Revue_Equipe_v0.3_FR.pdf` (replaces v0.2) with the lore and sheets PDFs; bring back the decisions.
- Next steps need approval: sheets of Pyrotom, Lignotom, Cryotom (models delivered); Cindertom/Noctutom model descriptions need a look at the views (read-deny).
- Next steps need approval: Phase 3 rest (roster and cards proposals), Phase 4 simulations, model updates as Hamza delivers.
- Confirm you added the two `production/` deny lines to `.claude/settings.local.json`.
- `noctutom` / `fulgitom-model` stay unmerged on purpose ([D002](decisions/002-unmerged-branches.md)). Optional: tell the team about the 13 un-committed texture `.import` auto-changes and the `project.godot` timestamp noise ([task 003](tasks/2026-10-25-003-baseline-agents-perms.md)).

## Test baseline (`main` @ 56598d9, Godot 4.7.2) — [task 004](tasks/2026-10-25-004-v5-merge-rebaseline.md)
- AI tests: 226/226 PASS (168s)
- Combat suite: 356/356 PASS (11s)
- Deployment regressions: 479/479 PASS + fiche_ui 41/41 (76s)

## Tools
- Godot CLI: `C:\Godot\Godot_v4.7.2-stable_win64_console.exe`. Run tests only with the editor closed.
- Python / Graphify: conda env `insector` (Graphify covers spec, Python and JSON only, not GDScript)
- Blender: not installed (`.blend` import disabled when the editor asks; source art only)
- Paths and usage: CLAUDE.md, Tools section.

## Project snapshot
- Godot 4.7 (Mobile renderer, Jolt physics), main scene `main_menu.tscn`, project name "insectron".
- Repo `git@github.com:Jouraki/insector.git`. **Working branch: `analysis`** (local, fast-forwarded to `origin/main` @ `5619e81` on 2026-11-07; editor import pending) — [D003](decisions/003-analysis-branch.md).
- Remote branches: `main`, `V5` (merged), `fulgitom-model` (+1 unmerged), `noctutom` (+4 unmerged).
- Spec human docs now V5.0 (`docs/Insector_Gameplay_V5.0_EN.docx` / `_FR.docx`).
- Team uses Codex: `AGENTS.md`, `.agents/skills/`, `.codex/`, spec-sync workflow.
- Opening the editor modifies tracked files (`project.godot` timestamp, Blender setting, texture `.import`s). Restore them before committing.

## Last 10 journal entries
See [JOURNAL.md](JOURNAL.md). Latest:
- 2026-11-22 | One unsent version per team document: review v0.7 merged, lore v0.4 (task 020)
- 2026-11-22 | Bible v0.6, edit pass on FR sheets, review v0.9 (task 019)
- 2026-11-22 | French only, team folder, second lore review launched (task 018)
- 2026-11-22 | Two lore reviews, bible v0.5, review v0.8, exports reorganised (task 017)
- 2026-11-21 | Pull + meeting decisions: no evolution, final kits, bible v0.4, review v0.7 (task 016)
- 2026-11-21 | Review v0.6 + M10 (map); Ambersong web check (task 015)
- 2026-11-21 | Hamza's questionnaire applied; review v0.6, Briefs DA v1.1 (task 015)
- 2026-11-15 | V8 sync of the design docs, DA briefs v1, questionnaire v1 (task 014)
- 2026-11-15 | Pull to main @ 2a83951 (V8); `tripo_export/` now `nadir/tripo_export/`; V8 analysis
- 2026-11-10 | Hamza's answers: scorpion, spider, mosquito, no passives; review v0.5 (task 013)

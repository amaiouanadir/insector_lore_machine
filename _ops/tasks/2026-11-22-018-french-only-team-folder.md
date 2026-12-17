# 018 — French only, team folder, second lore review

- **Date:** 2026-11-22
- **Status:** done
- **Approved by user:** 2026-11-22 ("efface le lore et les fiches en anglais…"; option "Passer en FR")

## Who did what
| Step | Who (model) | Result |
|------|-------------|--------|
| 1 | Operator (Opus) | Archive `_design/_archives/2026-11-22-anglais/` (43 files: 27 EN sheets, 6 retired EN sheets, bible, roster, regions, fragments, pitches, EN exports), sizes checked; 39 originals removed |
| 2 | Operator (Opus) | French sources: bible v0.5 (from the FR export + internal header and §14 translated), roster v0.9, regions v0.2, fragments v0.4 (FR column only). Same file names, so links hold |
| 3 | Operator (Opus) | `outils/build_lore.py` (bible → export, drops `<!-- internal -->`), `build_sheets.py` FR only, `collect_equipe.py` → `exports/_pour-equipe/` (revue v0.8, briefs DA v1.2, fiches FR, lore FR, questionnaire). Lore FR 12 p., fiches FR 58 p. README translated |
| 4 | Agents #14, #15 (Sonnet, resumed) | Second review: writer (8 points: 4 fixed, 1 nearly, 2 partly, 1 not; rule of awakening missing), gamer 8/10 (read all 27 sheets). Claims spot-checked. Fixes in [task 019](2026-11-22-019-lore-v06-edit-pass.md) |

Still in English: `04-synergies.md`, `insects/_TEMPLATE.md`, `models/model-notes.md`, `_current-kits.md`.

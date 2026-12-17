# 007 — Insect sheets (21 insects, lore-based)

- **Date:** 2026-11-01
- **Status:** done (awaiting group review)
- **Approved by user:** 2026-11-01 ("go ahead", one run without stops; group review at the end)

## Goal
One sheet per insect (base + evolution): story, hidden truth, evolution meaning, visual direction and anatomy draft (Hamza's DA v0.3),
attacks renamed in the lore. EN + FR PDFs for the team.

## Approved plan
1. Prep: template with DA identity sheet + anatomy draft; concept art and DA saved in `_design/concept-art/`; current kits extracted.
2. Roster table of 21 (new: Phyllotom, PLANT physical) → `_design/02-roster.md`.
3. Three pilots by the operator: Pyrotom, Frimatom, Hydratom.
4. 18 sheets by 4 general-purpose (Sonnet) agents, one per faction; operator review for consistency. Same agents translate to FR afterwards.
5. EN + FR PDFs; a cover page lists the default choices to confirm in the group.

**Defaults taken (to confirm in the group):** B1 element ↔ season, B2 the Hostess is named, B4 factions kept as lore, WIND replaces FLYING,
art mapping by the operator, Phyllotom = spiny leaf insect. DA v0.3 is the frame for visuals. Guest correction (no smile) to raise in the group.

## Who did what
| Step | Who (model) | Result |
|------|-------------|--------|
| 1–3 | Operator (Opus) | Template, `_current-kits.md`, roster, 3 pilots |
| 4 | 4 × general-purpose (Sonnet) | 18 EN sheets with web-checked biology; then 21 FR translations |
| 4 | Operator (Opus) | Review: mechanics vs data, DA words, cross-links. Fixes: Lignotom season, pill beetle doesn't roll, Cryotom/Givrotom linked, Cindertom line, FR Phyllotom species |
| 5 | Operator (Opus) | Renderer: page breaks + secret boxes; `build_sheets.py`; covers EN/FR; PDFs |

## Files changed
- `_design/insects/_TEMPLATE.md` (rewritten), `_design/insects/_current-kits.md` (generated), `_design/02-roster.md`
- `_design/insects/{pyrotom,frimatom,hydratom}.md`
- `_design/concept-art/` (board, Phyllotom views, DA v0.3)
- `_design/insects/*.md` (18 more sheets), `_design/insects/fr/*.md` (21)
- `_design/exports/`: `md2pdf.py` (page break, quote box), `build_sheets.py`, `insect-sheets-cover-{en,fr}.md`, `insect-sheets-{en,fr}.md`,
  `Insector_Insect_Sheets_EN.pdf`, `Insector_Fiches_Insectes_FR.pdf`

## Validation
Operator review of all sheets (lore, DA rules, current kit, biology).
Pre-review check (user request): every "Biology facts used" list read; fire-ant rafts (Mlot 2011) and water-storing repletes (hypothesis, Conway 1986) web-checked.
Coherence fixes in EN + FR: Cindertom/Ondatom heard the Chorus (not Frimatom); individual "centuries" → lineages (Ondatom, Thalatom, Lignotom);
Thalatom/Lustratom duplicate "two halves"; Cindertom gender neutral; antlion wings confirmed. PDFs rebuilt.

## Open
- Group review of the defaults (cover page) and of the art mapping.
- Phyllotom kit [PROPOSAL]: close to Geotom's push and Arenatom's counter → Phase 4.
- Biology is Wikipedia-level: verify before any player-facing text.
- Invented hidden truths (e.g. Tectotom's tunnels → Deep Nests, Termitom's nursery plans) need a bible pass (v0.2).

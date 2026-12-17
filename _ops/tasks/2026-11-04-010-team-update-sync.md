# 010 — Sync the design docs with the team's 2026-11 update

- **Date:** 2026-11-04
- **Status:** done, awaiting the group review (v0.3)
- **Approved by user:** 2026-11-04 ("aaproved", plan of 6 points)

## Goal
After merging `origin/main` @ 4ba23e9 (fast-forward): bring the private design docs in line with the team's changes:
Cindertom back (Météore SA3), Bombardotom controller, Vespatom (WIND tank) new, Noctutom model, mark reactions + same-element bonus, status stacks, free movement.
Inputs from the team chat: Bombardotom needs a fire-controller kit, Noctutom a new kit; Vespatom concept n°5 (slim, air-bubble shield VFX, Saad).

## Approved plan
1. Synergies: rewrite the marks section for the new rule; recheck the 11 families.
2. Sheets EN + FR: Cindertom (rename from Coccimage), Bombardotom (controller kit proposal, DA question), Noctutom (model, kit proposal), Vespatom (new); regenerate `_current-kits.md`.
3. Roster, bible, regions, fragments: 25 insects, WIND 3, Vespatom.
4. Team review page v0.3.
5. Rebuild the PDFs.
6. `_ops/`.

## Who did what
| Step | Who (model) | Result |
|------|-------------|--------|
| 1 | Operator (Opus) | `04-synergies.md` v0.2: §2 split into same-element chain (+25 %) and the 7 reactions (table with setters, triggers, use, lore pair); families updated (Fragile per hit, stacks, Tourbillon reaction, Poison per move, Vespatom in Guard / Clear Water / Mound); Stoker resonance no longer copies *Pyromane*; Phase 4 inputs 5–7 added |
| 2 | Operator (Opus) | `cindertom.md` (renamed, kit from data); `bombardotom.md` (controller; [PROPOSAL] SA2 *Charge de souffle*, SA3 *Barricade de ferraille*; DA gear question); `noctutom.md` (MODEL DONE; [PROPOSAL] SA1 *Poudre d'écailles* = Numb, SA3 renamed *Cap perdu*); new `vespatom.md` (paper wasp, Frost Remnant [PROPOSAL], brief from concept n°5 + air-bubble shield VFX). EN + FR. Snapshots in `insects/_snapshots/2026-11-04-pre-010/` |
| 3 | Operator (Opus) | `02-roster.md` v0.3 (25, WIND 3, 15 DONE / 10 TO GUIDE), bible §7 + threads, lore exports EN/FR, `regions/README.md` (huddle node, Paper Nest), `07-fragments.md` v0.2 (P-42, I-11, B-13; 54 + 13) |
| 4 | Operator (Opus) | `exports/revue-equipe-v0.3-fr.md`: B6 Bombardotom kit, B7 Noctutom kit, B8 Vespatom species/faction, C2 rewritten, C5 spec fix, D5, E7–E10 |
| 5 | Operator (Opus) | PDFs: sheets EN 56 p. / FR 67 p. (v0.3 covers), lore EN/FR 9 p. (v0.2.1), review v0.3 FR 3 p. `md2pdf.py`: short columns ×1.3 so "oui · non · à revoir" stays on one line |

No agents launched. One WebFetch (Wikipedia, *Polistes dominula*) for Vespatom's biology.

## Findings worth keeping
- **Spec §16.4 text vs code:** the reaction list says WATER mark → LIGHTNING, ICE and PLANT mark → FIRE, WIND; the matrix in `combat_config.json` (read by `combat_rules.gd:1755`) gives LIGHTNING, WIND and FIRE, ICE. Flagged in the review (C5); spec not touched.
- **Name clash:** three "Tourbillon" (mark reaction, Noctutom SA3, Vespatomex SA3).
- FIRE stays 4 (Cindertom replaces the Coccimage slot); only WIND goes 2 → 3.

## Validation
- Kits from `balance/insectors_v1.json` @ 4ba23e9 (regenerated `_current-kits.md`, diff checked); swap and reaction rules checked in `combat_rules.gd`.
- Fragment counts by script (54: L1 9, L2 26, L3 8, L4 5, L5 6; 13 bond lines).
- Review PDF pages rendered and checked; Vespatom sheet page checked.

## Open
- Cindertom and Noctutom model descriptions come from the commit notes: the `tripo_export` views are behind the read-deny rule, and the deny rule also blocked making their front thumbnails, so their PDF pages show the MODEL DONE stamp without a picture.
- Pyrotom, Lignotom and Cryotom have models now; their sheets still carry the brief (next step, needs approval).
- Old `Insector_Revue_Equipe_v0.2_FR.pdf` and `exports/models/coccimage.jpg` kept (superseded).

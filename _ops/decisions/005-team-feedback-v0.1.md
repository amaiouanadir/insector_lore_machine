# D005 — Team feedback on lore v0.1 (Hamza)

- **Date:** 2026-10-30
- **Decided by:** User (approved), proposals from Hamza
- **Status:** design proposals. Gameplay changes go to the team via the `AGENTS.md` spec workflow; nothing changed in code or spec.

## Accepted
- **Unit loss:** no unit is ever lost. Lore: the Tome protects every inked name; a new capture's "ink isn't dry" until the act is won. Hamza agrees.
- **Capture:** one capture per run, in act 2 only. It gives a tower-pool species the player does not own yet, so never a duplicate.
  Lore: an insect watches you through act 1 and chooses to follow you once you have proven yourself.
- **Banner tickets removed** (duplicates can no longer happen in a capture).
- **Duplicate once the pool is complete:** gives a level/XP item ("Rare Candy"). Operator proposal: name it **Royal Jelly** (real biology: it turns a larva into a queen), capped by the tower's level cap.
- **Reserve 2 → 1**, in PvE and PvP (engine option `reserve_size` exists).
- **WIND replaces FLYING** with Hamza's matrix plus the 2-swap fix (Glace > Plante and Vent > Eau, instead of Glace > Eau and Vent > Plante). **Multiplier stays ×1.5** (shorter fights); check with simulations.

## Open (asked to Hamza)
- The relic that grants a 2nd capture needs a new effect.
- Does the banner itself stay? (tickets are also an end-of-run reward, `docs/PVE_ROGUELITE.md` L145)
- Knock-on of reserve 1: half-XP reserve rule, capture-replacement rule (L93), team-selection screen, PvP rules.

## Effect on the lore bible
Added to the v0.2 plan (see `STATUS.md`). v0.2 itself still needs the user's approval.

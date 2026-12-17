# Insector — Game Overview

_2026-10-25 · `main` @ 56598d9 · Sources: 3 Haiku scouts + operator spot-checks ([task 005](../tasks/2026-10-25-005-game-overview.md))_

## In one paragraph
Insector is a **deterministic 4v4 tactics game with collectible insects** ("Insectors") on a **6×8 grid**, built in Godot 4.7.
Each team fields 4 fighters + 2 reserves. You win by **killing or ringing out the enemy King**.
Positioning, facing, pushes and short combos matter more than stats. There is no hit roll: combat is 100% deterministic.
On top sits a **team mana + card layer** (Hearthstone-style ramp) and **7 elements** in an advantage cycle.
There are two modes on one engine: **PvP** and a **PvE roguelite tower** strongly inspired by **Slay the Spire 2** (map, shop, relics, cards)
and **Into the Breach** (visible enemy intentions, undo).

## Rules (spec `Insector_Gameplay_AI_Spec_V1_2_EN.md`, "V1.2 / gameplay V5.0")
- **Win:** King KO or King Ring Out = loss, checked after every damage/KO event. Fatigue (King loses 10/20/30% HP per turn when the deck is empty) bounds match length.
- **Turn:** each Insector gets 1 Move + 1 Action per turn, freely interleaved. Turn ends on End Turn or a 180s timer (no timer in PvE).
- **Mana:** team pool, start 3 (4 for the second player), +1/turn, cap 10, unspent mana lost. A Basic attack gives +1 mana; specials SA1/2/3 cost 1/2/3. Reserve swap costs 1.
- **Units:** only HP and MOVE as stats. Damage is fixed per attack and grows by level tier (1–30). SA1/SA2/SA3 unlock at 1/10/20; evolutions at 20. 7 elements: FIRE > ICE > FLYING > PLANT > EARTH > LIGHTNING > WATER > FIRE (×1.5).
- **Combat:** 8-direction movement, 4-direction combat facing. Back Attack ×1.5 from the exact rear cell only. Guard (free facing, Stable, −25%). Push / Charge / Ring Out (leaving the board = KO). Collision damage 35%.
- **Deployment:** 30s private placement in your own 2 rows, simultaneous reveal, coin toss.

## Modes
- **PvP:** deck builder → arena match.
- **PvE roguelite:** world map (only the Prairie is playable) → tower of 2 acts (8 + 10 floors), boss per act.
  - Nodes: fights, elite, chest, shop, event, campfire, capture, "?".
  - Rewards: cards, relics (50, cap 15/run), consumables. Capture minigame, XP curve, saves after each node.
  - Status: PvE is mostly implemented. Planned: final balance, higher towers.

## Code map
- **Entry:** `main_menu.tscn` → PvE (`pve/world_map.tscn`), free arena (`prairie_arena.tscn`), PvP deck (`deck_builder.tscn`).
- **Engine:** `combat_rules.gd` (3,411 lines), the authoritative rules.
- **Arena controller:** `insector_showcase.gd` (4,072 lines): input, HUD, PvE wiring, AI turn on a worker thread. The biggest file and the likeliest refactor target.
- **Data-driven:** `combat_config.json` (rules), `balance/*.json` (roster: 40 entries incl. forms; cards; match profiles; all PvE tables, e.g. XP curve in `balance/pve_xp.json`).
- **AI:** `ai/commands.gd` is the single command API for UI, AI and tests. `ai/agent.gd` has profiles easy / medium / pattern / hard. Search runs on `engine.clone()`. `ai/monster_planner.gd` handles PvE intentions.
- **Assets:** Tripo-generated models → Blender rig → Godot (pipeline doc is mostly a plan; pilot rig built).
- **Tests:** about 55 `test_*.gd` suites + about 37 `run_*` drivers, all headless. Balance is measured with `tests/run_balance.gd`, `run_pve_fight_sim.gd`, `run_pve_xp_calibration.gd`.

## Inconsistencies found (candidates for analysis)
| # | Topic | Conflict | Verified |
|---|-------|----------|----------|
| 1 | Guard reduction | Spec L951 says 20%; spec L2421 + `combat_rules.gd:1590` say 25% | ✅ operator |
| 2 | Mana pool | `docs/AI.md:22` says "2,3,3,4,4… up to 8"; `combat_config.json` has start 3/4, cap 10 | ✅ operator |
| 3 | Roster size | `docs/AI.md:70` says 11; `insectors/` has 18 folders; `insectors_v1.json` has 40 entries | ✅ operator |
| 4 | Team size | Spec says 5 vs 4+2 reserves; reserve default 0 (engine) vs 2 (production) | scout |
| 5 | PvE normal fight size | 3 vs 2–3 groups vs "must rise to 4" (PVE docs, BALANCE) | scout |
| 6 | PvE mana | "monsters have none, budget 4" vs "pool 3/3 cap 10 applied" | scout |
| 7 | Potions in combat | "no effect applies" vs "effects wired" (PVE_ROGUELITE §14 vs §7) | scout |
| 8 | Act 1 boss | two special Insectors vs fights alone | scout |
| 9 | PvE pace | 5-minute target vs median 18–23 turns (p90 61); minutes never measured | scout |
| 10 | Doc status | STS2_RULES says "nothing implemented" but lists features taken; PVE_INTENTIONS "plan" but steps 1–5 done | scout |

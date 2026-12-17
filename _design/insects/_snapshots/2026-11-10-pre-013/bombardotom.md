# Bombardotom → Bombardotomex

_FIRE · Controller · The Stokers · Summer · Real species: African bombardier beetle (*Stenaptinus insignis*) · Model: DONE (2026-11)_
<!-- model: done -->

> **Verb:** scalds, blasts the enemy back and builds the battlefield out of scrap.
> **Pitch:** the cheerful artificer whose belly is a little furnace.

## Story
- **Personality (3 words):** cheerful, tinkering, boastful.
- **Who they are (≤80 words):** the road's favourite show-off. Bombardotom hums while it works, taps its glowing abdomen to "check the pressure", and picks over
  every battlefield afterwards for anything useful. Trade goods, spent flasks, a dropped card. It calls this "salvage" and believes nothing should be wasted.
  It is also the one the Guests like best: it is always glad to take a gift.
- **Motive:** to build a bigger, better, safer Furnace for everyone. **Fear:** a pressure it cannot release.
- **Relationships:**
  - **Cindertom:** the little fire mage whose scepter it keeps in repair; they still argue about whose bang is louder.
  - **Pyrotom:** the stoic hauler Bombardotom keeps supplied with scrap and gossip.
  - **The Guests:** a favoured customer, always first at the shop.

## Hidden truth (secret: never shown to players directly)
Real bombardier beetles mix two chemicals in a chamber and let the heat out in pulses, so the reaction never wrecks the body. Bombardotom's kind
once did the same. Now they are fed by the Guests' gifts and cannot stop making the mix. They have built a Furnace-shaped habit into their own bodies, and the "pressure"
Bombardotom keeps checking is a pressure it can no longer vent. Its charges crack open wrecks, the salvage goes to the Guests' shops, and it never asks where the gifts come from.

## Evolution: Bombardotomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* more pressure than a body should hold, a crack in the shell where the heat looks for a way out.
  - *After the Turning:* a controlled, precise blast: the reaction finally has a season to rest between.
- **Visual change:**
  - Major: the abdomen's rear opening becomes a broader pair of aiming nozzles that swivel, set in a reinforced plate.
  - Secondary: the glowing dots on the abdomen deepen into clear amber rings; thicker, straighter hind legs for bracing.
- **Kit change:** SA3 **[PROPOSAL]** *Scrap Barricade*: with a body that can finally aim, it builds instead of blowing up (team placeholder today: *Nuage de cendres*). *Météore* went back to Cindertom.

## Model (approved: tripo_export/bombardotom/)
Described from the four views and the pose in `tripo_export/bombardotom/` (2026-11-08).

| Field | On the model |
|---|---|
| Silhouette | Slim and upright, narrow shoulders, a large rounded rear abdomen; pose: one fist raised, the other hand on the hip |
| Species markers | Glossy blue-black body with cream diamond and oval spots in mirrored pairs; thread-like antennae with glowing orange tips; a segmented abdomen with gold seams and a **twin nozzle** at the tip |
| Emblematic organ or object | The abdominal twin nozzle (organ, no separate tool; no tools in the views) |
| Palette | Blue-black / cream / gold and amber, amber eyes; red scarf with yellow flames: matches the brief (blue-black / bone-white spots / amber glow) |
| Personality gesture | Pose: proud fist raised, hand on the hip: the boastful tinkerer |
| Against the brief | Palette, spots, abdomen and nozzles match. **Worn objects:** goggles on the head (strap at the back), a leather belt with a pouch, and a **red scarf with flame patterns** that floats in the wind (new since the concept sheet) |

**Open DA point for the team (review E12):** goggles, belt, pouch and scarf are clothing or worn objects, which DA v0.3 forbids. Proposal: one "tinkerer's gear" exception for Bombardotom only (goggles + belt); the scarf is the team's call.

The evolved form (Bombardotomex) has no separate model yet.

## Attacks
Game data after the team's 2026-11 update (`bomber_fire`, role **controller**). Basic, SA1, SA2 and the passive are kept from V6; the SA3 *Nuage de cendres* is the team's placeholder.
The team asked for a real **fire-controller** kit for the tinkerer: the rows marked **[PROPOSAL]** use only mechanics that already exist in the data (push at range, walls, Burn, Slow, Fragile). Numbers are left to Phase 4.

| Slot | Current (data) | Name (EN / FR) | In the story | Mechanic |
|---|---|---|---|---|
| Basic | Attaque de base (12 dmg) | Pressure Pop / Petit éclat (name proposed) | A short, hot puff of the mix | Range 1–2, diagonal allowed |
| SA1 | Jet bouillant (16 dmg) | Boiling Jet / Jet bouillant (kept) | The beetle's real trick: two plain chemicals made scalding | Free target, range 1–3, Burn (2 turns) |
| SA2 **[PROPOSAL]** | Charge creuse (12 dmg, Fragile 2) | Blast Charge / Charge de souffle | A shaped charge set against the shell: it cracks it and throws the target back | Free target, range 1–3, **Push 1** (away from Bombardotom) + Fragile (1). Reason: a controller moves the enemy; the push sends a cracked target into a wall, a unit (collision) or onto a Wind mark (push +1) |
| SA3 (evolved) **[PROPOSAL]** | Nuage de cendres (14 dmg, cross, Burn 2 + Slow 1, placeholder) | Scrap Barricade / Barricade de ferraille | It throws together a hot wall of salvage, and whoever stood there is singed | Area, range 1–3, small damage, **places walls** (as Termitom's *Éboulement*) + Burn (1). Reason: the tinkerer shapes the board. **Alternative** if walls stay Termitom's alone: keep the team's *Nuage de cendres* and rename it *Smoke Screen / Écran de fumée* |
| Passive | Butin | Spoils / Butin (kept) | Nothing is wasted: a finished foe leaves something for the team | Once per turn, on a direct-hit KO, the team draws 1 card |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Two abdominal glands hold hydroquinones and hydrogen peroxide; enzymes in a reaction chamber heat the mix to near 100 °C; the spray is fired in rapid pulses, which protects the beetle from its own heat. Some African species can swivel the gland openings through 270° to aim. Source: Wikipedia, *Bombardier beetle* (fetched 2026-11-01; the evolution section there is flagged as uncited, we do not use it).
  - Species-level traits of *S. insignis* were not separately verified; claims above are for bombardier beetles in general or "some African species".
- **V6 changes handled:** SA2 is now Charge creuse (+fragile 2, replaces Pillage: the discard-a-card idea is gone, so "Salvage" flavour now lives only in the passive and the story); SA3 is now Météore (replaces Salve acide). The shop-economy open question about discard is dropped.
- **Synergy hints (Phase 3, see 04-synergies):** Blast Charge feeds the Mound (collisions) and Crack (Fragile 1); Jet bouillant feeds Embers; walls give cover to the back line; the team-draw passive rewards finishing blows.
- **Fragment ideas (Phase 5):**
  - Tome entry (L1): "Never wastes anything. Gifts included, especially gifts."
  - Card flavor (L2): "It's not a leak. It's a feature."
- **2026-11 team update:** role magical → controller; Météore moved to Cindertom (where it came from in V5); SA3 placeholder *Nuage de cendres* (cross, range 1–3, 14 / 19, Burn 2 + Slow 1). The team asked for a full controller kit: see the [PROPOSAL] rows.
- **Open questions:** the DA gear exception (above); scrap walls vs Termitom's walls (who owns walls?); does Blast Charge's push make Bombardotom too strong with Wind marks (Phase 4)?

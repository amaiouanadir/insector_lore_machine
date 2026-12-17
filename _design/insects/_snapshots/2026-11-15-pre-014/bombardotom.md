# Bombardotom → Bombardotomex

_FIRE · Controller · The Stokers · Summer · Real species: African bombardier beetle (*Stenaptinus insignis*) · Model: TO GUIDE (new model wanted, 2026-11-10)_
<!-- model: guide -->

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

## Modelling brief v2 (for the art team)
Model = TO GUIDE (DA v0.3). **A new model is wanted (Hamza, 2026-11-10, review E8):** the first model (views in `tripo_export/bombardotom/`, 2026-11-08) is too far from the game's overall DA: a slim humanoid with goggles, a leather belt, a pouch and a red flame scarf. This brief keeps what worked (palette, cream spots, the glowing abdomen and its twin nozzle) and moves the "tinkerer" into the body and the effects.

| Field | Proposal |
|---|---|
| Emotional promise | Playful craftsman; the friend you ask to fix things |
| Silhouette | Compact and bottom-heavy: a large, rounded rear abdomen under closed wing cases, narrow shoulders, short bowed legs. Readable as a solid shadow: a small body on a big round "boiler" |
| 3 species markers | Dark glossy wing cases (elytra) closed over the abdomen, with cream spots in mirrored pairs; a glowing amber abdomen tip with a **twin nozzle**; long thin legs and thread-like antennae |
| Emblematic organ or object | The twin nozzle (organ, no tool). The heat it vents is a **VFX**: short steam plumes that trail behind it like a scarf, never cloth |
| Personality gesture | Idle: taps the abdomen with a knuckle and listens. Small gesture: leans away from its own heat, then looks back with bright, pleased eyes |
| Palette | Blue-black / cream spots / amber glow (as on the first model, which matched) |
| Evolution promise | Two small closed ports at the abdomen tip on the base form |
| Closest approved model | **Pyrotom** for the glowing segmented abdomen and the Stokers' finish; **Cindertom** for the elytra closed around the body and the scale |

**What the tinkerer keeps, without worn objects**
- The goggles become **large round amber eyes** with a glassy shine (its own eyes).
- The belt becomes a **cream chitin band** around the waist, part of the body.
- The pouch, the tools and the flasks become **VFX props** in its attacks (scrap, sparks), never carried.
- The scarf becomes the **steam plume** of the nozzle (VFX).

**Anatomy lock**
| Field | Base | Evolved |
|---|---|---|
| Body type | Biped | Biped |
| Arms / legs | 2 / 2 | 2 / 2 |
| Antennae | 2, long and thin, straight | 2, same |
| Wings | 1 per side: simple wing case (elytron), closed over the abdomen | 1 per side, same, slightly flared at the rear |
| Abdomen | Rear, rounded, glowing seams, twin nozzle at the tip | Rear, same shape, wider swivel nozzles |
| Weapon or tool (separate) | None: the abdomen is the instrument | None |
| Specific don'ts | No goggles, belt, pouch, scarf or any worn object; no mouth, no mandibles; no asymmetric spots; wing cases must not read as a cape | No single-sided nozzle; no extra limbs |

**Views to deliver** (same as `tripo_export/`): front (avant), back (dos), left (gauche), right (droite). No separate tool.

All forms follow the DA rules: no mouth, smile or mandibles; no clothing or pseudo-clothing; perfect left/right symmetry; simple wings.

## Attacks
**On hold (Hamza, 2026-11-10, review B6):** a big kit change is coming; the proposals below wait for the team's rework. Passives move to equippable items.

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
- **First model (2026-11-08, record):** the description of the first model's views is kept in `_snapshots/2026-11-10-pre-013/bombardotom.md`.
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

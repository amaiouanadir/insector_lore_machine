# Cryotom → Cryotomex

_ICE · Magical · The Frost Remnant · Winter · Real species: webspinner (Embioptera) · Model: DONE (2026-11)_
<!-- model: done -->

> **Verb:** weaves frost that lingers.
> **Pitch:** the frost weaver who spins silk tunnels to keep the cold in.

## Story
- **Personality (3 words):** patient, careful, quiet.
- **Who they are:** a small grey-blue weaver that never seems to hurry. Cryotom lives in long silk galleries and prefers them to open ground:
  it walks backwards through its own tunnels as easily as forwards, and turns up behind you when you thought it was ahead. Other insects
  call it gloomy because it spends hours at its loom saying nothing. Those who sit with it find it a good listener and a better host.
  Its tunnels are always warm inside, whatever the weather.
- **Motive:** to finish the tunnel it is working on. **Fear:** an open sky with nothing over it, and a tunnel left unfinished.
- **Relationships:**
  - **Frimatom:** Cryotom hangs silk around the place where Frimatom sings, so the song carries and the singer is hidden.
  - **Termitom:** a fellow builder from the Deep; they argue politely about walls and tunnels.
  - **Givrotom:** the youngest of the frozen nest, asleep in Cryotom's silk when the door was sealed. Cryotom still checks on it.
  - **Winter's Hold:** Cryotom's galleries run under the Ice region, and it knows the way through them.

## Hidden truth (secret: never shown to players directly)
Cryotom's colony wove the tunnels of the frozen nest in Winter's Hold: the nest that sealed itself in ice to starve a Guest. Every
gallery was built to hold the cold in, and it worked. The Guest starved, and so did the colony. It happened two winters ago. Cryotom survived because it was
out on the silk, finishing a tunnel. It has been weaving ever since, every day of its short life, and it will not say which tunnel it is trying to finish.

## Evolution: Cryotomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt. It weaves faster than it should, without ever stopping to rest, until the work is all it does.
  - *After the Turning:* it weaves a winter shelter: a gallery meant to keep the cold out for the ones who need it, and to open again in spring.
- **Visual change:**
  - Major: the swollen front-leg tarsi (the silk organs) grow into larger, ringed silk-spools, visible as the focal point.
  - Secondary: longer, finer cerci at the rear (matched pair); the pale frost banding on the body deepens.
- **Kit change:** Skill 3 *Silk Blizzard*: not one thread but a whole gallery of silk laid down at once, freezing as it falls.

## Model (approved: nadir/tripo_export/cryotom/)
Described from the team's integration notes (commit 4a65a793); **checked on all views** in `nadir/tripo_export/` (front 2026-11-07; back, sides and accessories 2026-11-08).

| Field | On the model |
|---|---|
| Silhouette | Humanoid with a carapace (from `pose.png`) |
| Species markers | Long straight antennae; a slim pale body of layered plates; back view: no cerci, a single ice spike at the tip of the abdomen; no wings |
| Emblematic organ or object | **Ice-silk launchers**: rigid, with muzzle sockets (`cannons` effect family) |
| Palette | Pale grey and white, blue-white silk on the spools: close to the brief (smoke grey / ivory / cyan thread) |
| Signature effect | Frost thread, binding web, blizzard |
| Against the brief | Matches: seen from the front, the launchers are two large spools wound with silk on the forearms. They read as its own swollen forelegs (webspinner), not as held cannons |

Replaces the old eight-legged spider: the webspinner choice (review E5) is kept.

The evolved form borrows the base model (`model_from` in the data); no separate evolved model yet.

## Skills (V8)
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Silk Flick / Trait de soie | Lv 1 | A quick snap of thread from its forelegs | 17 dmg, range 1–2, diagonals allowed, marks the cell |
| 1 | Frost Thread / Fil de givre | Lv 1 | One thread, hung where it will freeze | 20 dmg, range 1–3, Slow 1 |
| 2 | Snaring Gallery / Galerie entravante | Lv 10 · recharge 1 | A web of tunnels laid across the field | 20 dmg, cross area, range 1–3, Slow 1 |
| 3 | Silk Blizzard / Blizzard de soie | Lv 20 (evolved) · recharge 1 | Renamed: a spider is not an insect. The whole gallery freezes at once | 17 dmg, 3×3 area, range 1–3, Slow 1, +25 % vs Slow |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Webspinners make silk in glands in the swollen tarsi of the forelegs (up to about 150 per foreleg in some species), spin by moving the forelegs back and forth, and live in silk-lined galleries and tunnels.
  - Their cerci are touch-sensitive and they run backwards through narrow tunnels.
  - Females and nymphs are wingless; most species are tropical and subsocial (mothers guard eggs and young).
  - Source: Wikipedia, *Embioptera* (fetched 2026-11-01). Thin sourcing: a primary reference (e.g. Edgerly) is advisable before player-facing text.
  - The cold-living Cryotom is a lore choice; real webspinners are warm-climate insects. Drop any claim that they tolerate frost.
- **Synergy hints (Phase 3):** Slow and mark duration pair with Frimatom (Slow stacks) and Givrotom's unmovable cocoons; a Termitom wall plus Cryotom Slow makes a funnel.
- **Fragment ideas (Phase 5):**
  - Tome entry (L4): "Wove for forty winters. Not one tunnel was ever finished."
  - Card flavor (L2): "It always leaves the last thread loose."
- **Open questions:** keep Cryotom female-coded or neutral? (Title-neutral kept here.) Does the Ice event reveal the frozen nest through Cryotom's tunnels?

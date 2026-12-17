# Cryotom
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

**If the Year turns:** it weaves a winter shelter: a gallery meant to keep the cold out for the ones who need it, and to open again in spring.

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

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Silk Flick / Trait de soie *(name proposed)* | Lv 1 | A quick snap of thread from its forelegs | 17 dmg, range 1–2, marks the cells hit |
| 1 | Frost Thread / Fil de givre | Lv 1 | One thread, hung where it will freeze | 13 dmg, range 1–3, Slow 2, reads a Ice mark, marks the cells hit |
| 2 | Snaring Gallery / Toile entravante | Lv 10 · recharge 1 | A web of tunnels laid across the field | 20 dmg, cross area, range 1–3, Slow 2, marks the cells hit |
| 3 | Silk Blizzard / Blizzard arachnide | Lv 20 · recharge 2 | Renamed: a spider is not an insect. The whole gallery freezes at once | 17 dmg, 3×3 area, range 1–3, Slow 1, +25 % vs Slow, marks the cells hit |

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

# Regions: the four Spires of the Song

_v0.1 · 2026-11-01 · Operator (Opus) · Phase 5. Built on the [lore bible v0.2](../01-lore-bible.md) §8 and §12, the 27 [insect sheets](../insects/),
and the V6 PvE data (`balance/pve_tower.json`, `pve_world.json`, `pve_monsters.json`, `pve_events.json`). Proposal for group discussion._
_Only the Prairie is playable in V6. The other three Spires are sketches for the team's later towers. Fragment IDs (P-…, D-…, I-…, F-…) point to [07-fragments.md](../07-fragments.md)._

---

## 0. One page

| Spire | Season it holds | Layer it reveals | Act 1 boss → Act 2 boss | Signature BAM | Hazard (as lore) | Lore pool **[PROPOSAL]** |
|---|---|---|---|---|---|---|
| **Prairie** (V6, "Tour de la Prairie", easy) | The stopped summer at its brightest | 1 Surface → 2 Unease | Cuckoo Queen → Storm Lord | Marsh Dragonfly | Lightning: the Storm Lord's summer storm | Wetlands + the Storm's Stokers |
| **Desert** ("Tour du Désert") | The summer's dried-out underside | 3 Suspicion | The Pit (scorpion BAM; was antlion) → the Last Scribe | The Nursery Keeper | Heat shimmer / sinking sand | The Deep + Bullatom |
| **Ice** ("Tour des Glaces") | Winter, locked away | 4 Reveal | The Frozen Nest → the Warden of Winter | Frimatom's refuge and the wasps' huddle (non-hostile) | Freezing cold snaps | Out-of-Season |
| **Fire** (the Furnace) | The heat that feeds the summer | 5 Deep lore | The Stoker Forge-Queen → the Hostess (and the Chorus ritual) | The Ember Colossus | Burning ground, heat vents | The Stokers |

**The map (meeting 2026-11-21, as in the game):** the Empty City and its Tournament circles sit at the **centre** of the map, between the four Spires; the Desert Spire rises on the city's dry eastern edge, so a Desert climb goes through the city. The map is painted as the Scribe travels (closed lands stay as sketches); the seasons' compass is stuck on summer. **[PROPOSAL]** The Prairie's black pond hides a secret for those who click on it (P-44). The Spire names are placeholders.

**Why the order works:** each Spire answers the question the previous one raised. The Prairie asks *why are things off?* The Desert answers *the Guests did this before*.
The Ice answers *how, and who pays*. The Fire answers *why it never stopped*, and lets it stop.

**Lore pool [PROPOSAL]:** today a run's pool takes 2 species per element from the whole roster. A lore pool would weight it toward the insects who live in that Spire
(captures feel local: "the pond insects watched you through act 1"). It touches balance and the capture rules (D005), so it is for Phase 4 and the team, not a default.

---

## 1. Prairie — the bright surface (playable in V6)

**What the player sees:** an endless summer meadow, a busy hive, cheerful merchants, a warm campfire every few floors, cicadas every evening.
**What is true:** the hive is the Guests' latest host. Its queen is an impostor. The storm over the meadow is the swarm the Long Summer made.

**Structure (V6 data):** 2 acts (8 and 10 floors), level cap 9, lightning hazard in both acts, normal fights by PvE monsters, elites and bosses by Insectors.

| Beat | In the game | In the story |
|---|---|---|
| Act 1 | Floors 1–8; chest on floor 4; camp on floor 8 | The colony climbs through the meadow. Small things feel off (P-01 to P-06) |
| Act 1 boss | Reine bourdon (`monster_reine_bourdon`) | **The Cuckoo Queen**: she wears the dead queen's scent and has come to believe she is the mother (P-10) |
| Capture (act 2) | 1 to 3 capture nodes, act 2 only; a duplicate gives an awakening shard | An insect that watched the colony through act 1 chooses to follow; its ink isn't dry until act 2 is won |
| Act 2 | Floors 1–10 | The hive behind the queen: empty cells, a Nurse Bee whose count is wrong (P-04) |
| Act 2 boss | Seigneur de l'orage (`monster_seigneur_orage`) | **The Storm Lord**: what crowding makes of a grasshopper. Fulgitom refuses to become it (P-11) |
| Hazard | Lightning strikes (`hazard.type = lightning`) | The Storm Lord's summer storm, felt from floor 1. It is why LIGHTNING insects thrive here |

**Monsters, reread (existing data, no change):**

| Monster | Tier | Reading | Fragment |
|---|---|---|---|
| Bourdon de garde (Guard Bumblebee) | normal | Loyal to the wrong queen | P-20 |
| Frelon éclair (Lightning Hornet) | normal | The Storm Lord's outrider; Capacitom's sisters among them | P-21 |
| Scarabée braise (Ember Scarab) | normal | A Stoker hauling heat south to the Furnace | P-22 |
| Abeille soigneuse (Nurse Bee) | normal | Counts the larvae; the numbers don't match | P-04 |
| Mante des herbes (Grass Mantis) | elite | An ambusher grown fat in the endless season | P-23 |
| Guêpe fulgurante (Lightning Wasp) | elite | The storm's vanguard | P-21 |
| Scarabée colosse (Colossal Scarab) | elite | The biggest hauler; its load is honey, not heat | P-22 |
| Libellule des marais (Marsh Dragonfly) | elite | Its nymph grew in the pond's deep cold layer, the last cold in the Prairie (link: Pelagotom) | P-24 |

**Existing events, reread (no mechanical change; a flavour line each):**

| Event (data) | Reading | Fragment |
|---|---|---|
| Source cachée | A spring between roots: one of the last places that renews itself (Wetlands) | P-30 |
| Marchand d'ombre | A veiled seller whose relic "leaves a trace": a Guest whose eyes never blink: they are false eyespots | P-31 |
| Péage | Ants guarding a road: a tithe "for the Furnace" | P-32 |
| Terrain d'entraînement | An old Tournament ring, still marked out; nobody remembers the rules (Lignotom does) | P-33 |
| Pari de la cigale | A cicada offers a coin toss: a Chorus singer, betting because it can't leave | P-34 |
| Piège de toile | A web over a small treasure: silk like Cryotom's, far from home | P-35 |
| Forge abandonnée | An ant forge, still warm: a Stoker post, left in a hurry | P-36 |
| Atelier ambulant | A beetle craftsman: a Stoker on the road | P-37 |
| Autel de sève | A root that gives a gift for some of your strength: the bright-surface bargain, in small | P-38 |
| Sanctuaire des runes | Ants who carve signs on cards: copyists of old Tome pages | P-39 |

**New event proposals [PROPOSAL]:**
- **The Clear Sphere** (Bullatom in the team): Herbatom's elixir touches Bullatom's water and the water turns cloudy. Choice: pour it out (lose a Rage card / gain nothing) or keep it (keep the card; a Tome line notes the sweetness). The honey-at-home scene from the bible, kept small (P-40).
- **The Evening Song**: a rest event; the cicadas start, slower than last time. Choice: listen (heal) or count the voices (a fragment, no heal) (P-41).
- **The Paper Nest** (flavour only, 2026-11): an empty paper-wasp nest under a branch, clean, untouched by ants. No choice; a Tome line (P-42). Seeds Vespatom's story for the Ice Spire.

**What the Prairie must leave the player with:** a good run, a fond memory of the merchant, and three or four things that don't add up.

---

## 2. Desert — the Empty City (sketch)

**Place:** the old valley city, dried into dunes. Ventilated nurseries (Termitom's line), sand rings (the old Tournament grounds), the scribes' archive.
**Layer:** 3, Suspicion. The player finds what Guests do: a city that was loved to death.
**Season:** summer's underside. No seasonal insect thrives; the Deep insects know the tunnels.

| Beat | Proposal |
|---|---|
| Act 1 | The dunes and the sand rings. Arenatom's kin wait in the pits |
| Act 1 boss | **The Pit**: the oldest scorpion line, which forgot what it was waiting for and stings whoever comes near (Arenatom's hidden truth; Arenatom is a scorpion since 2026-11-10). Mechanic idea: a sinking-sand centre that pulls units in, now under a great stone |
| Act 2 | The city: spotless nurseries, every cradle empty and clean (D-01) |
| Act 2 boss | **The Last Scribe**: a honeypot ant guarding the Tome's final pages; it fights to keep them unread. Bullatom's line. Defeating it is reading them (D-10) |
| Signature BAM | **The Nursery Keeper**: a termite architect still keeping rooms at the perfect temperature for no one (Termitom's line) |
| Hazard | Heat shimmer (attacks from range miss the first turn) or sinking sand (`mark_effects.sand_move_cost` already exists) |
| Reveals | Guests adopted the city (D-02), the scribes stored honey (D-03), the dung beetles rolled their brood balls out of the city (D-04), the tunnels went down to the Deep (D-05) |

---

## 3. Ice — Winter's Hold (sketch)

**Place:** the north, where winter was sealed. Snow that does not melt; silk tunnels in the ice; a nest sealed from the inside.
**Layer:** 4, Reveal. The Bargain is learned here, from the one singer who stopped.
**Season:** winter, alive and waiting. ICE insects are at home; FIRE is the outsider.

| Beat | Proposal |
|---|---|
| Act 1 | Frost fields and silk tunnels (Cryotom's colony's work) |
| Act 1 boss | **The Frozen Nest**: not a creature but the nest itself, sealed long ago to starve a Guest. Fight the cold and the Guest's frozen pupa; the colony is beyond saving (I-03) |
| Frimatom's refuge | A non-hostile node: Frimatom's testimony. **[PROPOSAL]** Frimatom's capture is a story beat here (bible §5) (I-01) |
| The huddle **[PROPOSAL]** | A second non-hostile node: young paper-wasp queens packed in a rock crack, awake, and a lance in the snow at the entrance (Vespatom's hidden truth) (I-11) |
| Act 2 | Toward the seal: winter itself pressing at the wall |
| Act 2 boss | **The Warden of Winter**: a woolly bear frozen a hundred times, still standing at the nest's door. It doesn't fight to win; it fights so the door stays shut (I-10). Givrotom, the nest's youngest and the Warden's little sister, slept through the end behind it |
| Hazard | Cold snaps: a random column freezes for a turn (ICE > WIND: flyers grounded) |
| Reveals | The Chorus sang the Last Autumn away (I-01), the Guests die in the cold (I-02), a colony chose its own end (I-03) |

---

## 4. Fire — the Furnace (sketch)

**Place:** the Fire lands turned into a great hearth. Ember roads (Pyrotom's colony), honey-orchards guarded by foreign ladybirds (Jabatom's kind), the Guests' warmest shops.
**Layer:** 5, Deep lore, and the climax.
**Season:** the summer's engine. Every Stoker believes it keeps the world safe.

| Beat | Proposal |
|---|---|
| Act 1 | The ember roads and the orchards; Stokers who greet the colony as friends |
| Act 1 boss | **The Forge-Queen** **[PROPOSAL]**: the fire ants' queen who took the first gift and never yielded. Tragic, not evil (F-02) |
| Signature BAM | **The Ember Colossus**: the biggest hauler of all, full of honey |
| Act 2 | The heart of the Furnace, where the Chorus sings from the highest Spire |
| Act 2 boss | **The Hostess**: the elder Guest who made the Bargain. She cried at every winter she saw (F-10) |
| Final "fight" | **The Chorus ritual**: not a battle. The player protects the singers while the last song ends; the choice is to let it stop (bible §11) |
| Hazard | Burning ground: Fire marks appear each turn (they prime WATER and WIND attacks, §2 of [synergies](../04-synergies.md)) |
| Reveals | The Stokers feed the Guests' summer (F-01), the Furnace's honey turned the golden line gold (F-03), the late-born Queen's egg (F-11) |

---

## 5. Open points
- **Act-boss specials:** in V6, act bosses are 2 special Insectors (`boss_specials`), not monsters. The Cuckoo Queen and the Storm Lord fit the Prairie's monster bosses; the team decides how they map.
- **Lore pools** (§0): for Phase 4 and the team.
- **Hazards for Desert, Ice, Fire:** proposals only; the engine has a lightning hazard today.
- **The Chorus ritual** needs a non-combat or protect-the-target fight type, which does not exist yet.

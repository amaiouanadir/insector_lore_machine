# Synergies: how the 27 insects play together

_v0.3 · 2026-11-15 · Operator (Opus) · Light V8 update. v0.2 (2026-11-04), Phase 3: Built on the V6 kits after the team's 2026-11 update (`balance/insectors_v1.json` @ 4ba23e9, summary in [insects/_current-kits.md](insects/_current-kits.md)),
`combat_config.json` and `combat_rules.gd`. Proposal for group discussion._
_**No numbers change here.** Anything that needs new rules or new values is marked **[PROPOSAL]** and goes to Phase 4 (balance) and then to the team through the `AGENTS.md` spec workflow._

> ⚠️ **V8 (2026-11-15): this document was built on V6 and will be rethought with the cards** (the card models are coming from Hamza). Only the parts that V8 made false are fixed here:
> - skills cost **no mana** and there is **no Counter**; mana pays only the cards, so the old mana loops are gone (§1.2);
> - **no skill heals**: the Wetlands' "sustain" becomes currents, cleanse and shields (§1.7, §4);
> - **passives became orbs** (one per insect, any insect can wear any orb): passive-based combos now depend on the orb chosen;
> - **every damaging skill marks**, skill 0 included, and the matrix is **V5.5**, which changes four reaction triggers (§2);
> - teams are **3 fighters + 1 reserve**, so a combo is a pair or a trio, not a quartet.
> **Team answer (Hamza, 2026-11-21, K7):** the card effects of today are proposals, not a reference. The team will lock them in workshops, then decide how they unlock; only then are the synergies rethought.
> V8 also adds a status bonus on many skills (+25 % against a status the target already carries): see each insect's sheet. The rest of the text is kept as a record.
>
> **What changed in v0.2 (V6):** the mark rule changed in the game (spec §16.4, V5.4). A mark now gives **+25 % to an attack of its own element**, and an attack whose element
> **beats** the mark triggers a **reaction** (7 reactions, §2). Statuses now **stack** (a new source adds turns), Fragile spends **one unit per hit**, and movement is **free around the action**
> (movement points are a turn resource). Roster: Cindertom is back (Météore is its SA3), Bombardotom becomes a controller, Vespatom (WIND tank) is new.

---

## 0. In short

Synergy in Insector works on four layers. Only the last one needs engine work.

| Layer | What it is | Needs a change? |
|---|---|---|
| **1. Kit combos** | Kits that feed each other (written for V6, partly fixed for V8): one insect sets up, another pays off | No: it is how the game already plays |
| **2. Marks: same-element chains and reactions** | A damaging skill marks its cells. An attack of the **same** element on that mark gets +25 %; an attack of an element that **beats** it triggers the mark's reaction (spec §16.4) | No |
| **3. Bonds** | Lore pairs from the sheets (kin, rivals, survivors of the same place) | No numbers: Tome lines and fragments only |
| **4. Faction resonance** | A small team bonus for fielding 2 or 3 insects of one faction | **[PROPOSAL]**: new rule, numbers in Phase 4 |

Factions give the lore. Combos cross factions on purpose: the strongest teams in §1 mix two or three factions, which keeps team building open.

---

## 1. Kit combos (existing in V6)

Each family has a **setter** (makes the opening), a **payoff** (cashes it in) and often a **glue** insect. "In the story" says why the combo feels right.

### 1.1 The Brew / la Potion (Rage)
- **How it works:** Herbatom's *Élixir de fureur* puts Rage on any unit. An enraged unit gets +50 % damage and a free forced action at the nearest unit,
  friend or foe (`rage.gd`, the only friendly fire in the game). Herbatom's passive *Curée* gives Fury (+25 %) when the enraged ally lands a KO.
- **Two uses:**
  - *On an ally:* a hard hitter next to the enemy line. Best payoffs: Jabatom (its hits ignore Guard), Pyrotom (*Charge*), Fulgitom (*Élan*: a KO gives all its movement points back), Indratom.
  - *On an enemy:* an enemy standing among its own team hits a teammate. Noctutom's swaps, pushes (§1.6) and Spinotom's thorns set this up: an enraged enemy whose nearest unit is Spinotom hits the thorns.
- **In the story:** Herbatom's brew makes friends fearless and keeps them coming back. It is the honey at home ([bible §7](01-lore-bible.md)).
- **Watch (Phase 4):** Rage on an enemy carrier of a big SA3 is a free Special for them; the forced action takes the best damage.

### 1.2 The Storm Battery / la Batterie d'orage (lightning rod + paralysis)
- **How it works:** Indratom puts *Paratonnerre* (lightning rod) on targets. Every direct damage from Indratom's team on a marked unit adds a fixed bolt.
  Multi-hit attacks trigger one bolt per hit. *Tonnerre fendeur* (skill 3) detonates the rods into Paralysis.
- **Payoffs (multi-hit):** Capacitom *Arc en chaîne* (3 hits), Jabatom *Un-deux* (2), Phyllatom *Double fauche* (2), Sillatom's clone (repeats the attack).
- **V8:** the mana loop is gone (skills are free; *Surtension* and *Dynamo* are no longer passives, and the *Dynamo* orb gives 1 mana when its wearer inflicts a new negative status). The payoff is now Paralysis: Capacitom's *Décharge paralysante*, then *Estoc fulgurant* (Fulgitom) and *Surtension* (Capacitom) deal +25 % to a paralysed target.
- **New with the mark rule:** the three LIGHTNING insects chain on their own marks: the first Lightning Special lays a Lightning mark, the next Lightning hits on that cell get +25 % (§2.1).
- **In the story:** the summer storm. Capacitom stores it, Indratom calls it down. Both are Stokers: the Furnace's two batteries.
- **Watch (Phase 4, V6 note):** the 2-mana loop plus the same-element chain is the strongest engine in the roster on paper (Indratom is already the top win rate in `docs/BALANCE.md`).

### 1.3 Crack and Burst / Fendre et frapper (Fragile, Weak)
- **How it works:** Fragile makes the target take ×1.5. **Each hit received spends one unit of the stack** (multi-hits included). So Fragile 2 boosts up to two hits,
  and a second source adds to the stack instead of being wasted. Multi-hits are now real payoffs when the stack is deep enough.
- **Setters:** Tectotom *Fracture*, Bombardotom *Charge creuse* (Fragile 2), Spinotom *Hérissement* (all around it), Herbatom *Nuée de pollen*,
  and the **Trempé** reaction (a LIGHTNING or WIND hit on a Water mark gives Fragile 1, §2.2).
- **Payoffs:** Cindertom *Météore*, Pyrotom *Brasier* / *Charge*, Fulgitom *Éclair traversant*, Lustratom *Jet purifiant*, Spinotom *Avalanche de feuilles*; with a stack of 2+, Capacitom *Arc en chaîne* and Jabatom *Un-deux*.
- **Weak** (the target deals −25 %) is the defensive half: Arenatom (its Basic), Herbatom, Capacitom *Surtension*, Givrotom's flakes, and the **Vapeur** reaction (WATER or WIND on a Fire mark).
- **In the story:** Bombardotom's charges crack open wrecks; Tectotom breaks ranks so the others can dig.

### 1.4 Turn Your Back / Dos tourné (facing)
- **How it works:** a unit hit from behind takes a Back Attack. Some attacks turn the target.
- **Setters:** Noctutom *Reflet aveuglant* (now a half-turn, FLIP), *Tourbillon* (flips an area); Jabatom *Un-deux* (flips);
  and the **Tourbillon reaction**: any LIGHTNING or ICE hit on a Wind mark makes the target do a half-turn, from any source (§2.2).
- **Wind marks** come from Aerotom, Noctutom and now **Vespatom** (*Lance perçante* marks a line of 3). So a Wind insect plus a Lightning or Ice hitter is a facing engine.
- **Payoffs:** Phyllatom (*Affût*: its back attacks also poison), Fulgitom and Aerotom (high movement; with free movement they can strike and then step away).
- **Defence:** Noctutom itself has no back (*Regard des ocelles*); Capacitom's Paralysis locks facing.
- **In the story:** the moth's flash and the ghost mantis's ambush: the Frost Remnant and the Wetlands, two kinds of hiding.

### 1.5 The Long Frost / le Long Gel (tempo denial)
- **How it works:** slow the enemy, tax its mana, cut its reach, and keep the own line still and safe.
- **Members:** Frimatom (*Chant du frimas* and *Hiver prolongé* tax 1 mana; *Veille* gives +1 range when it did not move), Cryotom (slows; its Ice marks last a turn longer),
  Givrotom (Weak flakes; *Cocon de givre* makes an ally Unmovable, *Voile de givre* adds Tenacity), plus slows from Indratom, Arenatom, Herbatom,
  Bombardotom *Nuage de cendres* and Vespatomex *Tourbillon de la ruche*.
- **New tools from the reactions:** **Boue** (WATER or PLANT on an Earth mark: Slow) and **Doigts gourds** (FIRE or EARTH on an Ice mark: Numb, every attack reaches 1 cell less).
  Cryotom's long Ice marks make Doigts gourds the easiest reaction to set up; the Fire insects trigger it.
- **Stacks:** two slows now add up their turns instead of overwriting.
- **Payoff:** the enemy reaches the line late, with less mana and less reach; Frost casters fire from range without moving.
- **In the story:** winter is stillness. The exiles fight the way winter works.
- **Watch (Phase 4):** a full tax-and-slow team, with stacking slows, may feel frustrating to play against; check turn counts in simulations.

### 1.6 The Mound / la Termitière (walls, pushes, collisions)
- **How it works:** a pushed unit that hits a wall, an obstacle or a unit takes collision damage (`collision_damage_fraction` in `combat_config.json`), and the board edge means a Ring Out.
- **Members:** Termitom places walls (its team's walls are passable for it: *Galeries*). Pushers: the *Poussée* passive (Geotom, Pelagotom, Tectotom, Lignotom, **Vespatom**),
  Tectotom *Poussée*, Jabatom *Uppercut* / *Poing du volcan*, Spinotom *Griffes d'artichaut*, Aerotom *Bourrasque finale*. Aerotom takes no collision damage (*Plume légère*).
- **Wind marks** (*Bourrasque*): a push on a unit standing on a Wind mark goes 1 cell further. Vespatom lays the Wind line and pushes with its Basic.
- **In the story:** the Deep build and push. The Ring Out is the stag beetle's old Tournament win (Lignotom).

### 1.7 Clear Water / l'Eau claire (currents, cleanse and shields; was sustain)
- **V8:** no skill heals any more. The Water team now protects ahead of the blow (shields, cleanse, Tenacity, Unmovable) and places the enemy (Pull, outward Push). The heal-based lines below are kept as a record.
- **How it works (V6):** heals, shields and cleanses, best in a tight formation.
- **Members:** Bullatom (*Rosée*: adjacent allies heal 3 % each turn; big heals), Lustratom (cleanse, *Marée vive*), Pelagotom (*Brume protectrice*: heal + shield + cleanse; *Consécration*),
  Lignotom (shields), **Vespatom** (*Bouclier alvéolaire*: an 8 % shield on a 3×3 area, itself included), Givrotom (cocoons), Herbatom (*Nuée de pollen* heals and gives Tenacity).
- **Shape:** a front of Vespatom or Pelagotom / Lignotom with Bullatom behind and adjacent, so *Rosée* reaches both.
- **Counter to know:** the **Mise à la terre** reaction (EARTH or ICE on a Lightning mark, V5.5) strips the Shield and the positive statuses. A shield team should keep off Lightning marks.
- **In the story:** the last places that still renew themselves.

### 1.8 Mirror Dance / la Danse des reflets (swaps and clones)
- **How it works:** Sillatom leaves a water clone on the start cell of its **first** move each turn; the clone repeats its attacks. *Permutation fluide* swaps Sillatom with an ally, gives the clone +25 % damage and an extra action.
  Noctutom *Échange aérien* swaps places with an ally.
- **Free movement:** a unit can now swap, act, then step; a swap no longer ends the positioning of the turn.
- **Uses:** pull a wounded ally out to Bullatom's side; put a hitter behind an enemy for §1.4; double a lightning-rod hit for §1.2.
- **In the story:** Sillatom keeps the Chorus's tempo; Noctutom still remembers the way home. Both move by night.

### 1.9 Embers / les Braises (Burn)
- **How it works:** Burn deals 10 % max HP at the end of the target's turn; a new Burn **adds turns** to the one already there. Fire Specials leave Fire marks (Pyrotom's *Cendres* leaves one on a KO);
  a FIRE unit hitting a target on a Fire mark gets +25 % (§2.1).
- **Members:** **Cindertom** (*Pyromane*: its Burns last 1 turn longer; *Embrasement* Burn 3; *Boule de feu*; *Météore*), Pyrotom, Bombardotom *Jet bouillant* and *Nuage de cendres*, Jabatom *Poing du volcan*.
- **Combustion** reaction: FIRE or ICE on a Plant mark gives Burn 1 (Cindertom's *Pyromane* lengthens it; on Spores it lasts longer too).
- **Burn-proof allies:** Jabatom (*Poings de braise*) and Givrotom (*Duvet isolant*). A Frost caterpillar beside the Furnace's boxer is a cross-faction front line.
- **In the story:** the Stokers' fire, which keeps winter locked away.

### 1.10 Venom / le Venin (Poison)
- **How it works:** Poison deals 5 % max HP **each time the unit moves or attacks**. With free movement, every separate move ticks: a poisoned unit that splits its moves pays more.
  Pairs well with slows (the enemy must choose between moving and bleeding).
- **Members:** Herbatom *Décoction toxique* (Poison 3 + Weak 2), Phyllatom *Sève collante* and *Affût*, Spinotom *Hérissement*. Lustratom is immune to Poison.
- **In the story:** the Wetlands' quiet side: the green that bites back.

### 1.11 The Guard / la Garde (Guard, thorns, shields)
- **V8:** there is no Counter, and *Riposte en garde* and *Carapace d'épines* are no longer passives (thorns survive as an orb). The Guard (−25 % damage) and the shields remain.
- **How it works (V6):** punish the enemy for attacking, and hold a line it has to go through.
- **Members:** Arenatom (*Frappe en garde*, *Riposte en garde* counters from 2 cells), Pelagotom (*Estoc du gardien* gives Guard), Spinotom (*Carapace d'épines*: melee attackers take fixed damage),
  **Vespatom** (128 HP, area shield, *Lance perçante* through a line of 3). The Guard stays up after a move.
- **Setter:** Herbatom's Rage on an enemy beside them (§1.1) forces the attack into the counter or the thorns.
- **In the story:** the scorpion waits; the leaf insect is not a bush; the wasp stands at the door.

### Coverage
Every insect is in at least two families:

| Insect | Families | Insect | Families |
|---|---|---|---|
| Pyrotom | Brew, Crack, Embers | Bullatom | Clear Water, Mirror (target) |
| Jabatom | Brew, Storm, Facing, Mound, Embers | Pelagotom | Clear Water, Mound, Guard |
| Cindertom | Embers, Crack (Météore) | Sillatom | Mirror, Storm |
| Bombardotom | Crack, Embers, Long Frost, Storm (draw) | Lustratom | Clear Water, Crack |
| Fulgitom | Brew, Crack, Facing | Herbatom | Brew, Venom, Crack, Clear Water |
| Capacitom | Storm, Crack | Spinotom | Guard, Venom, Crack, Mound |
| Indratom | Storm, Brew, Long Frost | Phyllatom | Facing, Venom, Storm |
| Geotom | Mound, Guard (front) | Frimatom | Long Frost |
| Tectotom | Mound, Crack | Cryotom | Long Frost, marks (§2) |
| Arenatom | Guard, Long Frost, Crack | Givrotom | Long Frost, Clear Water, Embers |
| Termitom | Mound | Aerotom | Facing, Mound |
| Lignotom | Clear Water, Mound | Noctutom | Facing, Mirror, Brew |
| **Vespatom** | Guard, Clear Water, Mound, Facing (Wind marks) | | |

**Thin spots:** Frimatom and Termitom each anchor one family only. Geotom has the plainest kit (pushes and an AoE SA3).
**Kits asked for by the team:** Bombardotom (a real controller kit; its SA3 *Nuage de cendres* is a placeholder) and Noctutom. Proposals are in their sheets, marked [PROPOSAL].

---

## 2. Marks: same-element chains and reactions (spec §16.4, V5.4)

Every damaging skill marks the cells it hits with its element (`places_mark`), skill 0 included (V8; there is no Counter). A cell holds one mark; a new one replaces it.
Marks last through the placer's turn and the opponent's next one (Cryotom's Ice marks one turn more). The game does not tell an allied mark from an enemy one.
The mark is read **before** the attack lays its own, so the attack that lays a mark never uses it.

### 2.1 Same-element chain (+25 %)
An attack of the **same element** as the mark under its target deals **+25 %** (`mark_effects.same_element_bonus`), any skill, with no status.
So two insects of one element chain: the first Special marks, the second hits harder. Counts per element (27 insects): FIRE 4, EARTH 4, WATER 4, PLANT 4, LIGHTNING 4, WIND 4, ICE 3.
- Strongest chains on paper: **LIGHTNING** (Indratom, Capacitom, Fulgitom: all three hit hard or often) and **FIRE** (Cindertom's AoE marks a cross of 5 cells for Pyrotom and Jabatom).
- This rewards **mono-element pairs**, which pull against the cross-element reactions below: a real team-building choice, with no new rule.

### 2.2 Reactions (element that beats the mark)
An attack whose element **beats** the mark's element (×1.5 in the matrix) triggers that mark's reaction on the target, after the damage, if the target still stands.
The skill then replaces the mark with its own (V8: every damaging skill marks), so a mark reacts once.

| Mark | Laid by | Triggered by (beats it) | Reaction | Effect | Team use | Lore pair worth showing |
|---|---|---|---|---|---|---|
| FIRE | Pyrotom, Jabatom, Cindertom, Bombardotom | WATER, WIND | **Vapeur** | Weak 1 turn | Disarm a hitter that stands in its own fire | Pyrotom → Pelagotom: water quenches the Furnace's soldier |
| WATER | Bullatom, Pelagotom, Sillatom, Lustratom | LIGHTNING, PLANT | **Trempé** | Fragile 1 turn | Opens §1.3: the next hit lands ×1.5 | Sillatom → Indratom: the storm charges the pond |
| EARTH | Geotom, Tectotom, Arenatom, Termitom | WATER, PLANT | **Boue** | Slow 1 turn | §1.5: the target stays in reach | Termitom → Pelagotom: water floods the mound |
| LIGHTNING | Fulgitom, Capacitom, Indratom | EARTH, ICE | **Mise à la terre** | Loses Shield and positive statuses (not Unmovable, Tenacity) | Breaks §1.7 shields and buffs | Indratom → Geotom: the earth grounds the storm |
| ICE | Frimatom, Cryotom, Givrotom | FIRE, EARTH | **Doigts gourds** | Numb 1 turn: every attack reaches 1 cell less | Keeps a ranged threat out of reach | Cryotom → Cindertom: the fever that melts the frost |
| WIND | Aerotom, Noctutom, Vespatom | LIGHTNING, ICE | **Tourbillon** | Half-turn (180°) | Opens §1.4: a Back Attack next | Vespatom → Frimatom: the guard and the singer who stopped |
| PLANT | Lignotom, Herbatom, Spinotom, Phyllatom | FIRE, WIND | **Combustion** | Burn 1 turn (Pyromane lengthens it) | Feeds §1.9 | Phyllatom → Cindertom: the green that was waiting for a fire |

The "Triggered by" column follows the V5.5 matrix (2026-11-08) in `combat_config.json`; the spec §16.4 now says the same.

Three things follow:
- **Rival factions still pair best for reactions.** Ice marks are opened by Fire (Doigts gourds), Fire marks by Wind (Vapeur), Wind marks by Ice (Tourbillon):
  the Stokers and the Frost Remnant help each other most on the board, which is a good lore tension (winter's exiles and the Furnace on the same team).
- **Two sets of best partners.** Same element for damage (§2.1), beating element for control (§2.2). A team picks which one it plays.
- **Reactions are the setup for half the families:** Trempé → Crack, Tourbillon → Facing, Boue and Doigts gourds → Long Frost, Mise à la terre → anti-Clear Water, Combustion → Embers.
- Herbatom and Bullatom deal little or no damage with their Specials, so they rarely lay marks: their place is in §1.

---

## 3. Bonds (lore pairs, no numbers)

A bond is a pair of insects with a shared story in the sheets. Fielding them together could unlock a **Tome line** (a fragment, §12 of the bible) the first time,
with no stat effect. This makes the Tome reward variety, and costs only text. Registry: [07-fragments.md](07-fragments.md).

| Bond (EN / FR) | Pair | Shared story |
|---|---|---|
| The Split Line / la Lignée scindée | Lignotom + Indratom | The same stag beetle line: one stayed in the wood, one was taken to the Furnace and turned gold |
| Two Ladybirds / Deux coccinelles | Jabatom + Cindertom | Jabatom's kind replaced the native ladybirds; Cindertom is one of the native ones it is careful around |
| Never Honey / Jamais de miel | Bullatom + Herbatom | The rule and the elixir, side by side in the Wetlands |
| Clear Water / l'Eau claire | Bullatom + Lustratom | Two waters kept clear, for different reasons |
| The Tempo / le Tempo | Sillatom + Frimatom | The dancer who keeps the song's tempo and the singer who stopped |
| The Frozen Nest / le Nid gelé | Cryotom + Givrotom | The weaver who was outside and the youngest who slept through the end |
| The Valley City / la Cité de la vallée | Bullatom + Termitom (+ Geotom) | The scribes' line, the nursery builders, the family that rolled its brood balls out |
| The Ring / le Cercle | Lignotom + Arenatom | The old champion who teaches the rules and the duelist who remembers them |
| Cousins / Cousines | Sillatom + Aerotom | Damselfly and dragonfly: one of the water, one of the wind |
| The Autumn Wind / le Vent d'automne | Aerotom + Noctutom (+ Vespatom) | Migrants and a guard, waiting for a wind that never came |
| The Last Solitary / le Dernier solitaire | Fulgitom + Capacitom | One refused the swarm; the other's sisters joined the Storm Lord |
| Out of Season / Hors saison | Spinotom + Phyllatom | One waits for a colour, one for a frost |
| The Sleepers' Watch / la Veille des dormeurs **[new]** | Vespatom + Givrotom | The guard who stays awake so the young can sleep through a winter |

---

## 4. Faction resonance **[PROPOSAL]**

An optional team bonus when a team fields insects of the same faction. Shapes only; the numbers are for Phase 4.

| Faction | 2 in the team | 3 or more | Why |
|---|---|---|---|
| **Stokers** | The first KO each turn gives 1 mana | + their Fire marks last 1 turn longer | The Furnace feeds on what falls and never cools |
| **The Deep** | Collision damage +X % | + allies adjacent to a wall or to a Deep insect take −X % damage | They build and push; the burrow protects |
| **The Wetlands** | Pushes and Pulls of Wetlands insects +1 cell once per fight (V8: was a heal bonus) | + one cleanse at the start of the fight | The last places that renew themselves |
| **The Frost Remnant** | The first slow each turn lasts +1 turn | + enemies start the fight with −1 mana | Winter is stillness |

- The Stokers' row changed: "Burns last +1 turn" was Cindertom's own passive (*Pyromane*), now in the data. Resonance must not copy a passive.
- **Why it is optional:** layers 1 to 3 already make teams play differently with no new rules. Resonance adds a rule, UI (a team-bar icon) and a balance axis.
- **Risk:** it pushes players toward mono-faction teams, which cuts across the cross-faction combos above. With the same-element chain (§2.1) also rewarding pairs, the pull is stronger.
  Mitigation: keep the 2-insect tier small and the 3-insect tier modest; with 4 fighters, a team can hold 2 + 2.
- **Alternative without numbers:** resonance as **Tome flavour only** (a faction line at the start of the fight), like bonds.
- **Recommendation:** ship layers 1–3 first; test resonance in simulation (Phase 4) before proposing it to the team.

---

## 5. Inputs for Phase 4 (balance)

1. **Storm Battery** (Indratom + Capacitom): measure the mana gain per turn, now with the Lightning same-element chain; Indratom is already the top win rate.
2. **Rage on enemies:** check how often the forced action hits a teammate versus the player's units, and the free-SA3 risk.
3. **Long Frost:** turn counts and win rate of a full Frost team (mana tax, stacking slows, Numb).
4. **Fragile vs multi-hit:** with one unit spent per hit, check that a Fragile 2 + multi-hit pair is not a burst spike.
5. **Same element vs reactions:** win rates of mono-element pairs against reaction pairs; neither should be the only answer.
6. **Tourbillon reaction:** a free half-turn from any Lightning or Ice hit may make Back Attacks too easy next to Vespatom's Wind line.
7. **Vespatom:** 128 HP, area shield and Poussée on a 2-move tank: compare with Pelagotom and Lignotom.
8. **Resonance** (if kept): simulate mono-faction teams against mixed ones.

## 6. Next in Phase 3 (not done here)
- `05-roster-proposal.md` (keep / rework / merge / cut / add) and `06-cards-proposal.md` (cards per family: e.g. a Rage card for the Brew, a mark card for reactions). Each needs your approval.

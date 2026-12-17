# Frimatom → Frimatomex

_ICE · Controller · The Frost Remnant · Winter · Real species: periodical cicada (*Magicicada*) · Model: TO GUIDE_
<!-- model: guide -->

> **Verb:** slows the whole battle with its song.
> **Pitch:** the runaway singer of the Chorus, freezing at winter's edge.

## Story
- **Personality (3 words):** shy, haunted, gentle.
- **Who they are:** a pale cicada that lives alone at the edge of the ice and sings only at night, very softly, to no one. The other
  insects find it gloomy and a little strange: cicadas belong to the summer, so why does this one hide in the cold? It answers questions
  with questions and listens more than it speaks. When the evening song of the Chorus drifts north, Frimatom stops and stays very still.
- **Motive:** to be forgiven, and to see the song end. **Fear:** being found by the Chorus, and singing again.
- **Relationships:**
  - **The Chorus:** its own choir, which it abandoned.
  - **Givrotom:** the woolly bear that sheltered it in the snow; its only friend.
  - **The Warden of Winter** (Ice boss): Frimatom knows the Warden and hides from it.

## Hidden truth (secret: never shown to players directly)
Frimatom sang in the Chorus that stopped the year. It sang for nine hundred evenings. Then, one evening, it didn't. It is the only singer
who ever stopped, and the only one alive who knows exactly what the Bargain cost. It fled to the cold because the cold is the one place
the Guests won't follow. It is the key witness of the Reveal (Ice region).

## Evolution: Frimatomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt cracks its voice. Its song grows stronger and colder, and it hurts to sing.
  - *After the Turning:* the song is allowed to end. Frimatomex sings the last song of the Chorus, finished at last, and isn't afraid of it.
- **Visual change:**
  - Major: the wings gain large frost patterns, painted in the texture (not added geometry).
  - Secondary: the tuning-fork staff branches into a wider fork; the posture straightens, more assured.
- **Kit change:** SA3 *Winter Held Long*: the winter song the Chorus was never allowed to sing.

## Modelling brief (for the art team)
Follows DA v0.3. Model = TO GUIDE.
| Field | Proposal |
|---|---|
| Emotional promise | Melancholic sage; tired grace |
| Silhouette | Tall and vertical; folded wings like a tent over the back; slightly bowed head |
| 3 species markers | Wide, blunt head with eyes set far apart; clear wings with a few large veins; ribbed tymbal plates on the sides of the abdomen |
| Emblematic organ or object | A separate tuning-fork staff of ice (DA v0.3 pilot) |
| Personality gesture | Idle: listens, head tilted to one side. Small gesture: touches the staff and lets it ring |
| Palette | Slate blue / ivory / pale cyan accent |
| Evolution promise | The faint frost veins already visible in the base wings |
| Closest approved model | Pelagotom: tall, noble, blue-toned build with a separate tool file (here the tuning-fork staff replaces the sword); same finish and scale. |

**Anatomy lock**
| Field | Base | Evolved |
|---|---|---|
| Body type | Biped | Biped |
| Arms / legs | 2 / 2 | 2 / 2 |
| Antennae | 2, short and bristle-like (cicada) | 2, same |
| Wings | 1 per side, folded tent-like over the back (simplified: real cicadas have 2 pairs) | 1 per side, larger, painted frost pattern |
| Abdomen | Rear, ribbed, tymbal plates in mirror | Rear, same |
| Weapon or tool (separate) | Tuning-fork staff, simple | Branched tuning-fork staff |
| Specific don'ts | No mouth: the song comes from the tymbals, never from a face | No cape-like wings; no wing lace |

**Views to deliver** (same as `tripo_export/`): front (avant), back (dos), left (gauche), right (droite), plus the weapon or tool alone if any.

All forms follow the DA rules: no mouth, smile or mandibles; no clothing or pseudo-clothing; perfect left/right symmetry; simple wings.

## Attacks
Current mechanics are kept (checked against V6 data, `_current-kits.md`). Attack names the team already gave in V6 are kept; generic names ("Attaque de base") get a proposal. Any mechanical change is marked **[PROPOSAL]** with its reason. No numbers change.

| Slot | Current (data) | Name (EN / FR) | In the story | Mechanic |
|---|---|---|---|---|
| Basic | Attaque de base | Tymbal Click / Claquement de cymbale | A sharp click from its tymbals | Range 1–2 |
| SA1 | Chant du frimas | Rime Song / Chant du frimas (kept) | A single cold note | Range 1–3, free target, mana tax 1 |
| SA2 | Souffle polaire | Winter Hush / Silence d'hiver | A note so low the air freezes. Renamed: "breath" implies a mouth | Area, range 1–3, Slow 1 |
| SA3 (evolved) | Hiver prolongé | Winter Held Long / Hiver prolongé (kept) | The winter song the Chorus never sang | Area, range 1–3, Slow 1, mana tax 1 |
| Passive | Veille | Listening / Écoute | Standing still, it hears farther | If it didn't move this turn: +1 range |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used:**
  - Periodical cicadas live 13 or 17 years underground as nymphs, emerge together, and live only weeks as adults.
  - Males sing with tymbals, ribbed membranes on the sides of the abdomen, not with the mouth.
  - Sources: Williams & Simon 1995, *Annual Review of Entomology*; standard references.
- **Synergy hints (Phase 3):**
  - A Slow and delay controller; pairs with Cryotom's lingering ice marks.
  - Its "stand still" passive rewards a protected back line (Givrotom's cocoons).
- **Fragment ideas (Phase 5):**
  - Tome entry (L4): "Sang for nine hundred evenings. Then, one evening, didn't."
  - Card flavor (L2): "It never sings while the others do."
- **Story beat:** its capture is a story beat in the Ice region (bible §5).

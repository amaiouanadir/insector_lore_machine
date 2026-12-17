# Capacitom → Capacitomex

_LIGHTNING · Controller · The Stokers · Summer · Real species: oriental hornet (*Vespa orientalis*) · Model: DONE (nadir/tripo_export/capacitom/)_
<!-- model: done -->

> **Verb:** stores the storm, releases it as paralysis.
> **Pitch:** a hornet that drinks sunlight and gives it back as lightning.

## Story
- **Personality (3 words):** patient, watchful, precise.
- **Who they are (≤80 words):** the quiet one at the edge of the camp, facing the sun at midday while the others hide from the heat. Capacitom keeps still and "charges", and
  when something threatens the road, it lifts its scepter and the afternoon answers. The Stokers trust it with the delicate work: stopping fights before they start.
  It speaks rarely and never raises its voice.
- **Motive:** to keep the peace by being strong enough that nobody tests it. **Fear:** a charge it cannot set down.
- **Relationships:**
  - **Fulgitom:** a friend Capacitom looks after; it keeps the lone locust's tools charged.
  - **The Lightning Hornet and Lightning Wasp:** the Storm Lord's outriders. They are its kin, and it does not talk about them.
  - **Pyrotom and Cindertom:** its camp-mates; it dims their fires when they flare too high.

## Hidden truth (secret: never shown to players directly)
Oriental hornet colonies are seasonal: one queen founds a nest in spring and the colony ends in the autumn. Under the Long Summer nothing ends. Its nest has grown for centuries,
and its queen never yielded. The hornets that left to serve the Storm Lord were Capacitom's sisters, the ones that could not bear a nest with no end.
Capacitom stayed, and keeps drinking the sun because it is the only thing left to do.

## Evolution: Capacitomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt. A charge it can never put down; every night it is still humming.
  - *After the Turning:* a battery that finally empties. Capacitomex gives the last of the sun back and rests in its season.
- **Visual change:**
  - Major: the wide yellow abdominal bands become broad, polished plates that gather light, with fine brass lines.
  - Secondary: the scepter's crystal gains a second ring of gold claws; the antennae grow longer.
- **Kit change:** Skill 3 *Surtension*: it lets the whole day's stored sun go in one wide flash that leaves everything near it weakened.

## Model (approved: nadir/tripo_export/capacitom/)
Described from the views in `nadir/tripo_export/capacitom/` (front, back, both sides, pose, wings, scepter; checked 2026-11-15).

| Field | On the model |
|---|---|
| Emotional promise | A calm, elegant guardian who is not to be crossed |
| Silhouette | Tall and slender with a pinched waist; a long striped abdomen behind, ending in a gold point; a tall scepter held upright at its side |
| 3 species markers | Reddish-brown body with broad gold bands on the abdomen; long segmented antennae with gold tips; the narrow hornet waist |
| Emblematic organ or object | One separate scepter (`sceptre/`): an amber crystal held by gold claws, a brown shaft with gold rings, a pointed gold foot |
| Wings | Four translucent, gold-veined wings (`ailes.png`), two per side, laid flat along the back: an exception to "simple wings", like Lustratom |
| Personality gesture | Idle: stands straight, scepter grounded. Small gesture: tilts the head to track a cloud |
| Palette | Dominant reddish-brown / secondary gold and cream (chest, plates) / accent amber (eyes, crystal) |
| How the story explains it | The scepter is a Stoker hearth-scepter, and its crystal holds the stored afternoon. The gold plates are its own chitin, polished by the sun |
| DA decision (Hamza, 2026-11-21, D2) | The **four wings are kept** (an exception, like Lustratom). The hip plates and the heel-like feet stay, checked to read as chitin and not as a skirt or shoes |

## Skills (V8)
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Scepter Tap / Touche du sceptre (name proposed) | Lv 1 | A light touch of the scepter's crystal | 13 dmg, range 1–2, diagonals allowed, marks the cell |
| 1 | Chain Arc / Arc en chaîne | Lv 1 | A stored spark jumps from one foe to the next, three times | 3 hits of 7, range 1–3 |
| 2 | Paralysing Discharge / Décharge paralysante | Lv 10 · recharge 1 | The whole afternoon in one touch: the target stops | 17 dmg, range 1–3, Paralysis 1 |
| 3 | Surge / Surtension | Lv 20 (evolved) · recharge 1 | Everything it saved is spent in one wide flash | 17 dmg, cross area, range 1–3, Weak 2, +25 % vs Paralysis |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - The oriental hornet is most active at midday, and its digging tracks sunlight levels. Its yellow stripe contains xanthopterin; the cuticle *may* convert absorbed sunlight into a small electrical potential. Workers are the queen's daughters; colonies are seasonal: a mated queen founds a new nest each spring and the colony peaks in late summer or early autumn. Reddish-brown with broad yellow abdominal bands and yellow patches between the eyes; two pairs of wings. Source: Wikipedia, *Oriental hornet* (fetched 2026-11-01).
  - The "stores charge" idea is flavour only: the sunlight-to-electricity claim is a research hypothesis, so player-facing text should hedge ("some say").
  - Real lightning insects don't exist; lightning is the summer storm's voice.
- **Kit check vs V6 data:** matches (HP 100, MV 2). Old sheet's proposed names "Stilling Charge" and "Overcharge" are replaced by the team's V6 names (Décharge paralysante, Surtension). Note Indratom's passive is also called Surtension in the data: possible name clash, to flag to the team.
- **Synergy hints (Phase 3):** paralysis and mana refund for chain-combo decks; sets up Fulgitom's strikes; Indratom's bolts then Capacitom's chain.
- **Fragment ideas (Phase 5):**
  - Tome entry (L1): "Stands in the noon sun on purpose. Says the quiet is stored in it."
  - Card flavor (L2): "The afternoon is long. It is always long."
- **Open questions:** should Capacitom react to the Lightning Hornet monsters in the Prairie (a cutscene or Tome line)?

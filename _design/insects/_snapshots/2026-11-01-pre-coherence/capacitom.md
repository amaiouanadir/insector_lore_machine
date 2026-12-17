# Capacitom → Capacitomex

_LIGHTNING · Controller · The Stokers · Summer · Real species: oriental hornet (*Vespa orientalis*) · Model: TO GUIDE_
<!-- model: guide -->

> **Verb:** stores the storm, releases it as paralysis.
> **Pitch:** a hornet that drinks sunlight and gives it back as lightning.

## Story
- **Personality (3 words):** patient, watchful, precise.
- **Who they are (≤80 words):** the quiet one at the edge of the camp, facing the sun at midday while the others hide from the heat. Capacitom keeps still and "charges", and
  when something threatens the road, it lifts its spear and the afternoon answers. The Stokers trust it with the delicate work: stopping fights before they start.
  It speaks rarely and never raises its voice.
- **Motive:** to keep the peace by being strong enough that nobody tests it. **Fear:** a charge it cannot set down.
- **Relationships:**
  - **Fulgitom:** a friend Capacitom looks after; it keeps the lone locust's tools charged.
  - **The Lightning Hornet and Lightning Wasp:** the Storm Lord's outriders. They are its kin, and it does not talk about them.
  - **Pyrotom and Coccimage:** its camp-mates; it dims their fires when they flare too high.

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
  - Secondary: the spear's head gains a second, mirrored prong; the antennae grow longer.
- **Kit change:** SA3 *Surtension*: it lets the whole day's stored sun go in one wide flash that leaves everything near it weakened.

## Modelling brief (for the art team)
Model = TO GUIDE (DA v0.3). **Note:** the old in-game model of Capacitom is not DA-compliant; a new model will be made from this brief. Do not reuse the old one as reference.
| Field | Proposal |
|---|---|
| Emotional promise | Calm guardian who is not to be crossed |
| Silhouette | Slim with a pinched waist; broad, pointed abdomen; one long spear held upright |
| 3 species markers | Reddish-brown thorax with broad yellow abdominal bands; yellow patches between the eyes; a narrow waist |
| Emblematic organ or object | One separate lightning-rod spear (compact, rigid); the yellow bands are the focal organ |
| Personality gesture | Idle: stands facing the sun, spear grounded. Small gesture: tilts the head to track a cloud |
| Palette | Reddish-brown / warm yellow / indigo-brass lightning accent |
| Evolution promise | Faint brass lines already crossing the base form's yellow bands |
| Closest approved model | **Indratom** (same faction and element) for the glossy black-and-gold finish and the lightning glow; **Jabatom** for scale. Slim build like Sillatom, with a separate held tool (as Sillatom's blade) |

**Anatomy lock**
| Field | Base | Evolved |
|---|---|---|
| Body type | Biped | Biped |
| Arms / legs | 2 / 2 | 2 / 2 |
| Antennae | 2, medium, slightly bent | 2, longer, slightly bent |
| Wings | 1 per side: narrow, simple, folded along the back (the real hornet has two pairs; one simplified wing per side for rigging) | 1 per side, same |
| Abdomen | Rear, pointed, yellow-banded | Rear, same, polished plates |
| Weapon or tool (separate) | Lightning-rod spear, single head | Spear with a mirrored second prong |
| Specific don'ts | No mouth, no mandibles; no stinger used as a tail weapon; no bands that differ left to right; no cape-like wings | No extra limbs; no cape-like wings |

**Views to deliver** (same as `tripo_export/`): front (avant), back (dos), left (gauche), right (droite), plus the spear alone.

All forms follow the DA rules: no mouth, smile or mandibles; no clothing or pseudo-clothing; perfect left/right symmetry; simple wings.

## Attacks
Current mechanics are kept. Attack names the team already gave in V6 are kept; generic names ("Attaque de base") get a proposal.
Any mechanical change is marked **[PROPOSAL]** with its reason. No numbers change (balance is Phase 4).

| Slot | Current (data) | Name (EN / FR) | In the story | Mechanic |
|---|---|---|---|---|
| Basic | Attaque de base (10 dmg) | Spear Tap / Touche de lance (name proposed) | A light touch of the spear's point | Range 1–2, diagonal allowed |
| SA1 | Arc en chaîne (6 dmg) | Chain Arc / Arc en chaîne | A stored spark jumps from one foe to the next, three times | Free target, range 1–3, 3 hits |
| SA2 | Décharge paralysante (14 dmg) | Paralysing Discharge / Décharge paralysante | The whole afternoon in one touch: the target stops | Free target, range 1–3, Paralysis (1 turn) |
| SA3 (evolved) | Surtension (20 dmg) | Surge / Surtension | Everything it saved is spent in one wide flash | Area, range 1–3, Weak (2 turns) |
| Passive | Dynamo | Dynamo / Dynamo | Sunlight stored, shared with the team | When it paralyses an enemy, the team gains 1 mana (once per turn, never above the crystals) |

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

# Lignotom → Lignotomex

_PLANT · Tank · The Deep · Spring · Real species: European stag beetle (*Lucanus cervus*) · Model: DONE (2026-11)_
<!-- model: done -->

> **Verb:** shields allies, then pins the enemy.
> **Pitch:** the old wrestler of the Tournaments, raised for years in dead wood.

## Story
- **Personality (3 words):** gruff, fair, weathered.
- **Who they are (≤80 words):** a big, slow, honourable wrestler with a pair of branching antlers on its brow. Lignotom spent years as a grub in
  the heart of a rotting log, and it still smells faintly of old oak. In the Tournaments it stood in the ring and threw challengers over the
  edge, never harming them. It shields the weak first, always, and then deals with whoever is behind them. It lectures the young about the rules.
- **Motive:** keep the ring fair and the weak covered. **Fear:** a match with no rules; a log with nothing left alive in it.
- **Relationships:**
  - **Indratom:** a golden cousin of its line, taken by the Stokers to the Furnace. Lignotom wears the oak, Indratom wears the storm: two stag beetles, one old ring. They are rivals who each know the other's throws, and Lignotom has never stopped hoping for a rematch with rules.
  - **Arenatom:** its Tournament rival and friend; the two share a long, silent respect.
  - **Geotom:** the other Deep guardian; Lignotom shields the line Geotom holds.

## Hidden truth (secret: never shown to players directly)
Lignotom's line were the champions of the old Tournaments. When the Tournaments turned into wars, its colony fed it Guest honey to make it bigger for the ring.
It grew huge, but only a handful of its brood ever came out of the log. The golden ones of its line were taken by the Stokers to the Furnace,
and the Furnace's honey turned them gold. Lignotom's shield is thick because it does not want anyone to lose again. It teaches the young the rules of
the ring precisely because the ring was the last thing the Guests could not buy.

## Evolution: Lignotomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* years of growth squeezed into a season. Lignotomex is huge, brittle and rootless, like a tree grown in a week.
  - *After the Turning:* the full patience of the wood. It waits out the winter in its chamber and rises from the log in spring, at the right size.
- **Visual change** (from the base model):
  - Major: the brow antlers grow into a broad, many-tined crown of horns, a ring-thrower's fork.
  - Secondary: a wider thorax with layered bark-like plates; broader forearms.
- **Kit change:** Skill 3 *Prison de ronces* (Bramble Prison): it pins the enemy down with a cage of thorn and root; the match is over.

## Model (approved: nadir/tripo_export/lignotom/)
Described from the team's integration notes (commits 7a27b18c, f4f87c5b, 355cf175); **checked on all views** in `nadir/tripo_export/` (front 2026-11-07; back, sides and accessories 2026-11-08).

| Field | On the model |
|---|---|
| Silhouette | Humanoid bark colossus |
| Species markers | Large horns curving up from the head; moss on the shoulders; a green gem on the chest; chestnut and bark plates |
| Emblematic organ or object | Shield: **not in `nadir/tripo_export/lignotom/`** (no shield on any view, no accessory file). To ask Hamza |
| Palette | Chestnut and bark brown with moss green; one green gem: close to the brief, which asked for no glow |
| Signature effect | *Coup de bouclier*, *Prison de ronces*, protective bark |
| Against the brief | Heavy build and horns match. The horns are large and curved upward, not the brief's short forward fork: the contrast with Indratom rests on the colour and the heavy build. The back is covered with layered bark plates down to the knees; they read as its own plates (moss on the shoulders and knees) |

Replaces the old six-legged stag beetle. "Not Indratom" contrast (old brief: low, matte, short forked horns): the views show tall curved horns and an upright stance; matte finish and colour keep it apart.

The evolved form borrows the base model (`model_from` in the data); no separate evolved model yet.

## Skills (V8)
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Antler Shove / Poussée de ramure **[proposed name]** | Lv 1 | A braced shoulder-and-horn shove | 13 dmg, melee, diagonals allowed, marks the cell |
| 1 | Protective Bark / Écorce protectrice | Lv 1 | Wraps an ally in a layer of bark | Range 0–3, shield 30 |
| 2 | Plant Rampart / Rempart végétal | Lv 10 · recharge 1 | A wall of leaf and bough rises over the team | Cross area, range 0–3, shield 20 |
| 3 | Bramble Prison / Prison de ronces | Lv 20 (evolved) · recharge 1 | The final hold of the ring: pinned, helpless | 13 dmg, melee, diagonals allowed, Stun 1 |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Larvae feed on rotting wood and take 3 to 7 years to pupate (Wikipedia *Lucanus cervus*).
  - Males use their antler-like enlarged mandibles to fight rivals, trying to throw the opponent off the log or branch; these are too weak to do harm (same).
  - Adults live a few weeks and drink sap, nectar and fallen fruit (same).
  - Adults fly slowly and clumsily at dusk (same): not used (0 wings).
  - Colour "black with reddish elytra" per the same source.
  - Indratom's species (golden stag beetle, *Lamprima aurata*) is also a stag beetle (Lucanidae, Wikipedia): the kinship is plausible; the "Lignotom's line were taken to the Furnace" link is lore only, a hypothesis.
- **Synergy hints (Phase 3):** shield family with Geotom; Poussée + Stun pin with Termitom walls; Tournament-themed cards; a possible Lignotom vs Indratom PvP/PvE rematch fragment.
- **Fragment ideas (Phase 5):**
  - Tome entry (L2): "Seven years in the dark of one log. Three weeks of light. It says it was enough."
  - Card flavor (L1): "Nobody falls out of the ring on my watch." (39 chars)
- **Open questions:** the "honey-fed champion" backstory vs. real biology (grubs eat wood): keep as lore only. Should a Tournament-era cameo fragment exist in the Desert grounds? Does the Indratom team want the cousin link (Indratom's own sheet is not written yet)?

# Lore craft — Souls-style fragments, roguelite delivery, Hollow Knight differentiation

_2026-10-25 · researcher-lore (Sonnet) · [task 006](../tasks/2026-10-25-006-pve-design-phase0.md)_

> ⚠️ **Source quality:** web searches returned little; this is mostly model knowledge. The techniques are well established.
> The length limits are rules of thumb. Confidence: medium.

## Core rule
Every fragment is (a) meaningful on its own, (b) consistent with a hidden canon, and (c) tied to a game object.

## FromSoftware techniques
- **Item as archive:** a 2–3 line description implies an owner and their fate.
- **Aftermath staging:** show the result, not the event.
- **Enemy placement as narrative:** who guards what, and who hides.
- **Architecture as history:** spaces that were repurposed or collapsed.
- **Boss as tragedy:** the boss is a victim or a keeper, and the fight is a grief ritual.
- **Unreliable narrators:** texts contradict each other on purpose.
- **Short NPC arcs:** 3–4 missable steps that end in despair.
- **Deliberate gaps:** the community fills them in.

## Roguelite delivery (short sessions)
- **Examples:**
  - Hades gates story by run count and context.
  - Slay the Spire puts its story in event and relic text.
  - Darkest Dungeon's narrator lines reward repetition.
  - Inscryption reveals its story through a meta layer.
- **Rules:**
  - 1 fragment per object, readable in 5 seconds.
  - Never lock lore behind a long run.
  - Unlock by **discovery, not by winning**.
  - Show a "new entry" marker.
  - The **bestiary is the lore archive**.

## Why "bright surface, hidden tragedy" reveals land
References: Undertale, Ori, Made in Abyss, Pikmin, Bugsnax, Inscryption.
- The early cheerfulness is sincere.
- Clues are present from the start but read as quirks.
- **The player is complicit through a mechanic they enjoyed.**
- The reveal changes the meaning of familiar things (cards, captures), not new ones.

## Hollow Knight
**Its pillars:**
- a dead, descending bug kingdom;
- Infection, a plague of light and dreams;
- the Pale King's crime of making vessels;
- a forgotten light god (the Radiance);
- a hollow, empty hero;
- themes of sacrifice, abandonment and duty.

**Avoid:**
- a plague or infection as the central corruption;
- a noble king with a secret sin;
- a hollow protagonist;
- "ruined bug civilization" as the whole setting;
- a forgotten light or dream god as the final villain;
- vessel or sacrificial-child imagery, and a pale and orange-light palette.

**Directions it never used:**
1. **Collection as the crime:** the player's capturing causes the tragedy.
2. **A seasonal or ecological cycle:** 4 regions as 4 stages of one loop of life and death.
3. **Inherited memory:** the bestiary as a record of extinction.
4. **Cultivation gone wrong:** domestication, breeding, a gift turned into a cage.
5. **Ghosts of earlier collectors or naturalists.**
6. **Metamorphosis as a dead end:** transformation as loss.

## Production rules
- **Two layers:** the hidden canon (private) and the revealed fragments.
- **Fragment registry:** ID, region, carrier, EN, FR, the canon fact it points to, reliability (true / partial / false by narrator), unlock condition, status.
- **Consistency:** each fragment implies one canon fact. No fragment states the canon outright. Only deliberate contradictions are allowed.
- **Length:**
  - card flavor ≤80–100 characters, 1 sentence;
  - relic ≤140 characters, 1–2 lines;
  - event ≤3 short paragraphs;
  - bestiary 2–3 lines.
- **EN/FR:**
  - French runs 15–25% longer;
  - translate from intent, not word for word;
  - few puns;
  - lock a glossary of proper nouns;
  - keep one voice and tense throughout.

## Top 5 recommendations
1. Anchor the tragedy in **capture and collection**, so the player's hobby becomes the reveal.
2. Write the canon first; every fragment is a one-line proof of it.
3. Each region has its own tragedy, plus a shared thread visible only across regions.
4. The bestiary is the main lore channel, unlocked by discovery.
5. Keep the fragment registry with EN/FR and length limits from day one.

## Sources
Kasavin / Hades: Game Developer article + GDC podcast ep. 16; davideaversa.it Hades case study; Windows Central on roguelike repetition; University of Malta piece on FromSoftware lore through items.

"""Extract a compact current-state table of insects, monsters and cards into Markdown."""
import json
import sys
from pathlib import Path

root = Path(sys.argv[1])
out = Path(sys.argv[2])


def load(rel):
    return json.loads((root / rel).read_text(encoding="utf-8"))


def attack(a):
    if not a:
        return ""
    bits = [a.get("display_name", "?"), f"{a.get('damage', '-')}dmg"]
    rmin, rmax = a.get("range_min"), a.get("range_max")
    if rmax is not None:
        bits.append(f"r{rmin}-{rmax}" if rmin != rmax else f"r{rmax}")
    if a.get("physical_effect_type"):
        bits.append(f"{a['physical_effect_type']}{a.get('physical_effect_distance', '')}")
    for s in a.get("status_effects", []) or []:
        bits.append(s.get("id", "?"))
    if a.get("area") or a.get("aoe") or a.get("shape"):
        bits.append("AoE")
    return " ".join(str(b) for b in bits)


def cell(s):
    return str(s).replace("|", "/").replace("\n", " ")


lines = ["# Current state — insects, monsters, cards", "",
         "_Generated from `balance/*.json` on `main` @ 56598d9. Data snapshot for design work; not authoritative._", ""]

R = load("balance/insectors_v1.json")["insectors"]
lines += ["## Insects (base → evolved)", "",
          "| # | Name / Evolved | Title | Elem | Role | Size | HP/MV | Basic | Specials | Passive |",
          "|---|---|---|---|---|---|---|---|---|---|"]
by_id = {e["id"]: e for e in R}
n = 0
for e in R:
    if e["id"].endswith("_ex"):
        continue
    n += 1
    ex = by_id.get(e.get("evolved_form_id") or e["id"] + "_ex")
    name = e["name"] + (f" → {ex['name']}" if ex else "")
    p = e.get("passive") or {}
    passive = f"**{p.get('name', '')}**: {p.get('description', '')}" if p else ""
    specials = "<br>".join(attack(s) for s in e.get("specials", []))
    st = e.get("stats", {})
    lines.append(f"| {n} | {cell(name)} | {cell(e.get('title', ''))} | {e['element']} | {e['role']} | {e.get('size_class', '')} "
                 f"| {st.get('max_hp')}/{st.get('move')} | {cell(attack(e.get('basic')))} | {cell(specials)} | {cell(passive)} |")

M = load("balance/pve_monsters.json")["monsters"]
lines += ["", "## PvE monsters", "",
          "| Id | Name | Title | Elem | Role | HP/MV | Attacks | Other flags |", "|---|---|---|---|---|---|---|---|"]
for m in M:
    atks = "<br>".join([attack(m.get("basic"))] + [attack(s) for s in m.get("specials", [])])
    flags = ", ".join(f"{k}={m[k]}" for k in m if k in ("boss", "elite", "tier", "kind", "act", "hazard"))
    if m.get("phases"):
        flags = ", ".join(filter(None, [flags, "phases: " + " / ".join(f"{p.get('name')} (<{p.get('below_hp_fraction')})" for p in m["phases"])]))
    st = m.get("stats", {})
    lines.append(f"| {m['id']} | {cell(m.get('name', ''))} | {cell(m.get('title', ''))} | {m.get('element', '')} | {m.get('role', '')} "
                 f"| {st.get('max_hp')}/{st.get('move')} | {cell(atks)} | {cell(flags)} |")

C = load("balance/cards_v1.json")
cards = list(C["cards"].values()) if isinstance(C["cards"], dict) else C["cards"]
pools = {k: set(C.get(k, []) if isinstance(C.get(k), list) else []) for k in ("pvp_pool", "pve_extra_pool", "pve_starter_deck")}
lines += ["", f"## Cards ({len(cards)})", "", "| Id | Name | Cost | Rarity | Theme | Effect | Pools |", "|---|---|---|---|---|---|---|"]
for c in cards:
    cid = c.get("id", "?")
    in_pools = ", ".join(k for k, v in pools.items() if cid in v)
    desc = c.get("description") or c.get("text") or c.get("effect_text") or ""
    lines.append(f"| {cid} | {cell(c.get('name', ''))} | {c.get('cost', c.get('mana', ''))} | {c.get('rarity', '')} "
                 f"| {c.get('theme', '')} | {cell(desc)[:160]} | {in_pools} |")

out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"insects={n} monsters={len(M)} cards={len(cards)} -> {out}")

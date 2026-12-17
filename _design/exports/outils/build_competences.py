"""Build the skills document: competences/competences-fr.md -> Insector_Competences_v<version>_FR.pdf.

Generates the Markdown skeleton from the FR insect sheets (one page per insectom), unless the
Markdown already exists (then it is kept: it is the working document). Use --reset to regenerate it.

Usage: python build_competences.py <version> [--reset]
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[3]
VERSION = sys.argv[1]
RESET = "--reset" in sys.argv
DIR = ROOT / "_design/exports/competences"
MD = DIR / "competences-fr.md"
PDF = DIR / f"Insector_Competences_v{VERSION}_FR.pdf"
PY = "C:/Users/nadir/anaconda3/envs/insector/python.exe"  # has reportlab
SHEETS = ROOT / "_design/insects/fr"

DATA = json.loads((ROOT / "balance/insectors_v1.json").read_text(encoding="utf-8"))
NATIVE = {i["name"]: i for i in DATA["insectors"] if not i["id"].endswith("_ex")}

# Validated base-attack names (skill 0), FR / EN.
BASE = {
    "Aerotom": ("Estoc ailé", "Wingbeat Thrust"), "Arenatom": ("Coup de pince", "Pincer Snap"),
    "Bombardotom": ("Bouffée de vapeur", "Steam Puff"), "Bullatom": ("Éclaboussure", "Splash"),
    "Capacitom": ("Étincelle d'ambre", "Amber Spark"), "Cindertom": ("Pichenette de braise", "Ember Flick"),
    "Cryotom": ("Trait de soie", "Silk Flick"), "Frimatom": ("Claquement de cymbale", "Tymbal Click"),
    "Fulgitom": ("Entaille du croissant", "Crescent Cut"), "Geotom": ("Choc de la boule", "Ball Bump"),
    "Givrotom": ("Coup de poil", "Bristle Flick"), "Herbatom": ("Coup de rostre", "Snout Knock"),
    "Indratom": ("Coup de corne", "Horn Strike"), "Lignotom": ("Coup de ramure", "Antler Knock"),
    "Lustratom": ("Touche du roseau", "Reed Tap"), "Noctutom": ("Poudre d'aile", "Dust Flick"),
    "Pyrotom": ("Coup de gantelet", "Gauntlet Jab"), "Spinotom": ("Coup d'épine", "Thorn Strike"),
    "Tectotom": ("Coup de pelle", "Shovel Jab"), "Termitom": ("Coup de terre", "Earth Rap"),
}
UNLOCK = ["Niv. 1", "Niv. 1", "Niv. 10", "Niv. 20"]
TODO = "*à définir*"


def sheet_info(path):
    t = path.read_text(encoding="utf-8")
    t = re.sub(r"<!-- internal -->.*", "", t, flags=re.S)
    name = re.search(r"^# (.+)$", t, re.M).group(1).strip()
    head = re.search(r"^_(.+)_$", t, re.M).group(1)
    parts = [p.strip() for p in head.split("·")]
    elem, role, faction, season = parts[:4]
    species = next((p.split(":", 1)[1].strip() for p in parts if p.startswith("Espèce réelle")), "")

    def grab(label):
        m = re.search(rf"\*\*{label}[^*]*:\*\*\s*(.+)", t)
        return m.group(1).strip() if m else ""
    return dict(name=name, elem=elem.capitalize(), role=role, faction=faction, season=season, species=species,
                verb=grab("Verbe"), traits=grab("Personnalité"), motive=grab("Motivation"))


def base_name(name):
    if name in BASE:
        fr, en = BASE[name]
        return f"**{fr}** / {en}"
    skills = NATIVE.get(name, {}).get("skills") or []
    return f"**{skills[0]['display_name']}**" if skills and skills[0].get("display_name") else TODO


def stats(name):
    st = NATIVE.get(name, {}).get("stats") or {}
    return f"PV {st.get('max_hp', '?')} · PM {st.get('move', '?')}"


def page(info):
    n = info["name"]
    out = [f"## {n}", "",
           f"_{info['elem']} · {info['role']} · {info['faction']} · {info['season']} · {info['species']} · {stats(n)}_", "",
           f"> **Verbe :** {info['verb']}",
           f"> **Personnalité :** {info['traits']}"]
    if info["motive"]:
        out.append(f"> **Motivation :** {info['motive']}")
    out += ["", "| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |", "|---|---|---|---|"]
    for k in range(4):
        nm = base_name(n) if k == 0 else TODO
        out.append(f"| {k} | {nm} | {UNLOCK[k]} · {TODO if k >= 2 else '—'} | {TODO} |")
    out += ["", "| # | Type · portée · zone | Dégâts / effet chiffré | Description |", "|---|---|---|---|"]
    for k in range(4):
        out.append(f"| {k} | {TODO} | {TODO} | {TODO} |")
    out += ["", "**Ce que le kit doit faire sentir :** " + TODO, "", "<!-- pagebreak -->", ""]
    return out


def intro():
    st = DATA["status_definitions"]
    names = ", ".join(v["display_name"] for v in st.values())
    return [
        "# Insector — Compétences", "",
        "_Un kit de 4 compétences par insectom, construit à partir de sa personnalité et du lore_", "",
        "## Principe",
        "- **Chaque kit part de l'insectom :** sa biologie réelle, sa personnalité et son verbe donnent le geste ; le geste donne la mécanique.",
        "- **Une page par insectom.** On écrit le nom, le geste dans l'histoire, puis les chiffres exacts.",
        "- **Les noms des attaques de base sont arrêtés.** Tout le reste est à construire.", "",
        "## Les règles communes",
        "- **4 compétences :** 0 et 1 au niveau 1, 2 au niveau 10, 3 au niveau 20. Pas de mana, pas de passif, pas d'évolution.",
        "- **Pas de diagonales**, ni pour le déplacement ni pour les attaques. Les portées se comptent en cases orthogonales ;"
        " pousser, tirer et charger se font en ligne droite. Les PM et le placement comptent davantage.",
        "- **Dégâts au niveau 1**, augmentés par paliers aux niveaux 10, 20 et 30.", "",
        "## Ce que chaque compétence doit préciser",
        "- **Nom** FR / EN, et le geste **dans l'histoire**.",
        "- **Type :** corps à corps, distance, ou sans dégâts (soin, soutien, contrôle).",
        "- **Portée** min et max, **cible** (ennemi, allié, soi, case), **forme de zone** (case, ligne, croix, T…).",
        "- **Dégâts exacts**, ou à défaut **l'effet chiffré** (statut et durée, distance de poussée, bouclier…).",
        "- **Recharge** pour les compétences 2 et 3, et une **description** libre pour le joueur.", "",
        "## La boîte à outils du jeu",
        f"- **Statuts :** {names}.",
        "- **Mouvements forcés :** pousser, tirer, charger, Dispersion.",
        "- **Autres effets :** garde, bouclier, provocation, marques, murs, échange de place, coups multiples, vol de vie.", "",
        "<!-- pagebreak -->", "",
    ]


def main():
    DIR.mkdir(parents=True, exist_ok=True)
    if RESET or not MD.exists():
        infos = sorted((sheet_info(p) for p in SHEETS.glob("*.md")), key=lambda x: x["name"])
        lines = intro()
        for info in infos:
            lines += page(info)
        while lines and lines[-1] in ("", "<!-- pagebreak -->"):
            lines.pop()
        MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"md: {len(infos)} insectoms")
    tool = ROOT / "_design/exports/outils/md2pdf.py"
    subprocess.run([PY, "-I", str(tool), str(MD), str(PDF), f"Insector — Compétences v{VERSION}"], check=True)
    print("pdf:", PDF.name)


if __name__ == "__main__":
    main()

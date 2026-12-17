"""Fills exports/_pour-equipe/ with the latest version of every PDF or Excel file worth sending to the team.
Usage: python -I collect_equipe.py   (rerun after any rebuild)"""
import re, shutil
from pathlib import Path

x = Path(__file__).parent.parent
out = x / "_pour-equipe"
out.mkdir(exist_ok=True)
for f in out.iterdir():
    if f.suffix.lower() in (".pdf", ".xlsx"): f.unlink()

def latest(folder, pattern):
    files = sorted(folder.glob(pattern), key=lambda p: [int(n) for n in re.findall(r"\d+", p.stem)])
    return files[-1] if files else None

picks = [latest(x / "revues", "Insector_Revue_Equipe_v*_FR.pdf"), latest(x / "briefs-da", "Insector_Briefs_DA_v*_FR.pdf"),
         x / "fiches" / "Insector_Fiches_Insectes_FR.pdf", x / "lore" / "Insector_Proposition_Lore_FR.pdf",
         x / "questionnaires" / "Insector_Questions_v1.xlsx", latest(x / "recit", "Ambersong_Le_Long_Ete_v*_FR.pdf")]
for p in picks:
    if p and p.exists():
        shutil.copy2(p, out / p.name); print("copied", p.relative_to(x))

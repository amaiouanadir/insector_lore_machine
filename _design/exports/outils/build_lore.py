"""Builds the team's lore export from the French bible: drops the <!-- internal --> blocks, writes lore/lore-proposal-fr.md and its PDF.
Usage: python -I build_lore.py"""
import re, subprocess, sys
from pathlib import Path

here = Path(__file__).parent
bible = here.parent.parent / "01-lore-bible.md"
text = bible.read_text(encoding="utf-8")
text = re.sub(r"<!-- internal -->.*?<!-- /internal -->\n?", "", text, flags=re.S)
text = text.replace("# Ambersong — Bible du lore (canon caché)", "# Ambersong — Proposition de lore", 1)
md = here.parent / "lore" / "lore-proposal-fr.md"
md.write_text(re.sub(r"\n{3,}", "\n\n", text).rstrip() + "\n", encoding="utf-8")
subprocess.run([sys.executable, "-I", str(here / "md2pdf.py"), str(md), str(here.parent / "lore" / "Insector_Proposition_Lore_FR.pdf"), "Ambersong — Proposition de lore"], check=True)

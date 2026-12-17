"""Combine the insect sheets into one export Markdown + PDF.

Usage: python build_sheets.py en|fr
Reads insects/<name>.md (en) or insects/fr/<name>.md (fr), cuts the internal notes, boxes the hidden truth,
prepends exports/fiches/insect-sheets-cover-<lang>.md and renders with md2pdf.py.
"""
import subprocess
import sys
from pathlib import Path

ORDER = ["pyrotom", "jabatom", "cindertom", "bombardotom", "fulgitom", "capacitom", "indratom",
         "geotom", "tectotom", "arenatom", "termitom", "lignotom",
         "bullatom", "pelagotom", "sillatom", "lustratom", "herbatom", "spinotom", "phyllatom",
         "frimatom", "cryotom", "givrotom", "aerotom", "noctutom", "vespatom", "filatom", "sanguitom"]
FOLDER = {"spinotom": "spinatom"}  # nadir/tripo_export folder names that differ
STAMP = {"en": {"done": ("MODEL DONE", "Approved views: nadir/tripo_export/{}/"),
                "guide": ("MODEL TO GUIDE", "No approved model yet: see the modelling brief")},
         "fr": {"done": ("MODÈLE FAIT", "Vues approuvées : nadir/tripo_export/{}/"),
                "guide": ("MODÈLE À GUIDER", "Pas encore de modèle approuvé : voir le brief de modélisation")}}
SECRET = {"en": "## Hidden truth", "fr": "## Vérité cachée"}
FOOTER = {"en": "Insector — Insect sheets (proposal)", "fr": "Insector — Fiches des insectes (proposition)"}
PDF = {"en": "Insector_Insect_Sheets_EN.pdf", "fr": "Insector_Fiches_Insectes_FR.pdf"}

lang = sys.argv[1] if len(sys.argv) > 1 else "fr"
if lang != "fr": sys.exit("English sheets are archived since 2026-11-22 (_design/_archives/2026-11-22-anglais/): French only")
here = Path(__file__).parent
src_dir = here.parent.parent / "insects" / ("fr" if lang == "fr" else "")


def clean(text, name):
    text = text.split("<!-- internal -->")[0].rstrip()
    out, in_secret = [], False
    for line in text.split("\n"):
        if line.strip() in ("<!-- model: done -->", "<!-- model: guide -->"):
            kind = line.strip()[len("<!-- model: "):-len(" -->")]
            label, caption = STAMP[lang][kind]
            img = here.parent / "models" / f"{name}.jpg"
            pic = img.as_posix() if kind == "done" and img.exists() else ""
            out.append(f"<!-- stamp|{kind}|{label}|{caption.format(FOLDER.get(name, name))}|{pic} -->")
            continue
        if line.startswith("## "):
            in_secret = line.startswith(SECRET[lang])
            out.append(line)
            continue
        out.append("> " + line if in_secret and line.strip() else line)
    return "\n".join(out)


parts = [(here.parent / "fiches" / f"insect-sheets-cover-{lang}.md").read_text(encoding="utf-8").rstrip()]
for name in ORDER:
    f = src_dir / f"{name}.md"
    if not f.exists():
        print(f"missing: {f}")
        continue
    parts.append(clean(f.read_text(encoding="utf-8"), name))
md = here.parent / "fiches" / f"insect-sheets-{lang}.md"
md.write_text("\n\n<!-- pagebreak -->\n\n".join(parts) + "\n", encoding="utf-8")
subprocess.run([sys.executable, "-I", str(here / "md2pdf.py"), str(md), str(here.parent / "fiches" / PDF[lang]), FOOTER[lang]], check=True)

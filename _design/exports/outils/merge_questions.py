"""Merges the answered copies of Insector_Questions_v1.xlsx into one synthesis workbook.
Usage: python merge_questions.py <folder with the answered .xlsx files> [output.xlsx]"""
import sys
from collections import Counter
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

src = Path(sys.argv[1])
out = Path(sys.argv[2]) if len(sys.argv) > 2 else src / "Insector_Questions_v1_Synthese.xlsx"
people, answers, questions = [], {}, []  # answers[(qid, person)] = (answer, comment)
for f in sorted(src.glob("*.xlsx")):
    if f.resolve() == out.resolve() or f.name.startswith("~$"): continue
    wb = load_workbook(f, data_only=True)
    who = (wb["Mode d'emploi"]["A5"].value or "").replace("Ton nom :", "").strip() or f.stem
    people.append(who)
    for ws in wb.worksheets:
        if ws.title in ("Mode d'emploi", "_ids"): continue
        for row in ws.iter_rows(min_row=2, values_only=True):
            qid, q, ctx, default, ans, com, where = (list(row) + [None] * 7)[:7]
            if not qid: continue
            if (ws.title, qid, q, default) not in questions: questions.append((ws.title, qid, q, default))
            answers[(qid, who)] = (ans or "", com or "")

wb = Workbook(); ws = wb.active; ws.title = "Synthèse"
head = ["Thème", "N°", "Question", "Proposition par défaut", "Bilan"] + [h for p in people for h in (p, f"{p} : commentaire")]
ws.append(head)
for c in ws[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="3B2F2A")
for theme, qid, q, default in questions:
    got = [answers.get((qid, p), ("", "")) for p in people]
    tally = Counter(a for a, _ in got if a)
    ws.append([theme, qid, q, default, " · ".join(f"{k} {v}" for k, v in tally.most_common()) or "pas de réponse"]
              + [x for a in got for x in a])
for col, w in zip("ABCDE", (18, 6, 40, 40, 26)): ws.column_dimensions[col].width = w
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
ws.freeze_panes = "F2"
wb.save(out)
print(out.name, len(people), "people,", len(questions), "questions")

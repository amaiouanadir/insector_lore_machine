"""Render a simple Markdown document (headings, paragraphs, lists, tables) to an A4 PDF with reportlab."""
import re
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from reportlab.platypus.flowables import PageBreakIfNotEmpty
from reportlab.platypus import (HRFlowable, Image, KeepTogether, ListFlowable, ListItem, PageBreak, Paragraph,
                                SimpleDocTemplate, Spacer, Table, TableStyle)

src, dst, footer_label = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]

FONTS = "C:/Windows/Fonts/"
pdfmetrics.registerFont(TTFont("Body", FONTS + "arial.ttf"))
pdfmetrics.registerFont(TTFont("Body-Bold", FONTS + "arialbd.ttf"))
pdfmetrics.registerFont(TTFont("Body-Italic", FONTS + "ariali.ttf"))
pdfmetrics.registerFont(TTFont("Body-BoldItalic", FONTS + "arialbi.ttf"))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-Bold", italic="Body-Italic", boldItalic="Body-BoldItalic")

# Dark theme (team request 2026-11-25: dark pages are easier on the eyes)
PAGE_BG = colors.HexColor("#16181d")
INK = colors.HexColor("#e4e1d8")
ACCENT = colors.HexColor("#d9b45a")
MUTED = colors.HexColor("#9aa0a9")
RULE = colors.HexColor("#3a3f48")
HEAD_BG = colors.HexColor("#262a31")
QUOTE_BG = colors.HexColor("#1f2228")
QUOTE_RULE = colors.HexColor("#d9b45a")

base = ParagraphStyle("base", fontName="Body", fontSize=9.6, leading=13.4, textColor=INK, alignment=TA_LEFT, spaceAfter=5)
S = {
    "title": ParagraphStyle("title", parent=base, fontName="Body-Bold", fontSize=22, leading=27, textColor=ACCENT, spaceAfter=4),
    "subtitle": ParagraphStyle("subtitle", parent=base, fontName="Body-Italic", fontSize=10.5, textColor=MUTED, spaceAfter=10),
    "h2": ParagraphStyle("h2", parent=base, fontName="Body-Bold", fontSize=14, leading=18, textColor=ACCENT, spaceBefore=12, spaceAfter=6),
    "h3": ParagraphStyle("h3", parent=base, fontName="Body-Bold", fontSize=11.2, leading=15, textColor=INK, spaceBefore=8, spaceAfter=4),
    "p": base,
    "li": ParagraphStyle("li", parent=base, spaceAfter=2),
    "cell": ParagraphStyle("cell", parent=base, fontSize=8.4, leading=11, spaceAfter=0),
    "cellh": ParagraphStyle("cellh", parent=base, fontName="Body-Bold", fontSize=8.4, leading=11, spaceAfter=0),
}


def inline(text):
    text = text.replace("\u2011", "-").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", text)
    text = re.sub(r"(?<![\w])_(?!\s)(.+?)(?<!\s)_(?![\w])", r"<i>\1</i>", text)
    text = re.sub(r"`(.+?)`", r"\1", text)
    text = re.sub(r"\[(.+?)\]\((.+?)\)", r"\1", text)
    return text


def make_table(rows, width):
    header, body = rows[0], rows[1:]
    ncols = len(header)
    lengths = [max(len(r[i]) if i < len(r) else 0 for r in rows) for i in range(ncols)]
    weights = [min(max(l, 8), 90) for l in lengths]
    weights = [w * 1.3 if l <= 24 else w for w, l in zip(weights, lengths)]  # short columns (e.g. "oui · non · à revoir") stay on one line
    total = sum(weights)
    widths = [width * w / total for w in weights]
    # no column narrower than its longest word (e.g. "unité" in a short "Cible" column)
    need = [max(pdfmetrics.stringWidth(word, "Body-Bold", 8.4) for r in rows for word in (r[i] if i < len(r) else "").replace("*", "").split() or [""]) + 10
            for i in range(ncols)]
    for i in range(ncols):
        if widths[i] < need[i]:
            j = max(range(ncols), key=lambda k: widths[k] - need[k])
            gap = need[i] - widths[i]; widths[i] += gap; widths[j] -= gap
    data = [[Paragraph(inline(c), S["cellh"]) for c in header]]
    for r in body:
        r = r + [""] * (ncols - len(r))
        data.append([Paragraph(inline(c), S["cell"]) for c in r[:ncols]])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), HEAD_BG),
        ("LINEBELOW", (0, 0), (-1, 0), 0.8, ACCENT),
        ("LINEBELOW", (0, 1), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def make_list(items, ordered):
    """items: list of (text, children) where children is a list of texts."""
    flow = []
    for text, children in items:
        parts = [Paragraph(inline(text), S["li"])]
        if children:
            numbered = all(re.match(r"\d+\.\s", c) for c in children)
            sub = [ListItem(Paragraph(inline(re.sub(r"^\d+\.\s", "", c) if numbered else c), S["li"]), leftIndent=12) for c in children]
            parts.append(ListFlowable(sub, bulletType="1", bulletFontName="Body", bulletColor=INK, bulletFontSize=9, leftIndent=14) if numbered
                         else ListFlowable(sub, bulletType="bullet", start="◦", leftIndent=12, bulletFontName="Body", bulletColor=INK, bulletFontSize=9))
        flow.append(ListItem(parts, leftIndent=14))
    kw = dict(bulletType="1", bulletFontName="Body", bulletColor=INK, bulletFontSize=9.6) if ordered else dict(bulletType="bullet", start="•", bulletFontName="Body", bulletColor=INK)
    return ListFlowable(flow, leftIndent=14, **kw)


STAMP = {"done": colors.HexColor("#2f7d4a"), "guide": colors.HexColor("#c77a1e")}


def make_stamp(kind, label, caption, image=""):
    """Status badge (MODEL DONE / TO GUIDE), with the model's front view beside it when there is one."""
    badge = Table([[Paragraph(f'<font color="white"><b>{label}</b></font>', ParagraphStyle(
        "stamp", parent=base, fontSize=13, leading=16, spaceAfter=0))],
        [Paragraph(f'<font color="white">{inline(caption)}</font>', ParagraphStyle(
            "stampc", parent=base, fontSize=8, leading=10, spaceAfter=0))]], colWidths=[62 * mm], hAlign="LEFT")
    badge.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), STAMP[kind]),
        ("BOX", (0, 0), (-1, -1), 1.2, STAMP[kind]),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    if not image:
        return KeepTogether([badge, Spacer(1, 6)])
    iw, ih = ImageReader(image).getSize()
    h = 78 * mm
    pic = Image(image, width=h * iw / ih, height=h)
    t = Table([[badge, pic]], colWidths=[66 * mm, width - 66 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("ALIGN", (1, 0), (1, 0), "CENTER"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0), ("BOX", (1, 0), (1, 0), 0.4, RULE)]))
    return KeepTogether([t, Spacer(1, 8)])


lines = src.read_text(encoding="utf-8").split("\n")
story, width = [], A4[0] - 36 * mm
i = 0
para = []


def flush_para():
    global para
    if para:
        story.append(Paragraph(inline(" ".join(para)), S["p"]))
        para = []


while i < len(lines):
    line = lines[i]
    s = line.strip()
    if not s:
        flush_para(); i += 1; continue
    if s.startswith("# "):
        flush_para(); story.append(Paragraph(inline(s[2:]), S["title"])); i += 1
        if i + 1 < len(lines) and not lines[i].strip() and lines[i + 1].strip().startswith("_"):
            story.append(Paragraph(inline(lines[i + 1].strip().strip("_")), S["subtitle"])); i += 2
        continue
    if s.startswith("## "):
        flush_para(); story.append(Paragraph(inline(s[3:]), S["h2"])); i += 1; continue
    if s.startswith("### "):
        flush_para(); story.append(Paragraph(inline(s[4:]), S["h3"])); i += 1; continue
    if s == "<!-- pagebreak -->":
        flush_para(); story.append(PageBreakIfNotEmpty()); i += 1; continue
    if s.startswith("<!-- stamp|"):
        flush_para(); story.append(make_stamp(*s[len("<!-- stamp|"):-len("-->")].strip().split("|"))); i += 1; continue
    if s.startswith("<!-- photo|"):  # <!-- photo|path|height_mm --> : a centred picture
        flush_para()
        p_path, p_h = (s[len("<!-- photo|"):-len("-->")].strip().split("|") + ["60"])[:2]
        iw, ih = ImageReader(p_path).getSize()
        ph = float(p_h) * mm
        story.append(Image(p_path, width=ph * iw / ih, height=ph)); story.append(Spacer(1, 6)); i += 1; continue
    if s.startswith("<!--"):
        i += 1; continue
    if s.startswith(">"):
        flush_para(); quote = []
        while i < len(lines) and lines[i].strip().startswith(">"):
            quote.append(lines[i].strip()[1:].strip()); i += 1
        paras, cur = [], []
        for q in quote + [""]:
            if q.startswith("**") and cur:
                paras.append(" ".join(cur)); cur = []
            if q:
                cur.append(q)
            elif cur:
                paras.append(" ".join(cur)); cur = []
        box = Table([[Paragraph(inline(q), S["p"])] for q in paras], colWidths=[width], hAlign="LEFT")
        box.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), QUOTE_BG), ("LINEBEFORE", (0, 0), (0, -1), 2, QUOTE_RULE),
                                 ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                                 ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
        story.append(box); story.append(Spacer(1, 6)); continue
    if s == "---":
        flush_para(); story.append(HRFlowable(width="100%", thickness=0.6, color=RULE, spaceBefore=4, spaceAfter=6)); i += 1; continue
    if s.startswith("|"):
        flush_para(); rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                rows.append(cells)
            i += 1
        story.append(Spacer(1, 3)); story.append(make_table(rows, width)); story.append(Spacer(1, 7)); continue
    m = re.match(r"^(\d+)\.\s+(.*)", s) if not line.startswith(" ") else None
    if s.startswith("- ") or m:
        flush_para(); ordered = bool(m); items = []
        while i < len(lines):
            l = lines[i]; st = l.strip()
            mm_ = re.match(r"^(\d+)\.\s+(.*)", st)
            top = not l.startswith(" ")
            if top and ((not ordered and st.startswith("- ")) or (ordered and mm_)):
                items.append([st[2:] if not ordered else mm_.group(2), []])
            elif l.startswith("  ") and st.startswith("- ") and items:
                items[-1][1].append(st[2:])
            elif l.startswith("  ") and mm_ and items:
                items[-1][1].append(f"{mm_.group(1)}. {mm_.group(2)}")
            elif l.startswith("  ") and st and items:
                if items[-1][1]:
                    items[-1][1][-1] += " " + st
                else:
                    items[-1][0] += " " + st
            else:
                break
            i += 1
        story.append(make_list(items, ordered)); story.append(Spacer(1, 4)); continue
    para.append(s); i += 1
flush_para()


def decorate(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(PAGE_BG)
    canvas.rect(0, 0, A4[0], A4[1], stroke=0, fill=1)
    canvas.setFont("Body", 7.8)
    canvas.setFillColor(MUTED)
    canvas.drawString(18 * mm, 10 * mm, footer_label)
    canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, str(doc.page))
    canvas.restoreState()


doc = SimpleDocTemplate(str(dst), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
                        title=footer_label, author="Insector")
doc.build(story, onFirstPage=decorate, onLaterPages=decorate)
print(f"wrote {dst}")

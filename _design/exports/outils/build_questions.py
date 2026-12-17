"""Builds Insector_Questions_v1.xlsx: the same questions for everyone, one tab per theme, a dropdown answer and a free comment.
Run with a Python that has openpyxl (e.g. C:/Users/nadir/anaconda3/python.exe build_questions.py)."""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

HERE = Path(__file__).parent
OUT = HERE.parent / "questionnaires" / "Insector_Questions_v1.xlsx"
CHOICES = ["Oui, d'accord", "Non", "À revoir", "Sans avis"]

# (id, question, context, default proposal, where to read)
THEMES = {
    "Lore et monde": [
        ("L1", "Les cartes sont-elles des pages du Tome ?",
         "Le jeu montre maintenant le Tome : l'arène dessinée sur ses pages, la collection de cartes sur le pupitre du scribe, l'herbier des Insectors.",
         "Oui : c'est une vérité du lore, les cartes sont des pages écrites par les scribes d'avant.", "Lore v0.3, §6"),
        ("L2", "Le mana est-il de l'encre ?",
         "En V8, les compétences ne coûtent rien et seul le jeu de cartes coûte du mana. La collection dessine déjà le mana en gouttes d'encre.",
         "Oui : les insectes agissent d'eux-mêmes, le Scribe dépense de l'encre pour ouvrir une page.", "Lore v0.3, §6"),
        ("L3", "Les types de cartes lus comme des pages ?",
         "Technique = geste de maître, Tactique = ordre de terrain, Garde = protection, Catalyseur = page qui exige un ennemi déjà marqué, Pouvoir = page ouverte tout le combat. Les cartes malus = des taches sur les pages.",
         "Oui, comme proposé.", "Lore v0.3, §6"),
        ("L4", "Comment le lore explique-t-il qu'on ne soigne plus en combat ?",
         "En V8, aucune compétence ni carte ne soigne. Les PV reviennent au feu de camp, par les reliques, les potions, certains orbes et le vol de vie.",
         "« Le Tome garde les noms, pas les corps. » Seuls les cadeaux des Invités (reliques, potions) soignent en plein combat : un indice discret de la dépendance de la colonie.", "Lore v0.3, §6 (règles de run)"),
        ("L5", "Que sont les orbes dans le monde ?",
         "Les orbes remplacent les passifs : un par insecte, gardés pour de bon si la run est gagnée.",
         "Une perle d'ambre qui garde le trait d'un insecte d'autrefois. Elle n'est gardée que si la run est gagnée : « l'ambre doit prendre ». À peindre d'une teinte différente du miel des Invités.", "Lore v0.3, §6"),
        ("L6", "Trois champions et un Second, la Reine protégée par sa colonie : d'accord ?",
         "En V8, les équipes sont de 3 combattants + 1 réserve, et la Reine est protégée tant qu'un allié tient debout, où qu'il soit.",
         "Oui : c'est le vieux nombre des Tournois ; c'est la colonie entière qui protège la Reine.", "Lore v0.3, §9 et §10"),
        ("L7", "Les nouveaux « pourquoi » de la table des éléments (V5.5) ?",
         "La Glace bat la Foudre et le Vent, le Vent bat le Feu et la Plante, la Plante bat la Terre et l'Eau.",
         "Les orages meurent dans le froid ; le vent d'automne arrache les feuilles ; les racines boivent l'eau.", "Lore v0.3, §2"),
        ("L8", "Les « huit-pattes » : araignée et scorpion sans page dans le Tome ?",
         "Filatom et Arenatom sont des arachnides, pas des insectes (revue F6).",
         "Oui : les scribes n'ont donné de pages qu'aux six-pattes ; les huit-pattes vivent à côté des colonies, « parents en tout sauf dans l'encre ».", "Lore v0.3, §7"),
        ("L9", "Une entrée du Tome par insecte ?",
         "Revue C3 : une entrée de 2 à 3 lignes dans le journal du Tome, sans bonus de jeu.",
         "Oui, sans bonus.", "Revue v0.5, C3"),
    ],
    "Roster et espèces": [
        ("R1", "Arenatom : comment « contrer » sans contre-attaque ?",
         "Hamza le veut « roi des contres et du poison », mais la V8 a retiré la contre-attaque. Son kit V8 : Frappe en garde (Garde), Dard sablonneux (Ralenti, Affaibli), Tempête de sable.",
         "Le « contre » devient la Garde puis la riposte du dard ; ajouter un Poison au Dard sablonneux.", "Fiche Arenatom"),
        ("R2", "Termitom reçoit le modèle actuel d'Arenatom ?",
         "La larve pâle et renflée va bien à un termite (revue F2).", "Oui, avec retouches si besoin.", "Fiche Termitom ; Briefs DA §6"),
        ("R3", "Filatom : nom, espèce, faction et kit ?",
         "Araignée naine (Erigone atra), FOUDRE, contrôleuse des Profonds. Kit V8 : Traction (existe déjà), Paralysie ; l'état « Attaché » seulement en compétence 3.",
         "Oui, comme proposé.", "Fiche Filatom"),
        ("R4", "Sanguitom : nom, espèce, faction et kit ?",
         "Moustique commun femelle (Culex pipiens), VENT, physique des Marais. Kit V8 : vol de vie sur ses coups.",
         "Oui, comme proposé.", "Fiche Sanguitom"),
        ("R5", "Bullatom, gardienne des courants ?",
         "Elle ne soigne plus (V8). On garde la fourmi pot-de-miel et sa sphère d'eau claire ; elle ne donne plus son eau, elle la fait bouger (Traction, Poussée).",
         "Oui : histoire réécrite comme proposé.", "Fiche Bullatom"),
        ("R6", "Tectotom : courtilière ou fourmi légionnaire ?",
         "Les vues montrent une courtilière ; la bible dit encore fourmi légionnaire (revue B10, sans réponse).",
         "Courtilière : on suit les vues et on réécrit le lore.", "Fiche Tectotom ; Revue v0.5, B10"),
        ("R7", "Titres de Filatom et Sanguitom ?",
         "Chaque Insector a un titre dans le jeu (« Porteuse des Courants »…). Les deux nouveaux n'en ont pas.",
         "Filatom « Tisseuse d'Orage », Sanguitom « Danseuse du Crépuscule ».", "Roster v0.6"),
        ("R8", "Verbes revus pour la V8 ?",
         "Jabatom, Fulgitom, Spinotom et Phyllatom avaient un verbe tiré de leur ancien passif ; celui d'Arenatom parlait de contre-attaque.",
         "Oui : verbes alignés sur les kits V8 (ex. Fulgitom « frappe vite, bondit, transperce »).", "Roster v0.6"),
        ("R9", "Noctutom : deux compétences qui retournent la cible, et un nom en double ?",
         "Ses compétences 1 et 3 retournent toutes deux les cibles, comme la réaction Tourbillon ; sa compétence 3 s'appelle aussi Tourbillon.",
         "Renommer sa compétence 3 et lui donner un autre effet à la refonte.", "Fiche Noctutom"),
    ],
    "DA et modèles": [
        ("D1", "Fulgitom : la ceinture de tissu et la sacoche ?",
         "Les vues montrent une ceinture avec un pan devant et une sacoche à la hanche : contraire à « pas de vêtement ».",
         "Ceinture remplacée par une bande de chitine, sacoche retirée.", "Briefs DA §2-3 ; Fiche Fulgitom"),
        ("D2", "Capacitom : quatre ailes, plaques de hanches et pieds en talon ?",
         "Quatre ailes, comme l'exception de Lustratom. Les plaques des hanches s'évasent comme une jupe et les pieds finissent en talon.",
         "Garder les 4 ailes ; vérifier que les hanches et les pieds se lisent comme de la chitine.", "Briefs DA §3 ; Fiche Capacitom"),
        ("D3", "Pelagotom : épée et bouclier ?",
         "La DA prévoit un seul objet séparé (arme, bouclier ou outil). Pelagotom a les deux.", "Garder les deux : c'est un chevalier tank.", "Briefs DA §3"),
        ("D4", "Bombardotom : brief v2 sans objets portés ?",
         "Grands yeux ambre au lieu des lunettes, bande de chitine au lieu de la ceinture, vapeur en VFX au lieu de l'écharpe.", "Oui.", "Briefs DA §4"),
        ("D5", "Arenatom scorpion : pinces comme mains, pas d'antennes ?",
         "Revue F9 : les pinces font office de mains, la queue enroulée tient lieu d'abdomen, pas d'antennes (les scorpions n'en ont pas).", "Oui.", "Briefs DA §5"),
        ("D6", "Filatom : les 8 pattes de l'araignée ?",
         "Revue F7 : 2 bras + 2 jambes, les 4 autres pattes en épines repliées dans le dos ; pas d'antennes.", "Oui.", "Briefs DA §8"),
        ("D7", "Sanguitom : la trompe du moustique ?",
         "Revue F8 : la trompe est une pièce buccale (interdite). Elle devient une rapière-aiguille tenue à la main ; aucune goutte de sang.", "Oui.", "Briefs DA §9"),
        ("D8", "Vespatom : le brief convient-il ?",
         "Guêpe poliste, tank VENT des Derniers du Givre, d'après la fiche de concept n°5.", "Oui.", "Briefs DA §7"),
        ("D9", "Geotom à refaire : quelle direction ?",
         "Revue E4 : le modèle ne convainc pas.", "Rester un coléoptère pilule qui se roule en boule ; silhouette de mur vivant.", "Fiche Geotom"),
        ("D10", "Renommer le dossier `spinatom/` en `spinotom/` ?",
         "Le dossier des vues de Spinotom porte une faute de frappe.", "Oui.", "Briefs DA §3"),
        ("D11", "Les illustrations aquarelle de la Collection suivent-elles les règles de la DA ?",
         "La Collection des Insectors montre des illustrations aquarelle (OpenArt) à la place des modèles 3D.",
         "Oui : mêmes règles (pas de vêtement, symétrie, pas de bouche) que les modèles.", "Briefs DA §1"),
    ],
    "Jeu, kits et cartes": [
        ("K1", "Le vol de vie réservé à Sanguitom ?",
         "La V8 garde le vol de vie comme seule façon de regagner des PV en combat, « pour de futurs moustiques ».",
         "Oui : Sanguitom est le seul Insector qui en a.", "Fiche Sanguitom"),
        ("K2", "Coder un nouvel état « Attaché » pour Filatom ?",
         "Revue F10. Proposition : seulement sur sa compétence 3 ; ses autres compétences utilisent la Traction qui existe déjà.",
         "Oui, plus tard, sur la compétence 3 seulement.", "Fiche Filatom"),
        ("K3", "La potion qui soigne encore en combat ?",
         "Point ouvert de la V8 : la transformer en bouclier ?", "La garder : le lore l'utilise (un cadeau des Invités qui soigne).", "Lore v0.3, §6"),
        ("K4", "Les monstres qui se soignent eux-mêmes ?",
         "L'Abeille soigneuse soigne encore (point ouvert de la V8).", "Les garder : c'est un trait d'ennemi, pas un outil du joueur.", "docs/V8_PVE_KITS.md §8"),
        ("K5", "Une ligne de lore sur chaque carte ?",
         "Les 133 cartes n'ont pas de texte d'ambiance.", "Oui : une ligne de 90 caractères au plus, écrite par Nadir, à valider par l'équipe.", "nadir/cards/"),
        ("K6", "Les noms proposés pour les « Attaque de base » ?",
         "11 Insectors ont encore « Attaque de base » en compétence 0 ; les fiches proposent un nom (Éclaboussure, Touche du sceptre…).", "Oui : les reprendre dans le jeu.", "Fiches (compétence 0)"),
        ("K7", "Repenser les synergies avec les cartes ?",
         "Le document des synergies date de la V6. Il sera refait avec les modèles de cartes de Hamza.", "Oui, comme prochain chantier.", "04-synergies (bandeau V8)"),
    ],
}

HEAD = ["N°", "Question", "Contexte", "Proposition par défaut", "Ta réponse", "Commentaire (libre)", "Où lire"]
WIDTH = [6, 38, 52, 46, 16, 42, 22]
INK = "3B2F2A"
thin = Side(style="thin", color="C9BFAE")
box = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(wrap_text=True, vertical="top")

wb = Workbook()
ws = wb.active
ws.title = "Mode d'emploi"
lines = [
    ("Insector : questions à l'équipe (v1, 2026-11-15)", Font(bold=True, size=16, color=INK)),
    ("Les mêmes questions pour tout le monde. Il y a une proposition par défaut pour chaque point : si tu es d'accord, choisis « Oui, d'accord ».", None),
    ("", None),
    ("Ton nom :", Font(bold=True, size=12)),
    ("", None),
    ("Comment répondre", Font(bold=True, size=12, color=INK)),
    ("1. Écris ton nom dans la case jaune ci-dessus.", None),
    ("2. Ouvre chaque onglet (Lore et monde, Roster et espèces, DA et modèles, Jeu, kits et cartes).", None),
    ("3. Dans la colonne « Ta réponse », choisis dans la liste : Oui, d'accord · Non · À revoir · Sans avis.", None),
    ("4. Si tu réponds Non ou À revoir, dis pourquoi dans « Commentaire (libre) ». Tu peux aussi commenter un Oui.", None),
    ("5. Enregistre le fichier sous ton nom (ex. Insector_Questions_v1_Hamza.xlsx) et renvoie-le à Nadir.", None),
    ("", None),
    ("Où lire (les PDF envoyés avec ce fichier)", Font(bold=True, size=12, color=INK)),
    ("• Insector_Proposition_Lore_FR.pdf (v0.3) : le monde et les règles lues par le lore.", None),
    ("• Insector_Fiches_Insectes_FR.pdf (v0.6) : les 27 Insectors, leur histoire, leur modèle et leurs compétences V8.", None),
    ("• Insector_Briefs_DA_v1_FR.pdf : les règles de la DA, l'état des modèles et les 6 briefs à guider.", None),
]
for i, (txt, font) in enumerate(lines, 1):
    c = ws.cell(row=i, column=1, value=txt)
    if font: c.font = font
    c.alignment = Alignment(wrap_text=True, vertical="top")
ws.column_dimensions["A"].width = 110
name = ws.cell(row=5, column=1)
name.fill = PatternFill("solid", fgColor="FFF2B3"); name.border = box
ws.row_dimensions[2].height = 32

dv_rows = []
for title, qs in THEMES.items():
    sh = wb.create_sheet(title)
    for j, (h, w) in enumerate(zip(HEAD, WIDTH), 1):
        c = sh.cell(row=1, column=j, value=h)
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor=INK)
        c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = box
        sh.column_dimensions[c.column_letter].width = w
    dv = DataValidation(type="list", formula1='"' + ",".join(CHOICES) + '"', allow_blank=True,
                        promptTitle="Ta réponse", prompt="Choisis dans la liste", showDropDown=False)
    sh.add_data_validation(dv)
    for r, (qid, q, ctx, default, where) in enumerate(qs, 2):
        vals = [qid, q, ctx, default, None, None, where]
        for j, v in enumerate(vals, 1):
            c = sh.cell(row=r, column=j, value=v)
            c.alignment = wrap; c.border = box
        sh.cell(row=r, column=2).font = Font(bold=True)
        sh.cell(row=r, column=5).fill = PatternFill("solid", fgColor="FFF2B3")
        sh.cell(row=r, column=6).fill = PatternFill("solid", fgColor="FFFBE6")
        dv.add(sh.cell(row=r, column=5))
        longest = max(len(ctx) / 50, len(default) / 44, len(q) / 36)
        sh.row_dimensions[r].height = max(45, 15 * (int(longest) + 2))
    sh.freeze_panes = "C2"
    sh.row_dimensions[1].height = 22

meta = wb.create_sheet("_ids")
meta.append(["version", "v1", "2026-11-15"])
for title, qs in THEMES.items():
    for q in qs:
        meta.append([title, q[0], q[1]])
meta.sheet_state = "hidden"
wb.save(OUT)
print(OUT.name, sum(len(q) for q in THEMES.values()), "questions")

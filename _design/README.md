# Ambersong — Monde PvE et roster (privé)

> Dossier de travail privé (exclu de Git). Pas partagé avec l'équipe tant que l'utilisateur ne le dit pas.
> Tout ici est une **proposition pour discussion**, jamais un changement imposé.

## Vision
Donner au jeu un monde unifié. Un lore à la manière des Souls, jamais raconté directement et trouvé par fragments, relie l'origine du monde,
les 4 régions, la personnalité de chaque insectom, les BAM (élites et mini-boss) et les boss. Le kit et les cartes de chaque insectom expriment
sa personnalité. Les combinaisons d'insectoms créent des synergies distinctes, et l'équilibrage tient entre insectoms et cartes.

## Règles de fond
- **Direction choisie (2026-10-25) : B + C.** « L'Été sans fin » et « l'Invité bienveillant » : l'Invité a appris au Chœur des cigales à arrêter l'hiver, parce que l'Invité meurt dans le froid.
- **Résoudre localement, faire tourner le cycle globalement.** L'histoire PvE résout la tragédie, mais le monde continue de tourner. Après l'histoire, les joueurs
  doivent encore avoir des raisons de monter de niveau, capturer, faire des donjons de fin de jeu et jouer en PvP. Aucune fin ne doit détruire, clore ou délégitimer l'un d'eux.
- **PvP = Tournois de colonies :** des affrontements rituels et non mortels entre colonies (biologie réelle : tournois des fourmis à miel, combats de lucanes). Un KO n'est pas la mort.
- **Capturer = un insecte qui choisit de te suivre** (gagner sa confiance), c'est-à-dire **écrire son nom dans le Tome**. Le Chant éveille, le Tome garde (bible §6).
- **Le Tome = le bestiaire**, la mémoire de la colonie. Le nom en « ‑tom » est celui qu'un insecte reçoit en y entrant. **Plus d'évolution** depuis le 2026-11-21 : la page garde la forme.
- **La Reine** remplace le « Roi » dans le lore (le cœur de la colonie ; n'importe quel insectom peut porter le titre).
- **Ton :** surface lumineuse, tragédie cachée.
- **Langue :** **le français seulement** depuis le 2026-11-22. La bible, le roster, les régions, les fragments et les fiches anglais sont archivés dans `_archives/2026-11-22-anglais/` (à reprendre quand le développement sera plus stable). `04-synergies.md`, `insects/_TEMPLATE.md` et `models/model-notes.md` sont encore en anglais.
- **Pas Hollow Knight :** vérifier chaque prémisse, thème et structure (voir `_ops/research/lore-craft.md` et bible §14).
- **La biologie d'abord :** chaque personnalité part d'un comportement réel de l'espèce.
- **Le lore fixe le thème, l'équilibrage fixe les nombres.** Chaque insectom a un « verbe » mécanique.
- **Propositions seulement :** les changements de gameplay passent par le circuit `AGENTS.md` de l'équipe.

## Documents
| Doc | Contenu | Statut |
|-----|---------|--------|
| `01-lore-bible.md` | Canon caché, **en français** : origine, tragédie, chronologie, factions, le Scribe, les Flèches, les règles de partie lues par le lore. Les blocs `<!-- internal -->` (en-tête, §14) ne vont pas à l'équipe | ✅ v0.6 (2026-11-22 : deuxième relecture, règle de l'éveil ; source FR) |
| `regions/README.md` | Les quatre Flèches : lieux, boss, BAM, dangers, ce que chacune révèle | ✅ v0.2 (2026-11-22, FR) |
| `02-roster.md` | Les 27 insectoms en un coup d'œil (espèce, faction, verbe, modèle) | ✅ v0.9 (2026-11-22, FR ; 22 FAITS / 5 À GUIDER) |
| `07-fragments.md` | Registre : ID, texte, support, ce qu'il sous-entend (58 + 13 lignes de lien) | ✅ v0.4 (2026-11-22, FR) |
| `insects/fr/<insectom>.md` | Une fiche par insectom, en français | ✅ 27 fiches (kits finaux V8, 20 noms de compétence 0) |
| `insects/_TEMPLATE.md`, `insects/_current-kits.md` | Modèle de fiche ; kits actuels générés depuis les données | référence (EN) |
| `04-synergies.md` | Combos de kits (11 familles), relais d'éléments, liens, résonance de faction [PROPOSITION] | ⚠️ v0.3 (EN) : à repenser avec les cartes |
| `concept-art/`, `models/` | Planche de concepts, DA v0.3 de Hamza ; notes de modèles | référence |
| `_archives/2026-11-22-anglais/` | Tout l'anglais retiré le 2026-11-22 (bible, roster, régions, fragments, 27 fiches, pitches, exports EN) | archive |

## Exports (pour l'équipe)
**À envoyer : `exports/_pour-equipe/`** contient la dernière version de chaque PDF ou Excel utile à l'équipe. Après chaque reconstruction, lancer `python -I exports/outils/collect_equipe.py`.

Chaque dossier garde la version courante à sa racine et les versions **envoyées** dans `archives/`. Une version ne change de numéro qu'une fois envoyée ; dernières envoyées (2026-11-22) : revue v0.7, lore v0.4, briefs DA v1.2, fiches v0.8, récit v0.1.

| Dossier | Courant | Contenu |
|---|---|---|
| `exports/_pour-equipe/` | revue, briefs DA, fiches, lore, questionnaire | Copies de la dernière version (ne pas modifier : régénéré par `collect_equipe.py`) |
| `exports/revues/` | `Insector_Revue_Equipe_v0.7_FR.pdf` (de `revue-equipe-v0.7-fr.md`, envoyée le 2026-11-22) | Revues d'équipe. v0.7 : décisions de la réunion, V8, 20 noms d'attaque de base, décisions de lore E1–E4, fragments, à faire pour l'équipe. `archives/` = versions envoyées (v0.2–v0.6) ; brouillons jamais envoyés dans `_archives/brouillons/` |
| `exports/briefs-da/` | `Insector_Briefs_DA_v1.2_FR.pdf` (de `briefs-da-v1.2-fr.md`) | Règles DA, état des 27 modèles, briefs à guider (pour Hamza). v1 et v1.1 dans `archives/` |
| `exports/fiches/` | `Insector_Fiches_Insectes_FR.pdf` | Les fiches, construites par `outils/build_sheets.py` (couverture `insect-sheets-cover-fr.md`, généré `insect-sheets-fr.md`) |
| `exports/lore/` | `Insector_Proposition_Lore_FR.pdf` (de `lore-proposal-fr.md`) | Généré depuis la bible par `outils/build_lore.py` (retire les blocs internes) |
| `exports/questionnaires/` | `Insector_Questions_v1.xlsx` (de `outils/build_questions.py`) | Les 36 questions ; réponses reçues dans `reponses/` (synthèse par `outils/merge_questions.py <dossier>`) |
| `exports/recit/` | `Ambersong_Le_Long_Ete_v0.1_FR.pdf` (de `recit-fr.md`, envoyé le 2026-11-22) | L'histoire cachée racontée en clair : prologue, 11 chapitres, épilogue (~12 500 mots, 45–50 min). Suit la bible ; scènes et dialogues inventés |
| `exports/models/` | `<nom>.jpg` | Miniatures des modèles pour les fiches |
| `exports/outils/` | `md2pdf.py`, `build_sheets.py`, `build_lore.py`, `build_questions.py`, `merge_questions.py`, `collect_equipe.py` | Scripts (reportlab/openpyxl dans l'env `insector`) |

## Entrées
- État des données : `_ops/research/current-state.md` ; vue d'ensemble du jeu : `_ops/research/game-overview.md`
- Biologie des insectes : `_ops/research/insect-biology.md` ; art du lore et différence avec Hollow Knight : `_ops/research/lore-craft.md`

## Phases
0 Entrées → 1 Pitch et bible → 2 Fiches → 3 Roster, synergies, cartes → 4 Équilibrage → 5 Régions et fragments → 6 Proposition à l'équipe.
Chaque phase se termine par la revue de l'utilisateur.

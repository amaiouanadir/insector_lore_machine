# Sillatom
_EAU · Physique · Les Marais · Printemps · Espèce réelle : agrion jouvencelle (*Coenagrion puella*) · Modèle : FAIT (nadir/tripo_export/sillatom/)_
<!-- model: done -->

> **Verbe :** laisse un double d'eau et échange sa place avec lui.
> **Pitch :** le duelliste des reflets : on ne sait jamais lequel est le vrai.

## Histoire
- **Personnalité (3 mots) :** agité, gracieux, observateur.
- **Qui est-il :** l'Épéiste des Reflets : un insecte grand, mince et bleu vif, avec une longue queue articulée et une fine
  lame bleue tenue basse. Il passe ses premières années sous l'eau et ses jours d'adulte au-dessus, et n'a oublié aucune des deux vues.
  Partout où il pose le pied, une copie d'eau reste derrière lui, et l'on ne sait plus lequel des deux bouge. Il a l'air insouciant.
  Observez-le assez longtemps : il compte, toujours à la même heure.
- **Motivation :** continuer à danser sans jamais être cloué. **Peur :** l'immobilité ; être celui qui s'arrête.
- **Relations :**
  - **Aerotom** (Vestige du Givre) : son cousin, la libellule du vent. Sillatom a pris l'eau, Aerotom le ciel, et ils s'échangent des nouvelles d'un regard par-dessus l'étang.
  - **Pelagotom :** le chevalier immobile sous ses pas ; ils partagent un étang et se parlent presque jamais.
  - **Le Chœur :** le chant du soir est la seule musique sur laquelle Sillatom ait dansé, et il remarque quand elle traîne.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Depuis des siècles, les Sillatom dansent chaque soir sur le chant du Chœur, sans savoir que le chœur est retenu là contre son gré. Il a
été le premier à remarquer que le chant ralentit. Ses pas ont ralenti avec lui, et ses reflets aussi : la copie d'eau a toujours un
demi-temps de retard. Il croit vieillir. En vérité, c'est la seule créature de l'eau qui garde le tempo du Chœur, et quand le chant
s'arrêtera, son reflet s'arrêtera le premier.

**Si l'Année tourne :** la danse finit avec la marée, à son propre rythme. Sillatom devient un corps pour un reflet, et flotte en regardant le ciel.

## Modèle (approuvé : nadir/tripo_export/sillatom/)
| Champ | Sur le modèle |
|---|---|
| Promesse émotionnelle | Duelliste fier et léger, toujours en mouvement |
| Silhouette | Grande et mince ; longue ligne de la tête aux pieds ; longue queue-abdomen segmentée qui frôle le sol ; fine lame tenue basse |
| 3 marqueurs d'espèce | Corps bleu et blanc, élancé ; longue queue-abdomen segmentée ; antennes à bille (les ailes de l'agrion ne sont pas dessinées) |
| Organe ou objet emblématique | Une fine lame bleue avec un petit anneau doré à la garde, tenue d'une main |
| Geste de personnalité | Repos : un lent demi-tour sur place, comme s'il glissait sur l'eau. Petit geste : la lame s'incline, comme pour tester un courant |
| Palette | Dominante bleu azur, secondaire plaques blanches et bleu pâle, accent anneau doré à la garde |
| Comment l'histoire l'explique | Le bleu azur est la couleur même de l'étang ; la queue est le long corps gardé de ses années de nage. La lame est un éclat d'étang qui tient un fil. Ses ailes restent repliées et invisibles, comme celles des agrions au repos |

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Sword Stroke / Coup d'épée | Niv. 1 | Un passage vif au bord de la danse | 17 dégâts, au contact, marque les cases touchées |
| 1 | Water Thrust / Estoc aquatique | Niv. 1 | Un estoc le long de la ligne mouillée de la lame, qui attire l'ennemi | 13 dégâts, portée 1–2, Traction 1, marque les cases touchées |
| 2 | Fluid Swap / Permutation fluide | Niv. 10 · recharge 1 | Lui et son reflet échangent leur place | Sur un allié, portée 1–8, échange avec son clone, action en plus |
| 3 | Whirl of Reflections / Tourbillon des reflets | Niv. 20 · recharge 2 | Il tournoie et chaque reflet frappe | 20 dégâts, les 8 cases autour, sur soi, Affaibli 1, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - *Coenagrion puella* est un agrion bleu et mince à l'abdomen long et fin ; au repos, il tient les ailes repliées le long du corps. Les larves vivent dans l'eau environ un an. Source : [Wikipedia, Azure damselfly](https://en.wikipedia.org/wiki/Azure_damselfly) et [Damselfly](https://en.wikipedia.org/wiki/Damselfly).
  - Les larves respirent par des branchies externes au bout de l'abdomen (hypothèse : simple écho visuel de la queue).
  - Agrions et libellules forment l'ordre des Odonates : de vrais cousins (lien avec Aerotom).
- **Modèle vs DA v0.3 :** ailes non visibles (acceptable : zéro aile est plus simple). La lame est un objet séparé, comme demandé. Corps très élancé, jambes à talons. Rien à corriger.
- **Repris de l'ancienne fiche Ondatom :** personnalité, motif « au-dessus et au-dessous de l'eau », vérité cachée du tempo du Chœur, la danse et le compte, lien avec Pelagotom. Changé : espèce (gyrin vers agrion), corps, arme (lame au lieu de nageoires), kit (clone et permutation), lien avec Aerotom.
- **Pistes de synergie (Phase 3) :** le clone répète les attaques : à associer à tout ce qui fragilise ou affaiblit une cible ; la permutation peut sortir un allié d'une ligne dangereuse ; la Garde de Pelagotom derrière lui.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C2) : « Danse chaque soir sur le même compte. Il dit que le chant ralentit. »
  - Texte de carte (C2) : « Ils sont deux. L'un a un demi-temps de retard. »
- **Questions ouvertes :** révéler le tempo dans un événement de la Prairie ou après le Tournant ? La cible « allié » de Permutation fluide désigne-t-elle seulement le clone ? (à confirmer avec le responsable du code)

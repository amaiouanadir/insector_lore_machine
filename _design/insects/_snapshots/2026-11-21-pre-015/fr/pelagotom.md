# Pelagotom → Pelagotomex

_EAU · Tank · Les Marais · Printemps · Espèce réelle : grand dytique (*Dytiscus marginalis*) · Modèle : FAIT (nadir/tripo_export/pelagotom/)_
<!-- model: done -->

> **Verbe :** garde, puis consacre le sol autour de lui.
> **Pitch :** le chevalier de l'étang, avec une épée d'eau claire.

## Histoire
- **Personnalité (3 mots) :** patient, loyal, sans hâte.
- **Qui ils sont (≤80 mots) :** le Chevalier des Marées : un large coléoptère bleu et or qui garde le bord des étangs calmes et n'est
  jamais pressé. Ses élytres se referment sur son dos comme une carapace bordée d'or, et deux grandes cornes recourbées s'élèvent de sa
  tête, assez hautes pour que les jeunes retrouvent leur gardien de l'autre côté de l'eau. Il porte un bouclier pour les autres et une
  épée d'eau cristalline pour le jour où il le faudra. Il remonte à la surface à heure fixe, prend une lente inspiration, et replonge.
- **Motivation :** garder l'étang calme et sûr un jour de plus. **Peur :** être retenu hors de l'eau ; un étang qui s'assèche par les bords.
- **Relations :**
  - **Bullatom :** elle garde l'eau que Pelagotom protège. Elle stocke, il garde.
  - **Sillatom :** danse à la surface, au-dessus de l'endroit où Pelagotom monte la garde. Pelagotom ne lui a jamais dit de faire attention.
  - **Lustratom :** l'éphémère met l'étang en ordre ; le chevalier veille à ce que personne ne le défasse.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
La couche la plus profonde de l'étang est la dernière poche de vrai froid de la Prairie : l'hiver n'y est jamais arrivé, le Pacte non
plus. Les Invités ne savent pas nager et n'approchent pas. L'épée de cristal est un éclat de cette eau profonde qui se souvient de
la glace. Les chevaliers de cette lignée la portent depuis des siècles sans savoir pourquoi ils redescendent toujours. Ils ne
connaissent que la règle : *garder le fond calme et sombre.*

## Évolution : Pelagotomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue précipitée agrandit sa réserve d'air, mais il ne la lâche jamais. Pelagotomex retient sans cesse son souffle,
    car s'il remonte, la garde est rompue.
  - *Après le Tournant :* il remonte respirer quand il veut. L'étang gèle puis dégèle, et le fond n'est plus un secret.
- **Changement visuel :**
  - Majeur : les élytres bordés d'or s'épaississent et gagnent une crête arrondie, une chambre à air bien visible de dos.
  - Secondaires : épaules plus larges, stance plus ancrée ; la lame de cristal s'allonge et sa garde reçoit une seconde aile dorée.
- **Changement de kit :** Compétence 3 *Consécration* : il plante l'épée, le sol autour de lui est béni, les alliés autour de lui tiennent bon (Ténacité) et il ne peut plus être déplacé pendant un tour.

## Modèle (approuvé : nadir/tripo_export/pelagotom/)
| Champ | Sur le modèle |
|---|---|
| Promesse émotionnelle | Le calme dans la pièce ; un gardien rassurant |
| Silhouette | Large, lourde, ancrée. Épaules larges, grande carapace bombée dans le dos, deux hautes cornes recourbées au-dessus de la tête, jambes courtes et solides |
| 3 marqueurs d'espèce | Élytres durs réunis par une suture nette, bordés d'or (trait réel du dytique) ; corps ovale, lisse et cuirassé ; pieds aplatis à pointe dorée. Les cornes sont une licence artistique |
| Organe ou objet emblématique | Une épée de cristal séparée qui luit en bleu, et un bouclier, tenus en main |
| Geste de personnalité | Repos : la carapace monte et descend lentement, comme une respiration. Petit geste : il lève le bouclier d'une main puis le rabaisse |
| Palette | Dominante bleu profond, secondaire bordures dorées, plastron crème, mains noires ; accent bleu lumineux sur l'épée |
| Comment l'histoire l'explique | La bordure dorée est la lumière de l'étang prise sur sa carapace. Le bouclier est pour ceux qui sont derrière lui ; l'épée est de l'eau du fond, durcie en lame. Les cornes sont la marque du gardien, hautes comme des roseaux pour que l'étang voie où il se tient |

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, V8, 2026-11-15) : jusqu'à quatre compétences, **sans coût en mana, sans passif** (les passifs sont devenus des orbes). Compétences 0 et 1 dès le niveau 1, compétence 2 au niveau 10, compétence 3 au niveau 20 (forme évoluée) ; les compétences 2 et 3 ont ensuite 1 tour de recharge. La compétence 0 est le coup élémentaire simple. Toute compétence qui fait des dégâts marque les cases touchées de son élément. Les chiffres sont ceux du niveau 1, provisoires.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Shield Bash / Coup de bouclier | Niv. 1 | Le bouclier lancé contre l'ennemi | 13 dégâts, au contact, diagonales permises, marque la case |
| 1 | Guardian's Thrust / Estoc du gardien | Niv. 1 | Un court estoc qui repousse l'ennemi, puis le bouclier se lève | 17 dégâts, au contact, diagonales permises, Poussée, Garde |
| 2 | Sheltering Mist / Brume protectrice | Niv. 10 · recharge 1 | Une brume fine se referme sur ses amis | Zone en croix, portée 0–3, bouclier 20, retire les statuts négatifs |
| 3 | Consecration / Consécration | Niv. 20 (évolué) · recharge 1 | L'épée est plantée, le sol devient sûr | 17 dégâts, zone en croix, sur soi, sur soi : Inamovible 1, alliés touchés : Ténacité 1 |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les grands dytiques emmagasinent de l'air sous leurs élytres avant de plonger ; la réserve diminue, ils remontent donc régulièrement. Sources : [Wikipedia, Dytiscus marginalis](https://en.wikipedia.org/wiki/Dytiscus_marginalis) ; [Wikipedia, Dytiscidae](https://en.wikipedia.org/wiki/Dytiscidae).
  - Le pronotum et les élytres ont une bordure jaune doré (la bordure dorée du modèle est réelle). Ils vivent en eau douce calme et volent la nuit pour coloniser de nouveaux étangs (mêmes sources).
  - Les vraies mandibules sont puissantes ; jamais dessinées (DA : pas de bouche). La forme des pattes nageuses est un choix artistique.
- **Modèle vs DA v0.3 :** le corps se lit comme une armure (plaques, épaulières, liserés d'or) : noté, modèle approuvé. Deux grandes cornes (aucun dytique n'en a) : licence artistique, gardée. Épée et bouclier sont des objets séparés, comme le demande la DA.
- **Repris de l'ancienne fiche Thalatom :** l'idée du souffle et de la réserve d'air, la poche de froid au fond (désormais portée par l'épée), les relations avec Bullatom et le danseur. Changé : kit de paladin ; l'histoire explique l'épée et le bouclier ; lien avec la Libellule des marais supprimé (hors roster).
- **Pistes de synergie (Phase 3) :** tank qui protège et purifie pour les Marais (V8 : plus de soin) ; Garde et Poussée de sa compétence 1, puis la Brume ; la Consécration récompense les alliés proches.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (N3) : « Prend une inspiration au crépuscule, puis redescend. Ne dit pas à quoi sert l'épée. »
  - Flavor de carte (N2) : « Au fond de l'étang, il fait froid. Depuis toujours. »
- **Questions ouvertes :** révéler la poche de froid dans la Glace (témoignage de Frimatom) ou seulement après le Tournant ? Le bouclier mérite-t-il sa propre ligne de Tome ?

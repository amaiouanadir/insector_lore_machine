# Cryotom
_GLACE · Magique · Les Hors-Saison · Hiver · Espèce réelle : embie, ou tisseuse de soie (Embioptera) · Modèle : FAIT (2026-11)_
<!-- model: done -->

> **Verbe :** tisse un givre qui s'attarde.
> **Pitch :** la tisseuse de givre qui file des tunnels de soie pour garder le froid dedans.

## Histoire
- **Personnalité (3 mots) :** patiente, soigneuse, discrète.
- **Qui est-elle :** une petite tisseuse gris-bleu qui ne se presse jamais. Cryotom vit dans de longues galeries de soie et les préfère au terrain découvert :
  elle recule dans ses tunnels aussi facilement qu'elle avance, et surgit derrière toi quand tu la croyais devant. Les autres insectes
  la trouvent sombre : elle passe des heures à son métier sans dire un mot. Ceux qui s'assoient près d'elle découvrent une bonne oreille et une meilleure hôte.
  Ses tunnels sont toujours chauds à l'intérieur, quel que soit le temps.
- **Désir :** finir le tunnel qu'elle est en train de tisser. **Peur :** un ciel ouvert sans rien au-dessus, et un tunnel resté inachevé.
- **Relations :**
  - **Frimatom :** Cryotom tend de la soie autour de l'endroit où Frimatom chante, pour que le chant porte et que la chanteuse reste cachée.
  - **Termitom :** une bâtisseuse comme elle, venue des Profonds. Elles se disputent poliment à propos de murs et de tunnels.
  - **Givrotom :** la plus jeune du nid gelé, endormie dans la soie de Cryotom quand la porte a été scellée. Cryotom vient encore la voir.
  - **La Geôle de l'Hiver :** les galeries de Cryotom courent sous la région de la Glace, et elle en connaît tous les passages.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
La colonie de Cryotom a tissé les tunnels du nid gelé, qu'elle partageait avec les chenilles ours laineux du Gardien de la Geôle de l'Hiver : le nid qui s'est scellé dans la glace pour affamer un Invité. Chaque
galerie était faite pour garder le froid, et cela a marché. L'Invité est mort de faim, et la colonie aussi. C'était il y a longtemps : plus personne ne compte les soirs. Cryotom a survécu parce qu'elle
était dehors, sur la soie, à finir un tunnel. Elle tisse depuis, chaque jour depuis, et ne dira pas quel tunnel elle essaie de finir.

**Si l'Année tourne :** elle tisse un abri d'hiver : une galerie qui garde le froid dehors pour ceux qui en ont besoin, et qui s'ouvre au printemps.

## Modèle (approuvé : nadir/tripo_export/cryotom/)
Décrit d'après les notes d'intégration de l'équipe (commit 4a65a793) ; **vérifié sur toutes les vues** de `nadir/tripo_export/` (face le 2026-11-07 ; dos, côtés et accessoires le 2026-11-08).

| Champ | Sur le modèle |
|---|---|
| Silhouette | Humanoïde à carapace (d'après `pose.png`) |
| Marqueurs d'espèce | Longues antennes droites ; un corps fin et pâle en plaques superposées ; vue de dos : pas de cerques, une seule pointe de glace au bout de l'abdomen ; pas d'ailes |
| Organe ou objet emblématique | **Lanceurs de soie de glace** : rigides, avec des embouchures (famille d'effets `cannons`) |
| Palette | Gris pâle et blanc, soie bleu-blanc sur les bobines : proche du brief (gris fumée / ivoire / fil cyan) |
| Effet signature | Fil de givre, toile entravante, blizzard |
| Par rapport au brief | Conforme : vus de face, les lanceurs sont deux grosses bobines enroulées de soie sur les avant-bras. Ils se lisent comme ses propres pattes avant renflées (embie), pas comme des canons tenus |

Remplace l'ancienne araignée à huit pattes : le choix de l'embie (revue E5) est gardé.

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Silk Flick / Trait de soie *(nom proposé)* | Niv. 1 | Un claquement rapide de fil, parti de ses pattes avant | 17 dégâts, portée 1–2, marque les cases touchées |
| 1 | Frost Thread / Fil de givre | Niv. 1 | Un fil, tendu là où il va geler | 13 dégâts, portée 1–3, Ralenti 2, lit une marque Glace, marque les cases touchées |
| 2 | Snaring Gallery / Toile entravante | Niv. 10 · recharge 1 | Un réseau de tunnels posé sur le terrain | 20 dégâts, zone en croix, portée 1–3, Ralenti 2, marque les cases touchées |
| 3 | Silk Blizzard / Blizzard arachnide | Niv. 20 · recharge 2 | Renommée : une araignée n'est pas un insecte. Toute la galerie gèle d'un coup | 17 dégâts, zone 3×3, portée 1–3, Ralenti 1, +25 % contre Ralenti, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les embies fabriquent la soie dans des glandes des tarses renflés des pattes avant (jusqu'à environ 150 par patte chez certaines espèces), tissent en faisant aller et venir ces pattes, et vivent dans des galeries et des tunnels tapissés de soie.
  - Leurs cerques sont sensibles au toucher, et elles reculent en courant dans les tunnels étroits.
  - Les femelles et les larves n'ont pas d'ailes ; la plupart des espèces sont tropicales et subsociales (les mères gardent les œufs et les petits).
  - Source : Wikipédia (en), *Embioptera* (consultée le 2026-11-01). Source mince : une référence primaire (par exemple Edgerly) est conseillée avant tout texte destiné aux joueurs.
  - Le Cryotom qui vit dans le froid est un choix de lore ; les vraies embies vivent sous des climats chauds. Ne jamais dire qu'elles supportent le gel.
- **Pistes de synergie (Phase 3) :** le Ralenti et la durée des marques vont avec Frimatom (Ralentis cumulés) et les cocons immobiles de Givrotom ; un mur de Termitom plus le Ralenti de Cryotom forment un entonnoir.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C4) : « A tissé pendant quarante mille soirs. Pas un seul tunnel n'a jamais été fini. »
  - Texte de carte (C2) : « Elle laisse toujours le dernier fil lâche. »
- **Questions ouvertes :** genre tranché le 2026-11-22 : féminin. L'événement de la Glace révèle-t-il le nid gelé par les tunnels de Cryotom ?

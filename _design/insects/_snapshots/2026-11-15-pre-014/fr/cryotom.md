# Cryotom → Cryotomex

_GLACE · Magique · Les Derniers du Givre · Hiver · Espèce réelle : embie, ou tisseuse de soie (Embioptera) · Modèle : FAIT (2026-11)_
<!-- model: done -->

> **Verbe :** tisse un givre qui s'attarde.
> **Pitch :** la tisseuse de givre qui file des tunnels de soie pour garder le froid dedans.

## Histoire
- **Personnalité (3 mots) :** patiente, soigneuse, discrète.
- **Qui est-ce :** une petite tisseuse gris-bleu qui ne se presse jamais. Cryotom vit dans de longues galeries de soie et les préfère au terrain découvert :
  elle recule dans ses tunnels aussi facilement qu'elle avance, et surgit derrière vous quand vous la croyiez devant. Les autres insectes
  la trouvent sombre : elle passe des heures à son métier sans dire un mot. Ceux qui s'assoient près d'elle découvrent une bonne oreille et une meilleure hôte.
  Ses tunnels sont toujours chauds à l'intérieur, quel que soit le temps.
- **Désir :** finir le tunnel qu'elle est en train de tisser. **Peur :** un ciel ouvert sans rien au-dessus, et un tunnel resté inachevé.
- **Relations :**
  - **Frimatom :** Cryotom tend de la soie autour de l'endroit où Frimatom chante, pour que le chant porte et que la chanteuse reste cachée.
  - **Termitom :** une bâtisseuse comme elle, venue des Profonds. Elles se disputent poliment à propos de murs et de tunnels.
  - **Givrotom :** le plus jeune du nid gelé, endormi dans la soie de Cryotom quand la porte a été scellée. Cryotom vient encore le voir.
  - **La Geôle de l'Hiver :** les galeries de Cryotom courent sous la région de la Glace, et elle en connaît tous les passages.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
La colonie de Cryotom a tissé les tunnels du nid gelé de la Geôle de l'Hiver : le nid qui s'est scellé dans la glace pour affamer un Invité. Chaque
galerie était faite pour garder le froid, et cela a marché. L'Invité est mort de faim, et la colonie aussi. C'était il y a deux hivers. Cryotom a survécu parce qu'elle
était dehors, sur la soie, à finir un tunnel. Elle tisse depuis, chaque jour de sa courte vie, et ne dira pas quel tunnel elle essaie de finir.

## Évolution : Cryotomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue précipitée. Elle tisse plus vite qu'elle ne le devrait, sans jamais se reposer, jusqu'à ne plus faire que cela.
  - *Après le Tournant :* elle tisse un abri d'hiver : une galerie qui garde le froid dehors pour ceux qui en ont besoin, et qui s'ouvre au printemps.
- **Changement visuel :**
  - Majeur : les tarses gonflés des pattes avant (les organes à soie) deviennent de grandes bobines de soie annelées, point focal du personnage.
  - Secondaires : cerques plus longs et plus fins à l'arrière (une paire en miroir) ; les bandes de givre pâle sur le corps s'accentuent.
- **Changement de kit :** SA3 *Blizzard de soie* : plus un seul fil, mais toute une galerie de soie posée d'un coup, qui gèle en tombant.

## Modèle (approuvé : tripo_export/cryotom/)
Décrit d'après les notes d'intégration de l'équipe (commit 4a65a793) ; **vérifié sur toutes les vues** de `tripo_export/` (face le 2026-11-07 ; dos, côtés et accessoires le 2026-11-08).

| Champ | Sur le modèle |
|---|---|
| Silhouette | Humanoïde à carapace (d'après `pose.png`) |
| Marqueurs d'espèce | Longues antennes droites ; un corps fin et pâle en plaques superposées ; vue de dos : pas de cerques, une seule pointe de glace au bout de l'abdomen ; pas d'ailes |
| Organe ou objet emblématique | **Lanceurs de soie de glace** : rigides, avec des embouchures (famille d'effets `cannons`) |
| Palette | Gris pâle et blanc, soie bleu-blanc sur les bobines : proche du brief (gris fumée / ivoire / fil cyan) |
| Effet signature | Fil de givre, toile entravante, blizzard |
| Par rapport au brief | Conforme : vus de face, les lanceurs sont deux grosses bobines enroulées de soie sur les avant-bras. Ils se lisent comme ses propres pattes avant renflées (embie), pas comme des canons tenus |

Remplace l'ancienne araignée à huit pattes : le choix de l'embie (revue E5) est gardé.

La forme évoluée emprunte le modèle de base (`model_from` dans les données) ; pas encore de modèle évolué à part.

## Attaques
Les mécaniques actuelles sont conservées (vérifiées avec les données V6, `_current-kits.md`). Les noms d'attaque déjà donnés par l'équipe en V6 sont gardés ; les noms génériques (« Attaque de base ») reçoivent une proposition. Tout changement de mécanique est marqué **[PROPOSITION]** avec sa raison. Aucun chiffre ne change.

| Emplacement | Actuel (données) | Nom (EN / FR) | Dans l'histoire | Mécanique |
|---|---|---|---|---|
| Base | Attaque de base | Silk Flick / Trait de soie | Un claquement rapide de fil, parti de ses pattes avant | Portée 1–2, diagonale permise |
| SA1 | Fil de givre | Frost Thread / Fil de givre (conservé) | Un fil, tendu là où il va geler | Portée 1–3, cible libre, Ralenti 1 |
| SA2 | Toile entravante | Snaring Gallery / Galerie entravante | Un réseau de tunnels posé sur le terrain | Zone, portée 1–3, Ralenti 1 |
| SA3 (évoluée) | Blizzard arachnide | Silk Blizzard / Blizzard de soie | Renommée : une araignée n'est pas un insecte. Toute la galerie gèle d'un coup | Zone, portée 1–3, Ralenti 1 |
| Passif | Toile persistante | Lingering Silk / Soie tenace | La soie garde le froid longtemps après avoir été filée | Les marques de Glace qu'elle pose durent 1 tour de plus |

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
  - Entrée du Tome (L4) : « A tissé pendant quarante hivers. Pas un seul tunnel n'a jamais été fini. »
  - Texte de carte (L2) : « Il laisse toujours le dernier fil lâche. »
- **Questions ouvertes :** Cryotom au féminin ou neutre ? (Titre neutre gardé ici.) L'événement de la Glace révèle-t-il le nid gelé par les tunnels de Cryotom ?

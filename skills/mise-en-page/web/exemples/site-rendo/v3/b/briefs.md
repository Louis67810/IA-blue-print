# Briefs · 03-B et 03-D (v3, 15/12/2026)
569 × 597, case **ouverte**, affichée à ≈ 0,67 : textes utiles de 17 px ou plus. Fond transparent ; l'ombre est libre, les objets restent dans la case.

| | Moment-preuve | Contraste | Mécanique (famille) | Silhouette | Accent |
|---|---|---|---|---|---|
| 03-B | la séance vient de changer de jour | place libre → place prise | la tâche → son résultat (montrer le résultat) | deux pages de jour en diagonale, reliées | bleu : câble + tag |
| 03-D | une personne de la liste d'attente vient de prendre la place | vide → plein | la cible choisie (choisir) | symétrique : des visages en haut, une journée large en bas | vert : câble + tag |
| 04-A (gardée) | Rendo pose un rendez-vous | – | action en cours | grille coupée au bord, curseur | – |

## 03-B · Déplacer sans aller-retour
**Phrase-concept** : deux pages de l'agenda. Jeudi, la place de 11 h est en creux, « Libre » ; vendredi, Hugo est à 16 h, « Déplacé ». Un câble va de l'une à l'autre. Ça prouve : le rendez-vous a bougé et l'agenda est à jour, sans un message.
**Pourquoi** : le câble entre les deux places était jugé « mieux, mais trop basique » (`trace-cable`). On garde le câble et on ajoute ce qui manquait d'après R57 : l'agenda, la personne, l'état.
**Référence** : `figma-31-02` (deux cartes à rangées, l'une au-dessus de l'autre, reliées par un trait à jointures).

| Dans la référence | On garde ? | Devient |
|---|---|---|
| carte du haut et ses rangées | oui | page « Jeudi 17 », trois heures, celle de 11 h en creux |
| trait vertical à jointures | oui | câble à segment bleu, coudé, de 11 h vers vendredi |
| carte du bas | oui, plus grande | page « Vendredi 18 », la séance de Hugo en relief |
| cartes centrées | non | en diagonale : on lit un changement de place |
| logos, coches, cadres pâles autour | non | un visage et un tag suffisent |

**Écarté**
- La traînée de contours : refusée avec ou sans barre (`trace-contours`, `barre-aucune`, R57).
- La barre à côté de la carte (`barre-grise`, R54). Pas de barres non plus dans les pages : une liste de trois noms n'a pas de types à ranger.
- La grille de deux jours avec une carte qui ressort : c'est 04-A.
- La conversation « je peux venir vendredi ? » : elle montre les messages que le bénéfice supprime.
- L'agenda de la semaine (`agenda-barres-plusieurs` : « beaucoup trop d'infos »).

**Test 3 s** : « Hugo était jeudi, il est maintenant vendredi. »

## 03-D · Les trous se remplissent
**Phrase-concept** : en haut, la liste d'attente, où la place de Léa est vide ; en bas, la journée, où Léa occupe les 14 h annulées. Ça prouve : l'annulation n'a pas laissé de trou.
**Pourquoi** : la v2 était « ça dépend » (`colonnes-barres-couleur`, `colonnes-neutres`). Le trou qui se remplit marchait ; on ne voyait pas **d'où vient Léa**, les petites colonnes ne disaient rien et l'accent était encore bleu. On garde le trou, on ajoute les gens qui attendent, on passe à trois heures lisibles et au vert.
**Référence** : `figma-26-02` (trois visages dont les traits se rejoignent vers un seul élément).

| Dans la référence | On garde ? | Devient |
|---|---|---|
| trois visages en rangée | oui | la liste d'attente ; celui du milieu est parti, son rond est en creux |
| traits qui se rejoignent | oui | mêmes traits arrondis, segment vert sur la branche de Léa |
| pilule sous les traits | oui, agrandie | la carte de Léa : visage, 14 h, tag vert « Reprise » |
| cercles concentriques | non | décor |
| – | ajout | la journée (13 h, 14 h, 15 h), creux « Annulée » sous Léa |

**Écarté**
- Les barres de couleur en haut des colonnes (R54) et les lignes squelette : remplacées par des noms.
- Griser les deux autres visages : griser veut dire « pas choisi », mais éteint l'image (`visages-gris`, `visages-un-couleur`) ; le rond vide dit déjà qui est parti.
- Trois cartes de patients avec leurs tags (`tags-un-bleu`) : bonne forme, mais la journée disparaît.
- La journée en liste verticale : trop proche de 03-B.

**Test 3 s** : « la place de 14 h a été annulée, Léa, qui attendait, l'a prise. »

## Contrôle
Une seule couleur d'accent par image, à deux endroits (R55) ; les visages ne comptent pas. Aucune icône, donc aucun carré blanc à poser (R56). Pas de pastille de marque (R47), pas de surlignage (R46), pas de barre (R54). Dates : jeudi 17 et vendredi 18 décembre 2026, et jeudi 11 h est bien vide dans 04-A.
Utilisations de `figma-31-02` et `figma-26-02` **non notées** sur la page « Références · Ruff » (consigne : ne rien écrire en ligne).

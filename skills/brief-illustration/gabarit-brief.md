# Gabarit d'un brief

Chaque variante a son brief écrit **et son schéma de structure** (`structures/<variante>.svg`).

```
# Brief d'illustration : <titre du bloc>
**Copie** : <titre> · <phrase>
**Format** : bento 569 × 597 (par défaut) | <l × h> · **Largeur** : <étroite, carrée ou large ; ce que ça impose à la composition> · **Fond** : <sable…> · **Case** : <fermée (sa couleur, son cadre : rien n'en sort), ouverte (même fond que la page) ou sans case (hero)>, R51

## 1. Du bénéfice au concept
1. Changement : avant, <ce que vit le client> ; après, <…>.
2. Piège du mot-clé (interdit) : <l'image évidente du titre>.
3. Moments-preuve possibles : juste avant <…> / pendant <…> / juste après <…>.
4. Contraste : <beaucoup → un, désordre → ordre, gris → couleur, vide → plein, en attente → fait…>.
5. Mécanique et famille.
6. Phrase-concept : Objet central : X. On voit : Y. Le contraste : Z. Ça prouve : W.

## 2. Les idées cherchées (au moins 5)
| # | Phrase-concept | Mécanique (famille) | Note /22 | Pourquoi |
**Choix** : n°…, n°…, n°… · **Recommandée** : n°… parce que <une phrase>.

## 3. Plan des 3 variantes
| Variante | Moment-preuve | Contraste | Mécanique | Famille | Objet central | Accent | Curseur |

## 4. Variante <A / B / C> : <nom>
**Phrase-concept** : …
**Référence** (une seule illustration, prise dans la Nappe ; à défaut une case recadrée d'une grille, jamais la grille entière ni la Section 1) :
`references/banque-nappe/img/<id>.jpg` (ou `sorties/<projet>/references/<case>.jpg` si recadrée), plus le lien du site d'origine quand il est connu, pour pouvoir la poser sous l'illustration.
| id (illustration) | Proportions de la case | Ce qu'on reprend (structure, composition, hiérarchie) | Ce qu'on adapte à la largeur | Ce qu'on laisse |

**De l'image à notre illustration** (retour de Louis du 06/12 : l'illustration doit **suivre la structure de la référence de près**, on doit la reconnaître ; la référence choisie d'abord, l'idée posée dedans ensuite, jamais l'inverse) :
| Dans la référence (ce qu'on voit, où, quelle taille) | On garde ? (utile à l'idée ? va avec la DA ?) | Devient chez nous (contenu + pièce de la DA) | Comment le représenter (garder la place, la taille relative, l'état) |
|---|---|---|---|
| ex. : 3 rangées empilées, celle du milieu sortie, plus large, icône verte | oui : c'est la structure | 3 tâches de Nodal, « Déclaration de TVA » sortie, petit carré blanc 6245:466, icône verte | même empilement, même décalage, les deux autres estompées comme dans l'image |
| ex. : la cloche en relief collée au bout de la ligne sortie | non tel quel : décor de l'image ; son rôle (l'agent) passe en rond blanc d'icône **dans** la pilule | — | — |

On suit la structure, mais **pas chaque élément** (R45) : un élément gardé doit servir l'idée et se dire avec une pièce de la DA. Icônes selon leur place (R41), liens d'un vers plusieurs en un seul tracé arrondi (R42), tags à la taille de la carte (R43).
Puis : **ce qu'on enlève** de l'image (et pourquoi), **ce qu'on ajoute** qui n'y est pas (le moins possible, et pourquoi). Si on ajoute plus de deux choses, c'est que la référence ne colle pas : en choisir une autre.

**Composition** : point focal (x %, y %) · ce qui descend en fondu · ce qui flotte entier · ce qui est coupé par le bord · profondeur (plans et opacités) · un seul accent.
**Fiche de construction** (du fond vers l'avant, une ligne par élément) :
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité / fondu | Matériau de la DA (pièce de `vocabulaire-da.md` : nom + id + rôle/couleur ; jamais d'ombres ni de rayons) |
**Structure** : `structures/<variante>.svg`
**Textes exacts** : <liste>
**Ce qui est nouveau** : illustration de la Section 1 la plus proche et en quoi ça diffère.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que … »
```

Positions et tailles toujours données. Textes de l'interface en français. Phrases courtes, sans jargon.

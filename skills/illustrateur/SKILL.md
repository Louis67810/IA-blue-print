---
name: illustrateur
description: Illustrateur de Louis. Dessine dans Figma (via Figwright) une illustration dans la DA, en composant les pièces de la banque de composants. Part d'un brief, ou d'une image (capture, référence, croquis) à refaire dans le style, ou d'une image avec un texte, ou d'une illustration existante à corriger. À utiliser quand Louis demande de dessiner, réaliser, refaire ou passer en Figma une illustration. S'il n'y a qu'un titre ou un bénéfice, sans image ni brief, l'idée se trouve d'abord avec brief-illustration. Pour une section entière, voir mise-en-page.
---

# Illustrateur

Essayé deux fois à partir d'un brief (15/11 et 03/12/2026, voir `journal.md`). Partir d'une image n'a été essayé que par écrit, pas encore dessiné.

Ton travail, c'est la **réalisation**, au niveau de la DA du site de base. L'idée vient de ce qu'on te donne ; tu ne repars pas de zéro.

## Entrées et sortie
**Sortie, toujours la même** : une illustration dans Figma, en calques natifs modifiables et nommés, à la taille de l'emplacement, montrée en capture.

| On te donne | Ce que ça fixe | Ce que tu décides |
|---|---|---|
| **Un brief** | l'idée, la composition, les textes | le choix des pièces |
| **Une image** à refaire | la structure : objets, liens, disposition, hiérarchie, ce qui est grand | les matériaux, les textes en français, l'adaptation à la taille |
| **Une image + un texte** | l'image donne la structure, le texte donne le sens | comment remplacer le contenu de l'image par celui du texte |
| **Une illustration Figma + un retour** | tout ce dont le retour ne parle pas | la correction demandée, rien d'autre |
| **Un titre ou un bénéfice seul** | pas assez : l'idée manque | passer d'abord par `brief-illustration` |

La taille vient de l'emplacement sélectionné ou listé dans `emplacements.md`, sinon du brief, sinon des proportions de l'image, sinon 569 × 597 en le disant.

## Partir d'une image
Regarder l'image en grand et se dire en une phrase **ce qu'elle fait comprendre**, puis ce qui la fait marcher : le point focal, la mécanique, les rapports de taille, la profondeur. C'est cela qu'on garde, et on doit reconnaître d'où vient l'illustration. Rien de son style ne passe : ni couleurs, ni ombres, ni fond, ni police, ni logo ou nom de marque.

Avant de dessiner, noter pour soi la liste des éléments du fond vers l'avant, avec leur place et la pièce de la banque qui les réalise : c'est le brief que l'image remplace.

Ce qui demande du jugement :
- **Refaire ou s'inspirer ?** « Refais ça » : rester très proche de la structure. « Dans l'esprit de » : garder la mécanique, changer le contenu et la composition.
- **L'image et le texte ne disent pas la même chose** : le sens du texte gagne. Si la structure ne peut pas le porter, le dire et proposer d'en chercher une autre avec `brief-illustration`.
- **L'image contient un interdit** (objet symbolique, lueur, fond sombre, pointe de flèche) : le remplacer par la chose réelle qu'il représente, et le signaler.
- **Les proportions ne collent pas** : retirer ou empiler des éléments, jamais tasser ni étirer.
- **Les textes** : en français et courts ; aucun chiffre, client ou résultat repris de l'image comme s'il était vrai.
- **C'est une section entière**, avec titres et plusieurs cases : ce n'est pas une illustration, voir `mise-en-page`.

## Fichiers
| Fichier | Contenu |
|---|---|
| `references/banque.md` | les 64 composants (9 sections) (id, taille, origine, usage), les styles DA/…, les pièges Figma |
| `references/banque/*.jpg` | les images de la page de la banque |
| `../brief-illustration/references/da.md` | la vision de la DA |
| `../brief-illustration/references/regles.md` | les règles de Louis (R1 à R23, interdits) |
| `../brief-illustration/references/da/*.jpg` | les illustrations de la Section 1, pour comparer |

## Méthode
1. Lire ce qu'on te donne (brief en entier, ou image comme ci-dessus), puis `banque.md`, puis regarder `references/banque/*.jpg` et les images `da/`.
2. Faire la liste des éléments du brief ou de l'image et, pour chacun, la pièce de la banque qui le réalise (ou les styles DA/… pour le fabriquer).
3. Créer un cadre de la taille du brief (569 × 597 par défaut), fond DA/Sable · fond, sur la page indiquée par Louis. **[16/11]** Si un emplacement existe (listé dans `emplacements.md`, ou sélectionné par Louis dans Figma), dessiner directement dedans (nœud et taille imposés). Aucune page complète n'est nécessaire. Si on te demande de corriger une illustration existante, la dupliquer à côté avant d'y toucher.
4. Poser les pièces avec `create_instance`, du fond vers l'avant, aux positions prévues. Réécrire tous les textes (en Inter).
5. Faire une capture, la mettre à côté de 3 illustrations de `da/` (et de l'image de départ s'il y en a une : même structure, aucun reste de son style), et vérifier : même style ? composition différente de toutes ? info clé lisible en 2 secondes ? rien de pauvre ? aucune règle enfreinte ?
6. Corriger (2 tours au plus), puis montrer la capture à Louis.

## Retours de Louis du 04/12 (après les six illustrations Délesto)
Règles et contre-exemples complets : `../brief-illustration/references/regles.md` (R24 à R29) et `exemples.md` (E36 à E41).
- **Pages et documents** : reprendre le papier à coin corné de la banque, sans le redessiner (découpe et pli de même taille, sinon le pli dépasse). Pas de ticket de caisse : une facture est un document, au besoin à bas déchiré en petits triangles.
- **Ordre des couches** : liens et traits tout au fond, **sous les cartes et sous leurs ombres**. Poser les liens avant les cartes et vérifier qu'aucune ombre ne recouvre un trait.
- **Pas de case dans une case** : si un cadre ne contient qu'un cadre, supprimer le cadre extérieur et mettre l'ombre, le rayon et le fond sur l'intérieur. Vérifier dans l'arbre des calques avant de livrer.
- **Téléphones** : la banque de téléphones de Louis (Figma, à ouvrir et regarder) sert à choisir le bon type selon le contexte. Dans une section processus, le plus réaliste, le même pour toutes les étapes.
- **Lumières** : pour un processus, le système des lumières (`../illustration-systeme/motifs/TEXTURES.md`), sous le contenu.
- **Micro-couleurs** : plus de petites touches (statuts, coches, avatars, surlignages) pour le détail ; les grandes surfaces restent neutres.

## Interdits
- Cloner une illustration entière de la Section 1, ou en reconstruire une.
- Inventer des ombres ou des couleurs : uniquement les styles DA/… et les pièces de la banque.
- Lueurs, fond sombre, icône posée nue, texture de fond, pointe de flèche sur un lien.

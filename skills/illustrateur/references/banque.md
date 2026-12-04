# Banque de composants · DA du site de base

Figma : page **« Banque · composants (15/11) »** (6110:17). Images de la page : `references/banque/*.jpg` (6110-834 = mode d'emploi, 6110-18 à 6110-22 = sections 1 à 5, 6175-385 à 6175-388 = sections 6 à 9).
**64 composants** en 9 sections : 1 Contenants, 2 Liens et lignes, 3 Objets en relief, 4 Interface, 5 Appareils et curseurs, 6 Notifications et messages, 7 Contrôles et indicateurs, 8 Cartes et graphiques, 9 Logos, avatars et fonds. Les sections 6 à 9 et 3 liens de la section 2 ont été ajoutés par Louis le 25/11 puis rangés.
Toutes les pièces viennent des vraies illustrations de la Section 1 (page Design, 6002:4), détachées une par une. Ce sont des **matériaux**, pas des illustrations.

## Modifié par Louis, relevé le 03/12/2026
**Figma fait foi.** Les ids n'ont pas changé, les composants si. Toujours `create_instance` depuis la page en direct, jamais recopier une pièce d'une illustration déjà faite : les anciennes gardent l'ancien bleu.
- **Le bleu de marque passe de l'indigo #3745F1 au bleu ciel #4FB4F2** : style DA/Bleu, pastille de marque (6110:767), avatar d'agent (6110:772), pilule de statut (6110:773), bouton à menu (6110:777), anneau (6110:779), pilule de relais (6175:427), marque seule (6175:441), avec leurs ombres.
- **Courbe montante (6175:433)** : la zone sous la courbe est hachurée.
- Un brief écrit avant le 03/12 peut encore citer #3745F1 : lire « DA/Bleu ».

## Règle d'usage
- On compose une illustration **nouvelle** avec ces pièces, d'après un brief (`brief-illustration`). Jamais une pièce seule, jamais une illustration de la Section 1 reconstruite.
- Poser une pièce = `create_instance` du composant (id ci-dessous), puis la placer, la redimensionner et réécrire ses textes.
- Ce qui n'est pas dans la banque se fabrique avec les **styles DA/…** (ci-dessous), jamais avec des valeurs inventées.

## Composants · sections 1 à 5 (33)
| Id | Composant | Taille | Vient de | Usage |
|---|---|---|---|---|
| 6110:754 | DA / Contenant / Cadre double | 307 × 356 | 6002:360 | Fenêtre d'interface posée dans un cadre beige. Contenu à poser dans « Intérieur blanc » (remplit le cadre quand on l'agrandit). |
| 6110:755 | DA / Contenant / Socle (patte) | 238 × 51 | 6002:360 | Sous un cadre double ou un objet, centré, chevauche le bas de 10 à 20 px. |
| 6110:756 | DA / Contenant / Fond d'appli flouté | 569 × 597 | 6002:360 | Contexte estompé : vraie appli floutée + fondu vers le sable. Mettre tout au fond. |
| 6110:757 | DA / Contenant / Rangée carte blanche | 258 × 58 | 6002:4968 | Rangée de liste en relief (logo + 2 lignes squelette + bouton). La rangée mise en avant : plus grande, décalée ; les autres à 60–80 % d'opacité. |
| 6110:758 | DA / Contenant / Rangée active (creux sable) | 219 × 46 | 6018:98 | Rangée sélectionnée, en creux sable. |
| 6110:759 | DA / Contenant / Rangée bordée | 177 × 32 | 6018:98 | Petite rangée secondaire autour d'une rangée active. |
| 6110:760 | DA / Lien / Lignes fines en éventail | 803 × 122 | 6002:360 | 8 lignes pâles qui partent sous un socle ou un objet. Décor d'ancrage, pas un lien (R23 : pas à chaque fois). |
| 6110:761 | DA / Lien / Jointure | 8 × 8 | 6002:4539 | Rond blanc au bout d'un lien. Jamais de pointe de flèche (R15). |
| 6110:762 | DA / Lien / Contour en écho | 129 × 271 | 6002:669 | 2–3 contours pâles autour d'un objet symbolique (R23). |
| 6110:763 | DA / Lien / Orbites | 428 × 206 | 6002:4968 | Deux ellipses fines autour d'une pastille / d'un objet central. |
| 6110:764 | DA / Lien / Câble droit | 220 × 60 | nouveau, d'après 6002:360 | Trait #CECBCA 1 px + reflet blanc 1 px dessous, jointure à chaque bout. Étirer l'instance : le trait suit, les jointures restent aux bouts. |
| 6110:765 | DA / Lien / Câble coudé | 220 × 180 | idem | Câble à deux coudes arrondis (rayon 20). Retourner (flip) si besoin. |
| 6110:766 | DA / Lien / Câble courbe | 220 × 180 | idem | Câble en S. |
| 6110:767 | DA / Objet / Pastille de marque | 64 × 86 | 6002:4968 | Le produit. Seul objet qui peut garder le très léger halo bleu dessous. |
| 6110:768 | DA / Objet / Bouclier en relief | 254 × 271 | 6002:669 | Sécurité. À intégrer dans un mécanisme, pas seul tel quel. |
| 6110:769 | DA / Objet / Nuage en relief | 449 × 351 | 6018:354 | Objet contenant (tuiles de logos dans sa cuvette). |
| 6110:770 | DA / Objet / Plateau d'avatars | 208 × 58 | 6002:669 | Ancre en bas : des humains concernés (R23). |
| 6110:771 | DA / Objet / Tuile de logo | 65 × 65 | 6018:98 | Logo d'outil dans une tuile bombée ; secondaires à 30 %. |
| 6110:778 | DA / Objet / Tuile d'icône | 45 × 45 | 6019:186 | Toute icône dans une tuile blanche, jamais nue (R21). |
| 6110:772 | DA / Objet / Avatar d'agent | 56 × 56 | conventions da.md | Un agent = pastille ronde pastel + marque bleue. Fond : DA/Pastel · … |
| 6110:773 | DA / Interface / Pilule de statut IA | 286 × 42 | 6018:264 | « L'agent prépare… » : marque + texte + chargement. |
| 6110:774 | DA / Interface / Étiquette d'état | 114 × 29 | 6002:4539 | Petite étiquette avec icône (« Problème »). Pas de majuscules par réflexe. |
| 6110:775 | DA / Interface / Infobulle sombre | 144 × 231 | 6002:4539 | Pilule sombre à 2 zones + tige + point. Toujours accrochée à un point (R16). Textes d'exemple en anglais : à réécrire. |
| 6110:776 | DA / Interface / Poignées de sélection | 274 × 42 | 6019:186 | Cadre fin à 4 poignées : « cet élément est choisi ». |
| 6110:777 | DA / Interface / Bouton bleu à menu | 220 × 38 | 6019:186 | Action principale ; le curseur se pose sur son coin bas-droit (R17). |
| 6110:779 | DA / Interface / Anneau de pourcentage | 28 × 28 | 6019:6 | Anneau fin + chiffre précis à côté. |
| 6110:780 | DA / Interface / Courbe et zone | 570 × 200 | 6002:4539 | Courbe fine + aplat dégradé + infobulle sur un point. Couleur de la courbe à adapter. |
| 6110:781 | DA / Interface / Rangée squelette | 240 × 32 | nouveau | Rond + ligne forte + ligne grise. |
| 6110:782 | DA / Interface / Ligne forte | 120 × 8 | nouveau | Remplace un titre secondaire. |
| 6110:783 | DA / Interface / Ligne grise | 176 × 6 | nouveau | Remplace un texte secondaire. |
| 6110:784 | DA / Appareil / Téléphone | 569 × 442 | 4001:52083 | Téléphone vide (barre d'état, encoche, écran blanc). Contenu idéalisé dedans. |
| 6110:785 | DA / Appareil / Fenêtre de navigateur | 520 × 360 | nouveau | 3 points + 1 onglet ; contenu dans « Contenu ». |
| 6110:786 | DA / Curseur / Curseur nommé | 81 × 46 | 6019:186, corrigé | Flèche + étiquette **rectangle à coins arrondis (rayon 8)**, pas une pilule. Couleur : DA/Vert curseur, un pastel, DA/Bleu. |

## Composants · ajoutés le 25/11 (31)
| Id | Composant | Taille | Vient de | Usage |
|---|---|---|---|---|
| 6175:442 | DA / Lien / Faisceau d'arcs | 375 × 130 | 4001:52274 | Arcs bleus très pâles qui partent d'un point : « ça se diffuse partout ». Rare. |
| 6175:443 | DA / Lien / Câble avec segment actif | 37 × 78 | 6002:4539 | Câble gris dont un segment est bleu : le flux en cours. |
| 6175:444 | DA / Lien / Connexion active verte | 1 × 57 | 6018:98 | Trait vert lumineux. C'est une lueur : seulement avec l'accord de Louis. |
| 6175:418 | DA / Notification / Notification d'alerte | 196 × 45 | 6002:786 | Tuile rouge à icône + titre + action en gris + bouton fermer sombre. Une seule par illustration. Textes anglais à réécrire. |
| 6175:419 | DA / Notification / Message de canal | 303 × 46 | 6018:218 | Logo du canal dans une tuile + nom + message. |
| 6175:420 | DA / Notification / Message de canal bordé | 252 × 46 | 6018:218 | Variante avec liseré ; plusieurs en cascade décalée = plusieurs canaux. |
| 6175:421 | DA / Notification / Message en creux sable | 182 × 37 | 6018:264 | Message posé dans un creux sable (cadran, socle). |
| 6175:422 | DA / Notification / Pile de messages estompée | 154 × 43 | 6018:264 | Deux messages empilés, celui du fond pâle et coupé. |
| 6175:423 | DA / Notification / Grille d'assistance humaine | 383 × 168 | 4001:52213 | Grille de vignettes : quelques photos d'humains, le reste vide. Le relais vers un humain. |
| 6175:417 | DA / Contrôle / Interrupteur | 44 × 22 | 6002:4417 | **Ensemble de variantes** : propriété `État` = `Activé` (vert, 6175:415) ou `Désactivé` (gris, 6175:416). Instancier la variante voulue. La variante grise est retournée en miroir : ne pas la re-retourner. |
| 6175:424 | DA / Contrôle / Liste à interrupteurs | 343 × 183 | 6002:4417 | Rangées icône + nom + phrase + interrupteur ; la dernière s'estompe. |
| 6175:425 | DA / Contrôle / Infobulle claire d'alerte | 72 × 26 | 6002:786 | Infobulle blanche à pointe, icône rouge, posée sur un point. |
| 6175:426 | DA / Contrôle / Bulles de langue | 535 × 26 | 6002:1110 | 7 bulles à drapeau ; en garder 1 ou 2, posées sur une carte du monde. |
| 6175:427 | DA / Contrôle / Pilule de passage de relais | 223 × 37 | 4001:52274 | **À corriger avant usage** : remplacer l'étoile par la marque (pas d'étoile ✦) et le texte « Botwise ». |
| 6175:428 | DA / Contrôle / Pilule de statut sans marque | 286 × 40 | 6018:264 | Statut en cours + chargement, sans pastille. Texte à réécrire. |
| 6175:429 | DA / Contrôle / Cadran chronomètre | 253 × 157 | 6018:264 | Demi-cercle gradué + chiffres de chrono + aiguilles : la vitesse. |
| 6175:430 | DA / Contrôle / Plateau en perspective | 237 × 144 | 6018:264 | Plateau sable en perspective où tombent des messages ou des cartes. |
| 6175:431 | DA / Carte et graphique / Carte du monde (contours) | 568 × 398 | 6002:786 | Carte estompée en fond, fondue sur les bords. |
| 6175:432 | DA / Carte et graphique / Carte du monde en points | 918 × 302 | 6002:1110 | Trame de points beige, quelques points bleus actifs : « partout ». |
| 6175:433 | DA / Carte et graphique / Courbe montante bleue | 577 × 231 | 6002:714, refaite par Louis | Courbe bleue qui monte + **zone hachurée en biais** (plus d'aplat uni) + grille pointillée + infobulle sombre. |
| 6175:434 | DA / Carte et graphique / Trajet d'alerte | 52 × 51 | 6002:786 | Trait rouge entre deux points rouges : un trajet suspect. |
| 6175:435 | DA / Carte et graphique / Repères d'alerte | 133 × 26 | 6002:786 | Pastilles rouges à icône posées sur une carte. |
| 6175:436 | DA / Logo et avatar / Pastilles de logo 18 px | 246 × 18 | 6002:4539 | Petits logos d'outils dans une pastille blanche. |
| 6175:437 | DA / Logo et avatar / Rangée de logos bombés | 414 × 44 | 6002:4968 | 6 logos dans des tuiles rondes bombées ; prendre ceux utiles. |
| 6175:438 | DA / Logo et avatar / Avatars photo fond sable | 218 × 47 | 6002:669 | Photos rondes 47 px sur fond sable : humains discrets. |
| 6175:439 | DA / Logo et avatar / Avatars photo fond couleur | 192 × 42 | 6002:669 | Photos rondes 42 px sur fond de couleur : humains mis en avant. |
| 6175:440 | DA / Logo et avatar / Fonds texturés | 19 × 119 | 6002:669 | Motifs de couleur utilisés derrière les avatars. |
| 6175:441 | DA / Logo et avatar / Marque seule | 23 × 19 | 6018:264 | Logo de marque bleu seul, à poser dans une pastille ou une tuile. |
| 6175:475 | DA / Curseur / Flèche seule | 20 × 22 | 6018:98 | Flèche noire sans étiquette (section 5) : curseur anonyme, ou à combiner avec une autre étiquette. |

Les pièces qui contiennent plusieurs éléments (bulles de langue, logos, avatars) : instancier puis masquer ou supprimer ceux qui ne servent pas (detach_instance si besoin).

## Styles (panneau de droite de Figma)
- **Ombres** : DA/Ombre · carte flottante, · rangée, · pilule, · pastille de marque, · jointure, · curseur, · étiquette ; DA/Relief · socle, · creux.
- **Couleurs** : DA/Sable · fond (#F7F5F3), · creux (#F3F0ED), · foncé (#EFEBE7) ; DA/Trait (#D6D0C8) ; DA/Câble (#CECBCA) ; DA/Squelette (#ECE7E1) ; DA/Encre (#1A1A1A) ; DA/Texte (#595959) ; DA/Texte secondaire (#707070) ; DA/Bleu (**#4FB4F2**, bleu ciel ; l'ancien #3745F1 est abandonné) ; DA/Vert curseur (#22B45E) ; DA/Pastel · orange, bleu, violet, rose ; DA/Rouge pâle.
- **Textes** : DA/Texte · titre de ligne (Inter Semi Bold 14), · secondaire (Inter Medium 11), · micro (9,5), · chiffre clé (Inter Semi Bold 34), · étiquette mono (DM Mono Medium 10).

## Pièges Figma connus
- Les textes clonés de la base sont souvent en « Inter Tight » : ils ne se modifient pas. Recréer le texte en Inter (même place), supprimer l'ancien.
- Les pièces clonées ont souvent des contraintes « Scale » : passer les enfants en Min avant d'agrandir un parent.
- Faire les modifications en petits lots (5 à 10 opérations) et vérifier par capture : un lot qui « expire » peut quand même avoir été appliqué.

## Pas encore dans la banque
Relevé par l'illustrateur (`journal.md`) : coche ; bouton bleu et bouton blanc sans menu ; étiquette pastel sans icône ; infobulle à une seule zone ; couleurs de curseur orange (#DA7D36) et rose (#E5689E). Et aussi : document de notes surligné, calendrier en semaine, graphique en barres. En attendant, les fabriquer avec les styles DA/… et le noter dans `journal.md`.

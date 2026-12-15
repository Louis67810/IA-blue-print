# Banque de composants · DA du site de base

Figma : page **« Banque · composants (15/11) »** (6110:17). Images de la page : `references/banque/*.jpg` (6110-834 = mode d'emploi, 6110-18 à 6110-22 = sections 1 à 5, 6175-385 à 6175-388 = sections 6 à 9).
**61 composants** en 9 sections, plus des **pièces à cloner** (téléphones réalistes, boutons, papier corné…) : 1 Contenants, 2 Liens et lignes, 3 Objets en relief, 4 Interface, 5 Appareils et curseurs, 6 Notifications et messages, 7 Contrôles et indicateurs, 8 Cartes et graphiques, 9 Logos, avatars et fonds. Les sections 6 à 9 et 3 liens de la section 2 ont été ajoutés par Louis le 25/11 puis rangés.
Toutes les pièces viennent des vraies illustrations de la Section 1 (page Design, 6002:4), détachées une par une. Ce sont des **matériaux**, pas des illustrations.

## Modifié par Louis, relevé le 04/12/2026
- **Retiré** : « Poignées de sélection » (6110:776). Le composant n'existe plus. Ne pas le refaire ; un brief qui le demande : montrer le choix par le curseur nommé ou par l'élément mis en avant.
- **Ajouté** : téléphones réalistes, boutons, tuile vide, page à coin corné, pilule blanche (« Pièces à cloner », plus bas).
- Les 61 autres composants n'ont pas bougé.
- **Trois illustrations corrigées par Louis** à côté des miennes, à regarder avant de dessiner : `banque/corrections-louis-04-12.jpg` (A1 6244:88, B1 6244:325, C1 6244:388). Ce qu'elles montrent : une seule carte au lieu d'une carte dans une cuvette ; la pilule détachée de l'objet ; les vrais boutons de la banque ; une petite tuile plate et discrète dans un document.

## Modifié par Louis, relevé le 03/12/2026
**Figma fait foi.** Les ids n'ont pas changé, les composants si. Toujours `create_instance` depuis la page en direct, jamais recopier une pièce d'une illustration déjà faite : les anciennes gardent l'ancien bleu. Seule exception : les « Pièces à cloner » listées plus bas.
- **Le bleu de marque passe de l'indigo #3745F1 au bleu ciel #4FB4F2** : style DA/Bleu, pastille de marque (6110:767), avatar d'agent (6110:772), pilule de statut (6110:773), bouton à menu (6110:777), anneau (6110:779), pilule de relais (6175:427), marque seule (6175:441), avec leurs ombres.
- **Courbe montante (6175:433)** : la zone sous la courbe est hachurée.
- Un brief écrit avant le 03/12 peut encore citer #3745F1 : lire « DA/Bleu ».

## Règle d'usage
- On compose une illustration **nouvelle** avec ces pièces, d'après un brief (`brief-illustration`). Jamais une pièce seule, jamais une illustration de la Section 1 reconstruite.
- Poser une pièce = `create_instance` du composant (id ci-dessous), ou `clone_node` pour les « Pièces à cloner », puis la placer, la redimensionner et réécrire ses textes.
- Ce qui n'est pas dans la banque se fabrique avec les **styles DA/…** (ci-dessous), jamais avec des valeurs inventées.

## Tags et pastille d'icône, ajoutés par Louis le 05/12/2026
Page « Illustrations · 3 nouveaux briefs (04/12) » (6261:549), section **« tag » (6264:216)**. Image : `banque/6264-216.png`. Ce sont des cadres en auto-layout : `clone_node`, puis réécrire le texte (la largeur suit). **Règle R30 : tout état et toute coche viennent d'ici, on n'en refait jamais.**

Tous font 18 px de haut, rayon plein, texte de 9 px. Fond = la couleur à 20 %, texte et icône dans la couleur pleine.
| Couleur | Texte seul | Point | Coche | Autre | Quand |
|---|---|---|---|---|---|
| **Gris** (fond #F3F0ED, texte #595959) | 6264:308 | 6264:332 | 6264:237 | **6264:241 rond qui tourne** | **le plus courant**. Rond qui tourne : en attente, relancé, en cours, occupé. Coche grise : fait, sans importance particulière |
| **Bleu** (#01A3E3) | 6264:220 | 6264:233 | 6264:225 | | **validé** : payé, confirmé, signé. Rare |
| Violet (#9747FF) | 6264:222 | 6264:282 | 6264:266 | | très rare, pour distinguer une catégorie |
| Orange (#C8892A) | 6264:401 | 6264:289 | 6264:285 | | très rare |
| Vert (#2AC44B) | 6264:306 | 6264:296 | 6264:292 | | très rare |

- Le bleu des tags (#01A3E3) n'est pas exactement DA/Bleu (#4FB4F2) : garder celui du tag.
- Le texte est en Inter Tight : si `set_text` refuse, créer un texte Inter Tight Medium 9 dans le tag et supprimer l'ancien.
- La pilule blanche à pastille (6245:461, plus bas) reste pour un état **posé hors de toute interface**, à côté d'un objet. Dans une liste, un tableau ou une carte : un tag.

### Pastille d'icône plate (R31)
**Modèle vide prêt à cloner : 6267:724** (page « Illustrations · Nodal · 3 briefs (05/12) », 6265:447) : la pastille de Louis sans icône, centrée, taille fixe. Cloner, redimensionner (26, 22, 18 ou 14 px selon la place), puis `import_svg` de l'icône Heroicons outline dedans (environ la moitié de la taille : 14 px dans 26, 10 dans 18, 8 dans 14). Sert aussi pour les **agents, outils et services** : jamais de rond pastel avec la marque (E45).

| Id | Pièce | Taille | Usage |
|---|---|---|---|
| 6264:409 | rond sable #F3F0ED, sans ombre, icône 16 px #333333 | 32 × 32 | **toute icône qui est un détail dans une interface, un document, une liste, un calcul**. Remplacer l'icône par une icône **Heroicons au trait** (outline, jamais solid), même gris pour toutes |

L'icône d'exemple (enveloppe) vient de svgrepo. **[08/12] Les Heroicons sont dans `heroicons/outline/`** (à côté de ce fichier) : `python heroicons/heroicon.py <nom> #333333` puis `import_svg`, 16 px. Aucune autre bibliothèque. Les tuiles bombées (6110:778, 6245:449 + 450) restent pour une icône qui est le sujet de l'illustration.

## Pièces à cloner, relevées le 04/12/2026
Ajoutées ou choisies par Louis. Ce sont de **simples cadres, pas des composants** : `clone_node`, puis déplacer la copie dans l'illustration. `create_instance` ne marche pas dessus. Ne jamais modifier l'original. Images : `banque/telephones-et-papier.jpg`, `banque/6245-419.jpg`, `banque/6110-21.jpg`.

### Téléphones réalistes (R27)
Même iPhone à bord métal pour les quatre premiers, 243 × 500, écran blanc. Le 6110:784 reste le téléphone **simple**, pour un décor ou un fond.
| Id | Page | Écran | Quand |
|---|---|---|---|
| 6251:386 | Banque, fiche 6248:139 | e-mail ouvert | **modèle par défaut** : une action ou un message lu dans une application |
| 6248:257 | Banque | scène 378 × 371 : le même téléphone, une pilule « génère une réponse », un téléphone pâle de chaque côté, fondu bas | voir comment Louis pose le téléphone. À étudier, pas à copier entière |
| 4001:2256 | Design (1:8) | conversation avec bulles | un échange en cours. Bulles encore en ancien bleu : passer en DA/Bleu |
| 4001:2402 | Design (1:8) | assistant avec réponses rapides | le client choisit une réponse. « Message… » encore en ancien bleu |
| 4001:52028 | Design (1:8) | écran verrouillé **sombre**, pile de notifications, 360 × 742 | une notification isolée. Fond sombre : demander à Louis, ou garder la structure avec un fond clair |

- **Vider l'écran du 6251:386** : le contenu est dans le cadre « Frame 2147240096 ». Masquer « Open Mail icons Top », « Title Message » et « Sender » ; garder l'heure, l'encoche et les icônes d'état.
- **Fondre le bas** : le téléphone sort du cadre, puis un dégradé de transparent vers la **couleur exacte du fond** (modèle 6255:445, réglé sur #F7F5F3).
- Textes d'exemple en anglais : réécrire en français, en Inter Tight Medium.
- Dans une section « processus », le même téléphone à toutes les étapes.

### Boutons (section « CTA » 6245:419)
| Id | Pièce | Taille | Usage |
|---|---|---|---|
| 6245:425 | Bouton noir à chevron | 144 × 51 | l'action à faire. Le curseur se pose sur son coin bas-droit (R17) |
| 6245:423 | Bouton noir | 102 × 47 | l'action, sans chevron |
| 6245:421 | Bouton sable | 108 × 47 | l'autre choix, à côté du noir |

Auto-layout : la largeur suit le texte. « Send message », « Join Waitlist » et « Contact us » sont des exemples : toujours les remplacer par le texte du brief.

### Page à coin corné (R24)
| Id | Page | Pièce | Usage |
|---|---|---|---|
| 4001:1503 | Design (1:8) | **coin soulevé réaliste**, 122 × 124, coin en bas à droite : pli, ombre portée sur la page, grain léger | la page est l'objet central. C'est celui que Louis a posé sur la facture B1 |
| 6244:309 | Délesto variantes (6241:163) | le même, déjà tourné pour un coin **en haut à droite** | le plus simple à cloner. Poser à **(droite − 118,3 ; haut + 116)** |
| 6244:113 | Délesto variantes | document entier à pli plat (papier 6244:114 + pli 6244:115, 30 × 30) | **retiré du kit web le 11/12** : prendre « DA / Document · coin corné réaliste » 6334:485 (web : `document-coin-corne`). Louis l'avait gardé tel quel sur A1 |

- Le coin soulevé cache l'angle de la page avec une forme « Rectangle 34624508 » (6244:310, #F7F5F3). **La mettre à la couleur du fond réel**, sinon un carré clair apparaît : c'est visible sur B1, dont le fond est #EFEBE7.
- Pli plat : la découpe du papier et le pli ont la même taille.
- **Corrigé le 05/12** : le pli de 4001:1503 et 6244:309 était décalé d'environ 3 px vers l'intérieur, une bande blanche de papier restait entre le pli et le bord. Le pli doit toucher exactement le bord droit et le bord du haut (ou du bas). 4001:1503 est maintenant à (59 ; 9,7) dans sa feuille. Toujours vérifier en capture ×6 qu'il ne reste pas de liseré blanc.

### Pilule blanche à pastille
| Id | Page | Taille | Usage |
|---|---|---|---|
| 6245:461 | Délesto variantes | 173 × 37 | état ou résultat : « Prêt à relire · 18:30 ». Pastille bleue ronde à gauche, texte Inter Medium 14, ombre bleue douce dessous |

Louis l'a mise à la place de ma pilule bleu pâle sur B1 et de la pilule de statut sur A1. Posée **à côté** de l'objet, sans le chevaucher. Son icône est une étoile ✦, que `regles.md` interdit : tant que Louis n'a pas tranché, mettre une coche (« Payée ») ou la marque à la place.

### Tuiles d'icône (fiche 6110:629)
| Id | Pièce | Taille | Usage |
|---|---|---|---|
| 6245:449 + 6245:450 | plaque sable + pastille blanche | 48 × 48, 34 × 34 | la tuile **vide** : cloner les deux, puis poser l'icône (exemple : 6245:451, violet #5B4BD8, trait 1,7). **[06/12] Pas pour les éléments importants qu'on relie : là, le composant complet 6110:778, logo masqué, icône en couleur par-dessus (R37).** |
| 6245:466 | **petit carré blanc : l'icône par défaut** (R56, choix de Louis du 15/12) | 36 × 36 (carré visible ≈ 26) | instance de 6110:778 dont le logo et la plaque sont masqués ; poser dedans une icône Heroicons (≈ 55 % du carré) |

## Composants · sections 1 à 5 (32)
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
| 6110:777 | DA / Interface / Bouton bleu à menu | 220 × 38 | 6019:186 | Action principale ; le curseur se pose sur son coin bas-droit (R17). |
| 6110:779 | DA / Interface / Anneau de pourcentage | 28 × 28 | 6019:6 | Anneau fin + chiffre précis à côté. |
| 6110:780 | DA / Interface / Courbe et zone | 570 × 200 | 6002:4539 | Courbe fine + aplat dégradé + infobulle sur un point. Couleur de la courbe à adapter. |
| 6110:781 | DA / Interface / Rangée squelette | 240 × 32 | nouveau | Rond + ligne forte + ligne grise. |
| 6110:782 | DA / Interface / Ligne forte | 120 × 8 | nouveau | Remplace un titre secondaire. |
| 6110:783 | DA / Interface / Ligne grise | 176 × 6 | nouveau | Remplace un texte secondaire. |
| 6110:784 | DA / Appareil / Téléphone | 569 × 442 | 4001:52083 | Téléphone **de style DA** (bord beige, écran blanc). C'est lui dès qu'une autre illustration DA est visible à l'écran (R33). L'iPhone réaliste seulement quand il est seul à l'écran. |
| 6110:785 | DA / Appareil / Fenêtre de navigateur | 520 × 360 | nouveau | 3 points + 1 onglet ; contenu dans « Contenu ». |
| 6110:786 | DA / Curseur / Curseur nommé | 81 × 46 | 6019:186, corrigé | Flèche + étiquette **rectangle à coins arrondis (rayon 8)**, pas une pilule. Couleur : DA/Vert curseur, un pastel, DA/Bleu. |

## Composants · ajoutés le 25/11 (29)
| Id | Composant | Taille | Vient de | Usage |
|---|---|---|---|---|
| 6175:442 | DA / Lien / Faisceau d'arcs | 375 × 130 | 4001:52274 | Arcs bleus très pâles qui partent d'un point : « ça se diffuse partout ». Rare. |
| 6175:443 | DA / Lien / Câble avec segment actif | 37 × 78 | 6002:4539 | Câble gris dont un segment est bleu : le flux en cours. Permis sur les liens (R35), sera animé plus tard. |
| 6175:444 | DA / Lien / Connexion active verte | 1 × 57 | 6018:98 | Trait vert lumineux. Seulement avec l'accord de Louis, une seule par illustration, avec un arc vert sur la tuile (6110:771). Connexion très forte (R36). |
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
- **Textes** : **police Inter Tight Medium (R32), pas les styles DA/Texte qui sont en Inter** ; garder leurs tailles. DA/Texte · titre de ligne (Inter Semi Bold 14), · secondaire (Inter Medium 11), · micro (9,5), · chiffre clé (Inter Semi Bold 34), · étiquette mono (DM Mono Medium 10).

## Pièces ajoutées par Louis le 07/12 (page 6279:212, ligne v4)
| Pièce | Id à cloner | Usage |
|---|---|---|
| Rond blanc d'icône | `6295:411` (04-B v4) | 38 × 38, blanc, rayon 100, auto-layout padding 10, ombres beiges en couches ; icône Heroicons au trait en couleur 18 px dedans. Pour les éléments séparés et importants (agents, outils branchés). Remplacer l'icône après le clone. |
| Tuile de fonction | `6295:501` (04-D v4) | groupe : tuile 6110:778 à 54 px + icône au trait couleur 20 px. Pour des fonctions en rangées séparées, pas les lignes d'une même carte (R53). |
| Tracé « un vers plusieurs » | `6295:425` (04-B v4) | vecteur, trait 1 px #CECBCA, coins arrondis 7 px. SVG : `<svg width="250" height="74" viewBox="0 0 250 74" fill="none"><path d="M0.5 74V65C0.5 61.134 3.63401 58 7.5 58H45M249 74V65C249 61.134 245.866 58 242 58H205M205 58V74M205 58H125M45 58V74M45 58H125M125 58V0" stroke="#CECBCA"/></svg>`. Cloner et redimensionner, ou adapter les x des descentes et `import_svg`. |
| Panneau de menu | `6295:522` (06-A v4) | cadre pleine hauteur, fond #EEE7DF à 50 %, qui porte les lignes du menu. |

## Pièges Figma connus
- **Poser une image locale** (référence sous l'illustration) : `import_image` ne lit ni `localhost` ni les fichiers ; une URL https publique marche. Sinon, passer l'image en base64 **par bandes** : la réduire (≈ 240 px), la découper en bandes de 30 px (≤ 2 000 caractères chacune), les poser l'une sous l'autre dans un cadre, puis vérifier en capture (une bande abîmée se refait en deux). Une seule image de 7 000 caractères ou plus arrive abîmée.
- **Inter Tight se charge bien** (vérifié le 05/12 : `create_text` puis `set_text_properties` en Inter Tight Medium, puis `set_text`). Si un texte cloné refuse `set_text`, créer un nouveau texte en Inter Tight Medium à la même place et supprimer l'ancien. Ne plus repasser en Inter.
- Les pièces clonées ont souvent des contraintes « Scale » : passer les enfants en Min avant d'agrandir un parent.
- Faire les modifications en petits lots (5 à 10 opérations) et vérifier par capture : un lot qui « expire » peut quand même avoir été appliqué.

## Pas encore dans la banque
Relevé par l'illustrateur (`journal.md`) : bouton bleu sans menu ; icônes Heroicons au trait dans le fichier ; **document à bas déchiré en petits triangles** (R24) ; écran verrouillé clair ; photo ronde seule ; étiquette pastel sans icône ; infobulle à une seule zone ; couleurs de curseur orange (#DA7D36) et rose (#E5689E). Et aussi : document de notes surligné, calendrier en semaine, graphique en barres. En attendant, les fabriquer avec les styles DA/… et le noter dans `journal.md`.

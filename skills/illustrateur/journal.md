# Journal de l'illustrateur

## 15/11/2026 · Premier test : 1A, 2A, 3A (agents IA)
Page Figma « Illustrations · agents IA (15/11) » (6115:3). Cadres 6115:4 (1A), 6115:5 (2A), 6115:6 (3A).

### Pièces qui manquent dans la banque
- **Couleurs des curseurs Robert et Alisa** : pas de style. Relevées sur 6019:263 : orange #DA7D36, rose #E5689E. À créer : « DA/Curseur · orange », « DA/Curseur · rose ».
- **Vert pâle de coche** (« traité ») : pas de style. Fabriqué avec DA/Vert curseur à 16 %.
- **Coche / case à cocher / bouton icône actif** : rien dans la banque. Faits en SVG à la main (coche verte dans un rond, case noire cochée, bouton « archiver » noir).
- **Boutons simples** (blanc bordé « Modifier », bleu plein « Valider ») : le seul bouton de la banque a un menu (chevron). Il faut un « Bouton bleu » et un « Bouton blanc » sans menu.
- **Étiquette pastel sans icône** (« En attente ») : l'étiquette d'état a une icône et une ombre rouge. Faite à la main.
- **Courbe montante + zone hachurée** : la « Courbe et zone » de la banque est une courbe rouge qui descend, avec aplat dégradé, sans hachures. J'ai généré la courbe et les hachures en SVG (script Python). À ajouter : une zone hachurée bleue réutilisable.
- **Infobulle à une seule zone** : la banque n'a que la version à deux zones (textes anglais en Inter Tight). Détachée, zone droite supprimée, texte recréé en Inter.
- **Point de courbe** (pastille blanche 26 px avec coche) : fabriqué (rond blanc + style DA/Ombre · pastille de marque).
- **Logo Gmail seul** (petit, pour un onglet) : la tuile de logo fait 65 px avec des anneaux. Importé en SVG.
- **Grille en pointillés** : faite avec un rectangle 1 px, trait du haut seulement, tirets 4/4.

### Pièges Figma rencontrés
- **`batch` refuse** apply_style_to_node, set_position, reorder_nodes, reparent_nodes. Les faire un par un. `move_nodes` (déplacement relatif) passe en batch.
- **Enfant d'instance** : on ne peut pas le déplacer (relative-transform) ; le redimensionner est accepté mais ne change rien à l'écran. Pour l'étiquette du curseur (« Réponse », « Archive » trop longs pour 60 px), il a fallu **détacher** l'instance.
- **Curseur nommé** : l'étiquette a une largeur fixe de 60 px. À refaire en auto-layout (largeur qui suit le texte) dans la banque.
- **Contraintes SCALE** : agrandir un cadre détaché étire la flèche du curseur ; il faut la remettre à 23,69 × 25,85. Dans la fenêtre de navigateur, les points de la barre deviennent ovales quand on change la hauteur.
- **Avatar d'agent** : le logo intérieur est en contrainte MIN, il ne suit pas quand on réduit l'avatar (56 → 28). Détacher, puis redimensionner et recentrer le logo à la main. À corriger dans la banque (logo en SCALE ou centré).
- **Onglet de la fenêtre** : son texte ne peut pas bouger, donc pas de place pour un logo. J'ai masqué le texte et posé logo + texte par-dessus. Prévoir un onglet en auto-layout avec un emplacement de logo.
- **Ajouter du contenu dans une instance** est impossible (« Intérieur blanc », « Contenu ») : le contenu est posé par-dessus, dans le cadre de l'illustration.
- Aucun lot n'a expiré cette fois.

### Écarts au brief (choix faits)
- 1A : la barre latérale floue dépasse à gauche de la fenêtre (x –14 à 62) au lieu de x 40–110, puisque la fenêtre commence à x 40. Ajout d'un petit bouton « archiver » actif sous le curseur Archive (R17 : le curseur doit viser une cible).
- 2A : ligne sortie de 132 px de haut (260–388) au lieu de 100, pour garder trois lignes lisibles. Boutons alignés à gauche, sinon l'étiquette « Alisa » sortait du cadre.
- 3A : tout le graphique est remonté de 40 px (courbe de y 430 à 150) et la carte « 37 » est posée à y 306–430, sinon elle cachait le repère « 07 h ». « 37 » en 40 px comme le brief (au-dessus du repère de 36 px de R18).

## 03/12/2026 · Délesto, section Bénéfices : A3, B1, C1, D1, A1, A2 (568 × 398)
Page Figma « Illustrations · Délesto · variantes (03/12) » (6241:163). Cadres : A3 6241:164, B1 6241:165, C1 6241:166, D1 6241:167, A1 6241:168, A2 6241:169. Captures 2x : `sorties/delesto-variantes-03-12/`. Composants instanciés en direct depuis la banque (nouveau bleu #4FB4F2).

### Ce qui a bien marché
- **`import_svg` garde les textes en vrais calques texte Inter** (graisse, alignement à droite ou centré) et les `id` deviennent les noms de calques, accents compris. Tout le contenu plat d'une illustration se pose en un seul appel, aux positions du brief. Ensuite : instances de la banque dessus, puis styles d'ombre DA/… sur les fonds, puis fondu en dernier.
- **Cadre double (6110:754)** redimensionné sans souci de 352 × 92 (notification) à 540 × 420 (fenêtre coupée) : il donne tout de suite la matière de la Section 1.
- **Plateau / cuvette** : fond sable + trait DA/Trait + DA/Relief · socle. Meilleur que DA/Relief · creux, dont l'ombre bleutée salit le beige et qui se noie sous l'ombre de la carte.
- Masquer un enfant d'instance (logo d'une tuile, barre d'état du téléphone, chargement de la pilule) marche sans détacher : `set_visible` sur `I<instance>;<enfant>`.

### Pièces qui manquent dans la banque
- **Document papier à coin corné** (fait 4 fois : B1, A1) et **document penché** derrière.
- ~~Ticket de caisse à bas dentelé~~ **retiré le 04/12** : Louis ne veut pas de ticket (valeur perçue trop basse). Remplacé par un **document à bas déchiré en petits triangles**, à ajouter à la banque avec le papier à coin corné (voir R24).
- **Pastille d'état** bleu pâle avec rond bleu et coche (« Payée », « Prêt à relire »).
- **Boutons pilule** noir actif et blanc bordé sans menu ; **coche** ; **tuile d'icône vide** (aujourd'hui il faut masquer le logo Facebook puis poser l'icône par-dessus).
- **Bleu pâle accordé au nouveau bleu** : DA/Pastel · bleu (#D6E0F5) tire vers l'ancien indigo et jure avec #4FB4F2. Utilisé à la place : DA/Bleu à 20 % (A3) et son équivalent opaque #E0F2FD (B1). Style à créer par Louis.
- **Photo ronde seule** : les avatars sont par lots de quatre ; il faut détacher et supprimer les autres.
- **Couleur de curseur rose** #E5689E : toujours pas de style.

### Pièges
- **Avatar d'agent (6110:772)** montre maintenant une photo d'homme, plus la marque : il sert d'avatar d'artisan. Sa photo ne suit pas la réduction : détacher, puis redimensionner le cadre ET la photo.
- **Curseur nommé** : l'étiquette est toujours une pilule (rayon 27) à largeur fixe de 60 px, malgré la description « rayon 8 ». « Claire » : détachée, 63 px.
- **Ombre de la pilule de statut** très longue : la placer tout au fond du cadre, sinon elle salit les cartes dessous.
- Coin corné : la découpe du papier et le pli doivent avoir la même taille, sinon le pli dépasse.

### Écarts au brief
- Partout : #3745F1 jamais utilisé ; texte des pastilles bleues en #1A1A1A, le bleu reste sur le rond.
- A3 : fenêtre remontée à y 32, plateaux teintés derrière les colonnes (comme la référence), tuiles d'icône ajoutées.
- B1 : pile agrandie (facture 210 × 292) et recentrée ; « Rappel en douceur » sur deux lignes ; coche dans le rond de la pastille ; lignes en éventail sous la facture ; rappels en sable opaque au lieu de 50 %.
- C1 : cuvette 384 × 324 (au lieu de 340 × 350) ; étiquette du curseur rose vif à texte blanc plutôt que rose pâle ; petit avatar de l'artisan devant « Réponse de l'atelier ».
- D1 : vrai composant Téléphone (écran 369 au lieu de 400), encoche et barre d'état masquées ; « 23 tâches réglées » plus lisible que les 45 % prévus, fondu dès y 322 ; carte squelette ajoutée dessous.
- A1 : documents agrandis ; marque à la place du rond bleu dans la pilule ; tuiles à coche.
- A2 : tuile 176 × 234, coches neutres devant chaque ligne.

## 04/12/2026 · Relevé de la banque après les retours de Louis
Rien de dessiné : seulement lu dans Figma et comparé aux images du 03/12.
- **Trouvées** parmi les pièces qui manquaient : page à coin corné, boutons noir et sable, tuile vide, pilule d'état. **Manquent encore** : document à bas déchiré en triangles, coche, photo ronde seule, écran verrouillé clair, bleu pâle accordé, curseur rose.
- Les nouvelles pièces sont des cadres, pas des composants : `clone_node`.
- La fiche « Tuile d'icône » 6245:440 est vide.
- Sur B1 corrigée, l'angle du coin soulevé laisse un carré clair (#F7F5F3 sur #EFEBE7). Sur C1 corrigée, les boutons portent encore les textes d'exemple anglais.
- Pas encore essayé : cloner le téléphone réaliste et le coin soulevé dans une nouvelle illustration.

## 04/12/2026 · Trois nouveaux briefs : C1 (téléphone), B1 (facture payée), B (temps rendu)
Page Figma « Illustrations · 3 nouveaux briefs (04/12) » (6261:549). Cadres : C1 6261:550, B1 6261:551 (568 × 398), piste B 6261:552 (569 × 597). Captures 2x : `sorties/nouveaux-briefs-04-12/`. Pas encore vues par Louis.

### Ce qui a marché
- **Téléphone réaliste 6251:386 cloné et agrandi à 1,2** (291 px de large) : le bord métal reste net. Ses calques sont en contrainte Min : agrandir chaque calque, puis sa position, puis les rayons (44,2 / 40,5 / 40,4). Supprimer les trois groupes du mail, garder réseau, batterie et encoche. Écran redessiné en conversation, textes de 12 px lisibles.
- **Coin soulevé 6244:309 avec une feuille derrière** : le cache (« Rectangle 34624508 ») se voit toujours, même à la bonne couleur. Mieux : découper vraiment le papier (tracé à coin coupé), puis supprimer le cache et le rectangle de grain. Garder le pli et son ombre. Pour une page dont l'angle est en (droite, haut), poser la pièce en (droite − 121, haut + 119). **Corrigé le 05/12 : (droite − 118,3, haut + 116)**, sinon un liseré blanc reste au bord.
- **Ordre des ombres (B1)** : la ligne sortie passe au-dessus de la notification, sinon l'ombre de la notification la grise à moitié. Ombre « rangée » sur la ligne : « carte flottante » salit les lignes dessous.
- Câble au fond, deux jointures posées par-dessus, à cheval sur les bords : le trait ne passe sur aucune carte.

### Pièges
- **Boutons de la banque** : texte en Inter Tight, police non chargeable. Créer un texte Inter dans le bouton, supprimer l'ancien ; la largeur suit.
- **Pastille de marque 6110:767** : l'instance arrive debout. La tourner de 90°.
- Avatars détachés : redimensionner le cadre avant la photo (contrainte Scale), sinon la photo devient minuscule.
- Un lot (`batch`) qui échoue annule tout le lot : sortir les textes du lot.

### Pièces qui manquent
Coche, pastille d'état (« Payée », « Relancée », « Occupé »), bulles de conversation, tuile d'initiales, icônes au trait (horloge, enveloppe, calendrier, retour), papier découpé prêt pour le coin soulevé. Couleurs sans style : bleu pâle #E0F2FD, orange #DA7D36, et les teintes foncées des initiales et des icônes.

### Écarts aux briefs
- **C1** : téléphone réaliste au lieu du simple (R27) ; créneaux avec les boutons noir et sable de la banque au lieu de la pastille bleue, le bleu passe sur la bulle de réponse ; « Ven. 14 h » entier au lieu de coupé ; carte « Vous » nette au lieu de 50 % et floue ; câble court ajouté entre la carte et le téléphone ; pilule Délesto à 100 % ; champ « Message » ajouté dans le fondu.
- **B1** : pas de trait entre la notification et la ligne (il passerait sur le tableau, R26), le lien se lit par le numéro et la coche bleue ; titre « Factures en retard » gardé (présent dans la fiche, retiré du schéma) ; tout remonté d'environ 50 px ; pastels et points orange (R29) ; texte « Payée » noir, pas bleu.
- **Piste B** : signes « × », « × », « = » ajoutés à droite pour que le calcul se lise ; pastille de marque au lieu de l'avatar de 28 px ; la tige s'arrête au bas de la feuille au lieu de monter jusqu'à la ligne (R26) ; feuille arrière opaque et penchée au lieu de 40 % ; chiffre clé en 30 px.
### Retour de Louis du 05/12
- Les pastilles « Payée », « Relancée », « Occupé » et les coches refaites à la main sont refusées : Louis a fait les tags (section 6264:216). Il a retiré la pastille « Payée » d'une copie de B1 (6264:335) pour y poser un tag.
- Les tuiles bombées colorées du calcul « Temps rendu » sont trop chargées : pastille plate 6264:409 avec icône Heroicons au trait.
- Règles R30, R31 ; pièces dans `references/banque.md`.
- Police : Inter Tight (comme le site modèle), Medium presque partout ; trop de Bold et de SemiBold dans les trois illustrations du 04/12. R32. Inter Tight se charge sans problème avec `set_text_properties`.

## 05/12/2026 · Nodal (agents IA) : 04-B A, 04-D A, 06-A A
Page Figma « Illustrations · Nodal · 3 briefs (05/12) » (6265:447). Cadres : 04-B 6265:448, 04-D 6265:449 (568 × 398), 06-A 6265:450 (760 × 460). Captures 2x : `sorties/nodal-05-12/`. Pas encore vues par Louis.

### Ce qui a marché
- **Tags de la banque clonés** (6264:225, 237, 241, 308, 332) puis `reparent_nodes` dans la carte : `set_text` passe sans souci, la largeur suit. Aucun état refait à la main.
- **Pastille plate 6264:409 avec initiales** (« AM ») : supprimer l'icône, créer un texte Inter Tight Medium 11, puis remettre la pastille en taille fixe 32 × 32 (en auto-layout elle se tasse à la largeur du texte).
- **La carte = le cadre importé** : `import_svg` crée un cadre ; lui donner fond blanc, rayon et ombre DA, et supprimer le rectangle de fond importé. Pas de case dans une case, et l'ombre du cadre n'est pas coupée par son propre clip.
- **Avatar d'agent fait à la main** : rond pastel DA + contour blanc + DA/Ombre · pastille de marque + instance « Marque seule » 6175:441 réduite (12 px dans un rond de 28, 7 à 8 px dans un rond de 18-20). Plus grand, la marque écrase la couleur de l'agent.
- **Coin corné 6244:309** sur une page à angle coupé (tracé : coupe de 44 px en haut à droite), cache et grain supprimés, posé à (droite − 121, haut + 119) : la recette du 04/12 marche du premier coup.
- **Fondu** = cadre SVG à dégradé transparent → #F7F5F3 (plein à 75-80 %), posé au-dessus de la carte coupée mais **sous** l'objet focal quand celui-ci doit rester entier (04-D).

### Pièces qui manquent
- **Avatar d'agent** : 6110:772 montre maintenant une photo d'homme ; il faut un vrai « avatar d'agent » (rond pastel + marque) à 3 tailles (18, 28, 56).
- **Barre de calendrier** (événement en vue semaine) et **carte-semaine** : faites en SVG.
- **Mini-pastille d'agent** pour signer une ligne (rond pastel 20 px + marque).
- Bouton noir et bouton sable en version compacte (40 px de haut, texte 13-14) : ceux de la banque (47 px, texte 15) dominent dans une petite carte.

### Pièges
- `batch` n'accepte ni `apply_style_to_node` ni `set_position` (utiliser `move_nodes`). Un lot de 10 `set_text_properties` a **expiré mais s'est appliqué à moitié** : rester à 5 opérations et revérifier.
- `import_svg` met les textes en **Inter Tight Regular** même avec `font-weight="500"` : repasser chaque texte en Medium.
- Le tag gris (#F3F0ED) **disparaît sur une ligne en creux sable** (même couleur). Sur 06-A, j'ai retiré le fond de la ligne Compta.
- Les enfants importés sont en contrainte Scale : passer en Min avant de redimensionner le cadre (sinon la puce s'étire).

### Écarts au brief
- **04-B** : puces d'agents en largeur ajustée au texte (96 à 108 px au lieu de 120) et ombre « rangée » au lieu de « pilule » (trop lourde pour de petites puces) ; mini-avatars à marque (20 px) au lieu des pastilles pastel de 10 px, pour qu'on relie chaque ligne à son agent ; filets fins entre les lignes.
- **04-D** : déclaration posée à x 336, y 170 (200 × 210) au lieu de 330, 156, pour ne pas mordre sur la barre de mercredi, et **pas tournée** de −2° (la jointure et le câble restent justes) ; tag « Prête » à gauche sous le titre ; câble qui part du bas de la barre de mercredi ; deux barres vides discrètes ajoutées lundi et mardi pour ne pas laisser le bas gauche vide ; barre de vendredi raccourcie à 76 px pour rester dans la carte.
- **06-A** : fond de la ligne Compta retiré (le tag « À valider » s'y perdait) ; colonne « En ce moment » décalée de 18 px ; carte de validation descendue de 36 px (y 80) pour être face à la ligne Compta ; boutons de la banque à largeur égale (121 px) au lieu de 92 × 40.
### Retour de Louis du 05/12 (illustrations Nodal)
- Les agents (Ventes, Compta, Planning, Relances, Support, Veille) avaient des ronds pastel avec la marque dedans : pièce inventée, refusée. Remplacés dans 04-B, 04-D et 06-A par la pastille 6264:409 avec une icône Heroicons au trait (sac, calculatrice, calendrier, enveloppe, bulle, loupe). Anciens avatars masqués, pas supprimés. Modèle vide : 6267:724.
- Coin corné pas tout à fait dans le coin (liseré blanc entre le pli et le bord) : 4001:1503 et 6244:309 décalés de 3 px, 04-D aussi. Nouvelle position pour 6244:309 : (droite − 118,3, haut + 116).

### Retour de Louis du 08/12 (landing Nodal v2)
- Icônes des illustrations prises dans un fichier Lucide maison (`icons.py`) au lieu de Heroicons : refusé. Les Heroicons outline sont maintenant dans `references/heroicons/` avec `heroicon.py`.
- Bleu `#4F8BF5` utilisé pour les barres, les curseurs texte et les segments actifs : pas le bon. Bleu de la DA `#4FB4F2` seulement (et `#01A3E3` dans les tags).

### Retour de Louis du 08/12 (landing Nodal v3)
- 02-A (hero) : fond sable de l'emplacement posé sur les tuiles du hero, le titre « Devis sans réponse » semblait sur un carré. Fond retiré, l'illustration se pose directement sur la section.
- 02-A : curseur fait d'une flèche 6175:475 + rectangle orange refait : refusé. Composant curseur nommé 6110:786.
- Ombres tranchées par les emplacements en `clipsContent` : à régler sur toutes les illustrations.
- 04-A « Un rôle par agent » : tuiles carrées dans des cases carrées = carré dans un carré (R25). À refaire avec des ronds blancs d'icône 6295:411.

- 08/12 (v3, corrections faites) : hero 02-A sorti de son emplacement (groupe posé dans la section, plus de fond, ombres entières) ; curseur nommé 6110:786 élargi pour que l'étiquette « Agent Relances » ne soit pas coupée par l'instance ; 08-A carte arrière remontée pour garder son ombre. 04-A refait : grille de cases carrées masquée, remplacée par une rangée de disques ronds 6295:411 (Heroicons en couleur), l'agent choisi en grand disque à double bordure ronde, relié à ses rôles par un câble gris avec segment actif bleu. Astuce : on ne peut rien ajouter dans une instance, poser l'icône par-dessus.

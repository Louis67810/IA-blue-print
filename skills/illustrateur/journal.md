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

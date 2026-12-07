# Nodal · nouvelle génération de briefs (06/12/2026)

La version du 05/12 reste dans `briefs.md` (ses variantes A ont été dessinées puis corrigées par Louis : 6265:448, 449, 450).
Cette génération part des **mêmes emplacements** et de la même recherche d'idées (sections 1 et 2 de `briefs.md`), mais :
- elle prend **une autre idée** que la A déjà dessinée, pour avoir du neuf à comparer ;
- elle applique les retours du 06/12 : R33 (deux téléphones seulement), R34 (cadre double et socle), R35 (câble à segment actif), R36 (connexion verte, seulement en option) ;
- elle applique aussi R24 à R32 : document et pas ticket, pas de case dans une case, liens tout au fond, tags de la banque (gris d'abord), pastilles plates avec icônes Heroicons au trait, aucun avatar inventé, Inter Tight Medium.

Une variante par emplacement, comme demandé (« une génération de 3 illustrations »).

## Tableau de série (la section « Une équipe d'agents » et la supervision)
| Carte | Moment-preuve | Contraste | Mécanique | Famille | Objet central |
|---|---|---|---|---|---|
| 04-B | pendant (le dernier agent finit sa part) | deux parts faites → la troisième en cours | chaque agent relié à sa part | Relier | le devis dans un cadre double |
| 04-D | lundi matin | la semaine commence → l'échéance de vendredi est déjà prête | le bon moment | Choisir | le téléphone DA et sa notification |
| 06-A | au moment du clic | en cours → en pause, sans rien perdre | clic décisif | Agir | le menu de l'agent Relances |

Trois mécaniques, trois familles, trois objets centraux. Aucune ne reprend une ligne horizontale (mise en garde de `emplacements.md` pour 04-B).

---

# Brief d'illustration : 04-B · Vos agents travaillent ensemble
**Copie** : ÉQUIPE · Vos agents travaillent ensemble · « Un objectif atteint par plusieurs agents, sans que vous ayez à faire le lien. »
**Format** : 568 × 398 (case 2/4, nœud 6185:13195) · **Largeur** : 1,43 ; un objet central au milieu et les agents sur les deux côtés remplissent la largeur sans la tasser · **Fond** : #F7F5F3

Le lecteur se projette : il ne fait plus passer l'information d'un outil à l'autre ; le devis se remplit tout seul, chaque agent sa partie.

## 1. Du bénéfice au concept
1. **Changement** : avant, il recopie le client depuis le mail, demande le prix à la compta, cherche une date de pose dans l'agenda ; après, un seul devis, chaque agent remplit sa ligne.
2. **Piège du mot-clé (interdit)** : des agents qui se tiennent la main, un engrenage, un puzzle, des bulles reliées en réseau.
3. **Moments-preuve** : pendant (le dernier agent finit sa ligne) / juste après (le devis complet) / avant (trois outils séparés).
4. **Contraste** : deux lignes faites (tag gris coche), la troisième en cours (rond qui tourne) ; un seul câble est actif.
5. **Mécanique** : chaque agent relié à sa part (Relier). Différente de la A du 05/12 (convergence vers une fiche).
6. **Phrase-concept** : *Objet central* : le devis n° 2026-118 d'Atelier Morel, posé dans un cadre double avec son socle. *On voit* : trois agents (Ventes, Compta, Planning) de part et d'autre, chacun relié par un câble à la ligne qu'il remplit ; Ventes et Compta ont fini, Planning remplit la date de pose (câble à segment actif). *Le contraste* : deux parts faites, la troisième arrive. *Ça prouve* : le travail se fait à plusieurs, sans que vous fassiez le lien.

## 2. Idées (reprises de `briefs.md`, 05/12, plus une nouvelle)
| # | Phrase-concept | Mécanique (famille) | Note /22 | Pourquoi |
|---|---|---|---|---|
| 1 | Le devis au centre, chaque agent relié à sa ligne, un seul câble actif | Relier | 19 | Nouvelle. On voit « plusieurs » et « un seul document » à la fois ; le câble actif dit ce qui se passe maintenant (R35) |
| 2 | Fiche Atelier Morel où convergent trois agents | Convergence (Relier) | 19 | Déjà dessinée (6265:448) |
| 3 | Trois curseurs sur le même devis | Plusieurs mains (Agir) | 17 | Trop proche de 6019-263 |
| 4 | Fil de messages entre agents | Conversation | 16 | Beaucoup de texte à lire |
| 5 | Relais en ligne de gauche à droite | Relais | 14 | Reprend la ligne de 03-A (interdit par `emplacements.md`) |

**Recommandée** : n° 1, parce que c'est la seule idée neuve qui montre à la fois le travail commun et la part de chacun.

## 4. Variante : Le devis rempli à trois
**Référence de la banque** :
| id (case) | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| da/6002-360 (fenêtre dans un cadre double, avec socle) | ≈ 0,9 | Un objet central **posé dans un cadre double avec sa patte**, qui lui donne du volume (R34) ; les liens partent de ses bords | Le cadre est plus bas (300 px) ; les liens partent vers les deux côtés pour remplir la largeur 1,43 | Le contenu d'origine |

**Composition** : point focal = la ligne « Pose » en cours (60 %, 62 %). Le cadre double est centré, entier. Les trois agents flottent sur les côtés, à mi-hauteur. Les câbles passent **sous** le cadre et son ombre (R26). Un seul accent : le segment bleu du câble de Planning.
**Ordre des couches** : fond → câbles → socle → cadre double → contenu du devis → agents.

**Fiche de construction** :
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité | Pièce |
|---|---|---|---|---|---|---|
| 0 | Fond | – | 0, 0 | 568 × 398 | 100 % | #F7F5F3 |
| 1 | Câble Ventes | de l'agent Ventes au bord gauche du cadre, à hauteur de la ligne Client | 92, 113 → 164, 113 | 1 px | 100 % | 6110:764 (étiré) |
| 1 | Câble Compta | de l'agent Compta au bord gauche du cadre, ligne Acompte | 92, 233 → 164, 233 | 1 px | 100 % | 6110:764 |
| 1 | Câble Planning (actif) | de l'agent Planning au bord droit du cadre, ligne Pose ; segment bleu | 404, 248 → 476, 248 | 1 px | 100 % | 6175:443 (couché à l'horizontale) |
| 2 | Socle | patte sous le cadre, centrée | 184, 330 | 200 × 44 | 100 % | 6110:755 |
| 3 | Cadre double | le devis, contenu posé dans « Intérieur blanc » | 154, 32 | 260 × 312 | 100 % | 6110:754 |
| 3a | Titre | « Devis n° 2026-118 » (Medium 14 #1A1A1A) + « Atelier Morel » (Medium 11 #707070) | 176, 58 | – | 100 % | Inter Tight |
| 3b | Ligne Client | « Client » / « Atelier Morel, Colmar » + tag gris coche « Fait » | 176, 100 | 216 × 28 | 100 % | 6264:237 |
| 3c | Ligne Prestations | « Cuisine sur mesure » / « 12 400 € HT » | 176, 140 | 216 × 28 | 100 % | texte + trait DA/Trait |
| 3d | Ligne Acompte | « Acompte 30 % » / « 3 720 € » + tag gris coche « Fait » | 176, 220 | 216 × 28 | 100 % | 6264:237 |
| 3e | Ligne Pose (focale) | « Pose » / « mar. 19 janv. » + tag gris rond qui tourne « En cours » ; surlignage DA/Pastel · bleu léger | 176, 236 | 216 × 28 | 100 % | 6264:241 |
| 3f | Total | « Total TTC » / « 14 880 € » (SemiBold 14) | 176, 282 | 216 × 28 | 100 % | Inter Tight |
| 4 | Agent Ventes | pastille plate 40 px, icône « briefcase » + nom « Ventes » dessous | 52, 93 | 40 × 40 | 100 % | 6267:724 + Heroicons |
| 4 | Agent Compta | pastille plate 40 px, icône « calculator » + « Compta » | 52, 213 | 40 × 40 | 100 % | 6267:724 + Heroicons |
| 4 | Agent Planning | pastille plate 40 px, icône « calendar-days » + « Planning » | 476, 228 | 40 × 40 | 100 % | 6267:724 + Heroicons |

**Pas de connexion verte** (R36) : le lien n'a rien d'exceptionnel ici. Option à valider si Louis la veut : aucune.
**Structure** : `structures/v2-04-B.svg`
**Textes exacts** : Devis n° 2026-118 · Atelier Morel · Client · Atelier Morel, Colmar · Fait · Cuisine sur mesure · 12 400 € HT · Acompte 30 % · 3 720 € · Fait · Pose · mar. 19 janv. · En cours · Total TTC · 14 880 € · Ventes · Compta · Planning.
**Ce qui est nouveau** : 6002-360 a la fenêtre dans le cadre double ; ici le cadre porte un **document commun**, et chaque lien dit **qui a rempli quoi**.
**Test des 3 secondes** : « On comprend que trois agents remplissent chacun une partie du même devis, et que le dernier est en train de finir. »

---

# Brief d'illustration : 04-D · Ne manquez plus aucune échéance
**Copie** : ÉCHÉANCES · Aucune date oubliée · « Vos agents surveillent les échéances et préparent le travail avant qu'il ne presse. »
**Format** : 568 × 398 (case 4/4, nœud 6185:16826) · **Largeur** : 1,43 ; un téléphone étroit au centre, la notification le déborde des deux côtés pour remplir la largeur · **Fond** : #F7F5F3

Le lecteur se projette : lundi en arrivant, il apprend que la déclaration de vendredi est déjà prête.

## 1. Du bénéfice au concept
1. **Changement** : avant, l'échéance se rappelle à lui le jour même ; après, il l'apprend en avance, avec le travail fait.
2. **Piège du mot-clé (interdit)** : sablier, compte à rebours, horloge, calendrier à points.
3. **Moments-preuve** : lundi matin (la notification) / juste avant la date / pendant (les pièces réunies).
4. **Contraste** : la semaine commence à peine → l'échéance de vendredi est déjà traitée.
5. **Mécanique** : le bon moment (Choisir). C'était la B du 05/12, pas encore dessinée.
6. **Phrase-concept** : *Objet central* : un téléphone, lundi 14 décembre, 8:30. *On voit* : la notification Nodal « Déclaration de TVA prête », tag gris coche, et derrière, plus pâle, « Relances devis envoyées ». *Le contraste* : on est lundi, l'échéance est vendredi, c'est déjà prêt. *Ça prouve* : le travail arrive avant que ça presse.

## 4. Variante : La notification du lundi
**Quel téléphone (R33)** : le **téléphone de style DA 6110:784**, pas l'iPhone réaliste : la case est l'une des quatre du bento, trois autres illustrations DA sont visibles à côté.
**Référence de la banque** :
| id (case) | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| bgfa316ac0, case « Powerful Notifications » | ≈ 1,25 | **L'heure en très grand**, la date dessus, **une notification** juste dessous, l'écran coupé par le bas | La notification déborde le téléphone des deux côtés pour remplir la largeur | Fond sombre, verre dépoli |

**Composition** : point focal = la notification (50 %, 58 %). Le téléphone est centré, coupé par le bas. La notification 2 est derrière, plus pâle. Un seul accent : le tag de la notification 1.
**Fiche de construction** :
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité | Pièce |
|---|---|---|---|---|---|---|
| 0 | Fond | – | 0, 0 | 568 × 398 | 100 % | #F7F5F3 |
| 1 | Téléphone DA | bord beige, écran blanc ; coupé par le bas de la case | 164, 34 | 240 × ≈ 420 (coupé à 398) | 100 % | 6110:784 (recadré sur le téléphone seul) |
| 1a | Date | « lundi 14 décembre » (Medium 12 #595959), centrée | 284, 92 | – | 100 % | Inter Tight |
| 1b | Heure | « 8:30 » (Medium 52 #1A1A1A), centrée | 284, 108 | – | 100 % | Inter Tight |
| 2 | Notification 2 (derrière) | pastille plate « envelope » + « Relances devis envoyées » + « Nodal · il y a 1 h » | 140, 270 | 288 × 52 | 55 % | carte blanche rayon 14, DA/Ombre · pilule |
| 3 | Notification 1 (focale) | pastille plate « document-text » 32 + « Déclaration de TVA prête » (SemiBold 13) + « À valider avant ven. 18 » (Medium 11 #707070) + tag gris coche « Prête » à droite | 96, 196 | 376 × 64 (déborde de 68 px de chaque côté) | 100 %, DA/Ombre · carte flottante | 6264:409, 6264:237 |

**Structure** : `structures/v2-04-D.svg`
**Textes exacts** : lundi 14 décembre · 8:30 · Déclaration de TVA prête · À valider avant ven. 18 · Prête · Relances devis envoyées · Nodal · il y a 1 h.
**Ce qui est nouveau** : 4001-51906 reçoit des messages ; ici le téléphone reçoit un travail **déjà fini**, en avance.
**Test des 3 secondes** : « On comprend que lundi matin, on apprend que la déclaration de vendredi est déjà prête. »

---

# Brief d'illustration : 06-A · Gardez le contrôle sur chaque agent
**Copie** : SUPERVISION · Chaque agent, sous vos yeux · « Un seul écran pour voir ce que fait chaque agent, le mettre en pause, corriger une étape ou valider une action sensible. »
**Format** : 760 × 460 (nœud 6185:17094) · **Largeur** : 1,65 ; on lit de gauche à droite : l'agent et son menu à gauche, ses étapes à droite · **Fond** : #F7F5F3

Le lecteur se projette : il peut arrêter un agent à tout moment, sans rien casser.

## 1. Du bénéfice au concept
1. **Changement** : avant, déléguer à une IA, c'est craindre de ne plus pouvoir l'arrêter ; après, un clic la met en pause et ses étapes restent là.
2. **Piège du mot-clé (interdit)** : un gros bouton pause, un bouclier, un cadenas, un œil, des interrupteurs.
3. **Moments-preuve** : au clic (pause) / pendant (corriger une étape) / juste avant (valider un virement, la A déjà dessinée).
4. **Contraste** : en cours → en pause, les étapes intactes à côté.
5. **Mécanique** : clic décisif (Agir). C'était la C du 05/12, pas encore dessinée.
6. **Phrase-concept** : *Objet central* : le menu de l'agent Relances ouvert, « Mettre en pause » survolé par le curseur « Vous ». *On voit* : à droite, ses étapes : la 7ᵉ relance envoyée, la 8ᵉ en cours (le câble actif y arrive), la 9ᵉ en attente. *Le contraste* : on l'arrête au milieu, rien n'est perdu. *Ça prouve* : vous gardez la main à tout moment.

## 4. Variante : La pause en un clic
**Référence de la banque** :
| id (case) | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| bg15371cdc, case « Powerful order management features » | ≈ 1,6 | À gauche une **petite barre d'en-tête** et dessous un **menu d'actions ouvert**, une action survolée avec le curseur ; à droite une **pile de cartes d'état** de plus en plus pâles, coupée à droite | En-tête = la pilule de l'agent ; un câble relie l'agent à ses étapes | Le bleu de l'étiquette de curseur, les ronds verts |

**Composition** : point focal = « Mettre en pause » (32 %, 52 %). Le menu flotte entier ; les étapes sont coupées à droite et s'effacent vers le bas. Un seul accent : la ligne survolée et le curseur.
**Ordre des couches** : fond → câbles → étapes → en-tête → menu → curseur.
**Fiche de construction** :
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité | Pièce |
|---|---|---|---|---|---|---|
| 0 | Fond | – | 0, 0 | 760 × 460 | 100 % | #F7F5F3 |
| 1 | Câble vers l'étape 7 | du bord droit de l'en-tête au bord gauche de l'étape 7 | 360, 92 → 420, 110 | 1 px | 100 % | 6110:765 (coudé) |
| 1 | Câble actif vers l'étape 8 | idem vers l'étape 8 ; segment bleu = l'étape en cours | 360, 92 → 420, 186 | 1 px | 100 % | 6175:443 |
| 2 | Étape 7 | carte : pastille plate « envelope » + « Relance 7 · Garage Petit » + « il y a 4 min » + tag gris coche « Envoyée » | 420, 80 | 360 × 60 (coupée à droite) | 100 % | 6264:409, 6264:237 |
| 2 | Étape 8 | idem « Relance 8 · Mme Lenoir » + tag gris rond qui tourne « En cours » | 420, 156 | 360 × 60 | 85 % | 6264:241 |
| 2 | Étape 9 | idem « Relance 9 · Atelier Morel » + tag gris « En attente » | 420, 232 | 360 × 60 | 55 % | 6264:308 |
| 2 | Étape 10 | squelette | 420, 308 | 360 × 60 | 25 % | 6110:781 |
| 3 | En-tête de l'agent | pilule blanche : pastille plate « envelope » (l'agent, pas d'avatar) + « Relances » + tag gris rond qui tourne « En cours » + bouton « ··· » | 70, 70 | 290 × 44 | 100 %, DA/Ombre · pilule | 6267:724, 6264:241 |
| 4 | Menu d'actions | carte blanche rayon 12 : « Voir le journal » (« document-text »), « Corriger une étape » (« pencil-square »), **« Mettre en pause »** (« pause », ligne survolée fond #F3F0ED), filet, « Arrêter l'agent » (« stop », texte #707070) | 110, 126 | 250 × 200 | 100 %, DA/Ombre · carte flottante | 6264:409 ×4 |
| 5 | Curseur | « Vous » sur le coin bas-droit de « Mettre en pause » | 290, 236 | 81 × 46 | 100 % | 6110:786, DA/Vert curseur |

**Structure** : `structures/v2-06-A.svg`
**Textes exacts** : Relances · En cours · ··· · Voir le journal · Corriger une étape · Mettre en pause · Arrêter l'agent · Relance 7 · Garage Petit · il y a 4 min · Envoyée · Relance 8 · Mme Lenoir · En cours · Relance 9 · Atelier Morel · En attente · Vous.
**Ce qui est nouveau** : aucune illustration de la Section 1 n'a de menu d'actions : le geste « pause » et les étapes intactes à côté.
**Test des 3 secondes** : « On comprend qu'on peut mettre un agent en pause au milieu de son travail. »

---

## Contrôle (les 3)
- Ni le titre, ni l'image du mot-clé ; contraste visible sans lire ; un seul accent par illustration.
- Documents : le devis est une interface dans un cadre double (pas un ticket) ; pas de case dans une case (le contenu va directement dans « Intérieur blanc »).
- Liens tout au fond, sous les cartes et leurs ombres (R26) ; câble à segment actif là où le travail se fait maintenant (R35), un seul par illustration.
- Téléphone : style DA en 04-D, car d'autres illustrations sont visibles (R33).
- Cadre double + socle en 04-B pour donner du volume (R34), pas ailleurs (pas obligatoire).
- Connexion verte : aucune (R36, pas de lien exceptionnel).
- Tags de la banque, gris (aucune validation ici, donc pas de bleu) ; pastilles plates avec Heroicons au trait, aucun avatar (R30, R31).
- Inter Tight Medium, SemiBold seulement pour l'info clé (R32).

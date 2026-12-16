# Palier · Direction artistique des dix illustrations

| Case | Moment montré | Mécanique | Objet central et silhouette | Référence | Accent | Geste |
|---|---|---|---|---|---|---|
| 02-A | Après la panne, le locataire apprend qui a été contacté | Suivi dans un fil continu | iPhone haut, axe de symétrie | hero-6359-53 | Vert | Le fil remonte pour faire place à la nouvelle |
| 02-B | Les demandes arrivent, le plombier est prévenu | Convergence des canaux | Relais Palier, entonnoir couché | figma-12-01 | Bleu, sortie électrique verte | Départ simultané, courant unique, arc |
| 03-A | Le gérant vient d’écrire, on le relance déjà | Interruption par recouvrement | Correspondance du gérant, triangle irrégulier | figma-32-03 | Orange discret | La question passe devant l’envoi |
| 03-B | La nouvelle arrive chez la bonne personne | Coulisses et résultat | Notification isolée, horizontale basse | figma-13-01 | Bleu | La ligne de contact cède la place au message |
| 04-A | Palier reçoit les mots du locataire | Ouverture d’un aperçu | Boîte de réception, grand angle ancré à gauche | figma-35-07 | Orange | Le corps du mail monte sous son objet |
| 04-B | Le locataire nomme la pièce qui goutte | Alternance des voix | Réponse en retrait à droite, diagonale descendante | figma-34-03 | Bleu | Trois points, puis la réponse se décale |
| 04-C | La précision parvient au plombier habituel | Reprise d’un détail dans le message adressé | Fiche de l’artisan, entonnoir vertical | figma-26-02 | Vert | Le détail descend dans la demande |
| 04-D | Le locataire est invité à se prononcer | Proposition laissée ouverte | Invitation de passage, L à droite | figma-36-05 | Orange | Le volet s’ouvre vers le locataire |
| 05-A | Le gérant retrouve un texte déjà commencé | Rédaction en cours | Brouillon large à deux niveaux, bord gauche étagé | figma-08-04 | Bleu | La phrase se compose en deux temps |
| 05-B | Le montant exige l’accord du gérant | Une exception se détache du document | Devis portrait avec épaulement à droite | figma-44-03 | Orange | Le constat devient une demande latérale |

## Repères communs

Les cotes décrivent **l’image finale**, du fond vers l’avant. `x,y · largeur × hauteur` en px depuis le haut gauche de la scène. Les positions précédées de **+** partent du coin de la pièce citée. Un diamètre vaut largeur et hauteur. Pour les textes sans largeur donnée, garder au moins 14 px jusqu’au bord de la pièce. Les textes entre guillemets sont les seuls à composer, sans les guillemets. Le signe ↵ impose un retour à la ligne. Aucun contenu d’origine des pièces ne subsiste.

- Utiliser `illustrateur/web/kit.py` et `kit.css`. Carte = `il.html` avec `.carte`, rangée = `.rangee` (6110:757), creux = `.creux` (6110:758). Filet = `.trait` horizontal de 1 px, ligne muette = `.squelette` de 8 px. Les indications « pâle » portent sur le support et les détails secondaires. Garder les mots utiles lisibles.
- Textes par `il.texte` ou en flux HTML, Inter Tight Medium, interligne corps + 5 px, encre #1A1A1A, secondaire #595959. Une mention « fort » indique SemiBold. Dans les rangées, centrer verticalement le bloc de texte sauf cote explicite. Tags entiers par `il.tag`, échelle 1,8, corps 16, hauteur voisine de 32. Les cotes des tags sont les espaces réservés, aligner au bord indiqué sans les étirer.
- Carré = `il.carre` ou `il.carre_flux` 6245:466, blanc, Heroicons au trait gris foncé sauf accent. Canal = `il.rond` 6175:437 blanc, logo original `gmail` ou `whatsapp`. Photos rondes en couleur par `il.avatar`, jamais de visage pour Palier. **Nina** (2, fond bleu) a perdu sa clé. **Léo** (0, lunettes) signale la fuite. **Marc** (1, chemise à carreaux) est le plombier choisi. Le portrait 3 reste celui d’une autre locataire. Prénoms fictifs.
- Bleu #4FB4F2, vert #22B45E, orange #F0803C. Pas de bande décorative, de surlignage ni de halo ajouté. Les câbles et leurs jointures blanches de 8 px passent sous les objets et leurs ombres. Aucun embout en flèche.
- Fond transparent sur le sable de la page. Cases ouvertes, garder les objets entre les traits et les ombres libres. Cases fermées, couper objets et ombres à la limite du cadre. Pas de nouvelle texture.
- Le cadre est en place dès le départ. Les temps sont locaux, en secondes. Lire chaque scène à l’entrée dans le champ, la suspendre à la sortie. Chaque cycle dure 6 s, repos compris. Régler `il.boucle` sur le temps de repos après le dernier geste, et `boucle=False` sur les courants. En 04, l’onglet suivant prend le relais à 6 s, rejouer depuis zéro à chaque retour ou sélection. La progression sous l’onglet appartient à la page. Sans animation, afficher directement l’arrêt final, sans points de frappe ni curseur.
- Sur petit écran, conserver les corps utiles à 16 px au moins en resserrant les marges et en autorisant le retour à la ligne. Recomposer les blocs dans leur ordre plutôt que réduire toute l’image. Pour 02-B, garder les entrées ensemble puis le relais puis la sortie, en colonne si nécessaire.

## 02-A · La nouvelle du chauffagiste

**946 × 440 · sans case · famille 4.** Sur le téléphone du locataire, sa réponse sur l’eau chaude fait remonter la conversation juste assez pour découvrir ce que Palier vient de faire.

`~/.claude/skills/mise-en-page/references/heros/img/hero-6359-53.jpg`  
Garder le téléphone frontal, la profondeur des deux côtés et le bas fondu. Le premier plan de la référence rentre dans l’écran pour laisser la priorité au H1. Les emplacements pâles remplacent les colonnes de données.

| Plan | Construction |
|---|---|
| Décor | Seulement `site.textures_hero()` posé par la page. `il.iphone(323, 0, largeur=300, hauteur=440, heure='', voisins=True, ecart=23, fondu=58, contenu=…)` (6251:386). Voisins de 300 px à x 0 et 646. |
| En-tête | Dans `contenu`, origine écran 344,52, largeur 258. Canal WhatsApp à +4,3 Ø32, « Palier » à +47,8 en 17 fort. Filet à +0,45 sur 258. Garder l’en-tête immobile. |
| Fil | Sous le filet, coordonnées locales du même contenu. Bulles 6175:421 adaptées en HTML, marge intérieure 11 px, texte 16/21. À droite, vert très dilué pour les mots du locataire. À gauche, blanc pour les mots reçus. |
| Premier échange | +12,60 · 246 × 44 « Ma chaudière ne démarre plus. » puis +0,114 · 226 × 62 « Avez-vous encore ↵ de l’eau chaude ? » |
| Suite | +98,186 · 160 × 44 « Non, plus du tout. » puis +0,240 · 248 × 50 « J’ai contacté le chauffagiste. » en 16 fort. |

**Accent et arrêt.** Le vert des deux envois répond au logo. Les quatre répliques tiennent au-dessus du fondu, la dernière seule gagne en graisse. Sur mobile, cadrer les 300 px centraux à taille réelle et laisser les voisins disparaître. Aucun bouton dans le téléphone.

**Boucle.** 0–0,6 les deux premiers messages sont en place, 32 px sous leur position finale. 0,6–1,1 la réponse courte monte de 12 px à droite. 1,1–2,1 `il.points` à gauche sous elle, dans le flux du fil. 1,7–2,3 `deplace` de tout le fil de 32 px vers le haut. 2,3–2,9 la dernière bulle remplace les points. 2,9–6 lecture, puis reprise.

## 02-B · Le relais

**1140 × 420 · ouverte.** Des deux côtés de la même pastille, le regard passe des mots reçus par deux canaux à une demande précise chez le plombier, sans étape chez le gérant.

`~/.claude/skills/brief-illustration/references/banque-nappe/img/figma-12-01.jpg`  
Garder le noyau sur l’axe médian et les pistes qui se courbent à son approche. Étendre les extrémités pour lire les messages. Remplacer le bouclier par Palier et réunir les sorties en une seule. Aucune carte aux coins à droite.

| Plan | Construction |
|---|---|
| Circuit | Câble 6110:766, un tracé `M350 120 H398 Q430 120 430 152 V178 Q430 210 462 210 H536 M350 300 H398 Q430 300 430 268 V242 Q430 210 462 210 M604 210 H782`. Jointures aux contacts. Animer exactement ces chemins, une seule fois sur la partie commune. |
| Deux entrées | Messages de canal 6175:419, rangées à 44,70 · 306 × 100 et 44,250 · 306 × 100. Première rangée, photo 0 à +20,28 Ø44, « Léo » à +80,21 en 16 secondaire, « Ça coule sous l’évier. » à +80,49 en 19. Seconde, photo 3 aux mêmes cotes, « Locataire » puis « Il y a une fuite. » Même famille de demandes, deux exemples distincts. |
| Canaux | Gmail à 26,52 Ø40 et WhatsApp à 26,232 Ø40, à cheval sur le coin supérieur gauche de chaque message. |
| Centre | `il.piece('pastille-de-marque', …)` 6110:767 à 534,174 · 72 × 72. Conserver le relief, masquer le signe de démonstration par une face blanche centrale Ø48. Écrire « Palier » centré en bleu 17 fort, logo à fournir. |
| Sortie | Carte 782,128 · 320 × 164. Photo 1 à +24,23 Ø46, « Marc » à +84,21 en 19 et « Plombier » à +84,46 en 16 secondaire. Tag gris à droite dans +177,29 · 129 × 34, « Contact » (gris-point) puis « Prévenu » (gris-coche). Filet +24,86 sur 272. À +24,107 « Fuite sous l’évier » en 20 fort. Seul l’exemple de Léo est développé à droite. |

**Accent et arrêt.** Bleu sur les deux courants entrants et le nom de Palier. Une seule connexion verte #26E891, celle demandée vers Marc. À l’arrêt, garder un segment bleu sur le tronc, un court segment vert à l’arrivée et l’arc partiel sur le bord gauche de sa fiche. Les deux messages restent lisibles.

**Boucle.** 0–1,1 les deux `il.courant` de type `segment` partent ensemble jusqu’à 462,210. 1,1–1,5 le segment commun atteint Palier. 1,5–2,1 un seul fil `electrique` rejoint 782,210. À 2,1 lancer `il.arrivee` depuis la gauche sur la carte, arc limité au tiers du contour. 2,3–3 `bascule` sur « Prévenu » et apparition du motif. 3–6 repos, puis reprise. Ne pas déplacer les cartes.

## 03-A · La relance revient au gérant

**570 × 395 · ouverte.** Le gérant a encore son message au serrurier sous les yeux quand le visage de Nina revient devant lui avec une question.

`~/.claude/skills/brief-illustration/references/banque-nappe/img/figma-32-03.jpg`  
Reprendre les trois départs de lignes décalés et le visage central qui avance le plus. Élargir la ligne du milieu vers la gauche. Supprimer podium, médailles et cercles. La relance prend la place du premier rang.

| Plan | Construction |
|---|---|
| Réserve | Laisser vide x 440–570, y 0–75. Les étiquettes et les deux lueurs de `s.avant_apres` soulignent l’opposition. Ne pas les redessiner. |
| Demande en haut | Message bordé 6175:420 à 126,57 · 296 × 91, support à 70 %. Photo 2 à +16,22 Ø40. À +70,13 « Nina » en 16 puis à +70,38 « J’ai perdu ma clé. ↵ Je ne peux plus rentrer. » en 17 secondaire. |
| Message parti | Rangée 191,222 · 321 × 106, blanc atténué. Laisser les 27 premiers px libres. Carré `paper-airplane` à +17,42 de 34. À +65,35 « Vous au serrurier » en 16 secondaire puis +65,61 « Pouvez-vous intervenir ? » en 18. |
| Retour devant | Carte 49,157 · 391 × 90. Photo 2 à +17,23 Ø44. À +76,17 « Nina » en 16, puis +76,43 « Vous avez pu joindre le serrurier ? » en 19. Carré `chat-bubble-left-ellipsis` à +338,11 de 28. |

**Accent et arrêt.** Orange discret sur les deux pictogrammes. Le visage répété explique la relance. La question couvre 25 px du support de l’envoi, sans toucher un mot. Aucun câble entre les trois interlocuteurs.

**Boucle.** 0–0,6 Nina a déjà écrit. 0,6–1,3 le message au serrurier glisse depuis la gauche de 28 px. 1,3–2,1 pause sur l’envoi. 2,1–2,8 la question arrive depuis la gauche de 32 px et passe devant. 2,8–6 maintien, puis reprise.

## 03-B · Nina reçoit la nouvelle

**570 × 395 · ouverte.** Dans la boîte de Nina, l’avis de Palier prend le premier plan dès que le serrurier a été prévenu.

`~/.claude/skills/brief-illustration/references/banque-nappe/img/figma-13-01.jpg`  
Conserver la notification longue, ses deux lignes et le feuillet plus étroit qui affleure derrière. Le feuillet devient la trace du contact. Le grand vide supérieur laisse respirer le résultat.

| Plan | Construction |
|---|---|
| Réserve | Laisser vide x 0–130, y 0–75 pour « Avec Palier ». Garder les lueurs rouge et bleue du séparateur commun. |
| En coulisses | Rangée 120,180 · 330 × 80. Carré `key` à +18,22 de 36, « Serrurier » à +68,28 en 18. Tag dans +183,23 · 129 × 34, « Contacté » gris-coche. Après l’arrivée, la rangée se loge à 120,209, seuls 12 px de papier dépassent sous la notification. |
| Avis | Carte 71,151 · 428 × 126. Photo 2 à +24,36 Ø54. À +96,24 « Palier à Nina » en 17 secondaire. À +96,60 « J’ai prévenu le serrurier. » en 22 fort. Carré `key` à +364,19 de 34. |
| Provenance | Canal WhatsApp à 126,222 Ø30, sur le bord inférieur droit du portrait, sans toucher le texte. |

**Accent et arrêt.** Le bleu passe de la clé en coulisses à celle de l’avis et au mot « Palier ». Même Nina, un seul bloc net, aucun contrôle. Le résultat doit dominer la moitié gauche même en plissant les yeux.

**Boucle.** 0–0,9 la fiche du serrurier est visible, sans tag. 0,9–1,4 le tag de contact apparaît. 1,5–2,2 la fiche descend de 29 px et pâlit. 1,7–2,4 l’avis monte de 18 px devant elle avec son portrait et son canal. 2,4–6 lecture, puis reprise.

## 04-A · Le mail s’ouvre

**569 × 442 · fermée.** Dans la boîte de Palier, la ligne de Léo s’ouvre et sa phrase suffit à faire comprendre la demande.

`~/.claude/skills/brief-illustration/references/banque-nappe/img/figma-35-07.jpg`  
Garder le grand coin supérieur gauche, la tête de fenêtre et les deux colonnes inégales qui continuent hors champ. La large zone de tâches devient le mail ouvert. Le bord droit ne garde qu’une amorce de correspondance.

| Plan | Construction |
|---|---|
| Fenêtre | Carte 42,76 · 626 × 421. Canal Gmail à 70,100 Ø40. « Réception » à 126,106 en 20, « Palier » à 241,109 en 17 secondaire. Filet 69,160 sur 562. Fondre le contexte vers la droite entre x 462 et 569. |
| Voisinage | Colonne en creux 493,186 · 150 × 258 à 35 %. Trois rangées squelettes 6110:781 à x 508, y 204, 274, 344, chacune 111 × 48. Dans la colonne principale, amorce d’un autre mail à 69,391 · 398 × 60, deux lignes muettes de 190 et 112 à +19,14 et +19,32. |
| Expéditeur | Message 6175:420 à 68,182 · 401 × 182. Photo 0 à +20,20 Ø46. « Léo » à +80,17 en 19, « Fuite dans la cuisine » à +80,44 en 17 secondaire. Carré `envelope-open` à +338,23 de 36. |
| Lecture | Filet à 88,266 sur 361. Corps à 88,286 · 361 × 58, « Bonjour, » en 16 secondaire puis « Ça coule sous l’évier. » en 22 fort à 88,311. |

**Accent et arrêt.** Orange sur l’enveloppe et le nom de Léo. La phrase reste au centre du champ lisible, loin des deux bords coupés. Pas de siphon avant la réponse de Léo.

**Boucle.** 0–0,6 la fenêtre est là. 0,6–1,2 l’en-tête du message arrive du bas sur 20 px, enveloppe fermée `envelope`. 1,2–1,7 passer à `envelope-open`. 1,7–2,5 le mail passe de 84 à 182 px de haut, pousse l’amorce suivante de 98 px et son corps monte de 24 px dans l’espace dégagé. 2,5–6 repos, puis retour au début.

## 04-B · Le mot qui manquait

**569 × 442 · fermée.** Entre « sous l’évier » et « le siphon », on voit la question que le gérant aurait dû poser et la réponse de Léo qui précise la fuite.

`~/.claude/skills/brief-illustration/references/banque-nappe/img/figma-34-03.jpg`  
Reprendre les extraits horizontaux décalés, une seule ligne nette et les voisines qui s’effacent. Grouper la citation initiale avec la question en haut. Donner le second niveau au locataire, sans étoile ni câble.

| Plan | Construction |
|---|---|
| Citation | Message en creux 6175:421 à 59,70 · 285 × 53. Canal Gmail à +14,10 Ø32. « Ça coule sous l’évier. » à +60,15 en 17 secondaire. |
| Question | Rangée 42,110 · 367 × 95, support à 85 %. Carré `chat-bubble-left-right` à +20,27 de 38. À +76,16 « Palier » en 16 secondaire, puis +76,44 « Où voyez-vous les gouttes ? » en 19. La citation dépasse de 40 px, texte intact. |
| Réponse | Après 49 px d’air, carte 190,254 · 331 × 108. Photo 0 à +21,28 Ø50. « Léo » à +89,21 en 17, « Le siphon goutte. » à +89,50 en 22 fort. |

**Accent et arrêt.** Bleu sur l’icône de dialogue et « Léo ». La question reste entièrement visible en retrait. La même photo relie la réponse au premier mail. Aucun nouvel outil de messagerie.

**Boucle.** 0–0,7 la question se glisse de 20 px vers la droite sous la citation. 0,9–2 `il.points(279,307)` côté Léo avec son portrait déjà là. 2–2,7 les points disparaissent, le texte et son support glissent depuis la droite de 22 px derrière la photo fixe. 2,7–6 lecture, puis reprise.

## 04-C · Le détail arrive chez Marc

**569 × 442 · fermée.** Le nom de la pièce et celui de la cuisine quittent le contexte du mail de Léo pour former une seule phrase dans la demande adressée à Marc.

`~/.claude/skills/brief-illustration/references/banque-nappe/img/figma-26-02.jpg`  
Garder les trois appuis au-dessus d’une jonction en Y et la sortie courte au centre. Les trois appuis deviennent les éléments d’un seul échange, dans une même rangée. En bas, élargir le bouton en fiche de destinataire pour lire ce qu’il reçoit. Écarter les orbites.

| Plan | Construction |
|---|---|
| Fond et liaison | Un seul câble gris 6110:766, `M120 144 V161 Q120 181 140 181 H264 Q284 181 284 201 V236 M284 144 V181 M448 144 V161 Q448 181 428 181 H304 Q284 181 284 201`. Jointures sous la rangée et la carte. Pas de courant électrique. |
| Source | Rangée 55,58 · 458 × 86. Trois groupes sur une ligne, sans cases. Photo 0 à 77,81 Ø40 et « Léo » à 127,89 en 17. Carré `home` à 218,84 de 34 puis « Cuisine » à 264,89 en 17. Carré `chat-bubble-left` à 371,84 de 34 puis « Siphon » à 416,89 en 17. Atténuer le blanc après le transfert. |
| Destinataire | Carte 102,236 · 364 × 151. Photo 1 à +20,17 Ø49. « Marc » à +84,16 en 19 fort et « Votre plombier » à +84,42 en 16 secondaire. Tag gris-coche « Prévenu » dans +230,25 · 120 × 34, à droite. |
| Message | Filet +20,81 sur 324. Une seule ligne à +20,103 · 324 × 30, « Siphon de l’évier de cuisine » en 21. |

**Accent et arrêt.** Vert sur le carré de la précision et sur « Marc ». La ligne du haut conserve la source, celle du bas donne le libellé complet au seul plombier choisi. Le tag porte sur la prise de contact.

**Boucle.** 0–0,7 « Siphon » devient net dans la rangée de Léo. 0,7–1,3 l’intitulé complet apparaît à 122,190 sur le sable, devant le dernier tronçon gris qui s’efface sous le texte. 1,3–2,1 faire descendre cette même ligne à 122,339 par `deplace` (dy −149). Pendant le passage, la partie supérieure de la fiche est réservée mais son contenu reste masqué. 2,1–2,6 révéler ensemble portrait, nom, métier et filet. 2,6–3 le tag apparaît. 3–6 lecture, puis reprise. Une seule instance du texte en mouvement, aucune traînée.

## 04-D · À Léo de répondre

**569 × 442 · fermée.** Une proposition au nom de Marc se déplie dans le courrier de Léo et s’arrête au point d’interrogation, au-dessus de la place laissée pour sa réponse.

`~/.claude/skills/brief-illustration/references/banque-nappe/img/figma-36-05.jpg`  
Conserver la boîte haute à droite, son bord coupé, l’expéditeur distinct et le renvoi court vers la gauche. Descendre le renvoi au niveau de la proposition pour former le pied du L. La boîte est celle de Léo. Les filtres et compteurs disparaissent.

| Plan | Construction |
|---|---|
| Courrier | Carte 227,45 · 396 × 382. Canal Gmail à 253,70 Ø36, « Léo » à 303,75 en 20, photo 0 à 485,66 Ø44. Filet 251,129 sur 310. Fondre les 40 derniers px à droite. |
| Objet du passage | À 255,152 photo 1 Ø40. À 309,149 « Marc » en 18 et à 309,174 « Plombier » en 16 secondaire. Tag gris-coche « Contacté » dans 412,155 · 133 × 34. |
| Réponse en attente | Champ en creux 6175:421 à 253,348 · 285 × 54. Carré `arrow-uturn-left` à +13,11 de 32, « Répondre » en 16 secondaire à +58,16. Aucun curseur, texte saisi ou bouton actif. |
| Invitation | Rangée blanche 46,218 · 492 × 106, bord droit aligné sur le champ. Carré `calendar-days` à +22,30 de 44. À +84,18 « Palier propose un passage » en 17 secondaire. À +84,49 « Ce créneau vous convient-il ? » en 22 fort. |

**Accent et arrêt.** Orange sur le calendrier et le pictogramme de réponse. L’œil passe du nom de Marc à la question, puis au champ vide. Aucune date, plage horaire, coche sur le créneau ou réponse simulée. La seule coche concerne le contact de Marc.

**Boucle.** 0–0,6 la boîte de Léo et Marc sont en place. 0,6–1,1 « Contacté » apparaît. 1,2–1,9 la rangée s’élargit vers la gauche depuis x 253, bord droit fixe à 538, icône à marge constante. 1,9–2,5 les deux lignes entrent ensemble de 14 px depuis la droite. 2,5–3 le champ vide devient visible. 3–6 suspendre la scène, puis reprendre sans validation.

## 05-A · Le brouillon a déjà ses premiers mots

**568 × 398 · ouverte.** Sous l’objet de la demande de quittance, le gérant voit Palier formuler la question du mois, avec « Brouillon » à portée de regard pendant toute la rédaction.

`~/.claude/skills/brief-illustration/references/banque-nappe/img/figma-08-04.jpg`  
Garder les lignes fines du courrier en haut et l’écriture plus grande sur un second niveau en retrait. La barre d’édition devient le point d’insertion. Retirer sélection, palette et outils de formatage.

| Plan | Construction |
|---|---|
| Demande | Message bordé 6175:420 à 43,62 · 449 × 119. Canal Gmail à +20,20 Ø38. À +74,16 « Quittance de loyer » en 18 secondaire, puis à +74,48 « Pouvez-vous m’envoyer ma quittance ? » en 17. |
| Réponse | Carte 81,151 · 444 × 184. Carré `pencil-square` à +21,18 de 36. À +72,24 « Réponse de Palier » en 17. Tag `gris-point` « Brouillon » à droite dans +287,20 · 135 × 34. Filet +22,70 sur 400. |
| Écriture | À 105,244 · 394 × 62, corps 21/29. « Bonjour, pour quel mois ↵ souhaitez-vous la quittance ? » Point d’insertion de 2 × 22 en fin du dernier mot écrit, dans le flux. |

**Accent et arrêt.** Bleu sur le crayon et « Palier », repris par le point d’insertion pendant la frappe. « Brouillon » reste gris et visible. L’objet tient au-dessus du décrochement. Aucun fichier, mois supposé, bouton d’envoi ou coche.

**Boucle.** 0–0,6 la demande est visible. 0,6–1,1 l’en-tête du brouillon apparaît dans l’espace de réponse déjà ouvert. 1,1–1,9 composer « Bonjour, pour quel mois » par groupes de mots, puis 1,9–2,8 « souhaitez-vous la quittance ? » sur la ligne suivante. Le point d’insertion suit le texte sans déplacer les mots déjà posés. 2,8–3 il s’efface. 3–6 lecture, puis reprise.

## 05-B · La dépense revient au gérant

**568 × 398 · ouverte.** Sur le devis, le montant dépasse la limite fixée par le gérant. La demande d’accord se détache du papier et s’arrête devant lui.

`~/.claude/skills/brief-illustration/references/banque-nappe/img/figma-44-03.jpg`  
Conserver le support vertical à gauche, le point de lecture à mi-hauteur et le petit format horizontal qui mord sur sa droite. La fenêtre devient une feuille à coin corné. Supprimer carte bancaire et coche de succès, qui feraient croire à un paiement.

| Plan | Construction |
|---|---|
| Document | `il.document(62,34,largeur=282,hauteur=321)` avec le vrai coin de la banque 4001:1503. Carré `document-currency-euro` à 85,59 de 36. « Devis » à 136,63 en 20 secondaire. Filet 85,113 sur 233. |
| Contexte | Lignes muettes 6110:783 à 85,135 sur 152 et 259,135 sur 59, puis 85,155 sur 105 et 275,155 sur 43. « Montant » à 85,184 en 16 secondaire. Aucune valeur. |
| Condition | À 85,210 · 245 × 28 « Au-dessus de votre limite » en 19 fort. Laisser cette ligne entièrement au-dessus du volet, même pendant le mouvement. |
| Décision | Carte 206,254 · 316 × 83. Carré `chat-bubble-left-ellipsis` à +18,23 de 36. À +70,14 en 20/26 fort « Votre accord ↵ est demandé ». Seule information du volet. |

**Accent et arrêt.** Orange sur les deux pictogrammes, du devis à la demande. Le papier est pâle, la condition et la demande restent en encre. La lumière et le relief viennent des pièces. Aucun bouton, aucun clic, aucune issue présumée.

**Boucle.** 0–0,7 le devis est déjà posé, titre et libellé « Montant » visibles. 0,7–1,4 la condition passe du gris lisible à l’encre. 1,5–2,3 `glisse` du volet depuis 38 px à gauche, sans couvrir la condition. 2,3–2,8 l’icône du volet prend l’orange. 2,8–6 attendre la décision, puis reprendre.

## Relecture de série

La plus faible était **04-D**. Une simple question aurait répété le dialogue de 04-B. L’invitation se déploie maintenant entre le contact de Marc et le champ vide de Léo. Même à l’arrêt, on sait qui doit répondre. Les quatre étapes se distinguent par ce qui change de place, du courrier ouvert à la parole du locataire, puis au détail transmis et enfin à la proposition.

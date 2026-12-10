# Briefs d'illustration : Tacito, landing web (10/12/2026)

Entrée : `contenu.md` (même dossier). Méthode : skill `brief-illustration` (échelle en 6 marches, banque Nappe, une seule référence par emplacement, R1 à R45). Une seule variante par emplacement : la recommandée, avec sa fiche de construction. Les idées écartées tiennent en une ligne chacune.

**Dessin sur le web** avec le kit `~/.claude/skills/illustrateur/web/` : chaque pièce est nommée par son **slug** (`pieces.json`, `catalogue.png`). Coordonnées = coin haut gauche de la pièce **sans** son ombre, dans le repère de l'emplacement (comme `il.piece(slug, x, y)`). La matière libre (cartes, lignes, textes) se fait avec `il.html` et les classes de `kit.css` (`.carte`, `.rangee`, `.creux`, `.squelette`, `.trait`, rôles `.t-titre-ligne`, `.t-secondaire`, `.t-micro`, `.t-chiffre-cle`). Icônes : Heroicons au trait seulement (`il.icone`), toutes vérifiées dans `illustrateur/references/heroicons/outline/`.

Références vérifiées sur la page « Références · Ruff » : `figma-05-03` et `figma-06-05` sont **retirées**, aucune n'est utilisée ici.

## À lire avant de dessiner (trois écarts avec `contenu.md`, voulus)
1. **04-A : pas de compte à rebours.** `contenu.md` propose « J-45 sur un calendrier ». C'est un interdit de `regles.md` (« pas de liste d'échéances avec barres de temps ou compte à rebours »). L'idée devient : la notification arrive sur le téléphone **un jour ordinaire, des semaines avant** la date limite. On ne voit ni « J-45 » ni minuteur.
2. **03-B : pas de ligne de temps.** Même interdit, et une ligne de temps à trois points est surtout pauvre (« deux éléments reliés »). L'idée devient : la **fiche du même contrat**, où la ligne « Rappel à Léa · 16 mai » sort en avant entre l'échéance et la date limite. Le contenu demandé est là (date limite, rappel 45 jours avant, prénom), sans la frise.
3. **Personnes = initiales, pas de photos** (demande de `contenu.md` : pas d'équipe qui aurait l'air réelle). Le kit n'a **pas de pièce « avatar à initiales »** : la fabriquer avec `pastille-icone-vide` (32 px, sable) et deux lettres en Inter Tight Medium 11 px #595959. Elle sert en 02-A, 03-B, 04-C, 07-A.

**Pièces qui manquent dans le kit** (à fabriquer avec `kit.css`, signalé dans chaque fiche) : avatar à initiales ; carte blanche générique (classe `.carte`) ; barre de montant horizontale (classe `.squelette` recolorée, ou `ligne-forte` mise à la bonne longueur) ; onglets de filtre ; notification d'écran verrouillé neutre (on détourne `message-de-canal-borde`, le seul `notification-d-alerte` est rouge).

**Même contrat partout où c'est utile** : « Assurance flotte », 18 420 € par an, préavis avant le 30 juin, échéance le 1er sept., responsable Léa Martin. Il revient en 02-A, 03-A, 03-B et en tête de 07-A, pour que la page raconte une seule histoire. Les autres cases prennent d'autres contrats, pour ne pas répéter le hero.

---

## Tableaux de série

### Section 03 (avant / après, 2 moitiés de 570 × 395)
| Carte | Moment-preuve | Contraste | Mécanique | Famille | Objet central |
|---|---|---|---|---|---|
| 03-A Avant | la facture du renouvellement arrive, le contrat est enfoui dans la boîte mail | caché → trop tard (le PDF noyé, la date dépassée en rouge) | calme ↔ bruit (l'objet enfoui) | Transformer | une boîte de réception pleine |
| 03-B Après | le rappel est calé, au bon jour, au nom de la bonne personne | caché → mis en avant (la même date, sortie en avant) | le bon moment | Choisir | la fiche du contrat |

Les deux moitiés montrent **le même contrat** (Assurance flotte). Aucune mécanique ni objet central en double. Conformément à R8, l'avant est plus pâle et moins mis en valeur (gris, une seule touche rouge) ; l'après porte le seul accent bleu.

### Section 04 (bento 2 × 2, 4 cases de 568 × 398)
| Carte | Moment-preuve | Contraste | Mécanique | Famille | Objet central |
|---|---|---|---|---|---|
| 04-A Alertes | la notification tombe sur le téléphone fin janvier, pour une date limite à la mi-mars | en attente → prévenu tôt (un jour ordinaire, une date lointaine) | la destination (le rappel arrive chez la bonne personne) | Relier | le téléphone DA et sa notification |
| 04-B Dépenses | la liste des fournisseurs rangée par montant, le plus gros sorti en avant | un parmi d'autres (une barre bleue, le reste beige) | le point qui ressort | Choisir | la liste de montants à barres |
| 04-C Équipe | Marc part : ses trois contrats portent déjà un autre prénom | transformation (le nom qui s'efface, les nouveaux en place) | la passation | Transformer | la carte « Contrats de Marc » |
| 04-D Décision | la nouvelle offre posée devant l'actuelle, l'appel encore à temps | comparaison (l'ancienne pâle derrière, la nouvelle nette devant) | comparaison côte à côte | Montrer le résultat | la carte de la nouvelle offre |

Quatre familles, quatre objets différents (téléphone, liste à barres, carte de passation, deux offres). Le hero (02-A) montre **la décision** sur une carte d'alerte ; 04-A montre **le temps qui reste** par la date du jour sur un téléphone : pas le même objet ni la même mécanique.

### La page entière (9 emplacements)
| N° | Mécanique | Famille | Objet central | Curseur |
|---|---|---|---|---|
| 02-A | le clic décisif (trois choix en attente) | Agir | carte d'alerte | Léa et Hugo, hors calque (déjà dans la section) |
| 03-A | calme ↔ bruit | Transformer | boîte de réception | non |
| 03-B | le bon moment | Choisir | fiche du contrat | non |
| 04-A | la destination | Relier | téléphone DA | non |
| 04-B | le point qui ressort | Choisir | liste à barres | non |
| 04-C | la passation | Transformer | carte de passation | non |
| 04-D | comparaison côte à côte | Montrer le résultat | deux offres | Hugo |
| 05-A | l'action en cours (document → fiche) | Agir | PDF et fiche qui se remplit | non |
| 07-A | le tri (liste triée et filtrée) | Transformer | registre en liste | non |

Aucune mécanique plus de deux fois. Interface comme objet principal : 03-A, 07-A et en partie 04-B (environ une sur trois, R2). Curseur dessiné dans l'illustration : 04-D seulement (R7).

---

## 02-A · Hero · « Plus aucun contrat ne se renouvelle sans vous. »
**Copie** : Plus aucun contrat ne se renouvelle sans vous. · Tacito lit vos contrats, repère chaque date de préavis et prévient la bonne personne à temps. Vous choisissez : garder, renégocier ou résilier.
**Format** : 754 × 612, calque `Group 1597880889` (6182:309). **Largeur** : large et presque carrée (1,23). Une colonne centrale de cartes tient bien ; on garde de l'air sur les côtés pour les deux curseurs de la section. **Fond** : aucun, l'illustration se pose sur la section.
**Zones à laisser libres** (curseurs hors calque) : à gauche x 0–60, y 255–330 (« Léa ») ; à droite x 690–754, y 395–470 (« Hugo »).

**Le lecteur se projette** : il reçoit, bien avant la date limite, une carte « Assurance flotte : préavis à envoyer avant le 30 juin », avec le montant annuel, la responsable et trois choix. **Ce que ça lui rapporte** : la tranquillité, et la main sur la décision.

### 1. Du bénéfice au concept
1. Changement : avant, on découvre la reconduction en recevant la facture ; après, on reçoit la question à temps et on choisit.
2. Piège du mot-clé (interdit) : un calendrier avec une date entourée, une cloche géante, un bouclier « protégé ».
3. Moment-preuve : juste avant le choix, la carte ouverte, les trois boutons prêts.
4. Contraste : en attente → à vous de décider (le contrat détecté pâle en haut, la décision nette en bas).
5. Mécanique : le clic décisif (Agir).
6. Phrase-concept : **Objet central** : la carte « Préavis à envoyer avant le 30 juin ». **On voit** : au-dessus, plus pâle, le contrat d'où vient la date, relié par un câble actif ; dans la carte, le montant, Léa, et trois boutons Garder, Renégocier, Résilier. **Le contraste** : le document qui dort → une question claire avec trois réponses. **Ça prouve** : Tacito trouve la date et vous laisse décider à temps.

### 2. Idées
| # | Phrase-concept | Mécanique (famille) | Note /22 | |
|---|---|---|---|---|
| 1 | Contrat détecté en haut, câble actif, carte d'alerte à trois boutons en bas | clic décisif (Agir) | 19 | **retenue** : la décision se lit tout de suite, et le hero porte toute la promesse |
| 2 | Pile de contrats ; un seul sort avec trois boutons | l'intrus (Choisir) | 16 | écartée : le « trois choix » se perd dans la pile |
| 3 | Boîte mail avec l'alerte Tacito en tête des messages | destination (Relier) | 15 | écartée : trop proche de 03-A et 04-A |
| 4 | Carte d'alerte et lettre de résiliation préremplie qui en sort | tâche → résultat | 16 | écartée : montre une seule issue, pas « vous choisissez » |
| 5 | Calendrier mensuel avec la date limite cerclée | (mot-clé) | 7 | écartée : piège du mot-clé, et R13 |

### 3. Référence
`references/banque-nappe/img/figma-60-02.jpg` (« Traiter un avis négatif dès son arrivée », Spreak)
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte à la largeur | Ce qu'on laisse |
|---|---|---|---|---|
| figma-60-02 | case haute (515 × 816) ; illustration du haut ≈ 1,3 | petite carte pâle en haut (ce qui est détecté), grande carte dessous (ce qu'on fait) avec un panneau intérieur et le bouton | la grande carte s'élargit à 540 ; un rang de trois boutons au lieu d'un seul | le bouton vert, les étoiles |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| petite carte en haut, centrée, pâle, coupée en fondu vers le bas, avec une pilule rouge « Avis négatif détecté » | oui : c'est l'origine de l'alerte | le contrat d'où vient la date : « Contrat_flotte_2024.pdf », tag orange « Reconduction tacite » | même place (haut, centrée, plus étroite que la grande), même pâleur, même fondu bas |
| grande carte dessous, en-tête icône + « Réponse suggérée par Spreak » | oui | carte d'alerte : pastille plate `bell` + « Préavis à envoyer avant le 30 juin » | même place, plus large |
| panneau intérieur clair avec deux lignes grises | oui | le creux qui porte le montant et la responsable | même place, mêmes rapports (panneau = 60 % de la carte) |
| bouton vert « Répondre » en bas à gauche | oui, triplé | trois boutons : Garder, Renégocier, Résilier | même ligne de base, alignés à gauche |
| rien ne relie les deux cartes | ajout | un câble avec segment actif entre le contrat et l'alerte | sous les cartes (R26) |

Ce qu'on enlève : les étoiles, le vert. Ce qu'on ajoute : le câble actif (montre que l'alerte vient du contrat), le socle sous la grande carte (volume, R34). Deux ajouts.

### 4. Composition
Point focal : le rang de boutons (x 50 %, y 72 %). Le contrat en haut descend en fondu (100 % → 0 % de y 150 à 190). Rien n'est coupé par le bord. Profondeur : contrat à 70 % d'opacité, carte d'alerte nette. Un seul accent : le câble actif bleu ; le bouton « Résilier » est en noir.

### 5. Fiche de construction (du fond vers l'avant)
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité / fondu | Pièce du kit |
|---|---|---|---|---|---|---|
| 1 | Lignes fines sous la carte | — | 0, 470 | 754 × 115 (échelle 0,94) | 60 % | `lignes-fines-en-eventail` (R23, possibilité) |
| 2 | Câble vertical contrat → alerte | — | 372, 150 | 10 × 70 | 100 % | `cable-avec-segment-actif`, `jointure` à chaque bout, sous les cartes |
| 3 | Socle sous la carte d'alerte | — | 186, 528 | 381 × 82 (échelle 1,6) | 100 % | `socle-patte` |
| 4 | Carte du contrat (détecté) | voir textes | 232, 40 | 290 × 150 | 70 %, fondu bas | `.carte` (fabriquée) |
| 4a | Tag | Reconduction tacite | 252, 60 | taille du composant | — | `tag-orange-point` |
| 4b | Icône du fichier | — | 252, 92 | 32 | — | `pastille-icone-plate`, icône `document-text` #333 |
| 4c | Nom du fichier | Contrat_flotte_2024.pdf | 294, 98 | 13 px | — | texte `.t-titre-ligne` |
| 4d | Deux lignes squelette | — | 252, 140 et 252, 156 | 200 et 150 | — | `ligne-grise` |
| 5 | Carte d'alerte (objet central) | voir textes | 107, 210 | 540 × 320 | 100 % | `.carte` (fabriquée) ; en option `cadre-double` en double bordure seule sur cette carte (R39) |
| 5a | Icône | — | 131, 234 | 32 | — | `pastille-icone-plate`, icône `bell` #333 |
| 5b | Titre | Préavis à envoyer avant le 30 juin | 173, 238 | 16 px **SemiBold** | — | `.t-titre-ligne` |
| 5c | Sous-titre | Assurance flotte · échéance le 1er sept. | 173, 260 | 12 px #707070 | — | `.t-secondaire` |
| 5d | Panneau intérieur | — | 131, 296 | 492 × 130 | — | `.creux` |
| 5e | Montant | 18 420 € par an | 155, 318 | chiffre clé 28 px Medium | — | `.t-chiffre-cle` |
| 5f | Responsable | avatar initiales « LM » + « Léa Martin, responsable » | 155, 372 | pastille 32 + texte 12 px | — | `pastille-icone-vide` + texte (**pièce manquante : avatar à initiales**) |
| 5g | Contrat lu | tag « Dates vérifiées » | 487, 374 | composant agrandi ×1,2 (R43) | — | `tag-gris-coche` |
| 5h | Bouton | Garder | 131, 452 | 108 × 47 | — | `bouton-sable` |
| 5i | Bouton | Renégocier | 251, 452 | ≈ 130 × 47 (texte plus long, pas d'étirement des coins) | — | `bouton-sable` |
| 5j | Bouton | Résilier | 395, 450 | 144 × 51 | — | `bouton-noir-chevron` |
| 5k | État du bouton | Lettre prête | 551, 466 | ×1,2 | — | `tag-gris-coche` |

**Textes exacts** : Reconduction tacite · Contrat_flotte_2024.pdf · Préavis à envoyer avant le 30 juin · Assurance flotte · échéance le 1er sept. · 18 420 € par an · LM · Léa Martin, responsable · Dates vérifiées · Garder · Renégocier · Résilier · Lettre prête.
**Ce qui est nouveau** : la plus proche de la Section 1 est 6002-360 (liste et ligne sortie). Ici, pas de liste : une seule carte de décision, alimentée par un document.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend qu'un contrat a été repéré et qu'on me demande, à temps, de garder, renégocier ou résilier. »

---

## 03-A · Avant · « Des dates que personne ne voit »
**Copie** : Des dates que personne ne voit · Les PDF dorment dans les mails, et le contrat repart pour un an au même prix.
**Format** : 570 × 395, calque `Frame 2147240182` (6182:6294), moitié gauche. **Largeur** : large et basse (1,44), **mais** la bande rouge de la section couvre x 344–569 : la composition vit dans x 0–344, la partie droite reste calme (sable vide ou fin de fondu). **Fond** : sable de la section.

**Le lecteur se projette** : sa boîte mail, le PDF du contrat enfoui, et la facture « Renouvellement » qui arrive trois semaines après la date limite. **Ce que ça lui coûte** : une année de plus, au même prix.

### 1. Du bénéfice au concept
1. Changement : avant, le contrat dort dans un mail parmi 248 autres et la date passe sans bruit ; (après : voir 03-B).
2. Piège du mot-clé (interdit) : un tas de papiers en vrac, un dossier débordant, un point d'interrogation.
3. Moment-preuve : juste après, la facture qui arrive devant la boîte mail encore pleine.
4. Contraste : caché → trop tard.
5. Mécanique : calme ↔ bruit, l'objet enfoui (Transformer).
6. Phrase-concept : **Objet central** : la boîte de réception « 248 non lus ». **On voit** : des lignes de mails grises, dont une, aussi pâle que les autres, porte le contrat en pièce jointe ; devant, la facture « Renouvellement » avec l'alerte « Préavis dépassé ». **Le contraste** : le contrat noyé, puis la facture qui tombe. **Ça prouve** : sans suivi, la date passe sans qu'on la voie.

### 2. Idées
| # | Phrase-concept | Mécanique | Note | |
|---|---|---|---|---|
| 1 | Boîte mail pleine, le PDF enfoui, la facture en retard devant | calme ↔ bruit (Transformer) | 18 | **retenue** : c'est exactement la scène que le lecteur a vécue |
| 2 | Dossier partagé avec dix PDF nommés « scan_003 » | désordre (Transformer) | 14 | écartée : sans la facture, pas de conséquence |
| 3 | Tableur de suivi abandonné, dernière modification il y a 2 ans | état figé | 13 | écartée : moins lisible en 3 secondes |
| 4 | Signataire parti (compte désactivé) et contrat orphelin | passation ratée | 14 | écartée : c'est le sujet de 04-C |
| 5 | Facture seule avec « +1 an » | (mot-clé) | 9 | écartée : on ne voit pas pourquoi |

### 3. Référence
`references/banque-nappe/img/figma-50-01.jpg` (« Rendre visible le stock d'avis sans réponse »)
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-50-01 | case haute ; carte ≈ 1,2 | une carte avec un titre et une pastille rouge de compte, puis des rangées grises (rond + barres) qui s'estompent | la carte tient dans x 20–320 (bande rouge à droite) ; la carte de la référence sort du cadre à droite, ici elle s'arrête avant la bande | les avatars photo |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| titre « Avis clients sans réponses » + pastille rouge « 531 » à droite | oui | « Boîte de réception » + compteur « 248 » | même place ; le compteur est la seule pastille rouge de la carte |
| rangées : rond gris + deux barres, en creux pâle | oui | mails : pastille plate `envelope` + barres squelette | mêmes rangées, mêmes creux |
| 3 rangées visibles, la carte fond vers le bas | oui | 5 rangées, la 3e porte le contrat (« Assureur · Votre contrat » + pièce jointe), **aussi pâle que les autres** | même fondu ; on ne sort pas la ligne du contrat (elle est enfouie) |
| — | ajout | la facture du renouvellement, posée devant en bas à droite de la carte, avec l'alerte rouge | document à coin corné (R24) ; seul objet net |

Ce qu'on enlève : les avatars photo. Ce qu'on ajoute : la facture et son alerte (une chose).

### 4. Composition
Point focal : la facture (x 45 %, y 70 %). La carte mail est pâle et fond vers le bas. La facture flotte entière, en avant, et déborde un peu sous la carte. Un seul accent : le rouge de l'alerte (le compteur « 248 » reste en gris foncé sur fond rouge pâle, plus discret). Tout reste à gauche de x 344.

### 5. Fiche de construction
| Plan | Élément | Contenu exact | Position | Taille | Opacité / fondu | Pièce du kit |
|---|---|---|---|---|---|---|
| 1 | Carte de la boîte mail | voir textes | 20, 28 | 300 × 330 | 85 % ; fondu vers le sable de y 260 à 358 | `.carte` (fabriquée) |
| 1a | Titre | Boîte de réception | 44, 52 | 14 px | — | `.t-titre-ligne` |
| 1b | Compteur | 248 | 268, 50 | composant | — | `tag-orange-texte` recoloré rouge pâle (#F4D9D6, texte #C2463B) via `styles` (le kit n'a pas de tag rouge ; dire si Louis préfère le garder orange) |
| 1c | Rangées de mails ×5 | squelette | 44, 92 / 136 / 180 / 224 / 268 | 252 × 36 | 100, 90, 80, 60, 40 % | `rangee-squelette` (rond = `pastille-icone-plate` icône `envelope`) |
| 1d | Rangée du contrat (3e) | « Assureur · Votre contrat 2024 » + trombone | 44, 180 | 252 × 36 | même pâleur que ses voisines | `pastille-icone-plate` `paper-clip` + texte 11 px #707070 |
| 2 | Facture (objet central) | voir textes | 150, 190 | 180 × 238, coupée en bas par le cadre (y 395) | 100 % | `document-pli-plat`, textes {« Devis » → « Facture », « 2 480,00 € » → « 18 420,00 € », « Cuisine Bernard » → « Renouvellement 2027 »} |
| 3 | Alerte | Préavis dépassé · le 30 juin | 120, 168 | 196 × 45 | 100 % | `notification-d-alerte`, textes {« Fraud Detected » → « Préavis dépassé », « Cancel Order » → « Date limite : 30 juin »} ; la seule alerte rouge de la page |

**Textes exacts** : Boîte de réception · 248 · Assureur · Votre contrat 2024 · Facture · 18 420,00 € · Renouvellement 2027 · Préavis dépassé · Date limite : 30 juin.
**Ce qui est nouveau** : la Section 1 a des listes avec une ligne sortie (6002-360) ; ici, la ligne importante **ne sort pas**, c'est l'idée : elle est noyée.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que le contrat s'est perdu dans les mails et que la facture du renouvellement est arrivée après la date. »

---

## 03-B · Après · « Un registre qui prévient à temps »
**Copie** : Un registre qui prévient à temps · Chaque contrat a sa date limite, son responsable et son rappel, au même endroit.
**Format** : 570 × 395, calque `Frame 2147261125` (6182:6399), moitié droite. **Largeur** : large et basse, **mais** la bande bleue couvre x 0–226 : la composition vit dans x 226–569 (une pilule peut entrer un peu dans la bande, jusqu'à x 210). **Fond** : sable.

**Le lecteur se projette** : le même contrat, rangé : sa date limite, le rappel prévu 45 jours avant, et le prénom de qui s'en occupe. **Ce que ça lui rapporte** : ne plus rien avoir à retenir.

### 1. Du bénéfice au concept
1. Changement : (avant, voir 03-A) ; après, la date limite a un rappel et une personne.
2. Piège du mot-clé (interdit) : une frise avec une date cerclée, un réveil, une liste d'échéances à barres (interdit de `regles.md`).
3. Moment-preuve : juste après le dépôt du contrat, la fiche où le rappel est déjà calé.
4. Contraste : caché → mis en avant (dans 03-A la ligne du contrat était noyée ; ici la ligne du rappel sort).
5. Mécanique : le bon moment (Choisir).
6. Phrase-concept : **Objet central** : la fiche « Assurance flotte ». **On voit** : l'échéance en haut, la date limite en bas, et entre les deux, sortie en avant, la pilule « Rappel à Léa · 16 mai ». **Le contraste** : la même date que l'on ratait, maintenant précédée d'un rappel nommé. **Ça prouve** : la date est vue à temps, par la bonne personne.

### 2. Idées
| # | Phrase-concept | Mécanique | Note | |
|---|---|---|---|---|
| 1 | Fiche du contrat, la ligne « Rappel à Léa · 16 mai » sortie entre échéance et date limite | le bon moment (Choisir) | 18 | **retenue** : même contrat que 03-A, et le rappel est l'élément qui sort |
| 2 | Ligne de temps : rappel, date limite, échéance | le bon moment | 13 | écartée : interdit (barres de temps) et pauvre |
| 3 | La boîte mail de 03-A, triée, le contrat en tête | tri | 15 | écartée : on rejoue l'avant au lieu de montrer le registre |
| 4 | Le contrat avec trois satellites : date, rappel, responsable | hub | 13 | écartée : nuage d'étiquettes |
| 5 | Agenda semaine du 16 mai avec la barre « Rappel » | le bon moment | 14 | écartée : on voit l'agenda, pas le contrat |

### 3. Référence
`references/banque-nappe/img/figma-42-01.jpg` (« Convertir une devise avant un virement »)
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-42-01 | case carrée ; carte ≈ 0,9 | une carte à deux champs (haut, bas) et, **entre les deux, une pilule plus large qui sort de la carte** et porte l'info vivante ; une bande d'action en bas | la carte se place à droite (x 250–540) ; la pilule déborde à gauche vers la bande bleue | les onglets du haut, les drapeaux, le curseur |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| en-tête « Send Money » | oui | « Assurance flotte » | même place |
| champ haut « You're paying 1,000.00 USD » | oui | « Échéance · 1er sept. » + « 18 420 € par an » | champ en creux, même hauteur |
| pilule sortie « 1USD = 0.75 GBP · Refreshed at… » avec rond qui tourne | oui : c'est le point focal | « Rappel à Léa · 16 mai » + tag « Prévu » (rond qui tourne) | même débord de chaque côté de la carte, même ombre plus forte |
| champ bas « Recipient gets » | oui | « Date limite de préavis · 30 juin » | même place ; la date en SemiBold |
| bande du bas « 150+ Countries · Send Money Now » | oui, simplifiée | « Léa Martin, responsable » avec son avatar à initiales | bande blanche, même largeur |
| onglets du haut, curseur | non | — | le rappel part seul, pas de clic |

### 4. Composition
Point focal : la pilule du rappel (x 66 %, y 46 %). La carte est nette ; la bande du bas un peu plus pâle (80 %). Un seul accent : le segment bleu (tag « Prévu » gris, le bleu va au câble court qui relie la pilule à la date limite).

### 5. Fiche de construction
| Plan | Élément | Contenu exact | Position | Taille | Opacité | Pièce du kit |
|---|---|---|---|---|---|---|
| 1 | Câble de la pilule à la date limite | — | 300, 200 | 10 × 40 | 100 % | `cable-avec-segment-actif` + `jointure` aux deux bouts, sous les cartes |
| 2 | Carte fiche | voir textes | 262, 34 | 270 × 270 | 100 % | `.carte` (fabriquée) |
| 2a | Titre | Assurance flotte | 282, 54 | 14 px SemiBold | — | `.t-titre-ligne` |
| 2b | Champ haut | « Échéance » (micro) / « 1er sept. · 18 420 € par an » | 282, 86 | 230 × 52 | — | `.creux` + `.t-micro` + `.t-titre-ligne` |
| 2c | Champ bas | « Date limite de préavis » / « 30 juin » | 282, 230 | 230 × 52 | — | `.creux` ; « 30 juin » en SemiBold |
| 3 | Pilule du rappel (sortie) | Rappel à Léa · 16 mai | 214, 160 | ≈ 330 × 44 (`echelle` 1,2 de la pilule) | 100 % | `pilule-blanche`, texte {« Prêt à relire · 18:30 » → « Rappel à Léa · 16 mai »}, l'étoile de sa pastille masquée et remplacée par l'icône `bell` bleue |
| 3a | État | Prévu | 470, 172 | ×1,2 | — | `tag-gris-en-cours` |
| 4 | Bande du responsable | avatar « LM » + « Léa Martin, responsable » | 262, 318 | 270 × 50 | 80 % | `.rangee` + avatar à initiales (**pièce manquante**) |

**Textes exacts** : Assurance flotte · Échéance · 1er sept. · 18 420 € par an · Rappel à Léa · 16 mai · Prévu · Date limite de préavis · 30 juin · LM · Léa Martin, responsable.
**Ce qui est nouveau** : aucune fiche de la Section 1 n'a de pilule qui sort **entre** deux champs ; 6019-6 pose des étiquettes autour d'un document, ici l'info est dans le flux de la fiche.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que ce contrat a un rappel calé avant sa date limite, au nom de Léa. »

---

## 04-A · Alertes · « Prévenu avant la date limite »
**Copie** : Prévenu avant la date limite · Tacito calcule la date de préavis de chaque contrat et vous prévient assez tôt pour avoir le choix.
**Format** : 568 × 398, calque `Frame 2147240233` (6182:1416). **Largeur** : large et basse (1,43). Le téléphone, vertical, se place au centre et se coupe par le bas ; la notification déborde du téléphone de chaque côté pour occuper la largeur. **Fond** : sable de la case (gardé).

**Le lecteur se projette** : un lundi de fin janvier, son téléphone affiche « Préavis à envoyer avant le 14 mars ». Il a six semaines. **Ce que ça lui rapporte** : le temps d'avoir le choix. **Écart voulu** : pas de « J-45 » ni de compte à rebours (interdit de `regles.md`).

### 1. Du bénéfice au concept
1. Changement : avant, on apprend la date le jour où elle passe ; après, on l'apprend un jour ordinaire, longtemps avant.
2. Piège du mot-clé (interdit) : un compte à rebours, un sablier, un réveil, une cloche seule.
3. Moment-preuve : l'instant où la notification arrive sur l'écran verrouillé.
4. Contraste : en attente → prévenu tôt (la date du jour, « Lundi 29 janvier », face à la date limite du 14 mars).
5. Mécanique : la destination (Relier) : l'alerte arrive chez la bonne personne, dans sa poche.
6. Phrase-concept : **Objet central** : le téléphone DA, écran verrouillé « Lundi 29 janvier ». **On voit** : la notification « Nettoyage des locaux · Préavis à envoyer avant le 14 mars », large, devant ; une deuxième, plus pâle, derrière. **Le contraste** : fin janvier sur l'écran, mi-mars dans le message. **Ça prouve** : on est prévenu tôt, là où on regarde.

### 2. Idées
| # | Phrase-concept | Mécanique | Note | |
|---|---|---|---|---|
| 1 | Téléphone verrouillé fin janvier, notification d'un préavis à mi-mars | destination (Relier) | 18 | **retenue** : le « tôt » se lit dans deux dates, sans minuteur |
| 2 | Calendrier avec « J-45 » | compte à rebours | 8 | écartée : interdit de `regles.md` |
| 3 | Agenda semaine, la barre « Appeler Ricoh » posée six semaines avant | le bon moment | 14 | écartée : trop proche de 03-B (rappel calé) |
| 4 | Mail Tacito en tête de boîte de réception | destination | 13 | écartée : boîte mail déjà en 03-A |
| 5 | Trois rappels successifs (60, 30, 15 jours) empilés | cascade | 14 | écartée : chiffres en série, retombe dans le compte à rebours |

### 3. Référence
`references/banque-nappe/img/figma-48-01.jpg` (« Recevoir une alerte de suivi sur mobile »)
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-48-01 | ≈ 1,1 | téléphone centré, coupé par le bas ; une notification **plus large que le téléphone**, au tiers haut, une seconde notification estompée dessous | case plus large : le téléphone à l'échelle 0,8, la notification à 380 de large | la photo de fond, le téléphone réaliste (R33 : le bento montre 4 illustrations à la fois → téléphone DA), les icônes d'applis |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| téléphone centré, coupé en bas | oui | téléphone DA, écran verrouillé | même place ; cadre blanc intérieur masqué (R40) |
| îlot sombre en haut | non | heure et date posées sur l'écran beige | « 9:41 » et « Lundi 29 janvier » |
| notification débordante « Syntra · Deadline Reached » | oui : point focal | « Nettoyage des locaux » / « Préavis à envoyer avant le 14 mars » | même débord, même tiers haut |
| deuxième notification derrière | oui | la même, pâle : « Abonnement CRM · Préavis avant le 2 mai » | décalée de 12 px vers le bas, plus étroite, 45 % |
| grille d'icônes d'applis | non | — | l'écran reste calme sous la notification |

### 4. Composition
Point focal : la notification (x 50 %, y 42 %). Le téléphone est coupé par le bas de la case ; rien d'autre. Profondeur : notification nette, la seconde pâle, le téléphone en fond. Un seul accent : l'icône `bell` en bleu dans sa pastille (seule couleur).

### 5. Fiche de construction
| Plan | Élément | Contenu exact | Position | Taille | Opacité | Pièce du kit |
|---|---|---|---|---|---|---|
| 1 | Téléphone DA | heure « 9:41 » | 132, 34 | `echelle` 0,8 → 455 × 354, coupé par le bas | 100 % | `telephone`, calque du cadre blanc intérieur masqué (`masquer`, R40) |
| 1a | Date de l'écran | Lundi 29 janvier | centrée, y 110 | 14 px #595959 | — | texte `.t-secondaire` |
| 2 | Notification derrière | « Abonnement CRM » / « Préavis à envoyer avant le 2 mai » | 112, 206 | `message-de-canal-borde` `echelle` 1,35 | 45 % | `message-de-canal-borde`, calque `image 2535` masqué |
| 3 | Notification (objet central) | « Nettoyage des locaux » / « Préavis à envoyer avant le 14 mars » | 94, 160 | `message-de-canal-borde` `echelle` 1,5 → ≈ 378 × 69 | 100 % | `message-de-canal-borde`, textes {« Order #5276 » → « Nettoyage des locaux », « Need help tracking my shipment. » → « Préavis à envoyer avant le 14 mars »} ; logo masqué, remplacé par `pastille-icone-plate` icône `bell` en #4FB4F2 (**pas de pièce « notification neutre » dans le kit**) |
| 3a | Heure de la notification | maintenant | bord droit de la notification | 10 px #707070 | — | texte `.t-micro` |

**Textes exacts** : 9:41 · Lundi 29 janvier · Nettoyage des locaux · Préavis à envoyer avant le 14 mars · maintenant · Abonnement CRM · Préavis à envoyer avant le 2 mai.
**Ce qui est nouveau** : la Section 1 montre le téléphone pour une conversation (4001-52083) ; ici, un écran verrouillé avec une seule notification.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend qu'on reçoit sur son téléphone, dès fin janvier, l'alerte d'une date de mars. »

---

## 04-B · Dépenses · « Chaque euro à sa place »
**Copie** : Chaque euro à sa place · Le montant annuel de chaque contrat s'affiche par fournisseur, par équipe et par date d'échéance.
**Format** : 568 × 398, calque `Frame 2147240232` (**6182:1481**, attention au doublon de nom avec 04-D). **Largeur** : large et basse : une liste horizontale (nom, montant, barre, échéance) en profite. **Fond** : sable de la case.

**Le lecteur se projette** : ses fournisseurs rangés par montant annuel, le plus gros (le logiciel de paie) qui ressort, l'échéance à côté. **Ce que ça lui rapporte** : savoir où va l'argent, et par où commencer.

### 1. Du bénéfice au concept
1. Changement : avant, les montants sont dans vingt PDF ; après, ils sont rangés, du plus gros au plus petit.
2. Piège du mot-clé (interdit) : un camembert, une tirelire, des pièces, un graphique seul.
3. Moment-preuve : juste après le tri par montant, la plus grosse ligne en tête.
4. Contraste : un parmi d'autres (une barre bleue, cinq beiges).
5. Mécanique : le point qui ressort (Choisir).
6. Phrase-concept : **Objet central** : la liste « Dépenses par fournisseur ». **On voit** : six lignes (nom, montant annuel, barre, échéance), triées ; la première, « Logiciel de paie · 24 180 € », sort en avant avec sa barre bleue. **Le contraste** : la plus grosse dépense mise en avant, les autres rangées derrière. **Ça prouve** : on voit d'un coup ce qu'on paie, et où regarder d'abord.

### 2. Idées
| # | Phrase-concept | Mécanique | Note | |
|---|---|---|---|---|
| 1 | Liste triée par montant, la première ligne sortie avec sa barre bleue | point qui ressort (Choisir) | 18 | **retenue** : le « où va l'argent » se lit en une ligne |
| 2 | Barres verticales par équipe | (mot-clé graphique) | 12 | écartée : graphique seul |
| 3 | Factures en pile qui deviennent une ligne « 86 400 € par an » | compression | 15 | écartée : un total ne dit pas « chaque euro à sa place » |
| 4 | Carte d'un fournisseur et ses trois contrats | contenant | 14 | écartée : un seul fournisseur, pas l'ensemble |
| 5 | Tableau croisé fournisseur × équipe | tri | 12 | écartée : illisible à cette taille |

Note : les barres ici sont des **montants**, pas du temps : l'interdit « liste d'échéances avec barres de temps » ne s'applique pas. L'échéance n'est qu'un petit texte gris.

### 3. Référence
`references/banque-nappe/img/figma-10-03.jpg` (« Compte courant professionnel », partie basse : la liste des postes)
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-10-03 | case haute ; la liste seule ≈ 1,5 | rangées : nom du poste dans une pilule, montant, barre horizontale ; **la première pilule seule en relief**, la barre la plus longue, les rangées suivantes de plus en plus pâles | on garde **seulement la liste** (le solde et la courbe partent) ; on ajoute l'échéance en gris à droite | le fond sombre, la courbe, le solde |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| solde « $208,210 » et courbe | non | — | hors sujet ici ; la liste prend toute la case |
| 1re rangée : pilule « Payroll » en relief, montant, barre longue claire | oui : point focal | « Logiciel de paie » en `rangee-carte-blanche` sortie, « 24 180 € », barre **bleue** | même place (en haut), même relief |
| rangées 2 à 6 : nom simple, montant, barre plus courte, de plus en plus pâles | oui | Assurance flotte, Location copieurs, Maintenance clim, Téléphonie, Énergie | mêmes paliers d'opacité (100, 90, 75, 55, 35 %) |
| — | ajout | l'échéance de chaque contrat, 11 px gris, au bout de la ligne | petit, ne fait pas une colonne de dates |

### 4. Composition
Point focal : la première rangée (x 50 %, y 22 %). Les rangées descendent en fondu ; la dernière se perd dans le sable. Pas de carte autour : les rangées se posent sur le fond de la case, comme dans la référence (R25 : pas de case pour rien). Un seul accent : la barre bleue.

### 5. Fiche de construction
| Plan | Élément | Contenu exact | Position | Taille | Opacité | Pièce du kit |
|---|---|---|---|---|---|---|
| 1 | Petit en-tête | Par an · toutes les équipes | 40, 34 | 11 px #707070 | — | texte `.t-micro` |
| 2 | Rangées 2 à 6 | voir textes | 40, 128 / 176 / 224 / 272 / 320 | rangée 488 × 36 | 100, 90, 75, 55, 35 % | texte nom `.t-titre-ligne` 13 px (x 56), montant 13 px (x 230), barre (x 320, longueurs 170, 88, 46, 32, 24 ; hauteur 8) en `ligne-forte` beige, échéance `.t-micro` (x 500) ; icône de chaque ligne en `pastille-icone-plate` grise (`truck`, `printer`, `wrench-screwdriver`, `phone`, `bolt`) |
| 3 | Rangée sortie (objet central) | Logiciel de paie · 24 180 € · 1er janv. | 26, 62 | `rangee-carte-blanche` agrandie (`echelle` ≈ 1,95 → 503 × 58 ; sinon `.rangee` à cette taille) | 100 % | `rangee-carte-blanche` ; icône `pastille-icone-plate` `computer-desktop` ; nom 14 px, montant 16 px **SemiBold**, barre 226 × 8 en #4FB4F2 (**pas de pièce « barre de montant »** : `ligne-forte` recolorée via `styles`) |

**Textes exacts** : Par an · toutes les équipes · Logiciel de paie · 24 180 € · 1er janv. · Assurance flotte · 18 420 € · 1er sept. · Location copieurs · 9 360 € · 14 sept. · Maintenance clim · 4 870 € · 31 déc. · Téléphonie · 3 215 € · 2 déc. · Énergie · 2 940 € · 31 déc.
**Ce qui est nouveau** : 6002-4764 (Section 1) est une courbe ; ici, une liste de montants triée avec une seule ligne en relief.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que toutes les dépenses de contrats sont rangées par montant, et laquelle pèse le plus. »

---

## 04-C · Équipe · « Un responsable par contrat »
**Copie** : Un responsable par contrat · Chaque contrat a son responsable. S'il quitte l'entreprise, ses contrats passent à quelqu'un d'autre.
**Format** : 568 × 398, calque `Frame 2147240235` (6182:1805). **Largeur** : large et basse ; une carte centrale de 340 de large, avec des orbites pâles derrière qui occupent les côtés. **Fond** : sable de la case.

**Le lecteur se projette** : un collègue part ; ses trois contrats ont déjà un autre prénom, aucun ne reste sans nom. **Ce que ça lui rapporte** : un départ ne fait plus perdre de contrat de vue.

### 1. Du bénéfice au concept
1. Changement : avant, le signataire part et ses contrats deviennent orphelins ; après, ils passent à quelqu'un, le jour même.
2. Piège du mot-clé (interdit) : un organigramme, une poignée de main, une flèche d'une personne à l'autre.
3. Moment-preuve : juste après la passation, la liste des contrats de Marc avec leurs nouveaux noms.
4. Contraste : transformation : le nom qui s'efface (Marc, compte fermé) → les nouveaux noms en place.
5. Mécanique : la passation (Transformer).
6. Phrase-concept : **Objet central** : la carte « Contrats de Marc Dubois ». **On voit** : trois contrats, chacun avec sa nouvelle responsable ou son nouveau responsable à droite (Sarah, Sarah, Karim), et en bas la ligne pâle « Marc Dubois · parti le 31 mars ». **Le contraste** : le nom parti, gris ; les noms reçus, nets. **Ça prouve** : aucun contrat ne reste sans responsable.

### 2. Idées
| # | Phrase-concept | Mécanique | Note | |
|---|---|---|---|---|
| 1 | Carte « Contrats de Marc », trois lignes avec leur nouveau nom, Marc archivé en bas | passation (Transformer) | 18 | **retenue** : on lit le départ et la reprise d'un coup |
| 2 | Avatar de Marc au centre, trois câbles vers trois contrats, puis vers Sarah | hub | 13 | écartée : chaîne de liens qui s'allonge (R5) |
| 3 | Liste de contrats avec une colonne « Responsable », aucun vide | état final rempli | 14 | écartée : on ne voit pas le départ |
| 4 | Interrupteur « Transférer à Sarah » basculé | clic décisif | 14 | écartée : montre le réglage, pas le bénéfice |
| 5 | Trombinoscope d'équipe | (mot-clé « équipe ») | 8 | écartée : visages, piège du mot-clé |

### 3. Référence
`references/banque-nappe/img/figma-03-04.jpg` (« Gérer les bénéficiaires »)
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-03-04 | ≈ 1,0 ; carte ≈ 1,5 | une carte « Employees » : en-tête avec action à droite, deux rangées nettes (avatar, nom, e-mail à droite), **une troisième pâle marquée « Archived »** ; des arcs fins derrière la carte | la carte est centrée et un peu plus large (340) ; les arcs remplissent les côtés de la case large | les deux pilules « Vendors / Contractors » sous la carte (elles répéteraient les noms, R3) |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| en-tête « Employees » + « Add new » en bleu à droite | oui | « Contrats de Marc Dubois » + « Départ le 31 mars » en gris | même place ; pas de bleu ici |
| rangées : avatar, nom, e-mail à droite | oui | rangées : icône du contrat, nom du contrat, **nouveau responsable à droite** (initiales + prénom) | même rangée, le nom à droite remplace l'e-mail |
| rangée pâle « Rahul… Archived » | oui : c'est le contraste | « Marc Dubois » / tag « Compte fermé » | même pâleur, même place (dernière rangée) |
| arcs concentriques derrière | oui | orbites très pâles | derrière la carte, coupés par les bords |
| pilules Vendors / Contractors | non | — | répéteraient les noms |

### 4. Composition
Point focal : la colonne des nouveaux noms (x 66 %, y 45 %). La carte flotte entière au centre ; les orbites débordent des bords. La dernière rangée (Marc) à 45 %. Un seul accent : le tag bleu « Transféré » de la première rangée (validé, R30) ; les deux autres en gris coche.

### 5. Fiche de construction
| Plan | Élément | Contenu exact | Position | Taille | Opacité | Pièce du kit |
|---|---|---|---|---|---|---|
| 1 | Orbites | — | 70, 96 | `echelle` 1 (428 × 206) | 40 % | `orbites` |
| 2 | Carte (objet central) | voir textes | 114, 56 | 340 × 286 | 100 % | `.carte` (fabriquée) |
| 2a | En-tête | « Contrats de Marc Dubois » · à droite « Départ le 31 mars » | 134, 76 | 13 px / 11 px #707070 | — | `.t-titre-ligne`, `.t-micro` ; trait de séparation `.trait` dessous |
| 2b | Rangée 1 | `pastille-icone-plate` `computer-desktop` · « Logiciel de paie » · à droite avatar « SM » + « Sarah » + tag « Transféré » | 134, 116 | 300 × 44 | 100 % | `pastille-icone-plate` ; avatar à initiales (**pièce manquante**) ; `tag-bleu-coche` |
| 2c | Rangée 2 | `wrench-screwdriver` · « Maintenance clim » · « SM » + « Sarah » + tag « Transféré » | 134, 168 | 300 × 44 | 100 % | idem ; `tag-gris-coche` |
| 2d | Rangée 3 | `printer` · « Location copieurs » · « KB » + « Karim » + tag « Transféré » | 134, 220 | 300 × 44 | 100 % | idem ; `tag-gris-coche` |
| 2e | Rangée de Marc | avatar « MD » · « Marc Dubois » · tag « Compte fermé » | 134, 276 | 300 × 44 | 45 % | `rangee-active-creux-sable` (creux, comme « Archived ») + `tag-gris-texte` |

**Textes exacts** : Contrats de Marc Dubois · Départ le 31 mars · Logiciel de paie · SM · Sarah · Transféré · Maintenance clim · Location copieurs · KB · Karim · MD · Marc Dubois · Compte fermé.
**Ce qui est nouveau** : la Section 1 n'a pas de passation ; la grille d'assistance humaine (4001-52213) montre des personnes disponibles, pas des contrats qui changent de mains.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que Marc part et que chacun de ses contrats a déjà quelqu'un d'autre. »

---

## 04-D · Décision · « Le temps de renégocier »
**Copie** : Le temps de renégocier · Prévenu tôt, vous comparez les offres et appelez le fournisseur avant qu'il soit trop tard.
**Format** : 568 × 398, calque `Frame 2147240232` (**6182:5112**, doublon de nom avec 04-B). **Largeur** : large et basse : deux objets côte à côte, l'ancien à gauche derrière, le nouveau à droite devant. **Fond** : sable de la case.

**Le lecteur se projette** : l'offre actuelle et une nouvelle posées côte à côte, et une note « appeler avant le 15 avril », encore largement dans les temps. **Ce que ça lui rapporte** : de l'argent, parce qu'il a le temps de comparer.

### 1. Du bénéfice au concept
1. Changement : avant, on paie le prix reconduit faute de temps ; après, on compare et on appelle avant la date.
2. Piège du mot-clé (interdit) : une poignée de main, une balance, un téléphone qui sonne.
3. Moment-preuve : pendant la comparaison, le curseur sur « Appeler Froid Service ».
4. Contraste : comparaison (l'offre actuelle pâle et derrière ; la nouvelle nette devant).
5. Mécanique : comparaison côte à côte (Montrer le résultat).
6. Phrase-concept : **Objet central** : la carte « Nouvelle offre · Froid Service ». **On voit** : derrière à gauche, pâle, le contrat actuel à 4 870 € ; devant, la nouvelle offre à 4 120 €, et sa dernière ligne « Appeler avant le 15 avril » sous le curseur de Hugo. **Le contraste** : l'ancien pâle, le nouveau net. **Ça prouve** : prévenu tôt, on a le temps de faire jouer la concurrence.

### 2. Idées
| # | Phrase-concept | Mécanique | Note | |
|---|---|---|---|---|
| 1 | Offre actuelle pâle derrière, nouvelle offre devant, curseur sur « Appeler avant le 15 avril » | comparaison côte à côte (Montrer le résultat) | 18 | **retenue** : c'est le geste que la copie décrit |
| 2 | Lettre de renégociation préremplie | tâche → résultat | 14 | écartée : la lettre préremplie est déjà promise dans le hero |
| 3 | Agenda : « Appel Froid Service » posé six semaines avant | le bon moment | 13 | écartée : agenda et rappel déjà en 03-B et 04-A |
| 4 | Deux prix géants barré / nouveau | symbole typographique | 11 | écartée : chiffre inventé mis en preuve |
| 5 | Trois devis en éventail, un choisi | cible choisie | 15 | écartée : la copie parle de deux offres et d'un appel |

### 3. Référence
`references/banque-nappe/img/figma-55-02.jpg` (« Comparer les tarifs de gestion locative »)
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-55-02 | ≈ 1,6 (partie illustration) | à gauche, derrière, une carte pâle « Autres solutions » ; à droite, devant et plus haute, la carte de l'offre avec trois rangées ; la dernière rangée en creux sous une main-curseur | proportions proches : on garde le placement, la carte de devant fait 280 de large | les barres rouges (graphique), le logo rentala, la main (remplacée par le curseur nommé DA) |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| carte gauche pâle, rouge pâle, « Autres solutions · Prix abusifs » + barres | oui, sans les barres | l'offre actuelle, en document : « Contrat actuel · Maintenance clim · 4 870 € par an » | document à coin corné (R24), pâle (55 %), derrière, à la même place |
| carte droite, devant, logo + titre + 3 rangées | oui : point focal | « Nouvelle offre · Froid Service » : rangées « 4 120 € par an », « Sans reconduction tacite », puis la rangée d'action | même place, même débord sur la carte de gauche |
| 3e rangée en creux « Sur devis » + main | oui | « Appeler avant le 15 avril » + curseur « Hugo » | rangée en creux, curseur au coin bas droit (R17) |
| barres rouges | non | — | graphique inutile ici |

### 4. Composition
Point focal : la rangée « Appeler avant le 15 avril » (x 68 %, y 70 %). La carte de droite est nette et chevauche le document de gauche. Profondeur : document à 55 %, carte à 100 %. Un seul accent : le curseur vert « Hugo » (la nouvelle offre reste neutre, son prix en SemiBold).

### 5. Fiche de construction
| Plan | Élément | Contenu exact | Position | Taille | Opacité | Pièce du kit |
|---|---|---|---|---|---|---|
| 1 | Offre actuelle | « Contrat actuel » / « 4 870,00 € » / « Maintenance clim · par an » | 92, 92 | 180 × 238, coupé en bas | 55 % | `document-pli-plat`, textes {« Devis » → « Contrat actuel », « 2 480,00 € » → « 4 870,00 € », « Cuisine Bernard » → « Maintenance clim · par an »} |
| 2 | Carte de la nouvelle offre (objet central) | voir textes | 236, 54 | 280 × 270 | 100 % | `.carte` (fabriquée) ; double bordure seule possible (R39, `cadre-double` à l'échelle si les proportions le permettent, sinon rien) |
| 2a | En-tête | `pastille-icone-plate` `wrench-screwdriver` · « Nouvelle offre » / « Froid Service » | 256, 74 | 13 px / 11 px | — | `pastille-icone-plate` + `.t-titre-ligne` + `.t-secondaire` |
| 2b | Rangée prix | « Prix » · « 4 120 € par an » | 256, 124 | 240 × 44 | — | `rangee-bordee` (textes {« Order Queries » → « 4 120 € par an », « 85+ » masqué}) ; prix en **SemiBold** |
| 2c | Rangée condition | « Sans reconduction tacite » | 256, 176 | 240 × 44 | — | `rangee-bordee` |
| 2d | Rangée d'action | `pastille-icone-plate` `phone` · « Appeler avant le 15 avril » | 256, 236 | 240 × 46 | — | `rangee-active-creux-sable` (textes {« Refund Requests » → « Appeler avant le 15 avril », « 34+ » masqué}) |
| 3 | Curseur | Hugo | 470, 272 | composant | 100 % | `curseur-nomme` (étiquette verte) |

**Textes exacts** : Contrat actuel · 4 870,00 € · Maintenance clim · par an · Nouvelle offre · Froid Service · Prix · 4 120 € par an · Sans reconduction tacite · Appeler avant le 15 avril · Hugo.
**Ce qui est nouveau** : 6002-4539 compare deux courbes ; ici, deux offres réelles du métier, l'ancienne en document derrière.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend qu'on compare son contrat actuel à une meilleure offre, et qu'on a encore le temps d'appeler. »

---

## 05-A · Méthode, étape 01 · « Déposez vos contrats »
**Copie** : Déposez vos contrats · Glissez vos PDF ou transférez-les par e-mail : Tacito relève dates, montant et fournisseur.
**Format** : 569 × 442, calque `Frame 2147240089` (6182:6182), dans la carte coupée en deux de L20. **Largeur** : presque carrée (1,29) : flux de gauche à droite en deux temps (PDF → fiche), qui tient sans tasser. **Fond** : sable de la case.

**Le lecteur se projette** : il glisse trois PDF, et la fiche du premier se remplit sous ses yeux : fournisseur, échéance, préavis, montant, chaque ligne à vérifier. **Ce que ça lui rapporte** : aucune ressaisie.

### 1. Du bénéfice au concept
1. Changement : avant, on ouvre chaque PDF et on recopie les dates dans un tableur ; après, on dépose et les champs se remplissent.
2. Piège du mot-clé (interdit) : une flèche d'upload, un nuage, une zone « Glissez ici » vide.
3. Moment-preuve : pendant la lecture : trois champs remplis, le quatrième en cours.
4. Contraste : en attente → fait (ligne validée, lignes à vérifier, ligne en cours de lecture).
5. Mécanique : l'action en cours, document → fiche (Agir).
6. Phrase-concept : **Objet central** : la fiche « Location copieurs » qui se remplit. **On voit** : à gauche la pile de trois PDF, reliée par un câble actif à la fiche ; dans la fiche, « Fournisseur » validé, « Échéance » et « Préavis » à vérifier, « Montant annuel » encore en squelette avec « Tacito lit le montant… ». **Le contraste** : le PDF muet → une fiche aux bonnes cases. **Ça prouve** : déposer suffit, les dates sortent seules (et une personne les relit).

### 2. Idées
| # | Phrase-concept | Mécanique | Note | |
|---|---|---|---|---|
| 1 | Pile de PDF → câble actif → fiche qui se remplit, ligne par ligne | action en cours (Agir) | 19 | **retenue** : on voit le travail se faire, sans écran entier |
| 2 | Mail transféré « Fwd: contrat » qui devient une fiche | destination | 15 | écartée : la boîte mail revient trop souvent (03-A) |
| 3 | Le PDF avec les dates surlignées, étiquettes autour | surlignage → effet | 15 | écartée : étiquettes flottantes, et proche de 6019-6 |
| 4 | Fenêtre « Glissez vos PDF » avec curseur qui dépose | clic décisif | 13 | écartée : montre l'outil, pas le résultat |
| 5 | Dix PDF compressés en une ligne de registre | compression | 14 | écartée : c'est le sujet de 07-A |

### 3. Référence
`references/banque-nappe/img/figma-17-03.jpg` (« Importer une paie mensuelle »)
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-17-03 | ≈ 1,3 (partie illustration) | à gauche une plaque grise avec la tuile du fichier et deux lignes ; un lien vers la droite ; à droite une carte plus grande : en-tête (nom + vignette), puis quatre rangées « libellé · valeur en squelette » | mêmes proportions ; la plaque de gauche devient une pile de trois PDF ; la carte de droite coupée par le bord droit et le bas, comme dans la référence | la flèche (R15 : câble à rond), la photo, le logo Excel |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| plaque grise + tuile Excel + deux lignes | oui | pile de trois PDF (document à coin corné), le premier net | même place (gauche, centrée en hauteur), même taille relative (≈ 40 % de la carte) |
| flèche grise courbe | non telle quelle | câble avec segment actif, rond au bout | même trajet, de la pile vers la carte (R15, R35) |
| carte : nom « Jessica Anderson », ID, photo à droite | oui | « Location copieurs » / « Bureau Pro Leasing », pastille d'icône à droite | même en-tête, pas de photo |
| 4 rangées libellé + valeur grise | oui : c'est la fiche qui se remplit | Fournisseur, Échéance, Préavis, Montant annuel, avec leur valeur et leur tag | mêmes rangées ; la 4e reste en squelette |
| — | ajout | `pilule-de-statut-ia` « Tacito lit le montant… » sous la 4e rangée | la seule action en cours (une chose ajoutée) |

### 4. Composition
Point focal : la fiche, rangées 2 à 4 (x 70 %, y 55 %). La carte est coupée par le bord droit et le bas. La pile à gauche : le PDF de devant net, deux derrière à 60 et 30 % (décalés de 10 px). Un seul accent : le segment bleu du câble ; le tag bleu « Validé » de la 1re rangée est petit (validé, R30). Section « processus » : l'éclairage de section (R28) peut passer derrière, c'est à la page de le décider, pas à l'illustration.

### 5. Fiche de construction
| Plan | Élément | Contenu exact | Position | Taille | Opacité | Pièce du kit |
|---|---|---|---|---|---|---|
| 1 | Câble pile → fiche | — | 196, 214 | 70 de long | 100 % | `cable-droit` raccourci + `cable-avec-segment-actif` dessus si l'orientation le permet (sinon `cable-droit` seul) ; `jointure` à chaque bout, sous les cartes (R26, R38) |
| 2 | PDF du fond ×2 | — | 54, 132 et 44, 122 | 150 × 198 | 30 % et 60 % | `document-pli-plat` `echelle` 0,83, textes masqués |
| 3 | PDF de devant | « Contrat » / « Bureau Pro Leasing » / « PDF · 12 pages » | 34, 112 | 150 × 198 (`echelle` 0,83) | 100 % | `document-pli-plat`, textes {« Devis » → « Contrat », « 2 480,00 € » → « Bureau Pro Leasing », « Cuisine Bernard » → « PDF · 12 pages »} |
| 4 | Fiche (objet central) | voir textes | 262, 72 | 330 × 400, coupée à droite et en bas | 100 % | `.carte` (fabriquée) |
| 4a | En-tête | « Location copieurs » / « Bureau Pro Leasing » + `pastille-icone-plate` `printer` à droite | 286, 96 | 14 px SemiBold / 12 px | — | `.t-titre-ligne`, `.t-secondaire` |
| 4b | Rangée Fournisseur | « Fournisseur » · « Bureau Pro Leasing » · tag « Validé » | 286, 156 | 260 × 40 | — | `.t-secondaire` + `.t-titre-ligne` + `tag-bleu-coche` |
| 4c | Rangée Échéance | « Échéance » · « 14 sept. 2027 » · tag « À vérifier » | 286, 204 | 260 × 40 | — | `tag-gris-point` |
| 4d | Rangée Préavis | « Préavis » · « 3 mois » · tag « À vérifier » | 286, 252 | 260 × 40 | — | `tag-gris-point` |
| 4e | Rangée Montant | « Montant annuel » · valeur en squelette | 286, 300 | 260 × 40 | — | `ligne-grise` à la place de la valeur |
| 5 | Lecture en cours | Tacito lit le montant… | 270, 350 | 286 × 40 | 100 % | `pilule-de-statut-sans-marque`, texte {« Botwise Generating Fast Reply... » → « Tacito lit le montant… »} |

**Textes exacts** : Contrat · Bureau Pro Leasing · PDF · 12 pages · Location copieurs · Fournisseur · Validé · Échéance · 14 sept. 2027 · À vérifier · Préavis · 3 mois · Montant annuel · Tacito lit le montant….
**Ce qui est nouveau** : 6019-186 lit des fichiers de haut en bas vers un bouton ; ici, un document à gauche devient une fiche à droite, ligne par ligne, avec la relecture humaine visible.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que le PDF déposé se transforme tout seul en fiche avec ses dates, et qu'on n'a qu'à vérifier. »

---

## 07-A · Registre · « Tous vos contrats, une seule liste »
**Copie** : Tous vos contrats, une seule liste · Logiciels, assurances, locations, maintenance : chaque engagement est rangé et suivi.
**Format** : 569 × 597, calque `Frame 2147260987` (6182:5991), case de L15. **Largeur** : carrée un peu haute : une liste verticale s'y sent naturelle. **Fond** : sable de la case.

**Le lecteur se projette** : sa liste de contrats rangée par date de préavis, trois lignes « ce trimestre » en haut, et une rangée de filtres (Assurances, Logiciels, Locations). **Ce que ça lui rapporte** : tout au même endroit, et l'urgent en premier.

### 1. Du bénéfice au concept
1. Changement : avant, les contrats sont dans des mails, des dossiers et un vieux tableur ; après, une liste unique, rangée par date de préavis.
2. Piège du mot-clé (interdit) : un classeur, un tiroir, un nuage de logos, des dossiers empilés.
3. Moment-preuve : juste après le tri, l'urgent en haut, le reste en dessous.
4. Contraste : désordre → ordre, lu dans l'ordre de la liste (orange pour ce trimestre, gris pour plus tard).
5. Mécanique : le tri (Transformer).
6. Phrase-concept : **Objet central** : le registre. **On voit** : une recherche, des filtres par type, puis « Ce trimestre » avec trois contrats (date en orange) et « Plus tard » avec trois contrats qui s'estompent. **Le contraste** : l'urgent rangé au-dessus du reste. **Ça prouve** : tout est au même endroit, et on trouve tout de suite ce qui compte.

### 2. Idées
| # | Phrase-concept | Mécanique | Note | |
|---|---|---|---|---|
| 1 | Registre avec filtres par type, groupes « Ce trimestre » / « Plus tard » | tri (Transformer) | 18 | **retenue** : c'est la promesse de la section, lue en un coup d'œil |
| 2 | Mails, dossiers et tableur qui se vident dans une liste | désordre → ordre | 15 | écartée : refait l'avant de 03-A |
| 3 | Colonnes par type (Assurances, Logiciels, Locations) en cartes | état final rempli | 14 | écartée : perd l'ordre par date |
| 4 | Recherche « copieur » avec un seul résultat sorti | loupe | 14 | écartée : un seul contrat, pas « tous » |
| 5 | Grille de logos des fournisseurs | abondance | 9 | écartée : logos de marques, et mot-clé |

### 3. Référence
`references/banque-nappe/img/figma-35-06.jpg` (« Rechercher dans ses outils », ClickUp)
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-35-06 | case ≈ 1,0 ; panneau ≈ 1,7, coupé par le bord droit | panneau : champ de recherche, rangée d'onglets avec le premier souligné, puis rangées (icône à gauche, titre + avatars, ligne grise avec point de couleur d'état) ; le panneau sort par la droite | case plus haute : on ajoute un groupe « Plus tard » qui fond vers le bas ; le panneau sort par la droite et par le bas | le fond sombre, les logos d'outils, le texte « Search everything » (le titre est dans la section) |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| champ « Search or run a command… » | oui | « Rechercher un contrat ou un fournisseur » | même place, en creux |
| onglets All, Tasks, Docs…, « All » souligné | oui | Tous, Assurances, Logiciels, Locations, Maintenance ; « Tous » souligné | même rangée, sort par la droite |
| rangées : icône, titre + avatars, ligne grise avec point d'état | oui | icône du type de contrat, nom + avatar à initiales du responsable, ligne « Préavis avant le … » avec tag de date | mêmes rangées |
| point de couleur bleu / jaune selon l'état | oui | tag orange pour ce trimestre, gris pour plus tard | micro-couleurs (R29) |
| — | ajout | deux petits titres de groupe « Ce trimestre » et « Plus tard » | texte micro, pas de case |

### 4. Composition
Point focal : le groupe « Ce trimestre » (x 45 %, y 45 %). Le panneau sort par la droite et par le bas ; le groupe « Plus tard » descend en fondu (80, 55, 30 %). Pas de ligne sortie : le tri par groupe suffit. Un seul accent : les trois tags orange.

### 5. Fiche de construction
| Plan | Élément | Contenu exact | Position | Taille | Opacité | Pièce du kit |
|---|---|---|---|---|---|---|
| 1 | Panneau du registre | — | 32, 48 | 560 × 580, coupé à droite et en bas | 100 % | `.carte` (fabriquée) |
| 1a | Recherche | `pastille-icone-plate` `magnifying-glass` · « Rechercher un contrat ou un fournisseur » | 56, 72 | 480 × 44 | — | `.creux` + `.t-secondaire` |
| 1b | Onglets de filtre | Tous · Assurances · Logiciels · Locations · Maintenance | 56, 136 | 13 px ; « Tous » souligné 2 px #1A1A1A | — | textes `.t-secondaire` + `.trait` (**pas de pièce « onglets »**) |
| 1c | Séparateur | — | 32, 166 | toute la largeur | — | `.trait` |
| 1d | Titre de groupe | Ce trimestre | 56, 186 | 11 px #707070 | — | `.t-micro` |
| 1e | Rangée 1 | `printer` · « Location copieurs » · « KB » · « Préavis avant le » + tag « 14 juin » | 56, 210 | 480 × 52 | 100 % | `pastille-icone-plate` + `.t-titre-ligne` + avatar à initiales (**manquant**) + `tag-orange-texte` |
| 1f | Rangée 2 | `truck` · « Assurance flotte » · « LM » · tag « 30 juin » | 56, 270 | 480 × 52 | 100 % | idem |
| 1g | Rangée 3 | `computer-desktop` · « Logiciel de paie » · « SM » · tag « 1er juil. » | 56, 330 | 480 × 52 | 100 % | idem |
| 1h | Titre de groupe | Plus tard | 56, 400 | 11 px | — | `.t-micro` |
| 1i | Rangées 4 à 6 | `wrench-screwdriver` « Maintenance clim » · tag « 30 sept. » ; `phone` « Téléphonie » · tag « 2 nov. » ; `building-office` « Bail des bureaux » · tag « 31 déc. » | 56, 424 / 484 / 544 | 480 × 52 | 80, 55, 30 % | `pastille-icone-plate` + `tag-gris-texte` |

Rangées triées par date de préavis (14 juin, 30 juin, 1er juil.) : c'est ce qui fait lire « rangé par date ».

**Textes exacts** : Rechercher un contrat ou un fournisseur · Tous · Assurances · Logiciels · Locations · Maintenance · Ce trimestre · Location copieurs · KB · Préavis avant le · 14 juin · Assurance flotte · LM · 30 juin · Logiciel de paie · SM · 1er juil. · Plus tard · Maintenance clim · 30 sept. · Téléphonie · 2 nov. · Bail des bureaux · 31 déc.
**Ce qui est nouveau** : 6018-98 (Section 1) est une liste de catégories avec une ligne sortie ; ici, un registre groupé par urgence, avec filtres, sans ligne sortie.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que tous les contrats sont dans une liste, rangée par date, avec les plus proches en haut. »

---

## Contrôle (les 9)
- Aucune n'illustre le mot du titre : pas de calendrier cerclé, compte à rebours, cloche géante, bouclier, tirelire, poignée de main (R9).
- Une seule référence de la Nappe par emplacement, aucune retirée, aucune fusion, aucune grille ni illustration de la Section 1.
- Documents en documents à coin corné (`document-pli-plat`), jamais en ticket (R24) : 03-A, 04-D, 05-A.
- États = tags de la banque : gris par défaut, bleu seulement pour « Validé » / « Transféré » (une fois chacun), orange pour les dates proches de 07-A, un seul rouge (l'alerte de 03-A) (R30).
- Icônes d'interface en pastille plate grise (R31, R41) ; seule icône en couleur : la cloche bleue de 04-A (dans sa pastille) et celle de la pilule de 03-B.
- Liens tout au fond, ronds sous les cartes (R26, R38), aucune pointe de flèche (R15) : 02-A, 03-B, 05-A.
- Inter Tight Medium partout, SemiBold sur une ou deux infos clés par illustration, jamais de Bold (R32).
- Téléphone : téléphone DA en 04-A (bento à 4 cases visibles ensemble, R33), cadre blanc intérieur masqué (R40).
- Pas de case qui ne contient qu'une case (R25) : 04-B n'a pas de carte autour de ses rangées.
- Aucun chiffre présenté comme preuve : montants et dates sont des exemples d'usage dans l'interface, pas des résultats clients.
- Les schémas de structure SVG n'ont pas été faits (facultatifs dans cette commande).

## Récapitulatif
| N° | Phrase-concept | Mécanique | Référence | Pièces principales |
|---|---|---|---|---|
| 02-A | Le contrat repéré en haut, la carte « Préavis à envoyer avant le 30 juin » en bas avec Garder, Renégocier, Résilier | clic décisif | figma-60-02 | `.carte`, `cable-avec-segment-actif`, `bouton-sable`, `bouton-noir-chevron`, `tag-gris-coche`, `tag-orange-point`, `socle-patte` |
| 03-A | La boîte mail pleine cache le contrat ; la facture du renouvellement arrive après la date | calme ↔ bruit | figma-50-01 | `rangee-squelette`, `pastille-icone-plate`, `document-pli-plat`, `notification-d-alerte` |
| 03-B | La fiche du même contrat, le rappel « à Léa · 16 mai » sorti entre l'échéance et la date limite | le bon moment | figma-42-01 | `.carte`, `pilule-blanche`, `tag-gris-en-cours`, `cable-avec-segment-actif` |
| 04-A | Fin janvier sur l'écran verrouillé, un préavis de mi-mars dans la notification | destination | figma-48-01 | `telephone`, `message-de-canal-borde`, `pastille-icone-plate` |
| 04-B | Les fournisseurs rangés par montant annuel, le logiciel de paie sorti en avant avec la barre bleue | point qui ressort | figma-10-03 | `rangee-carte-blanche`, `ligne-forte`, `pastille-icone-plate` |
| 04-C | Les trois contrats de Marc portent déjà Sarah ou Karim ; Marc, en bas, est grisé | passation | figma-03-04 | `.carte`, `orbites`, `tag-bleu-coche`, `tag-gris-coche`, `rangee-active-creux-sable`, avatar à initiales (à fabriquer) |
| 04-D | L'offre actuelle pâle derrière, la nouvelle devant, Hugo sur « Appeler avant le 15 avril » | comparaison côte à côte | figma-55-02 | `document-pli-plat`, `rangee-bordee`, `rangee-active-creux-sable`, `curseur-nomme` |
| 05-A | La pile de PDF reliée à une fiche qui se remplit : validé, à vérifier, en cours de lecture | action en cours | figma-17-03 | `document-pli-plat`, `cable-droit`, `cable-avec-segment-actif`, `tag-bleu-coche`, `tag-gris-point`, `pilule-de-statut-sans-marque` |
| 07-A | Le registre filtré par type, « Ce trimestre » en haut (dates orange), « Plus tard » qui s'estompe | tri | figma-35-06 | `.carte`, `pastille-icone-plate`, `tag-orange-texte`, `tag-gris-texte`, avatar à initiales (à fabriquer) |

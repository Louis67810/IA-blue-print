# Trois illustrations séparées · briefs du 08/12

> **À copier** : ce fichier dans `~/.claude/skills/brief-illustration/sorties/nodal-separees/briefs-08-12.md`, et le dossier `structures/` (9 SVG) dans `~/.claude/skills/brief-illustration/sorties/nodal-separees/structures/`. La session qui l'a écrit ne pouvait pas écrire de fichier dans `~/.claude` (protection). Un premier jeu des 9 SVG y a été posé par script avant que la protection se déclenche : les remplacer par ceux de ce dossier (seule différence : 1C, les mails du fond à 40 px du bord).

Même offre que la landing Nodal (des agents IA qui exécutent les tâches répétitives des petites entreprises : artisans, cabinets, commerces ; dans leurs outils ; ils rendent compte à chaque étape). **Aucun lien avec la page Nodal v3** : pas d'emplacement Figma, pas de landing, rien à toucher sur 6304:286.

Titres imposés (non modifiés) :
1. « Vos factures fournisseurs saisies sans vous »
2. « Chaque matin, le point sur ce que vos agents ont fait »
3. « Vos rendez-vous clients pris et confirmés tout seuls »

**Format** : bento 569 × 597 pour chacune (format par défaut, demandé). Rapport 0,95 : presque carré, un peu haut. Lecture de haut en bas ; pas de flux de gauche à droite en trois temps.
**Fond** : sable uni #F5F3F0 (pas de texture, pas de lumière : ce ne sont pas des illustrations de processus, R28).
**Schémas** : `structures/<variante>.svg` (9 fichiers, 569 × 597).

Un même petit monde court dans les trois, pour que la série se tienne : Paul, plombier-chauffagiste ; son fournisseur Durand Matériaux ; sa cliente Julie Lefèvre (chauffe-eau). Tous les noms sont inventés, aucune vraie marque.

## Ce que l'illustrateur applique partout (retours de Louis du 08/12)
- **Pas de case carrée qui ne contient qu'une autre case** (R25). Chaque carte de ces fiches contient plusieurs choses. Pour un acteur posé seul (un agent, un outil), **disque blanc 6295:411** avec une icône Heroicons au trait **en couleur**, sans case autour. Jamais une tuile carrée dans une case carrée.
- **Bleu : #4FB4F2 seulement** (et #01A3E3 à l'intérieur des tags bleus de la banque, tels quels). **Aucun violet**, ni indigo. Couleurs d'icônes de la série : vert #2E9E5B (factures), ocre #C8892A (relances), rose #E5689E (rendez-vous), bleu #4FB4F2 (le point, l'action).
- **Curseur** : toujours le composant **curseur nommé 6110:786** (flèche + étiquette), texte et couleur changés dans l'instance. Jamais refait à la main. Aucun curseur dans les trois variantes recommandées (le sujet est « sans vous ») ; il n'apparaît qu'en 3C.
- **Tags** : seulement ceux de la section « tag » 6264:216 : gris texte 6264:308, gris coche 6264:237, gris rond qui tourne 6264:241, bleu coche 6264:225 (validé : confirmé). Agrandis en entier quand la carte est grande (R43). **Aucun tag ni pastille d'état inventés.** Les pilules d'étape de 3A sont la pilule blanche à pastille 6245:461 de la banque.
- **Aucun vrai logo de marque** : pas de logo de logiciel de compta, d'agenda, de messagerie ni de banque. Les outils se disent par une icône Heroicons du métier ou par un simple libellé (« Achats · décembre », « Messages clients »).
- **Aucune ombre coupée** : `clipsContent` à faux sur le cadre, ou 40 px au moins entre toute carte à ombre et le bord. Ce qui doit sortir du cadre (le bas du téléphone en 2A, la colonne de droite en 3B) part dans un **fondu vers le sable qui recouvre la carte et son ombre**, jamais une ombre tranchée par le bord. Vérifier en capture 1x, bords compris.
- Icônes : Heroicons outline seulement (`illustrateur/references/heroicons/`, `python heroicon.py <nom> <couleur>`). Dans une carte, pastille plate grise 6264:409 (icône #333333) ; jamais d'icône en couleur dans une carte (R41).
- Textes en Inter Tight Medium ; SemiBold pour une ou deux infos clés au plus ; jamais de Bold (R32).
- Ordre des couches : fond → repères et liens → cartes, disques et pilules (avec leurs ombres) → tags → curseur.
- Documents : page à coin corné de la banque (6244:309, coin en haut à droite), jamais un ticket de caisse (R24). Cloner, ne pas redessiner le pli.
- Téléphone (2A seulement) : **téléphone de style DA 6110:784** (ces trois illustrations forment une série et seront vues ensemble : R33), cadre blanc intérieur 6110:505 **masqué** (écran de verrouillage, R40).

## Références
- Retirées par Louis (lues sur la page « Références · Ruff », collection `retires`) : figma-05-03, figma-06-05. Non prises.
- Déjà prises pour la landing Nodal, écartées pour que ces illustrations ne lui ressemblent pas : 26-01, 26-02, 29-01, 29-05, 34-01, 34-02, 07-02, 03-03, 15-06, 41-01, 31-01, 06-06, 38-01, 56-01.
- Retenues : neuf illustrations différentes, une par variante (03-05, 03-01, 16-02 · 48-01, 04-03, 15-02 · 39-01, 35-02, 58-01).

## Tableau de série (variantes recommandées)
| Illustration | Moment-preuve | Contraste | Mécanique (famille) | Objet central | Accent | Référence |
|---|---|---|---|---|---|---|
| 1 · Factures saisies (1A) | 06:13, la facture vient d'être lue : ses montants sont déjà dans la compta | papier en attente → ligne saisie | surlignage → l'effet (transformer) | la facture Durand Matériaux, page cornée, au-dessus de son écriture d'achat | câble à segment actif bleu entre les deux | figma-03-05 |
| 2 · Le point du matin (2A) | 7:30, le téléphone s'allume sur le point de la nuit | beaucoup de travail (la nuit) → un seul message ; une seule chose pour vous | le bon moment (choisir) | la notification « Point du matin » sur l'écran verrouillé | la ligne « 1 devis à valider » en creux sable | figma-48-01 |
| 3 · Rendez-vous tout seuls (3A) | la demande de Julie sort de la liste, déjà « Confirmé », et les étapes faites descendent en escalier | en attente → fait, sans geste de Paul | la tâche → son résultat (montrer le résultat) | la rangée « Julie Lefèvre » sortie avec son tag bleu « Confirmé » | tag bleu « Confirmé » | figma-39-01 |

Trois mécaniques et trois familles différentes ; trois objets centraux différents (un document, un téléphone, une liste de messages). Un seul téléphone dans la série (2A). Le câble actif n'est qu'en 1, la ligne en creux sable mise en avant qu'en 2, le tag bleu qu'en 3. Aucun curseur dans les trois recommandées.
Si Louis retient une autre variante, revérifier : 1B et 3B sont toutes deux « état final rempli » (à ne pas prendre ensemble).

---

# 1 · « Vos factures fournisseurs saisies sans vous »
**Copie** : titre seul (pas de phrase donnée). · **Format** : bento 569 × 597 · **Largeur** : presque carrée ; lecture verticale « document en haut → saisie en bas » · **Fond** : sable #F5F3F0.
**Le lecteur se projette** : il n'ouvre plus chaque PDF le soir pour recopier fournisseur, HT, TVA et échéance. Il retrouve sa compta déjà à jour.
**Ce que ça lui rapporte** : ses soirées, et zéro faute de frappe.

## 1. Du bénéfice au concept
1. **Changement** : avant, chaque facture reçue par mail s'ouvre, se lit et se recopie champ par champ dans le logiciel de compta, souvent le soir ou le week-end ; après, la facture arrive et ses chiffres sont déjà rangés dans la bonne ligne, sans qu'on y touche.
2. **Piège du mot-clé (interdit)** : une pile de factures avec une grosse coche, un scanner, un robot qui tape, une interface de logiciel comptable plein écran.
3. **Moments-preuve possibles** : juste avant, la facture arrive dans la boîte mail / pendant, les montants de la facture passent dans l'écriture / juste après, la liste des achats est pleine et « À saisir » est à 0.
4. **Contraste** : en attente → fait (le papier en haut, la ligne saisie en bas, les mêmes chiffres surlignés des deux côtés) ; en second : vide → plein.
5. **Mécanique et famille** : le surlignage → l'effet (transformer).
6. **Phrase-concept** : *Objet central* : la facture Durand Matériaux (page cornée), deux lignes surlignées en bleu pâle. *On voit* : un câble actif descend vers la carte « Achats · décembre » où les mêmes montants sont déjà écrits, surlignés pareil ; un tag « Saisie à 06:13 ». *Le contraste* : la feuille reçue → la ligne remplie. *Ça prouve* : la facture est saisie pendant que vous dormez.

## 2. Les idées cherchées
| # | Phrase-concept | Mécanique (famille) | Note /22 | Pourquoi |
|---|---|---|---|---|
| 1 | La facture lue en haut, ses montants surlignés retrouvés dans l'écriture d'achat en bas, saisie à 06:13 | surlignage → l'effet (transformer) | **20** | on voit le passage « papier → compta » d'un coup d'œil ; vrais libellés du métier |
| 2 | La liste des achats pleine, onglet « À saisir · 0 », la dernière facture en cours de saisie | état final rempli (montrer le résultat) | **19** | très clair « tout est fait » ; un peu plus d'interface |
| 3 | Le mail avec le PDF à gauche, l'agent Compta au centre, l'écriture à droite, d'autres mails empilés derrière | destination (relier) | **17** | lisible, mais on frôle « deux éléments reliés » ; objet central moins riche |
| 4 | Le formulaire de saisie qui se remplit tout seul, curseur « Agent Compta » dans le champ TVA | action en cours (agir) | 15 | trop d'interface (R2), c'est l'image de la fonction plus que du bénéfice |
| 5 | Comparaison : le soir à recopier (petit, rouge pâle) / la compta déjà à jour (grand) | comparaison côte à côte (montrer le résultat) | 14 | l'avant/après par réflexe (R8), deux panneaux tassés dans 569 |
| 6 | Une pile de papiers qui disparaît du bureau | calme ↔ bruit (transformer) | 11 | tourne à l'objet symbolique (R9), rien de concret sur la saisie |

**Choix** : n°1, n°2, n°3 · **Recommandée** : **n°1**, parce qu'elle montre le passage exact de la facture à la compta, avec les mêmes chiffres des deux côtés, sans écran de logiciel.

Détail des notes (critères 1 à 11) :
- n°1 : 2·2·2·2·2·2·2·2·2·1·1 = 20 (différence 1 : même sujet que 1B ; largeur 1 : la référence est plus étroite, la carte du bas est élargie).
- n°2 : 2·2·2·2·2·2·1·2·2·1·1 = 19 (sobriété 1 : quatre lignes et une pilule).
- n°3 : 1·2·1·2·1·2·2·2·2·1·1 = 17.

## 3. Plan des 3 variantes
| Variante | Moment-preuve | Contraste | Mécanique | Famille | Objet central | Accent | Curseur |
|---|---|---|---|---|---|---|---|
| 1A · La facture lue (recommandée) | les montants de la facture sont déjà dans l'écriture | papier → ligne saisie | surlignage → l'effet | transformer | facture Durand Matériaux + écriture d'achat | câble actif bleu | aucun |
| 1B · Plus rien à saisir | la liste des achats est pleine, « À saisir · 0 » | vide → plein | état final rempli | montrer le résultat | la liste « Saisies · 23 » | rond bleu de la pilule de statut | aucun |
| 1C · De la boîte mail à la compta | le PDF reçu part vers l'écriture par l'agent Compta | reçu → rangé | destination | relier | le disque de l'agent Compta entre deux cartes | segment actif bleu | aucun |

---

## 4. Variante 1A : La facture lue, la ligne remplie (recommandée)
**Phrase-concept** : voir la marche 6.
**Référence** : `references/banque-nappe/img/figma-03-05.jpg` « Payer des fournisseurs » (site d'origine inconnu).
| id | Proportions de la case | Ce qu'on reprend | Ce qu'on adapte à la largeur | Ce qu'on laisse |
|---|---|---|---|---|
| figma-03-05 | illustration ≈ 387 × 400 (0,97) | petit libellé au-dessus ; une petite carte centrée en haut (le montant) ; un trait qui descend ; une puce posée à cheval sur le bord d'un grand panneau ; le panneau avec 4 lignes « libellé gris à gauche / valeur à droite », fondu en bas ; un grand arc pâle derrière la petite carte | la carte du haut devient une page plus grande (210 × 160) ; le panneau s'élargit à 421 | le titre et la phrase anglais, le logo de banque, les données de compte |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| libellé « You're sending » au-dessus de la carte | oui : il pose le moment | « Facture reçue par e-mail · 06:12 » | texte seul, Medium 11 #707070, centré, même place |
| petite carte du montant, centrée en haut | oui : c'est l'objet de départ | la facture Durand Matériaux | **page à coin corné 6244:309**, plus grande que dans l'image ; deux lignes « Total HT » et « TVA 20 % » surlignées bleu pâle |
| grand arc très pâle derrière la carte | oui, en DA | contour en écho autour de la page | 2 contours 1 px DA/Trait #E3DDD5 à 55 % et 30 % (R23, une possibilité) |
| petite flèche qui descend | oui, sans pointe (R15) | le passage de la facture à la compta | **câble à segment actif 6175:443** vertical, segment bleu #4FB4F2 au milieu, rond blanc 8 px à chaque bout, sous la page et sous le panneau (R35, R38) |
| puce « Vendor » à cheval sur le bord du panneau | oui : même place | l'état « c'est fait » | **tag gris coche 6264:237** « Saisie à 06:13 », agrandi à 22 px de haut |
| panneau avec 4 lignes libellé / valeur, fondu en bas | oui : c'est la structure | l'écriture d'achat dans la compta | carte blanche flottante (DA/Ombre · carte flottante), 5 lignes séparées par un filet, la dernière dans le fondu |
| logo de banque dans une ligne | non : aucun vrai logo | — | — |

**On enlève** : le logo de banque, le numéro de compte, le texte anglais. **On ajoute** : les deux surlignages bleu pâle, des deux côtés (c'est ce qui dit « ce sont les mêmes chiffres »). Un seul ajout.

**Composition** : point focal (50 %, 28 %) sur la page · le panneau descend en fondu sur ses 70 derniers px (carte et ombre) · la page et le tag flottent entiers · rien n'est coupé par le bord · profondeur : écho → câble → page et panneau → tag · un seul accent : le segment bleu du câble (les surlignages bleu pâle sont de la micro-couleur).

**Fiche de construction** (du fond vers l'avant)
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité / fondu | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | 0, 0 | 569 × 597 | 100 % | sable #F5F3F0 uni |
| 1 | Contour en écho | — | (163, 76) et (147, 72) | 242 × 182 r 20 ; 274 × 200 r 26 | 55 % ; 30 % | traits 1 px DA/Trait #E3DDD5, sans fond |
| 1 | Câble | — | x 284, de y 240 à y 322 | 1 px, segment bleu de y 262 à 300 | 100 % | **câble à segment actif 6175:443** vertical ; rond blanc 8 px en (284, 242) sous la page et en (284, 320) sous le panneau |
| 2 | Libellé | « Facture reçue par e-mail · 06:12 » | centré x 284, ligne de base y 66 | Medium 11 | 100 % | texte #707070 |
| 3 | **Facture (objet central)** | « Durand Matériaux » ; « Facture F-4471 · 08/12 » ; 3 lignes squelette ; « Total HT · 1 070,50 € » ; « TVA 20 % · 214,10 € » | x 179, y 84 | 210 × 160 | 100 % | **page à coin corné 6244:309** (coin en haut à droite, cloné) ; nom Medium 13 #1A1A1A, numéro Medium 10 #707070 ; squelettes 6110:783 ; les deux lignes de montant sur surlignage bleu pâle #E3F2FC (rayon 5), libellé #595959 à gauche, montant #1A1A1A à droite, Medium 10,5 |
| 3 | Écriture d'achat | en-tête « Achats · décembre » ; lignes : « Fournisseur · Durand Matériaux », « N° de facture · F-4471 », « Montant HT · 1 070,50 € », « TVA 20 % · 214,10 € », « Échéance · 07/01/2027 » | x 74, y 320 | 421 × 236 | fondu vers le sable sur les 70 derniers px (carte et ombre) | carte blanche flottante ; libellés Medium 11 #707070 à x 98, valeurs Medium 12 #1A1A1A alignées à droite à x 471 ; **« 1 070,50 € » en SemiBold** (seule graisse) ; valeurs HT et TVA sur surlignage bleu pâle #E3F2FC (84 × 22) ; filets 1 px #EEE9E3 ; pas 40 px |
| 4 | Tag | « Saisie à 06:13 » | centré sur le bord haut du panneau, (228, 309) | ≈ 112 × 22 | 100 % | **tag gris coche 6264:237**, agrandi en entier (R43) |

Le panneau contient un en-tête et cinq lignes : ce n'est pas une case dans une case. Aucun disque, aucune tuile, aucun logo.
**Structure** : `structures/1A-facture-lue.svg`
**Textes exacts** : « Facture reçue par e-mail · 06:12 », « Durand Matériaux », « Facture F-4471 · 08/12 », « Total HT », « 1 070,50 € », « TVA 20 % », « 214,10 € », « Saisie à 06:13 », « Achats · décembre », « Fournisseur », « N° de facture », « F-4471 », « Montant HT », « Échéance », « 07/01/2027 ».
**Ce qui est nouveau** : le plus proche de la Section 1 est 6019-6 (document relié à des étiquettes) ; ici le document est relié à sa propre copie en compta, et ce sont les mêmes chiffres surlignés qui racontent le passage.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que les montants de la facture se sont retrouvés tout seuls dans la compta, à 6 h du matin. »

---

## 5. Variante 1B : Plus rien à saisir
**Phrase-concept** : *Objet central* : la liste des factures saisies, onglet « Saisies · 23 » actif, « À saisir · 0 » à côté. *On voit* : quatre fournisseurs avec leur montant ; la dernière ligne a encore un tag « Saisie en cours » ; dessous, la pilule « L'agent Compta saisit vos factures… ». *Le contraste* : la colonne « à saisir » est vide, la liste est pleine. *Ça prouve* : il n'y a plus rien à recopier.
**Référence** : `references/banque-nappe/img/figma-03-01.jpg` « Paiements groupés ».
| id | Proportions de la case | Ce qu'on reprend | Ce qu'on adapte à la largeur | Ce qu'on laisse |
|---|---|---|---|---|
| figma-03-01 | illustration ≈ 387 × 400 (0,97) | onglets en haut à gauche (un actif en pilule blanche) ; une carte-liste de 4 rangées « rond à gauche, nom, montant à droite » ; un large bouton pilule dessous | liste élargie à 385, tout centré verticalement | les e-mails, les avatars photo, le bouton « Pay » |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| onglets « Employee / Contractor / Freelancers », le premier en pilule blanche | oui : c'est le contraste | « Saisies · 23 » actif, « À saisir · 0 » grisé | pilule blanche (carte blanche flottante, petite) + texte gris #9A948E à côté ; ce n'est pas un tag |
| 4 rangées avec avatar rond, e-mail, montant | oui | 4 factures fournisseurs | dans une carte blanche flottante ; **pastille plate 6264:409**, icône document-text grise ; nom Medium 12 + ligne grise « n° · reçue à » ; montant à droite |
| avatars photo | non : ce ne sont pas des personnes | pastille plate grise | — |
| bouton « Pay » large dessous | non tel quel : ce serait une action de l'utilisateur | la pilule de statut, même place | **pilule de statut sans marque 6175:428**, chargement en #4FB4F2 |

**On enlève** : les photos, le bouton. **On ajoute** : le tag « Saisie en cours » sur la dernière rangée (le travail continue sans vous).

**Composition** : point focal (50 %, 45 %) sur la liste · rien en fondu · tout flotte entier, 92 px de marge sur les côtés · un seul accent : le rond bleu de la pilule.

**Fiche de construction**
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité / fondu | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | 0, 0 | 569 × 597 | 100 % | sable #F5F3F0 |
| 1 | Onglets | « Saisies · 23 » (actif) ; « À saisir · 0 » | pilule en (92, 112) ; texte gris à x 204 | 92 × 26 | 100 % | pilule blanche (carte flottante, rayon plein) ; Medium 11 #1A1A1A / #9A948E |
| 2 | **Liste (objet central)** | rangées : « Durand Matériaux · F-4471 · reçue 06:12 · 1 284,60 € » ; « Elec Distribution Morel · ED-2209 · reçue 06:40 · 342,18 € » ; « Garage Vidal · 0193 · reçue 07:02 · 96,00 € » ; « Papeterie Lenoir · PL-118 · reçue 07:21 » | x 92, y 152 | 385 × 240, rangées de 60 | 100 % | carte blanche flottante ; pastille plate 6264:409 (document-text #333333) centrée x 124 ; nom Medium 12 #1A1A1A, sous-ligne Medium 10 #707070 ; montant Medium 12 aligné à droite x 457 ; filets #EEE9E3 |
| 3 | Tag de la dernière rangée | « Saisie en cours » | (355, 352) | ≈ 102 × 20 | 100 % | **tag gris rond qui tourne 6264:241** |
| 2 | Pilule de statut | « L'agent Compta saisit vos factures… » | x 141, y 420 | 286 × 40 | 100 % | **pilule de statut sans marque 6175:428**, chargement #4FB4F2 |

**Structure** : `structures/1B-plus-rien-a-saisir.svg`
**Textes exacts** : ceux de la fiche.
**Ce qui est nouveau** : 6002-360 (liste de tickets triés) est la plus proche ; ici aucune ligne n'est « sortie » : c'est la liste entière, pleine, et l'onglet vide qui portent l'idée.
**Test des 3 secondes** : « On comprend que toutes les factures sont déjà saisies et qu'il n'en reste aucune à faire. »

---

## 6. Variante 1C : De la boîte mail à la compta
**Phrase-concept** : *Objet central* : le disque de l'agent Compta, entre la carte du mail reçu (PDF de la facture) et la carte de l'écriture d'achat. *On voit* : derrière le mail, deux autres mails empilés (il en arrive d'autres) ; l'écriture porte « Saisie ». *Le contraste* : reçu à gauche → rangé à droite. *Ça prouve* : chaque facture qui arrive part toute seule au bon endroit.
**Référence** : `references/banque-nappe/img/figma-16-02.jpg` « Automatiser la conformité ».
| id | Proportions de la case | Ce qu'on reprend | Ce qu'on adapte à la largeur | Ce qu'on laisse |
|---|---|---|---|---|
| figma-16-02 | illustration ≈ 550 × 300 (1,8) | deux cartes côte à côte (à gauche une zone image grise + libellé, à droite un titre + tag + lignes) ; un nœud rond au milieu relié aux deux ; cercles concentriques pâles derrière | notre case est plus haute : les cercles remplissent le haut et le bas ; cartes de 186 | l'étoile « IA » du nœud (interdite), le titre et la phrase, le tag vert « CSV » |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| carte gauche : zone grise avec une icône + « Website scanning » | oui | le mail reçu | carte blanche flottante ; zone en creux sable #F3F0ED avec la **page à pli plat 6244:113** (44 × 56) et « F-4471.pdf » ; dessous « Durand Matériaux » + « Facture de décembre » |
| nœud rond avec étoile | oui, sans étoile | l'agent Compta | **disque blanc 6295:411** 46 px, icône calculator **verte #2E9E5B** ; « Compta » dessous, Medium 11 #707070 |
| traits courts qui relient | oui | les deux liens | câble droit 6110:764 à gauche ; **câble à segment actif 6175:443** à droite ; ronds blancs sous les cartes |
| carte droite « Report » + tag + lignes | oui | l'écriture d'achat | carte blanche flottante : « Écriture d'achat » + **tag gris coche 6264:237** « Saisie » + 3 lignes (nom, HT, TVA) + 2 squelettes |
| cercles concentriques | oui | repère rond léger | cercles 1 px #D6D0C8, de 60 % à 20 % (des traits, pas des ombres : ils peuvent toucher le bord) |

**On enlève** : l'étoile, le tag vert. **On ajoute** : deux mails empilés derrière le premier (60 % et 30 %).

**Composition** : point focal (50 %, 50 %) sur le disque · les mails du fond estompés · tout flotte entier, 40 px au moins des bords · un seul accent : le segment bleu.

**Fiche de construction**
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité / fondu | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | 0, 0 | 569 × 597 | 100 % | sable #F5F3F0 |
| 1 | Cercles | — | centre (284, 300) | r 90 / 150 / 210 / 270 | 60 / 45 / 30 / 20 % | cercles 1 px #D6D0C8 |
| 1 | Liens | — | de x 242 à 326, y 300 | 1 px | 100 % | câble droit 6110:764 (gauche), câble à segment actif 6175:443 (droite), ronds blancs aux bouts, sous les cartes |
| 2 | Mails du fond | — | (40, 186) et (48, 199) | 186 × 176 | 30 % ; 60 % | cartes blanches flottantes vides |
| 3 | Mail reçu | « F-4471.pdf » ; « Durand Matériaux » ; « Facture de décembre » | x 56, y 212 | 186 × 176 | 100 % | carte blanche flottante ; creux sable 162 × 92 ; page à pli plat 6244:113 ; Medium 13 / 10 |
| 3 | **Agent Compta (objet central)** | « Compta » | centre (284, 300) | 46 px | 100 % | **disque blanc 6295:411**, icône calculator #2E9E5B 20 px |
| 3 | Écriture | « Écriture d'achat » ; « Durand Matériaux » ; « HT · 1 070,50 € » ; « TVA · 214,10 € » | x 326, y 212 | 186 × 176 | 100 % | carte blanche flottante, Medium 12 / 11 / 10,5 ; squelettes 6110:783 |
| 4 | Tag | « Saisie » | (342, 252) | ≈ 60 × 20 | 100 % | **tag gris coche 6264:237** |

**Structure** : `structures/1C-boite-vers-compta.svg`
**Ce qui est nouveau** : 6018-354 (nuage → pastille) relie des outils ; ici c'est un document précis qui traverse l'agent et ressort rangé.
**Test des 3 secondes** : « On comprend qu'une facture reçue par mail passe par l'agent et ressort saisie dans la compta. »

---

# 2 · « Chaque matin, le point sur ce que vos agents ont fait »
**Copie** : titre seul. · **Format** : bento 569 × 597 · **Largeur** : presque carrée ; un objet haut (téléphone, document, fil) se pose naturellement · **Fond** : sable #F5F3F0.
**Le lecteur se projette** : il prend son café, regarde son téléphone, et il sait en dix secondes ce qui a été fait cette nuit, et la seule chose qu'on attend de lui.
**Ce que ça lui rapporte** : la tranquillité : il fait confiance parce qu'on lui rend compte.

## 1. Du bénéfice au concept
1. **Changement** : avant, on ne sait pas ce qui a été fait : il faut ouvrir la boîte mail, la compta, l'agenda pour vérifier ; après, un seul message le matin dit tout ce qui a été fait, et ce qui reste à valider.
2. **Piège du mot-clé (interdit)** : un tableau de bord avec graphiques, un soleil, une tasse de café, un réveil ou une horloge posés comme symbole, un compteur géant.
3. **Moments-preuve possibles** : juste avant, la nuit, les agents travaillent / pendant, 7:30, le point arrive sur l'écran verrouillé / juste après, le point est ouvert, agent par agent, une seule action à faire.
4. **Contraste** : beaucoup → un (tout le travail de la nuit tient dans un message) ; un parmi d'autres (la seule ligne qui demande une action).
5. **Mécanique et famille** : le bon moment (choisir).
6. **Phrase-concept** : *Objet central* : la notification « Point du matin » sur l'écran verrouillé d'un téléphone, à 7:30. *On voit* : quatre lignes simples (6 factures saisies, 3 relances envoyées, 2 rendez-vous confirmés, 1 devis à valider), la dernière en creux sable avec le tag « À valider ». *Le contraste* : toute la nuit tient en quatre lignes, une seule est pour vous. *Ça prouve* : chaque matin, vous savez tout, sans rien chercher.

## 2. Les idées cherchées
| # | Phrase-concept | Mécanique (famille) | Note /22 | Pourquoi |
|---|---|---|---|---|
| 1 | Écran verrouillé à 7:30, la notification du point, une ligne « à valider » | le bon moment (choisir) | **20** | « chaque matin » se voit (l'heure, l'écran) ; le compte rendu est court et vrai |
| 2 | Le message du point ouvert, une section par agent avec son heure, les agents en disques à côté | état final rempli / résumé (montrer le résultat) | **19** | riche et clair, montre « chaque étape » ; moins « matin » |
| 3 | Le fil de la nuit : le message du matin en haut, les actions de la nuit en dessous, de plus en plus pâles | chronologie, coulisses → résultat (transformer) | **18** | belle profondeur (la nuit s'efface) ; un peu plus long à lire |
| 4 | Neuf actions grises, une seule « à valider » sortie de la liste | le point qui ressort (choisir) | 16 | clair mais perd le « matin » et le compte rendu |
| 5 | Un grand chiffre « 37 tâches cette nuit » | symbole typographique | 12 | chiffre inventé, et ne dit pas quoi |
| 6 | Un tableau de bord avec trois graphiques | — | 7 | le piège du mot-clé (0 au critère 2) |

**Choix** : n°1, n°2, n°3 · **Recommandée** : **n°1**, parce que l'écran du matin dit à la fois « chaque matin » et « voilà le point » en un regard, sans tableau de bord.

Détail des notes :
- n°1 : 2·2·2·2·2·2·2·2·2·1·1 = 20 (largeur 1 : la référence est un peu plus large ; la notification déborde du téléphone comme dans l'image).
- n°2 : 2·2·1·2·2·2·2·2·2·1·1 = 19.
- n°3 : 2·2·2·1·1·2·2·2·2·1·1 = 18.

## 3. Plan des 3 variantes
| Variante | Moment-preuve | Contraste | Mécanique | Famille | Objet central | Accent | Curseur |
|---|---|---|---|---|---|---|---|
| 2A · Le point de 7:30 (recommandée) | la notification arrive à 7:30 | beaucoup → un ; un parmi d'autres | le bon moment | choisir | notification sur le téléphone DA | ligne « 1 devis à valider » en creux sable | aucun |
| 2B · Le résumé, agent par agent | le point est ouvert | chaque agent a rendu compte | état final rempli (résumé) | montrer le résultat | la carte « Point du mardi 9 décembre » | bouton noir « Valider » | aucun |
| 2C · La nuit, puis le point | on remonte le fil de la nuit | nuit pâle → matin net | chronologie (coulisses → résultat) | transformer | le message du matin en haut du fil | disque bleu de l'agent | aucun |

---

## 4. Variante 2A : Le point de 7:30 (recommandée)
**Référence** : `references/banque-nappe/img/figma-48-01.jpg` « Recevoir une alerte de suivi sur mobile ».
| id | Proportions de la case | Ce qu'on reprend | Ce qu'on adapte à la largeur | Ce qu'on laisse |
|---|---|---|---|---|
| figma-48-01 | illustration ≈ 548 × 460 (1,19) | le haut d'un téléphone, coupé par le bas ; une notification **plus large que le téléphone**, posée dans le haut de l'écran ; le reste de l'écran flou dessous | notre case est plus haute : le téléphone commence plus bas (y 120), l'heure en grand trouve sa place au-dessus de la notification | la photo de fond, les icônes d'applis, le logo de l'appli |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| téléphone coupé par le bas | oui | le téléphone de Paul | **téléphone de style DA 6110:784**, réduit à ≈ 430 de large, cadre blanc intérieur 6110:505 masqué (R40) ; bas dans un fondu (téléphone et ombre) |
| îlot en haut de l'écran | non tel quel | la date et l'heure de l'écran verrouillé | « Mardi 9 décembre » + « 7:30 » en grand, posés sur l'écran beige |
| notification plus large que le téléphone | oui : c'est l'objet central | le point du matin, déplié | carte blanche flottante 477 × 232, qui déborde du téléphone de chaque côté |
| logo de l'appli dans la notification | non : aucun logo | pastille plate grise | **pastille plate 6264:409**, icône clipboard-document-check #333333 |
| texte rouge « Deadline Reached » | non : pas d'alerte | les 4 lignes du point | pastilles plates grises + texte |
| icônes d'applis floues dessous | oui, adaptées | les notifications plus anciennes | **pile de messages estompée 6175:422**, 45 % et 22 %, dans le fondu |

**On enlève** : le fond photo, les applis, le logo. **On ajoute** : l'heure en grand (c'est le « chaque matin »).

**Composition** : point focal (50 %, 62 %) sur la notification, la ligne « à valider » comme dernier arrêt de l'œil · le téléphone part dans un fondu sur ses 117 derniers px · la notification flotte entière, 46 px des bords · profondeur : téléphone → notification → tag · un seul accent : la ligne en creux sable avec son tag.

**Fiche de construction**
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité / fondu | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | 0, 0 | 569 × 597 | 100 % | sable #F5F3F0 |
| 1 | Téléphone | — | x 70, y 120 (le bas sort du cadre) | ≈ 430 de large | fondu vers le sable de y 480 à 597, **téléphone et ombre** | **téléphone de style DA 6110:784**, cadre blanc 6110:505 masqué |
| 2 | Date | « Mardi 9 décembre » | centré x 284, ligne de base y 180 | Medium 12 | 100 % | #707070, posé sur l'écran |
| 2 | Heure | « 7:30 » | centré x 284, ligne de base y 222 | **SemiBold 36** | 100 % | #1A1A1A (chiffre clé, R18) |
| 3 | **Notification (objet central)** | en-tête « Point du matin » · « maintenant » ; titre « Cette nuit, vos agents ont : » ; lignes « 6 factures fournisseurs saisies », « 3 relances de paiement envoyées », « 2 rendez-vous confirmés », « 1 devis à valider » | x 46, y 256 | 477 × 232 | 100 % | carte blanche flottante ; en-tête : pastille plate 6264:409 (clipboard-document-check #333333) en (76, 282), Medium 11 #707070, « maintenant » Medium 10 #9A948E à droite ; titre Medium 14 #1A1A1A ; lignes : pastille plate 6264:409 grise (receipt-percent, envelope, calendar-days, document-text) centrée x 84, texte Medium 12 #1A1A1A, pas 34 |
| 3 | Ligne mise en avant | « 1 devis à valider » | (58, 437) | 453 × 34 | 100 % | **rangée active en creux sable 6110:758** |
| 4 | Tag | « À valider » | (420, 445) | ≈ 70 × 20 | 100 % | **tag gris rond qui tourne 6264:241** |
| 3 | Notifications plus anciennes | — | (100, 500) et (116, 548) | 370 × 40 ; 338 × 36 | 45 % ; 22 %, dans le fondu | **pile de messages estompée 6175:422** |

Pas de tag sur les trois lignes déjà faites (R11 : on comprend sans). La notification contient un en-tête, un titre et quatre lignes : pas une case dans une case.
**Structure** : `structures/2A-point-7h30.svg`
**Textes exacts** : ceux de la fiche.
**Ce qui est nouveau** : 4001-52083 (téléphone avec conversation) est le plus proche ; ici l'écran est verrouillé, l'heure dit le moment et le message est un compte rendu, pas une conversation.
**Test des 3 secondes** : « On comprend qu'à 7 h 30, un seul message résume tout ce qui a été fait pendant la nuit, et qu'il ne reste qu'un devis à valider. »

---

## 5. Variante 2B : Le résumé, agent par agent
**Phrase-concept** : *Objet central* : la carte « Point du mardi 9 décembre », découpée en sections horodatées, une par agent. *On voit* : à droite de chaque section, le disque de l'agent qui l'a faite ; la dernière section « À valider » a un bouton noir « Valider ». *Le contraste* : tout est rendu, une seule chose demande un geste. *Ça prouve* : chaque agent rend compte de chaque étape.
**Référence** : `references/banque-nappe/img/figma-04-03.jpg` « Résumer un entretien ».
| id | Proportions de la case | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-04-03 | illustration ≈ 437 × 535 (0,82) | une grande carte-résumé avec des sections « titre · heure » + texte ; un rail de petites icônes, à droite de la carte, aligné sur les sections | sans le titre et la phrase de la référence, la carte monte et prend la hauteur | le fond orange pâle de la carte (R20), le titre « Magic summarize » |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| sections « Introductions 0:00 » + paragraphe | oui | sections « Factures · 06:12 », « Relances · 06:40 », « Agenda · 07:05 », « À valider » | titre Medium 12 + une phrase Medium 11 #707070 + une ligne squelette ; filets entre sections |
| carte orange pâle | oui, en blanc | la carte du point | carte blanche flottante, avec la **double bordure (R39)** : c'est là que se passe l'action (Valider) |
| rail de 4 icônes à droite | oui | les agents | **disques blancs 6295:411** 38 px (R41 : éléments séparés et importants, hors carte), icônes en couleur |

**On enlève** : le fond orange, le titre de la référence. **On ajoute** : le bouton noir « Valider » dans la dernière section.

**Fiche de construction**
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité / fondu | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | 0, 0 | 569 × 597 | 100 % | sable #F5F3F0 |
| 1 | **Carte du point (objet central)** | « Point du mardi 9 décembre » (SemiBold 14) ; « Envoyé à 7:30 » ; sections : « Factures · 06:12 / 6 factures saisies dans la compta. » ; « Relances · 06:40 / 3 clients relancés. Garage Vidal a payé. » ; « Agenda · 07:05 / 2 rendez-vous confirmés pour jeudi. » ; « À valider / Devis Benali · cuisine » | x 96, y 70 | 320 × 500 | fondu sur les 60 derniers px (carte et ombre) | carte blanche flottante + double bordure (cadre double 6110:754 en bordure seule, R39) ; sections tous les 100 px à partir de y 160 ; squelettes 6110:783 |
| 2 | Bouton | « Valider » | (300, 452) | 92 × 28 | 100 % | **bouton noir 6245:423** |
| 2 | Disques des agents | — | centres x 457 ; y 164, 264, 364, 464 | 38 px | 100 % | **disques blancs 6295:411** ; icônes receipt-percent #2E9E5B, envelope #C8892A, calendar-days #E5689E, document-check #4FB4F2 |

**Structure** : `structures/2B-resume-par-agent.svg`
**Ce qui est nouveau** : 6019-263 (document de notes) est le plus proche ; ici le document est un compte rendu écrit par des agents, qui se lit section par section, avec une seule action.
**Test des 3 secondes** : « On comprend que chaque agent a écrit ce qu'il a fait ce matin, et qu'il reste un devis à valider. »

---

## 6. Variante 2C : La nuit, puis le point
**Phrase-concept** : *Objet central* : le message du matin, en haut d'un fil vertical. *On voit* : sous lui, les actions de la nuit, chacune avec son heure, de plus en plus pâles en descendant (23:47, 22:10 presque effacées). *Le contraste* : la nuit qui s'efface → le matin net. *Ça prouve* : tout ce qui s'est fait pendant que vous dormiez vous est rendu au réveil.
**Référence** : `references/banque-nappe/img/figma-15-02.jpg` « Reconstituer la chronologie d'un incident ».
| id | Proportions de la case | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-15-02 | illustration ≈ 505 × 330 (1,5) | en haut, un rond + une bulle de message en pilule ; dessous, un trait vertical avec des événements (rond d'icône + texte), le dernier estompé | notre case est plus haute : 5 événements au lieu de 3, pas de 86 px, l'estompage s'étale | le fond sombre (interdit), les drapeaux, les icônes vertes, les tags de région |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| avatar + bulle « Could you please check… » | oui | l'agent qui envoie le point + son message | **disque blanc 6295:411** 46 px, icône clipboard-document-check **bleue #4FB4F2** ; carte blanche pilule « Bonjour Paul, voici votre point du matin. » |
| trait vertical | oui | le fil de la nuit | trait 1 px #CECBCA, sous les disques (R26) |
| rond d'icône vert + texte + tag de région | rond et texte oui, tag non (R11) | chaque action, avec son heure dessous | disques 6295:411 réduits à 30 px, icône de la couleur de l'agent ; texte Medium 13 + heure Medium 10 #707070 |
| dernière ligne estompée | oui | les heures les plus anciennes | 70 %, 40 %, 20 %, puis fondu |

**Fiche de construction**
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité / fondu | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | 0, 0 | 569 × 597 | 100 % | sable #F5F3F0 |
| 1 | Fil | — | x 115, de y 128 à 580 | 1 px | fondu à partir de y 500 | trait #CECBCA |
| 2 | Agent du point | — | centre (115, 104) | 46 px | 100 % | disque blanc 6295:411, icône clipboard-document-check #4FB4F2 |
| 2 | **Message du matin (objet central)** | « Bonjour Paul, voici votre point du matin. » | x 150, y 82 | 372 × 44 | 100 % | carte blanche flottante en pilule, Medium 13 #1A1A1A |
| 2 | Événements | « Rendez-vous de jeudi confirmé · 07:05 » ; « Relance envoyée à Garage Vidal · 06:40 » ; « Facture Durand Matériaux saisie · 02:18 » ; « Facture Elec Distribution saisie · 23:47 » ; « … · 22:10 » | disques en x 115, y 200 / 286 / 372 / 458 / 544 ; textes à x 150 | disques 30 px | 100, 100, 70, 40, 20 % | disques 6295:411 ; icônes calendar-days #E5689E, envelope #C8892A, receipt-percent #2E9E5B (×2), grise #9A948E pour la dernière |

Le disque à y 544 est dans le fondu (disque et ombre), il n'est pas coupé par le bord.
**Structure** : `structures/2C-nuit-puis-point.svg`
**Ce qui est nouveau** : aucune illustration de la Section 1 n'est une chronologie ; c'est la profondeur dans le temps (le pâle = la nuit) qui est nouvelle.
**Test des 3 secondes** : « On comprend que des choses se sont faites toute la nuit et qu'au matin on reçoit le récapitulatif. »

---

# 3 · « Vos rendez-vous clients pris et confirmés tout seuls »
**Copie** : titre seul. · **Format** : bento 569 × 597 · **Largeur** : presque carrée ; lecture de haut en bas (la demande, puis ce qui s'est fait) · **Fond** : sable #F5F3F0.
**Le lecteur se projette** : il est sous un évier, son téléphone vibre ; il ne rappelle pas. Le soir, le rendez-vous est dans l'agenda et la cliente a reçu sa confirmation.
**Ce que ça lui rapporte** : plus d'appels manqués ni de rappels, et des clients qui viennent au bon moment.

## 1. Du bénéfice au concept
1. **Changement** : avant, une demande de rendez-vous = rappeler, chercher un créneau, le noter, confirmer par SMS, relancer la veille ; après, la cliente écrit, on lui propose un créneau, c'est noté et confirmé, sans que l'artisan lâche son chantier.
2. **Piège du mot-clé (interdit)** : un calendrier avec un créneau coché (refusé en v1), une horloge, un téléphone qui sonne posé seul.
3. **Moments-preuve possibles** : juste avant, la demande arrive (« possible jeudi ? ») / pendant, la cliente choisit son créneau dans la réponse / juste après, la demande est marquée « Confirmé », les étapes faites en dessous.
4. **Contraste** : en attente → fait (une demande déjà réglée au milieu des autres) ; en second : plusieurs gestes → aucun.
5. **Mécanique et famille** : la tâche → son résultat (montrer le résultat).
6. **Phrase-concept** : *Objet central* : la rangée « Julie Lefèvre · Possible jeudi pour le chauffe-eau ? », sortie de la liste des messages clients, avec le tag bleu « Confirmé ». *On voit* : dessous, en escalier, trois pilules : « Créneau proposé · jeu. 14:00 », « Ajouté à l'agenda », « Confirmation envoyée par SMS ». *Le contraste* : une demande ouverte → déjà réglée, étape par étape. *Ça prouve* : le rendez-vous est pris et confirmé sans vous.

## 2. Les idées cherchées
| # | Phrase-concept | Mécanique (famille) | Note /22 | Pourquoi |
|---|---|---|---|---|
| 1 | La demande de Julie sortie de la liste, « Confirmé », les étapes faites en escalier dessous | la tâche → son résultat (montrer le résultat) | **20** | on lit la demande ET tout ce qui s'est fait ; aucun calendrier |
| 2 | La réponse de l'agent propose deux créneaux, la cliente clique « Jeu. 14:00 », tag « Confirmé » dessous | le clic décisif (agir) | **18** | le geste est celui de la cliente, pas le vôtre ; plus d'interface |
| 3 | La semaine Mardi / Jeudi / Vendredi, la nouvelle barre « 14:00 · Chauffe-eau » confirmée, « Pris par SMS à 12:41 » | état final rempli (montrer le résultat) | **17** | concret (R13 : vue semaine, barres) ; frôle le piège du calendrier, sauvé par la source |
| 4 | Paul (photo) « Sur chantier », la demande passe à côté de lui et arrive confirmée | coulisses → résultat (transformer) | 15 | l'idée est juste mais deux zones peu riches |
| 5 | Le rappel de la veille : « Répondez OUI », la cliente répond « OUI » | le bon moment (choisir) | 15 | ne montre que la confirmation, pas la prise ; même mécanique que 2A |
| 6 | Un calendrier du mois avec un créneau coché | — | 7 | le piège exact (refusé en v1) |

**Choix** : n°1, n°2, n°3 · **Recommandée** : **n°1**, parce qu'elle montre « pris » et « confirmé » en une image, avec les vraies étapes, sans calendrier et sans geste de l'artisan.

Détail des notes :
- n°1 : 2·2·2·2·2·2·2·2·2·1·1 = 20 (largeur 1 : la fenêtre de la référence est coupée à droite ; ici elle tient dans la case).
- n°2 : 2·2·1·2·2·2·1·2·2·1·1 = 18.
- n°3 : 2·1·2·2·2·2·1·2·2·0·1 = 17 (différence 0 : même mécanique que 1B).

## 3. Plan des 3 variantes
| Variante | Moment-preuve | Contraste | Mécanique | Famille | Objet central | Accent | Curseur |
|---|---|---|---|---|---|---|---|
| 3A · La demande réglée (recommandée) | la demande est déjà « Confirmé », étapes dessous | en attente → fait | la tâche → son résultat | montrer le résultat | rangée « Julie Lefèvre » sortie | tag bleu « Confirmé » | aucun |
| 3B · La semaine qui se remplit | le rendez-vous vient d'apparaître dans la semaine | vide → plein | état final rempli | montrer le résultat | la barre « 14:00 · Chauffe-eau » | trait bleu de l'onglet + tag bleu | aucun |
| 3C · La cliente choisit | la cliente clique son créneau dans la réponse de l'agent | un parmi d'autres | le clic décisif | agir | la réponse de l'agent avec deux créneaux | tag bleu « Confirmé · ajouté à l'agenda » | « Julie », rose |

---

## 4. Variante 3A : La demande réglée (recommandée)
**Référence** : `references/banque-nappe/img/figma-39-01.jpg` « Prédire le meilleur moment pour répondre ».
| id | Proportions de la case | Ce qu'on reprend | Ce qu'on adapte à la largeur | Ce qu'on laisse |
|---|---|---|---|---|
| figma-39-01 | ≈ 838 × 868 (0,97) | une fenêtre avec sa barre du haut ; une liste de messages (photo, nom, tag, sujet estompé) ; **une rangée sortie**, plus large que la fenêtre, avec une coche à gauche ; sous elle, des pilules qui descendent **en escalier** vers la droite, posées sur les rangées estompées | la fenêtre entière tient dans la case (pas coupée) ; la rangée sortie déborde de 26 px de chaque côté | le fond orange lumineux et le flou (hors DA), le champ de recherche, le logo, les pilules sombres (R16) |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| fenêtre avec 3 points et logo | oui, sans logo | la messagerie client | carte blanche flottante, 3 points gris #E2DCD4, libellé « Messages clients » Medium 12 ; filet sous la barre |
| champ de recherche « is:favourite » | non : n'aide pas l'idée (R45) | — | — |
| rangées : photo + nom + tag coloré + sujet | oui | 3 autres demandes, estompées | **avatars photo fond sable 6175:438** (vrais clients), nom Medium 12, squelette ; un **tag gris texte 6264:308** « Devis » sur la première |
| rangée sortie, coche orange à gauche | oui : c'est l'objet central | la demande de Julie | **rangée carte blanche 6110:757** sortie, plus large ; la coche devient le **tag bleu coche 6264:225** « Confirmé », dans la rangée, à droite (R44) |
| pilules sombres en escalier | oui, en blanc (R16 : la pilule sombre n'est qu'une infobulle) | les trois étapes faites | **pilules blanches à pastille 6245:461**, pastille plate grise avec icône |
| lumière orange derrière | non : interdit | — | — |

**On enlève** : la recherche, le logo, la lumière. **On ajoute** : rien.

**Composition** : point focal (50 %, 40 %) sur la rangée de Julie · le bas de la fenêtre et les rangées 3 et 4 en fondu (de y 360 à 470, carte et ombre) · la rangée sortie et les pilules flottent entières, 44 px des bords · profondeur : fenêtre → rangées estompées → rangée sortie → pilules · un seul accent : le tag bleu.

**Fiche de construction**
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité / fondu | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | 0, 0 | 569 × 597 | 100 % | sable #F5F3F0 |
| 1 | Fenêtre | barre : 3 points + « Messages clients » | x 70, y 96 | 429 × 380 | fondu de y 360 à 470 (carte et ombre) | carte blanche flottante ; points #E2DCD4 ; Medium 12 #1A1A1A ; filet #EEE9E3 à y 136 |
| 2 | Rangée estompée 1 | « Karim Benali » + tag « Devis » + squelette | y 158 | ligne de 24 | 55 % | avatar photo 6175:438 (22 px) ; **tag gris texte 6264:308** ; squelette 6110:783 |
| 2 | Rangées estompées 3 et 4 | « Camille Roux », « Hugo Martin » + squelettes | y 288 et 332 | — | 40 % ; 25 % | avatars photo 6175:438 ; squelettes |
| 3 | **Rangée de Julie (objet central)** | « Julie Lefèvre » (SemiBold 13) ; « Possible jeudi pour le chauffe-eau ? » (Medium 11 #707070) | x 44, y 202 | 481 × 66 | 100 % | **rangée carte blanche 6110:757** sortie ; avatar photo 6175:438 30 px à gauche |
| 4 | Tag | « Confirmé » | (410, 222) | ≈ 70 × 24 | 100 % | **tag bleu coche 6264:225**, agrandi (R43) |
| 3 | Pilule 1 | « Créneau proposé · jeu. 14:00 » | (92, 330) | ≈ 220 × 36 | 100 % | **pilule blanche à pastille 6245:461** ; pastille plate, icône clock #333333 ; Medium 11,5 |
| 3 | Pilule 2 | « Ajouté à l'agenda » | (172, 384) | ≈ 156 × 36 | 100 % | 6245:461 ; icône calendar-days #333333 |
| 3 | Pilule 3 | « Confirmation envoyée par SMS » | (252, 438) | ≈ 220 × 36 | 100 % | 6245:461 ; icône chat-bubble-left-ellipsis #333333 |

**Structure** : `structures/3A-demande-reglee.svg`
**Textes exacts** : ceux de la fiche.
**Ce qui est nouveau** : 6018-98 (liste avec une ligne sortie + curseur) est le plus proche ; ici pas de curseur (personne n'agit), et les étapes faites sortent de la ligne en escalier.
**Test des 3 secondes** : « On comprend que la demande de rendez-vous de Julie a été traitée de bout en bout : créneau, agenda, SMS, confirmé. »

---

## 5. Variante 3B : La semaine qui se remplit
**Phrase-concept** : *Objet central* : la barre « 14:00 · Chauffe-eau · Julie Lefèvre » dans la colonne Jeudi 11, à double bordure, tag bleu « Confirmé », et la ligne « Pris par SMS à 12:41 ». *On voit* : la vue Semaine (onglet souligné bleu), Mardi déjà rempli, Vendredi qui part dans le fondu. *Le contraste* : un nouveau rendez-vous est apparu, avec sa source. *Ça prouve* : l'agenda se remplit pendant que vous travaillez.
**Référence** : `references/banque-nappe/img/figma-35-02.jpg` « Changer de vue de travail ».
| id | Proportions de la case | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-35-02 | panneau ≈ 550 × 300 | un panneau blanc coupé à droite et en bas ; onglets en haut, l'actif souligné ; colonnes avec un en-tête et des cartes empilées (titre, avatars, ligne d'info) | la coupe devient un fondu à droite et en bas (aucune ombre tranchée) ; vue semaine (R13) | le fond bleu-violet (interdit), le titre, les icônes de liste |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| onglets List / Board / Calendar, actif souligné | oui | « Jour », « Semaine » (actif), « Mois » | texte Medium 12 ; soulignement 2 px #4FB4F2 sous « Semaine » |
| colonnes « To Do / In Progress » avec pastille | oui, en jours | « Mardi 9 », « Jeudi 11 », « Vendredi 12 » | texte Medium 13, sans tag (un jour n'est pas un état, R30) |
| cartes avec titre + avatars + « 4 subtasks » | oui | rendez-vous en barres | cartes blanches ; la nouvelle à double bordure (R39) ; avatars photo 6175:438 ; « Pris par SMS à 12:41 » avec pastille plate (chat-bubble-left-ellipsis) |

**Fiche de construction**
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité / fondu | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | 0, 0 | 569 × 597 | 100 % | sable #F5F3F0 |
| 1 | Panneau | onglets « Jour · Semaine · Mois » | x 52, y 120 | sort à droite et en bas | fondu à droite à partir de x 470 et en bas à partir de y 430 (panneau et ombre) | carte blanche flottante ; soulignement #4FB4F2 |
| 2 | Mardi | « 9:00 · Dépannage / Karim Benali » ; « 11:30 · Devis cuisine » | x 76, y 222 et 308 | 190 × 74 | 100 % ; 50 % | cartes blanches ; avatar photo 6175:438 |
| 3 | **Jeudi : le nouveau rendez-vous (objet central)** | « 14:00 · Chauffe-eau » (SemiBold 13) ; « Julie Lefèvre » ; « Pris par SMS à 12:41 » | x 282, y 214 | 214 × 128 | 100 % | carte blanche flottante + double bordure (6110:754 en bordure seule) ; avatar photo ; pastille plate 6264:409 grise |
| 4 | Tag | « Confirmé » | (298, 286) | ≈ 70 × 22 | 100 % | **tag bleu coche 6264:225** |
| 2 | Vendredi + carte sous Jeudi | squelettes | x 504 et (290, 356) | — | 60 % ; 50 % | cartes blanches, squelettes 6110:783 |

**Structure** : `structures/3B-semaine-remplie.svg`
**Ce qui est nouveau** : aucune vue semaine dans la Section 1 ; la nouveauté est la source écrite sur le rendez-vous (« Pris par SMS »).
**Test des 3 secondes** : « On comprend qu'un rendez-vous pris par SMS vient de s'ajouter tout seul à la semaine, déjà confirmé. »

---

## 6. Variante 3C : La cliente choisit, c'est confirmé
**Phrase-concept** : *Objet central* : la réponse de l'agent Planning, dans la conversation SMS de Julie, avec deux créneaux. *On voit* : le curseur « Julie » clique « Jeu. 14:00 » (le bouton passe en noir) ; sous la conversation, le tag bleu « Confirmé · ajouté à l'agenda ». *Le contraste* : un créneau choisi parmi deux. *Ça prouve* : c'est la cliente qui choisit, et tout se confirme sans l'artisan.
**Référence** : `references/banque-nappe/img/figma-58-01.jpg` « Valider une réponse générée en un clic ».
| id | Proportions de la case | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-58-01 | illustration ≈ 354 × 290 (1,2) | une carte avec un en-tête (étoiles + date) ; dedans, une carte « Réponse suggérée » avec des lignes squelette et un bouton ; le curseur posé sur le bouton | la carte s'élargit à 385 et descend ; le résultat (tag) passe sous la carte | le bouton vert (hors DA), les étoiles |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| en-tête étoiles + « il y a 2 jours » | oui | « Julie Lefèvre · SMS » · « 12:41 » | avatar photo 6175:438 + Medium 12 ; heure #9A948E à droite |
| (pas dans l'image) | ajout | le message de Julie | **message en creux sable 6175:421** « Bonjour, possible jeudi pour le chauffe-eau ? » |
| carte « Réponse suggérée par… » + lignes | oui | « Réponse de votre agent Planning » + « Bien sûr ! Voici mes créneaux : » + 2 squelettes | carte blanche ; pastille plate 6264:409 (chat-bubble-left-right #333333) |
| bouton vert « Valider et publier » | oui, en DA | deux créneaux | **bouton noir 6245:423** « Jeu. 14:00 » (actif sous le curseur, R17) + **bouton sable 6245:421** « Ven. 9:30 » |
| curseur | oui | la cliente | **curseur nommé 6110:786** « Julie », rose #E5689E, pointe sur le coin bas-droit de « Jeu. 14:00 » |

La carte extérieure contient l'en-tête, le message de Julie et la réponse : elle regroupe trois choses, ce n'est pas une case dans une case.

**Fiche de construction**
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité / fondu | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | 0, 0 | 569 × 597 | 100 % | sable #F5F3F0 |
| 1 | Conversation | « Julie Lefèvre · SMS » · « 12:41 » | x 92, y 96 | 385 × 344 | 100 % | carte blanche flottante |
| 2 | Message de Julie | « Bonjour, possible jeudi pour le chauffe-eau ? » | x 116, y 150 | 300 × 36 | 100 % | message en creux sable 6175:421 |
| 2 | **Réponse de l'agent (objet central)** | « Réponse de votre agent Planning » ; « Bien sûr ! Voici mes créneaux : » ; « Jeu. 14:00 » ; « Ven. 9:30 » | x 116, y 206 | 337 × 210 | 100 % | carte blanche flottante (double bordure R39 : c'est là que se fait l'action) ; boutons en (134, 330) et (250, 330), 104 × 34 |
| 3 | Curseur | « Julie » | pointe en (230, 356) | 81 × 46 | 100 % | **curseur nommé 6110:786**, étiquette rose #E5689E |
| 3 | Tag | « Confirmé · ajouté à l'agenda » | (196, 476) | ≈ 176 × 26 | 100 % | **tag bleu coche 6264:225**, agrandi |

**Structure** : `structures/3C-client-choisit.svg`
**Ce qui est nouveau** : 4001-52213 (conversation + analyse) est le plus proche ; ici la réponse propose un choix et c'est la cliente qui conclut.
**Test des 3 secondes** : « On comprend que la cliente a choisi son créneau dans la réponse automatique, et que c'est confirmé. »

---

## Contrôle (variantes recommandées 1A, 2A, 3A)
- Ni la phrase du titre ni l'image du mot-clé : pas de pile cochée, pas de tableau de bord, pas de calendrier coché. ✓
- Contraste visible sans lire : mêmes surlignages des deux côtés (1A), heure + une ligne en creux (2A), rangée sortie + escalier (3A). ✓
- Une seule chose « allumée » par image ; aucun objet symbolique (R9) ; aucun logo de marque. ✓
- Aucune case qui ne contient qu'une autre case ; acteurs isolés en disques 6295:411 (1C, 2B, 2C). ✓
- Bleu #4FB4F2 seul (plus #01A3E3 dans les tags bleus de la banque) ; aucun violet. ✓
- Tags uniquement de 6264:216 ; curseur uniquement 6110:786 (en 3C seulement). ✓
- Ombres : 40 px de marge ou fondu qui couvre carte et ombre ; à vérifier en capture 1x au dessin.
- Document en page cornée (1A), téléphone DA (2A) choisi parce que la série sera vue ensemble. ✓
- Une seule référence par variante, neuf différentes, aucune déjà prise pour Nodal, aucune retirée. ✓

## Après livraison
- Utilisations des références à noter sur la page « Références · Ruff » **quand Louis aura choisi** les variantes à dessiner (une utilisation = une référence vraiment retenue). Non notées pour l'instant.

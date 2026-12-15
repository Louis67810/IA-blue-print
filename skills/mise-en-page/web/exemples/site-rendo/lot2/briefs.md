# Lot 2 · Le système : briefs 02-A (hero) et 04-A (mise en route) · Rendo · 14/12/2026

Méthode : `brief-illustration` (étape 0 bis pour le hero : la référence hero passe avant la Nappe). Dessin : `illustrateur` kit web.
Rendus : `illu_02A.png`, `illu_04A.png` (pages `illu_02A.html`, `illu_04A.html`). Schémas : `structures/*.svg`.

## Pièces fixées par ce lot (à reprendre par les lots 1 et 3)
- **Rendo** = la pièce `pastille-de-marque` du kit (pastille bleue générique du système, pas de logo client). Attention : son image a **24 px de halo à gauche** ; pour centrer la pastille sur un point (cx, cy) : `il.piece('pastille-de-marque', cx - 28 - 24, cy - 28)`. En petite marque « posé par Rendo » dans un bloc : `echelle=.29` (≈ 16 px), décalage −7 px en x.
- **Bloc de rendez-vous** = rangée blanche (`.rangee`, 54-56 px de haut) : à gauche le jour (secondaire 11 px) et l'heure (titre 14 px), un filet vertical `#ECE7E1`, puis le prénom (titre-ligne 13 px) et le type de séance (secondaire 11,5 px), à droite un tag de la banque (`tag-bleu-coche` pour posé / déplacé, `tag-gris-coche` pour un rappel). Sans prénom lisible : une ligne squelette à la place. Version compacte en colonne d'agenda (04-A) : heure, type de séance, ligne squelette.
- Prénoms utilisés ici : Claire, Hugo, Mme Petit (02-A) ; aucun en 04-A. Aucun chiffre de résultat.

---

# Brief d'illustration : 02-A · Hero
**Copie** : « Votre agenda se tient / pendant que vous soignez. » · « Rendo répond à vos patients, tient votre agenda et ne vous dérange que pour ce qui demande votre avis. »
**Format** : 960 × 440 · **Largeur** : très large et basse → lecture gauche → droite, l'agent au milieu, plus haut (R7) · **Fond** : aucun, posée sur le décor du hero (tuiles bleues + lumières). Famille 4, illustration pure.
**Le lecteur se projette** : « je finis ma séance sans avoir décroché, et une seule question m'attend ». **Ce que ça lui rapporte** : des séances sans interruption, et la tranquillité que rien ne se perd.

## 1. Du bénéfice au concept
1. Changement : avant, le téléphone sonne en pleine séance, les messages s'empilent et se trient le soir ; après, chaque demande est déjà devenue un rendez-vous, et une seule question, médicale, attend le praticien.
2. Piège du mot-clé (interdit) : un agenda avec un créneau coché ; un téléphone qui sonne ; un robot ou une étoile « IA ».
3. Moments-preuve : juste avant (les demandes arrivent en vrac) / **pendant** (elles passent par Rendo et ressortent rangées) / juste après (la journée remplie).
4. Contraste : désordre → ordre (cartes inclinées en vrac à gauche, blocs droits et alignés à droite) + beaucoup → un (une seule carte monte vers le praticien).
5. Mécanique : le tri / l'aiguillage autour d'un centre (famille « transformation »).
6. Phrase-concept : **Objet central** : Rendo, au milieu, qui aiguille. **On voit** : trois demandes de patients (appel, SMS, message) qui arrivent de travers à gauche, deux rendez-vous posés et un rappel parti à droite, et une seule carte « Pour vous · Votre avis » qui monte au-dessus. **Le contraste** : le vrac devient rangé ; tout part dans l'agenda sauf une question. **Ça prouve** : les demandes se règlent sans le praticien ; on ne le dérange que pour son avis.

## 2. Les idées cherchées
| # | Phrase-concept | Mécanique (famille) | Note /22 | Pourquoi |
|---|---|---|---|---|
| 1 | Flux autour de Rendo : demandes en vrac → Rendo → rendez-vous rangés, une carte « votre avis » monte | tri autour d'un centre (transformation) | **20** | structure exacte de la référence imposée, contraste double, lisible en 3 s, tient la largeur |
| 2 | Une pile de demandes qui fond pendant que la journée du praticien reste nette, une pastille « votre avis » | compression beaucoup → un | 17 | bon contraste, mais la pile est un objet moins riche et la journée frôle la grille d'agenda réservée à 04-A |
| 3 | La séance en cours au centre (carte protégée), les demandes se règlent autour, une note attend | protection d'un moment (mise en avant) | 17 | très « projection », mais Rendo n'est plus le centre ; s'éloigne de la référence imposée |
| 4 | Le téléphone du cabinet qui sonne, Rendo décroche à la place | substitution | 13 | c'est l'image du mot « répondre » (piège) et la mécanique « échange » est réservée à 03-A |
| 5 | Tableau de bord du soir « tout est réglé » avec compteurs | récap | 9 | chiffres de résultat interdits (vocabulaire commun), interface-mot-clé |
| 6 | Le praticien (avatar photo) en séance, un mur de notifications grisées derrière lui | avant / après | 12 | avatar inventé, problème mis en valeur, pas de Rendo |

**Choix** : n°1, n°2, n°3 · **Recommandée** : **n°1**, parce qu'elle suit la référence hero imposée (l'agent au centre, les demandes arrivent d'un côté et repartent traitées de l'autre) et que la seule carte qui monte dit à elle seule « on ne vous dérange que pour votre avis ».

## 3. Plan des 3 variantes
| Variante | Moment-preuve | Contraste | Mécanique | Famille | Objet central | Accent | Curseur |
|---|---|---|---|---|---|---|---|
| A · Flux autour de Rendo (recommandée) | pendant le tri | désordre → ordre, beaucoup → un | aiguillage autour d'un centre | transformation | Rendo + la carte « Pour vous » | la carte « Pour vous », double contour + lien bleu | non |
| B · La pile qui fond | juste après | beaucoup → un | compression | transformation | la journée du praticien | une pastille « votre avis » | non |
| C · La séance protégée | pendant la séance | caché → mis en avant | mise en avant | état | la carte « Séance en cours » | la note « votre avis » | non |

## 4. Variante A : Flux autour de Rendo (recommandée)
**Référence** (hero imposé, avant la Nappe) : `C:/Users/louis/.claude/skills/mise-en-page/references/heros/img/hero-6359-50.jpg` (Brandwise). Structure seulement : ni violet, ni points, ni barre de logos.
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte à la largeur | Ce qu'on laisse |
|---|---|---|---|---|
| hero-6359-50 | bande ≈ 1260 × 340 sous les boutons | l'agent au centre, pilules inclinées qui arrivent à gauche, pilules traitées à droite, lignes qui convergent, éléments lointains estompés aux bords | 960 × 440 : 3 demandes / 2 rendez-vous + 1 estompé ; la barre verticale devient le seul lien actif vers la carte « Pour vous » en haut | logos de réseaux sociaux, halo violet, barre verticale dégradée, fond à points, barre de logos clients |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| hibou au centre dans des anneaux concentriques | oui : c'est l'agent | Rendo | `pastille-de-marque` (6110:767) au centre, `orbites` (6110:763) à 50 % derrière ; « Rendo » en secondaire dessous |
| pilules inclinées à gauche (Refund Request, Negative Comment), une lointaine coupée (Ad Data) | oui : les demandes en vrac | Appel de Claire, SMS de Hugo, Message de Mme Petit + un « Appel » lointain à 32 % | pilules blanches (`.rangee`, rayon 26), pastille plate vide + icône Heroicons grise (phone, chat-bubble-left-ellipsis, envelope), rotations −7° à +5° |
| pilules traitées à droite avec coche verte | oui : le résultat rangé | rendez-vous posés (bloc de rendez-vous commun) | droits, alignés à gauche ; tags `tag-bleu-coche` « Posé », « Déplacé », `tag-gris-coche` « Rappel envoyé » sur le 3e à 55 % ; un bloc lointain à 25 % en haut à droite |
| lignes fines qui convergent vers le centre | oui | liens plusieurs → un / un → plusieurs | deux tracés uniques à coins arrondis, 1 px `#CECBCA`, tout au fond (R42, R26) |
| barre verticale violette qui traverse l'agent | oui, transformée : c'est le « vers le haut » | le seul lien actif : Rendo → la carte « Pour vous » | `il.liaison` verticale, segment bleu en dégradé |
| logos des réseaux (Instagram, Shopify…) | non : pas de logo d'outil réel (agendas inconnus) | — | — |
| barre « Trusted by » | non : aucune preuve | — | — |
**On ajoute** : la carte « Pour vous » en haut (la seule chose qui ne se règle pas sans le praticien) : c'est le bénéfice, une seule addition.

**Composition** : point focal (50 %, 19 %) la carte « Pour vous » ; Rendo (50 %, 62 %) ; estompés aux bords (« Appel » à gauche, « Mer. 11:15 » à droite) ; rien coupé ; un seul accent (carte double contour + lien bleu + surlignage sable).
**Fiche de construction** (du fond vers l'avant)
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | liens gauche | 3 branches → Rendo | 260–452, 200–350 | — | 100 | tracé unique coins arrondis, 1 px #CECBCA (R42) |
| 0 | liens droite | Rendo → 3 blocs | 510–642, 200–346 | — | 100 | idem + jointures 6110 au bord des blocs |
| 0 | orbites | — | 266, 171 | 428 × 206 | 50 | orbites 6110:763 |
| 0 | lien actif | Rendo → carte | x 480, 150 → 244 | — | 100 | `il.liaison` (segment actif 6175:443) |
| 1 | demande lointaine | « Appel » | −6, 104 | 150 × 52, −7° | 32 | pilule blanche + pastille plate vide + phone |
| 1 | demandes | « Appel de Claire / Un créneau cette semaine ? », « SMS de Hugo / Je peux décaler jeudi ? », « Message de Mme Petit / Je peux reprendre le sport ? » | 48,174 · 30,248 · 52,324 | 250 × 52, +5° / −3° / +4° | 100 | pilule blanche (ombre de rangée) + pastille plate vide 6267:724 + Heroicons gris #333 |
| 2 | Rendo | « Rendo » | centre 480, 274 | 56 | 100 | pastille de marque 6110:767 (seule lueur bleue permise, dessous) |
| 2 | rendez-vous | « Mar. 9:30 · Claire · Séance kiné » [Posé] ; « Ven. 8:45 · Hugo · Séance ostéo » [Déplacé] ; « Lun. 14:00 · ▬ · Détartrage » [Rappel envoyé] | 642, 172 / 246 / 320 | 262 × 56 | 100 / 100 / 55 | rangée blanche + tags de la banque 6264:216 |
| 2 | rendez-vous lointain | « Mer. 11:15 » + squelettes | 780, 96 | 180 × 56 | 25 | rangée + squelettes 6110:781 |
| 3 | carte focale | « Pour vous » / « Pendant votre séance » / tag « Votre avis » / « Mme Petit : « Je peux reprendre le sport après mon entorse ? » » | 330, 16 | 300 × 134 | 100 | feuille double contour (R39) + pastille plate vide + icône user + `tag-orange-point` + surlignage sable sur « reprendre le sport » (R46) |
**Structure** : `structures/02A-A-flux-autour-de-rendo.svg` · foyer téléphone : la carte « Pour vous » (`foyer=` ≈ 480, 83).
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que toutes les demandes des patients passent par Rendo et ressortent en rendez-vous, et qu'une seule question remonte au praticien. »
**Ce qui est nouveau** : la plus proche de la Section 1 est 6002-669 (câbles vers un objet central) ; ici le centre trie et renvoie, avec un « avant » en vrac et un « après » rangé.

## 5. Variantes B et C (non dessinées)
- **B · La pile qui fond** : à gauche une pile de demandes en cascade (100 / 60 / 30 %), Rendo au milieu, à droite la journée du praticien nette avec une seule pastille « votre avis ». Référence Nappe : figma-10-08 (contacts empilés). Schéma : `structures/02A-B-pile-qui-fond.svg`.
- **C · La séance protégée** : la carte « Séance en cours · 10:00–10:45 » au centre en double contour, autour des demandes réglées, une note « votre avis » qui attend. Référence Nappe : figma-26-02 (centre + éléments autour). Schéma : `structures/02A-C-seance-protegee.svg`.

---

# Brief d'illustration : 04-A · Mise en route
**Copie** : « Il s'installe / dans votre agenda » · « Pas de nouveau logiciel à apprendre : Rendo travaille dans l'agenda que le cabinet utilise déjà. » (image commune aux onglets Brancher · Régler · Laisser faire)
**Format** : 569 × 442 · **Largeur** : presque carrée → lecture de haut en bas (Rendo en haut, l'agenda dessous) · **Fond** : celui de la carte L20 (sable), pas de fond propre.
**Le lecteur se projette** : « j'ouvre mon agenda habituel et les rendez-vous de Rendo y sont, comme si ma secrétaire les avait notés ». **Ce que ça lui rapporte** : rien à apprendre, rien à recopier, aucune double saisie.

## 1. Du bénéfice au concept
1. Changement : avant, un nouvel outil veut dire un nouveau logiciel, recopier ses rendez-vous, deux agendas à tenir ; après, l'agenda de toujours, où quelques rendez-vous ont simplement été écrits par Rendo.
2. Piège du mot-clé (interdit) : deux logos reliés par un trait (« connecté », bénéfices v4) ; une prise électrique ; un calendrier avec un créneau coché.
3. Moments-preuve : juste avant (le branchement) / pendant (Rendo écrit un rendez-vous) / **juste après** (la semaine ouverte, un rendez-vous vient d'apparaître, signé d'une petite marque).
4. Contraste : un parmi d'autres (les rendez-vous de Rendo sont identiques à ceux du cabinet, sauf une petite marque ; un seul est mis en avant).
5. Mécanique : l'intrus discret dans un ensemble existant (mise en avant) + un seul lien vers l'objet entier (R5).
6. Phrase-concept : **Objet central** : la semaine de l'agenda du cabinet, dans sa fenêtre habituelle. **On voit** : des colonnes Lun. à Ven., des rendez-vous d'orthophonie ; certains portent la petite marque Rendo ; « Mar. 10:30 · Bilan ortho » vient d'être posé, sorti en avant avec « Posé par Rendo » ; Rendo au-dessus, relié par un seul lien à la fenêtre entière. **Le contraste** : rien ne distingue les rendez-vous de Rendo, sinon sa marque. **Ça prouve** : on ne change pas d'agenda ; Rendo écrit dedans.

## 2. Les idées cherchées
| # | Phrase-concept | Mécanique (famille) | Note /22 | Pourquoi |
|---|---|---|---|---|
| 1 | La semaine du cabinet dans sa fenêtre, des rendez-vous marqués Rendo, un sorti « Posé par Rendo », Rendo relié à la fenêtre | intrus discret + un lien vers l'objet (mise en avant) | **19** | montre le bénéfice (rien ne change) sans logo d'agenda, vue semaine en barres (R13), très lisible |
| 2 | Trois cartes : votre agenda / Rendo et vos règles / le patient qui a son créneau, reliées | étapes côte à côte | 15 | colle aux 3 onglets, mais montre l'étape 02 (réglages non confirmés) et frôle « deux éléments reliés » |
| 3 | Une petite carte Rendo qui chevauche l'agenda et y dépose un rendez-vous | superposition | 16 | bon moment « pendant », mais Rendo devient une 2e interface (ce qu'on veut justement éviter de dire) |
| 4 | Deux agendas (ancien barré, nouveau) → un seul | avant / après | 11 | met le problème en avant, R8 ; images d'interface en double |
| 5 | Une rangée de logos d'agendas « compatibles » | branché à tout | 0 (✱ 9) | logos d'agendas du marché interdits (liste inconnue) |

**Choix** : n°1, n°2, n°3 · **Recommandée** : **n°1**, parce que le lecteur reconnaît « son » agenda tel quel et voit Rendo y écrire, sans rien inventer sur les réglages ni les agendas compatibles.

## 3. Plan des 3 variantes
| Variante | Moment-preuve | Contraste | Mécanique | Famille | Objet central | Accent | Curseur |
|---|---|---|---|---|---|---|---|
| A · L'agenda du cabinet (recommandée) | juste après | un parmi d'autres | intrus discret + lien vers l'objet | mise en avant | la semaine dans sa fenêtre | « Mar. 10:30 · Posé par Rendo » | non |
| B · Trois cartes branchées | pendant | en attente → fait | étapes côte à côte | processus | trois cartes | le lien actif | non |
| C · La carte par-dessus | pendant | caché → mis en avant | superposition | transformation | la carte Rendo | le rendez-vous déposé | non |

## 4. Variante A : L'agenda du cabinet (recommandée)
**Référence** (Nappe) : `C:/Users/louis/.claude/skills/brief-illustration/references/banque-nappe/img/figma-35-02.jpg` (« View work your way », ClickUp). Retirées vérifiées (figma-05-03, figma-06-05) ; pas une de celles prises sur Nodal ; utilisée une fois (Délesto 03-A).
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-35-02 | ≈ 778 × 753, presque carrée | fenêtre qui entre par le bas, rangée d'onglets de vue (une active), colonnes sur fond gris clair, cartes blanches empilées, dernière colonne coupée par le bord | 4 jours visibles + le 5e coupé ; fenêtre entière (pour ne pas couper son ombre) avec un fondu en bas à la place de la coupe ; l'espace du titre accueille Rendo | dégradé violet, titre et texte, avatars, sous-tâches, icônes de drapeau |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| fenêtre blanche qui occupe les 2/3 du bas | oui : c'est l'outil qu'on a déjà | « Agenda du cabinet » | `fenetre-de-navigateur` (6110:785), 520 × 326, onglet « Agenda du cabinet » |
| onglets List / Board / Calendar, Board actif souligné | oui | Jour · **Semaine** · Mois | `onglet-actif` (6019:280) sur « Semaine », les deux autres en secondaire |
| colonnes « To Do / In Progress » sur fond gris | oui | Lun. 12 · Mar. 13 · Mer. 14 · Jeu. 15 · (Ven. 16 coupé) | panneaux `#F7F5F3`, jour en secondaire, numéro en 18 px (R13) |
| cartes de tâches avec avatars et méta | oui, simplifiées | blocs de rendez-vous : heure, « Séance ortho » / « Bilan ortho », prénom en squelette | rangées blanches ; petite marque Rendo (pastille de marque × 0,29) sur 5 d'entre eux |
| titre et texte en haut | non (le texte est dans la carte L20) ; la place sert à Rendo | Rendo | pastille de marque + « Rendo », un seul lien actif vers le bord haut de la fenêtre (on relie l'objet entier, R5) |
**On ajoute** : le bloc mis en avant « 10:30 · Bilan ortho · Posé par Rendo » (feuille double contour, `tag-bleu-coche`), c'est la preuve.

**Composition** : point focal (39 %, 69 %) le bloc posé ; Rendo (50 %, 8 %) ; fondu blanc en bas de la fenêtre ; 5e colonne coupée à droite ; un seul accent (bloc double contour + tag bleu, lien bleu).
**Fiche de construction**
| Plan | Élément | Contenu exact | Position | Taille | Opacité | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | lien | Rendo → fenêtre | x 284, 66 → 104 | — | 100 | `il.liaison` segment actif en dégradé |
| 1 | Rendo | « Rendo » | 256, 6 | 56 | 100 | pastille de marque 6110:767 |
| 1 | fenêtre | « Agenda du cabinet » | 24, 104 | 520 × 326 | 100 | fenêtre de navigateur 6110:785 |
| 2 | onglets | Jour · Semaine · Mois | 46, 159 | — | 100 | onglet actif 6019:280 + textes secondaires |
| 2 | colonnes | Lun. 12 … Ven. 16 | 40 + k·124, 207 | 118 × … | 100 | panneau sable clair |
| 3 | rendez-vous | 9:00 Bilan ortho ; 14:30 Séance ortho ◉ ; 8:30 ; 9:15 ◉ ; 11:00 Bilan ortho ; 10:00 ; 15:45 ◉ ; 9:00 ; 13:30 ◉ ; 3e rangée à 50 % | colonnes | 106 × 54 | 100 / 50 | rangée blanche + squelette + pastille de marque × 0,29 (◉) |
| 3 | fondu | — | bas de la fenêtre | 70 px | — | dégradé vers blanc |
| 4 | bloc focal | « 10:30 · Bilan ortho » + ◉ + « Posé par Rendo » | 160, 323 | 126 × 82 | 100 | feuille double contour (R39) + tag bleu coche 6264:230 |
**Structure** : `structures/04A-A-agenda-du-cabinet.svg`
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que c'est l'agenda habituel du cabinet, et que Rendo y a écrit des rendez-vous comme les autres. »
**Ce qui est nouveau** : aucune illustration de la Section 1 ne montre un agenda ; la plus proche (6002-4968, pastille → liste) relie la marque à une liste d'applis, ici elle écrit dans l'outil du client.

## 5. Variantes B et C (non dessinées)
- **B · Trois cartes branchées** (figma-34-02) : « Votre agenda » · « Rendo » · « Le patient a son créneau » côte à côte, reliées. Schéma : `structures/04A-B-trois-cartes-branchees.svg`.
- **C · La carte par-dessus** (figma-09-04) : l'agenda au fond, une carte Rendo qui le chevauche et y dépose « Bilan ortho · Mar. 10:30 ». Schéma : `structures/04A-C-carte-par-dessus.svg`.

---

## Contrôle (rendus posés à côté de leur référence)
- 02-A ↔ hero-6359-50 : on reconnaît l'agent au centre, les pilules inclinées qui arrivent à gauche, les pilules traitées à droite, les éléments estompés aux bords. 2 tours de correction : (1) composition descendue de 12 px, prénom inventé « Rappel » remplacé par un squelette, tag qui débordait recalé ; (2) pastille de Rendo recentrée sur le lien (halo de 24 px dans l'image de la pièce).
- 04-A ↔ figma-35-02 : fenêtre à onglets, colonnes grises, cartes blanches, dernière colonne coupée. Corrections : hauteur de la fenêtre (le style de la pièce imposait 360 px), libellé « Semaine » trop long pour l'onglet, bloc estompé sous le bloc focal retiré, « Rendo » qui touchait la pastille.
- Les deux : Heroicons seulement, aucun logo d'agenda, aucun chiffre de résultat, liens sous les cartes, ombres entières (aucun clip sur le cadre), textes en Inter Tight Medium (SemiBold seulement sur l'heure des blocs du hero).
- Point à valider par Louis : la pastille de marque du kit porte l'étoile bleue du site de base (« pastille bleue générique du système ») ; à remplacer par le logo Rendo quand il existe.

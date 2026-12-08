# Nodal v3 · briefs du 08/12 : 04-A « Un rôle par agent » et 07-A « Intégrations »

> **À copier** : ce fichier dans `~/.claude/skills/brief-illustration/sorties/agents-ia/briefs-08-12.md`, et le dossier `structures/` (6 SVG) dans `~/.claude/skills/brief-illustration/sorties/agents-ia/structures/`. La session qui l'a écrit ne pouvait pas écrire dans `~/.claude`.

Page Figma : « Test · landing Nodal v3 (08/12) » (6304:285), frame 6304:286.
Copie : `mise-en-page/sorties/agents-ia/contenu.md` (sections 04 et 07) et `emplacements.md` (lignes 04-A, 07-A).
Ces deux illustrations sont **à refaire** (demande de Louis du 08/12). Les anciennes restent dans Figma, masquées par l'illustrateur, pas supprimées.

## Ce que l'illustrateur applique partout (retours de Louis du 08/12)
- **Pas de case carrée qui ne contient qu'une autre case** (R25). En 04-A, aucun carré du tout pour les agents : des **disques blancs 6295:411** avec une icône Heroicons au trait **en couleur**, posés sans case autour.
- **Bleu : #4FB4F2 seulement** (et #01A3E3 à l'intérieur des tags bleus de la banque). **Aucun violet**, ni indigo, ni pour une icône. Couleurs d'icônes utilisées ici : vert #2E9E5B, bleu #4FB4F2, orange #E8833A, rose #E5689E, ocre #C8892A.
- **Curseur** : toujours le composant **curseur nommé 6110:786** (flèche + étiquette), texte et couleur changés dans l'instance. Jamais une flèche + un rectangle refait.
- **Tags** : seulement ceux de la section « tag » 6264:216 (gris rond qui tourne 6264:241, gris coche 6264:237…). Aucun tag ni pilule inventés.
- **Fond** : 04-A est une case de bento, elle garde son fond de case. 07-A est posée sur la section : **retirer le remplissage de l'emplacement 6304:1128**, rien de posé « sur un carré ».
- **Ombres** : `clipsContent` à faux sur l'emplacement, ou 40 px entre toute carte à ombre et le bord. Vérifier en capture à 1x, bords compris.
- **Intégrations** : tuiles d'applis **génériques** (icône Heroicons du métier), **aucun vrai logo** de marque.
- Icônes : Heroicons outline seulement (`illustrateur/references/heroicons/`, `python heroicon.py <nom> <couleur>`). Textes en Inter Tight Medium ; SemiBold pour une ou deux infos clés ; jamais de Bold.
- Ordre des couches : fond → liens et traits → cartes, disques et tuiles (avec leurs ombres) → curseur.

## Références écartées
- Retirées par Louis : figma-05-03, figma-06-05.
- Déjà prises pour Nodal (on ne les reprend pas) : 26-01 (ancien 04-A, la grille refusée), 34-01 (ancien 07-A, les arcs), 26-02 et 29-01 (04-B), 07-02 (04-C), 03-03 / 15-06 (04-D), 41-01 / 31-01 (06-A), 06-06 (03-A), 38-01 (02-A), 56-01 (08-A).

## Tableau de série (avec les voisines)
| Case | Moment-preuve | Contraste | Mécanique | Objet central | Référence |
|---|---|---|---|---|---|
| 04-A (nouveau) | on confie une facture à relancer : le bon agent s'allume dans l'équipe | un parmi d'autres | constellation + barre de tâche | le disque « Agent Factures » sélectionné | figma-29-05 |
| 04-B (voisine) | trois agents rendent un seul chantier | plusieurs → un | branches qui se rejoignent | la pilule du chantier | 26-02 |
| 04-C (voisine) | on glisse un bloc dans l'enchaînement | vide → assemblé | bloc saisi au-dessus d'une liste | le bloc « Créer la facture » | 07-02 |
| 04-D (voisine) | la TVA est prête 4 jours avant | urgence → serein | carte avec son état | la carte d'échéance | 03-03 |
| 07-A (nouveau) | le même client traité dans la messagerie, le CRM et l'agenda | éparpillé → un seul fil | un fil qui traverse trois cartes | le fil « Atelier Morel » à travers trois outils | figma-34-02 |
| 06-A, 08-A (voisines) | choix « Me demander » / la barre de la semaine | seul → sous contrôle / invisible → mesuré | choix segmenté / barre mise en avant | panneau Relances / carte Temps rendu | 41-01 / 56-01 |

Aucune mécanique ni objet central en double. 04-A n'a **pas** de branches : c'est la mécanique de 04-B, juste à côté (la version refaite le 08/12, avec des branches vers les rôles, la répétait).

---

# 04-A · Un rôle par agent
**Copie** : A · SPÉCIALITÉ · « Un rôle par agent » · « Un agent pour les factures, un pour le support, un pour la veille : chacun son métier. »
**Format** : bento 568 × 398 (case 1/4 de la grille L10, nœud 6304:733) · **Largeur** : un peu large (1,43) ; une composition centrée qui respire sur les côtés, pas besoin d'un flux de gauche à droite · **Fond** : le fond de la case (sable), rien d'autre dessous.
**Le lecteur se projette** : il sait à qui confier quoi, comme dans une équipe bien rangée.

## 1. Du bénéfice au concept
1. **Changement** : avant, un seul assistant « à tout faire » à qui il faut tout réexpliquer, ou c'est lui qui se demande qui s'en occupe ; après, chaque tâche a son agent attitré, il suffit de la donner au bon.
2. **Piège du mot-clé (interdit)** : une grille de postes ou d'icônes rangées (la version refusée), un organigramme, des badges « rôle », des carrés dans des carrés.
3. **Moments-preuve possibles** : juste avant, une tâche arrive et on cherche à qui la donner / pendant, on clique sur le bon agent dans l'équipe / juste après, chaque agent est occupé sur une tâche de son métier.
4. **Contraste** : un parmi d'autres (l'agent qui reçoit la tâche s'allume, les autres attendent) ; en second : chacun son métier, lisible par son icône et son nom.
5. **Mécanique et famille** : la constellation avec une sélection (famille « choisir / un parmi d'autres »).
6. **Phrase-concept** : *Objet central* : le disque « Agent Factures », plus grand, à double bordure ronde, au milieu d'une constellation de disques d'agents. *On voit* : dessous, la barre de la tâche « Relancer la facture F-2041 », confiée à l'Agent Factures ; le curseur « Vous » vient de cliquer sur lui. *Le contraste* : un seul agent allumé parmi cinq métiers. *Ça prouve* : chaque tâche a son spécialiste, il suffit de la lui confier.

## 2. Les idées cherchées
| # | Phrase-concept | Mécanique (famille) | Note /22 | Pourquoi |
|---|---|---|---|---|
| 1 | Constellation de disques d'agents ; une tâche à confier dans une barre ; on clique sur le bon, il s'allume | constellation + sélection (un parmi d'autres) | **20** | le moment « à qui je confie ça » ; ronds partout, comme Louis le veut ; aucune branche |
| 2 | Trois pilules décalées : chaque agent (disque + nom + métier) traite une chose de son métier | pilules décalées, une mise en avant (chacun son métier) | **19** | se lit en 3 secondes, très « chacun son poste » ; moment un peu plus statique |
| 3 | Fiche de l'Agent Support (son métier, ses outils) au centre, les autres agents en satellites | carte focus + satellites (zoom sur un) | **17** | riche et concrète, mais plus d'interface ; le « à qui confier » se lit moins vite |
| 4 | Trois colonnes, chacune sous un agent, avec son tas de travail (factures, tickets, articles) | colonnes de tri (désordre → ordre) | 15 | disques posés sur des cartes à colonnes : retombe dans l'interface et les cases ; tassé en 568 |
| 5 | Le courrier du matin part vers le bon agent par des liens | aiguillage par branches | 13 | même mécanique que 04-B juste à côté (0 au critère 10) |
| 6 | Rangée de disques, survol d'un disque, infobulle avec son rôle | survol + infobulle | 14 | proche de la version refaite le 08/12, presque l'image du mot « rôle » (critère 2 à 1) |

**Choix** : n°1, n°2, n°3 · **Recommandée** : **n°1**, parce qu'elle montre exactement ce que le lecteur se projette (« je sais à qui confier quoi ») avec un geste, tout en ronds, sans répéter les branches de 04-B.

Détail des notes (critères 1 à 11) :
- n°1 : 2·2·2·2·2·2·1·2·2·2·1 = 20 (sobriété 1 : la barre et la constellation font deux zones ; largeur 1 : la référence est plus haute que large, adaptée en étalant la constellation).
- n°2 : 2·2·1·2·2·2·2·2·2·1·1 = 19.
- n°3 : 1·2·1·2·2·2·1·2·2·1·1 = 17.

## 3. Plan des 3 variantes
| Variante | Moment-preuve | Contraste | Mécanique | Famille | Objet central | Accent | Curseur |
|---|---|---|---|---|---|---|---|
| A · Confier au bon agent (recommandée) | le clic sur l'agent qui reçoit la tâche | un parmi d'autres | constellation + barre | choisir | disque Agent Factures à double bordure | double bordure + curseur vert | « Vous », vert #22B45E |
| B · Chacun sur sa tâche | trois agents occupés en même temps, chacun dans son métier | chacun son métier, un mis en avant | pilules décalées | classer | pilule Agent Support (disque à ondes) | ondes rondes derrière le disque Support | aucun |
| C · La fiche de l'agent | on ouvre l'agent Support : voilà ce qu'il fait, et seulement ça | un en grand, les autres autour | carte focus + satellites | zoom | carte Agent Support | tag « Actif » | aucun |

---

## 4. Variante A : Confier au bon agent (recommandée)
**Phrase-concept** : voir la marche 6 ci-dessus.
**Référence** : `references/banque-nappe/img/figma-29-05.jpg` « Collaborer au sein d'une équipe » (lien du site d'origine inconnu).
| id | Proportions de la case | Ce qu'on reprend | Ce qu'on adapte à la largeur | Ce qu'on laisse |
|---|---|---|---|---|
| figma-29-05 | 150 × 160 (0,94) | des personnes en ronds éparpillés sur de grands arcs très clairs en haut ; une barre d'action dessous, qui coupe les arcs | notre case est plus large (1,43) : les disques s'étalent sur 5 positions en arc ouvert ; la barre reste centrée, 380 px | les photos de vraies personnes, le « +9 », le bouton « Share », le titre et le texte |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| grands arcs concentriques très pâles, centrés sous la barre | oui : c'est le repère rond léger qui pose l'équipe sans case | 3 arcs de fond | cercles 1 px DA/Trait #D6D0C8 à 55 %, centre (284, 330), rayons 140 / 220 / 300, coupés par la case (des traits, pas des ombres) |
| 8 à 10 ronds-portraits éparpillés, quelques-uns estompés au bord | oui, en DA | 5 agents nets + 2 disques estompés | **disques blancs 6295:411** (R41 : éléments séparés et importants), icône Heroicons en couleur, petit nom dessous |
| un rond un peu plus grand et plus net que les autres | oui : c'est la sélection | l'Agent Factures, choisi | disque 64 px à **double bordure ronde** (R39 : sur l'élément où se passe l'action) |
| la barre blanche en bas, avec avatars, « + » et « Share » | oui : la barre, pas son contenu | la tâche à confier | carte blanche flottante en pilule : pastille plate + texte de la tâche + « Confié à » + tag |
| avatars empilés dans la barre | non : un disque en couleur dans une carte est interdit (R41) | remplacé par le tag gris « Agent Factures » | — |
| bouton « Share » | non : l'action est déjà le clic sur le disque | — | — |

**On enlève** : les photos, le compteur « +9 », le bouton (le geste, c'est le curseur sur le disque). **On ajoute** : le curseur nommé « Vous » (le moment-preuve). Un seul ajout.

**Composition** : point focal (50 %, 32 %) sur le disque Factures · rien en fondu sauf les deux disques du fond à 40 % · tout flotte entier, aucune ombre au bord · profondeur : arcs (fond) → disques → barre → curseur · un seul accent : la double bordure + le curseur vert.

**Fiche de construction** (du fond vers l'avant)
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité / fondu | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | case entière | 568 × 398 | 100 % | fond de la case du bento, gardé ; rien d'autre ; masquer l'ancienne illustration (6304:735-771, 6305:4280-4318) |
| 1 | Arcs | — | centre (284, 330) | rayons 140, 220, 300 | 55 % | cercles 1 px DA/Trait #D6D0C8 (repère rond léger, pas une case) |
| 2 | Disques du fond | sans nom | centres (70, 74) et (498, 74) | 30 px | 40 % | disque blanc 6295:411 réduit, icône cpu-chip grise #9A948E |
| 3 | Disque Veille | « Veille » | centre (110, 150) | 46 px | 100 % | disque blanc 6295:411, icône magnifying-glass **orange #E8833A** 20 px ; nom Inter Tight Medium 11 #707070, 8 px dessous |
| 3 | Disque Planning | « Planning » | centre (190, 82) | 46 px | 100 % | 6295:411, icône calendar-days **rose #E5689E** |
| 3 | Disque Support | « Support » | centre (378, 82) | 46 px | 100 % | 6295:411, icône chat-bubble-left-right **bleu #4FB4F2** |
| 3 | Disque Relances | « Relances » | centre (458, 150) | 46 px | 100 % | 6295:411, icône envelope **ocre #C8892A** |
| 4 | **Disque Factures (objet central)** | « Agent Factures » | centre (284, 128) | 64 px + double bordure ronde (≈ 78 px) | 100 % | 6295:411 agrandi en entier (l'ombre suit), icône receipt-percent **vert #2E9E5B** 26 px ; double bordure ronde comme « Agent choisi » 6304:747 ; nom Inter Tight **SemiBold** 12 #1A1A1A, 14 px dessous |
| 5 | Barre de la tâche | ligne 1 « Relancer la facture F-2041 » ; ligne 2 « Atelier Morel · en retard de 12 jours » | x 94, y 262 | 380 × 62, pilule | 100 % | carte blanche flottante (DA/Ombre · carte flottante) ; à gauche pastille plate 6264:409, icône document-text **grise #333333**, centre (124, 293) ; ligne 1 Medium 13 #1A1A1A, ligne 2 Medium 10,5 #707070 |
| 5 | Dans la barre, à droite | « Confié à » + tag « Agent Factures » | « Confié à » (352, 284) ; tag (352, 290) | tag ≈ 104 × 20 | 100 % | « Confié à » Medium 10 #707070 ; **tag gris rond qui tourne 6264:241** (c'est en cours), texte réécrit |
| 6 | Curseur | « Vous » | pointe au bas-droit du disque Factures (314, 136) | 81 × 46 | 100 % | **curseur nommé 6110:786**, DA/Vert curseur #22B45E |

La barre contient une pastille, deux lignes, un libellé et un tag : ce n'est pas une case dans une case. Aucune tuile carrée, aucun emplacement carré derrière les disques.

**Structure** : `structures/08-12-04-A-A.svg`
**Textes exacts** : Veille · Planning · Support · Relances · Agent Factures · Relancer la facture F-2041 · Atelier Morel · en retard de 12 jours · Confié à · Agent Factures · Vous
**Ce qui est nouveau** : la plus proche de la Section 1 serait une liste d'avatars ; ici pas de liste, une équipe en ronds dans l'espace et une tâche qu'on lui donne. Rien à voir avec la grille refusée (plus aucun carré) ni avec la rangée + branches du 08/12.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend qu'il y a une équipe d'agents qui ont chacun leur métier, et que la facture à relancer va à celui des factures. »

---

## 5. Variante B : Chacun sur sa tâche
**Phrase-concept** : *Objet central* : la pilule de l'Agent Support, plus grande, son disque entouré d'ondes rondes très pâles. *On voit* : au-dessus et en dessous, décalées, les pilules de l'Agent Factures et de l'Agent Veille ; chacune dit son métier et ce sur quoi il travaille en ce moment. *Le contraste* : trois métiers différents en même temps, un mis en avant. *Ça prouve* : chacun a son poste et s'y tient.
**Référence** : `references/banque-nappe/img/figma-32-03.jpg` « Afficher un classement » (lien inconnu).
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-32-03 | 227 × 212 (1,07) | 3 pilules décalées ; celle du milieu plus grande et plus à gauche, son avatar entouré d'anneaux concentriques | les pilules sortent du bord droit dans l'image : chez nous elles s'arrêtent à 40 px du bord (pas d'ombre coupée) ; on gagne la largeur en rallongeant les pilules | le fond sombre, les médailles, le titre et le texte |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| anneaux concentriques autour de l'avatar du milieu | oui : ils le mettent en avant, et c'est rond | ondes derrière le disque Support | 3 cercles 1 px #D6D0C8, centre (150, 199), rayons 52 / 82 / 112, de 64 % à 34 % |
| 3 pilules avatar + nom, décalées | oui : la structure | 3 agents | rangée carte blanche 6110:757 en pilule ; disque 6295:411 au bout gauche |
| médailles (or, argent, bronze) | non : pas de classement chez nous | un **tag gris rond qui tourne** 6264:241 avec ce qu'il traite | à droite dans chaque pilule, à la taille de la pilule (R43) |
| pilules coupées par le bord droit | non : ombre coupée interdite | pilules entières | fin à x 528 |

**On enlève** : les médailles, le fond sombre. **On ajoute** : la deuxième ligne (le métier) et le tag (ce qu'il fait maintenant). Deux ajouts.

**Composition** : point focal (26 %, 50 %) sur le disque Support · pilules du haut et du bas à 85 % · tout entier · profondeur : ondes → pilules → disques · un seul accent : les ondes et la taille de la pilule Support.

**Fiche de construction**
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | case | 568 × 398 | 100 % | fond de case gardé |
| 1 | Ondes | — | centre (150, 199) | rayons 52, 82, 112 | 64 → 34 % | cercles 1 px DA/Trait |
| 2 | Pilule Factures | « Agent Factures » / « Saisit et relance les factures » / tag « F-2041 » | x 232, y 62 | 296 × 54 | 85 % | rangée carte blanche 6110:757 en pilule ; disque 6295:411 38 px, icône receipt-percent **vert #2E9E5B** ; nom Medium 13 #1A1A1A, métier Medium 10,5 #707070 ; tag gris rond qui tourne 6264:241 à x 452 |
| 3 | **Pilule Support (objet central)** | « Agent Support » / « Répond à vos clients » / tag « Ticket 318 » | x 118, y 166 | 410 × 68 | 100 % | même pièce, plus grande ; disque 6295:411 agrandi à 60 px + double bordure ronde, icône chat-bubble-left-right **bleu #4FB4F2** ; nom **SemiBold** 16 ; tag gris rond qui tourne agrandi (R43) à x 408 |
| 2 | Pilule Veille | « Agent Veille » / « Surveille vos concurrents » / tag « Prix du jour » | x 204, y 282 | 324 × 54 | 85 % | même pièce ; disque, icône magnifying-glass **orange #E8833A** ; tag à x 430 |

**Structure** : `structures/08-12-04-A-B.svg`
**Textes exacts** : Agent Factures · Saisit et relance les factures · F-2041 · Agent Support · Répond à vos clients · Ticket 318 · Agent Veille · Surveille vos concurrents · Prix du jour
**Ce qui est nouveau** : pas une liste plate de la Section 1 : des pilules décalées autour d'un disque à ondes, chacune avec un métier différent en cours.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que trois agents travaillent en même temps, chacun sur son métier. »

---

## 6. Variante C : La fiche de l'agent
**Phrase-concept** : *Objet central* : la carte de l'Agent Support (disque, nom, « Son métier » en trois lignes, ses outils). *On voit* : autour, sans lien, les disques des autres agents (Factures, Veille, Planning, Relances) avec leur nom. *Le contraste* : un agent ouvert en grand, son métier précis ; les autres restent à leur place. *Ça prouve* : chaque agent a un rôle clair et limité.
**Référence** : `references/banque-nappe/img/figma-47-01.jpg` « Garder la maîtrise de ses abonnés » (lien inconnu).
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-47-01 | 723 × 556 (1,30) | une carte centrale (avatar rond + nom en haut, bloc d'info, ligne du bas), des ronds blancs posés aux quatre coins | proportions proches : on garde ; la carte est un peu plus haute pour trois lignes de métier | le fond bleu dégradé et sa lueur, la carte arrière, le prix |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| carte blanche centrale : avatar rond, nom, e-mail | oui | Agent Support : disque + nom + « Répond à vos clients » | carte blanche flottante 240 × 250 ; disque 6295:411 44 px, icône bleue |
| bloc « Active Subscription » + prix | oui, sa place | « Son métier » : 3 lignes | pastilles plates grises 6264:409 + texte Medium 11,5 (R41 : détails dans une carte = gris) |
| ligne du bas « You own this subscriber » | oui | « Outils » : 3 pastilles plates grises + tag | tag gris coche 6264:237 « Actif » |
| ronds blancs avec logos aux quatre coins | oui | les 4 autres agents | disques 6295:411 46 px, icône en couleur, nom dessous |
| carte arrière décalée à gauche | non : avec les disques autour, elle ferait doublon | — | — |
| fond bleu et lueur | non : interdit (lueur, fond coloré) | — | — |

**Composition** : point focal (50 %, 48 %) · rien en fondu · tout entier, 40 px de marge · profondeur : disques et carte au même plan, la carte plus grande · un seul accent : le tag « Actif ».

**Fiche de construction**
| Plan | Élément | Contenu exact | Position | Taille | Opacité | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | case | 568 × 398 | 100 % | fond de case gardé |
| 1 | **Carte Agent Support** | « Agent Support » / « Répond à vos clients » | x 164, y 70 | 240 × 250 | 100 % | carte blanche flottante ; disque 6295:411 44 px, icône chat-bubble-left-right **bleu #4FB4F2** ; nom **SemiBold** 15 |
| 1 | Bloc métier | « Son métier » ; « Répond aux e-mails clients » · « Trie les tickets du jour » · « Passe la main pour un litige » | dès y 166 | lignes de 34 px | 100 % | titre Medium 10 #707070 ; pastilles plates 6264:409, icônes grises (envelope, inbox-stack, user) ; texte Medium 11,5 #1A1A1A ; filets #EEE9E3 |
| 1 | Bas de carte | « Outils » + 3 pastilles + tag « Actif » | y 286-306 ; tag à x 320 | — | 100 % | pastilles plates 6264:409 (envelope, chat-bubble-left-right, user-group) grises ; tag gris coche 6264:237 |
| 2 | Disques des agents | « Factures » (vert, receipt-percent) · « Veille » (orange, magnifying-glass) · « Planning » (rose, calendar-days) · « Relances » (ocre, envelope) | centres (96, 96), (472, 96), (96, 284), (472, 284) | 46 px | 100 % | disques blancs 6295:411, icône en couleur ; nom Medium 11 #707070 |

**Structure** : `structures/08-12-04-A-C.svg`
**Textes exacts** : Agent Support · Répond à vos clients · Son métier · Répond aux e-mails clients · Trie les tickets du jour · Passe la main pour un litige · Outils · Actif · Factures · Veille · Planning · Relances
**Ce qui est nouveau** : une carte d'agent (R14) entourée de son équipe en ronds ; la Section 1 n'a pas de fiche d'agent posée ainsi.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que cet agent s'occupe du support, et que les autres ont d'autres métiers. »

---

# 07-A · Intégrations — Vos outils, connectés au même endroit
**Copie** : INTÉGRATIONS · « Tous vos outils, / au même endroit » · « Messagerie, CRM, tableur, agenda, comptabilité : vos agents travaillent là où sont déjà vos données. » · bouton « Voir les intégrations »
**Format** : **1139 × 420** (taille réelle lue dans Figma sur 6304:1128 ; 1140 × 420 annoncé) · **Largeur** : très large (2,71) ; il faut une composition qui occupe toute la largeur sans s'étirer : trois blocs côte à côte, ou une rangée · **Fond** : **aucun** ; l'illustration se pose sur la section (retirer le remplissage sable de 6304:1128, `clipsContent` à faux).
**Le lecteur se projette** : ses applications éparpillées réunies dans un seul espace.

## 1. Du bénéfice au concept
1. **Changement** : avant, il passe d'un outil à l'autre et recopie à la main (le mail du client, puis la fiche dans le CRM, puis le rendez-vous dans l'agenda) ; après, l'agent fait tout le travail directement dans ses outils, d'un seul tenant.
2. **Piège du mot-clé (interdit)** : Nodal au centre et des logos autour reliés par des traits (la version actuelle : des arcs avec de petits ronds), un mur de logos seul, deux éléments reliés.
3. **Moments-preuve possibles** : juste avant, on branche son dernier outil / pendant, l'agent pose le rendez-vous dans l'agenda après avoir répondu au mail et mis à jour la fiche / juste après, les trois outils montrent le même client à jour.
4. **Contraste** : éparpillé → un seul fil (le même client, « Atelier Morel », à jour dans trois outils différents).
5. **Mécanique et famille** : le fil qui traverse (famille « un seul geste à travers plusieurs lieux »).
6. **Phrase-concept** : *Objet central* : trois cartes d'outils côte à côte (Messagerie, CRM, Agenda), traversées par un seul câble qui part de Nodal. *On voit* : dans chacune, la même ligne « Atelier Morel » surlignée : le mail « Répondu », la fiche « Mis à jour », la visite posée dans la semaine, où le curseur « Agent Relances » vient de la placer. *Le contraste* : trois outils séparés, un seul fil de travail. *Ça prouve* : l'agent travaille directement dans vos outils, là où sont vos données.

## 2. Les idées cherchées
| # | Phrase-concept | Mécanique (famille) | Note /22 | Pourquoi |
|---|---|---|---|---|
| 1 | Un travail, trois outils : le même client à jour dans la messagerie, le CRM et l'agenda, un câble les traverse | fil qui traverse (un geste, plusieurs lieux) | **20** | prouve la phrase de la copie (« là où sont déjà vos données ») ; naturel en très large |
| 2 | Mur de tuiles d'applis génériques ; la rangée du milieu branchée à Nodal en couleur ; on branche la dernière (CRM) | mur + gris → couleur | **18** | le plus fidèle au layout L41 (tuiles) ; plus proche du mot-clé « intégrations » |
| 3 | Le panneau Nodal estompé derrière, quatre grandes tuiles d'outils posées devant, réunies dessous | superposition, outils au premier plan | **17** | dit « au même endroit » ; objet central un peu froid |
| 4 | Une seule recherche, des résultats venus de tous les outils | barre + liste (un point d'entrée) | 15 | c'est une recherche, pas l'agent qui travaille ; une liste laisse les côtés vides en 2,7 |
| 5 | Nodal au centre, outils sur des arcs (version actuelle) | centre + arcs | 12 | piège du mot-clé ; objet central pauvre (un rond « N ») ; à refaire selon Louis |
| 6 | Une bande de pastilles d'outils, l'une cochée | rangée de choix | 13 | pastilles proches de tags inventés ; pauvre |

**Choix** : n°1, n°2, n°3 · **Recommandée** : **n°1**, parce qu'elle montre le travail fait **dans** les outils (la promesse de la copie), au lieu d'un schéma de connexion, et qu'elle remplit la largeur naturellement.
Si Louis veut garder l'esprit « tuiles d'applis » du layout L41, c'est la variante B.

Détail des notes : n°1 : 2·2·2·2·2·2·1·2·2·2·1 = 20 (sobriété 1 : trois cartes riches ; largeur 1 : référence à 1,42 étalée sur 2,71) · n°2 : 1·1·2·2·2·1·2·2·2·1·2 = 18 · n°3 : 1·2·1·2·2·1·2·2·2·1·1 = 17.

## 3. Plan des 3 variantes
| Variante | Moment-preuve | Contraste | Mécanique | Famille | Objet central | Accent | Curseur |
|---|---|---|---|---|---|---|---|
| A · Un travail, trois outils (recommandée) | l'agent pose la visite dans l'agenda, après le mail et la fiche | éparpillé → un fil | fil qui traverse | un geste, plusieurs lieux | trois cartes traversées par le fil « Atelier Morel » | segment actif bleu entre Messagerie et CRM | « Agent Relances », orange #DA7D36 |
| B · Le dernier outil branché | on branche le CRM, il passe en couleur | gris → couleur | mur de tuiles | branché / pas branché | rangée du milieu autour de Nodal | segment actif vers le CRM | « Vous », vert #22B45E |
| C · Tout dans Nodal | les outils posés au premier plan de l'espace Nodal | dehors → dedans | superposition | réunir | 4 tuiles devant le panneau | segment actif Tableur → Agenda | aucun |

---

## 4. Variante A : Un travail, trois outils (recommandée)
**Phrase-concept** : voir la marche 6.
**Référence** : `references/banque-nappe/img/figma-34-02.jpg` « Connecter des contrôles à ses outils » (lien inconnu).
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte à la largeur | Ce qu'on laisse |
|---|---|---|---|---|
| figma-34-02 | 263 × 185 (1,42) | trois cartes blanches côte à côte, même taille, chacune avec les icônes de ses outils en haut à gauche et un petit contenu propre (liste, fil de commits, flux) | 2,71 : cartes de 260 × 260 avec 50 px entre elles, et Nodal à gauche, au départ du fil ; ça remplit la largeur sans étirer | les vrais logos (GitHub, GitLab…), le titre et le texte sous l'image |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| 3 cartes blanches de même taille, alignées | oui : la structure | Messagerie · CRM · Agenda | cartes blanches flottantes 260 × 260, y 80, x 200 / 510 / 820 |
| 1 à 3 vrais logos en haut de chaque carte | oui, sans vrais logos | une tuile d'outil générique par carte | **tuile d'icône 6110:778** (logo masqué, icône Heroicons en couleur), 34 px, + nom de l'outil + sous-titre gris |
| carte 1 : liste de tables avec pastilles | oui | les mails de la boîte | 3 lignes : pastilles plates grises 6264:409 ; la ligne « Atelier Morel » surlignée bleu pâle, avec tag |
| carte 2 : fil de commits, une ligne mise en avant | oui | la fiche client | nom du client surligné, 3 lignes libellé / valeur, tag |
| carte 3 : petit flux à nœuds | oui, transformé | la semaine de l'agenda (R13) | 5 colonnes Lun → Ven, barres sable, une barre vert pâle « Visite Morel · 10 h » |
| rien ne relie les cartes | ajout | un câble qui part de Nodal et passe sous les trois cartes | câble droit DA/Câble 1,5 px, y 210, **sous** les cartes et leurs ombres (R26) ; ronds blancs de jointure à cheval sur chaque bord de carte ; **segment actif 6175:443** entre Messagerie et CRM |
| — | ajout | Nodal au départ du fil | pastille de marque 6110:767 (marque Nodal, comme 6304:1184), seule lueur bleue permise, dessous |

**On enlève** : les vrais logos. **On ajoute** : le câble et la pastille Nodal (deux ajouts, c'est la limite).

**Composition** : point focal : le fil « Atelier Morel » qui se lit de gauche à droite (les trois surlignages + la barre de l'agenda) · rien en fondu · tout entier, au moins 40 px du bord (la carte 3 finit à 1080, l'étiquette du curseur vers 1084) · profondeur : câble → cartes → curseur · un seul accent bleu : le segment actif.

**Fiche de construction**
| Plan | Élément | Contenu exact | Position (x, y) | Taille | Opacité | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | — | — | — | **aucun** : retirer le remplissage de 6304:1128 ; masquer l'ancienne illustration (arcs 6304:1130-1133, ronds et centre 6304:1134-1186) |
| 1 | Câble | — | de (132, 210) à (1080, 210) | 1,5 px | 100 % | câble droit 6110:764, DA/Câble #CECBCA ; ronds de jointure blancs 8 px à x 200, 460, 510, 770, 820, sous les cartes |
| 1 | Segment actif | — | de x 460 à 510, y 210 | 50 px | 100 % | câble avec segment actif 6175:443, bleu #4FB4F2 |
| 2 | Nodal | « Nodal » dessous | centre (96, 210) | 68 px | 100 % | pastille de marque 6110:767 (marque N), lueur bleue légère dessous ; « Nodal » Medium 11 #707070 |
| 3 | Carte Messagerie | « Messagerie » / « Boîte de réception » | x 200, y 80 | 260 × 260 | 100 % | carte blanche flottante ; tuile d'icône 6110:778, icône envelope **bleu #4FB4F2** |
| 3 | — ligne surlignée | « Atelier Morel » / « Demande de devis » + tag « Répondu » | x 214, y 152 | 232 × 44 | 100 % | surlignage pastel bleu pâle ; pastille plate 6264:409, icône user grise ; **tag gris coche 6264:237** à x 380 |
| 3 | — autres mails | squelette | y 214, 254 | 2 lignes | 100 % | pastilles plates grises + rangées squelette 6110:781 |
| 3 | — pied | « Devis envoyé ce matin » | (214, 322) | — | 100 % | Medium 10,5 #707070 |
| 3 | Carte CRM | « CRM » / « Fiche client » | x 510, y 80 | 260 × 260 | 100 % | carte blanche flottante ; tuile 6110:778, icône user-group **orange #E8833A** |
| 3 | — fiche | « Atelier Morel » (surligné, SemiBold 13) ; « Étape · Devis envoyé » ; « Dernier échange · aujourd'hui » ; « Montant · 4 860 € » ; tag « Mis à jour » | x 524-756, y 152-326 | lignes de 34 px | 100 % | surlignage bleu pâle ; libellés Medium 10,5 #707070, valeurs Medium 11,5 #1A1A1A alignées à droite ; filets #EEE9E3 ; tag gris coche 6264:237 |
| 3 | Carte Agenda | « Agenda » / « Semaine 50 » | x 820, y 80 | 260 × 260 | 100 % | carte blanche flottante ; tuile 6110:778, icône calendar-days **vert #2E9E5B** |
| 3 | — semaine | Lun · Mar · Mer · Jeu · Ven ; 4 barres sable ; barre « Visite / Morel / 10 h » | colonnes de 48 px dès x 836 ; barre neuve x 932, y 210, 42 × 56 | — | 100 % | calendrier en semaine avec barres (R13) ; barres DA/Squelette #ECE7E1 ; barre neuve vert pâle #E3F2E8, bord vert |
| 4 | Curseur | « Agent Relances » | pointe au bas-droit de la barre neuve (972, 264) | — | 100 % | **curseur nommé 6110:786**, orange #DA7D36 |

**Structure** : `structures/08-12-07-A-A.svg`
**Textes exacts** : Nodal · Messagerie · Boîte de réception · Atelier Morel · Demande de devis · Répondu · Devis envoyé ce matin · CRM · Fiche client · Étape · Devis envoyé · Dernier échange · aujourd'hui · Montant · 4 860 € · Mis à jour · Agenda · Semaine 50 · Lun · Mar · Mer · Jeu · Ven · Visite · Morel · 10 h · Agent Relances
(Le montant est un détail de la fiche, pas un résultat ; on peut l'enlever si Louis ne veut aucun chiffre.)
**Ce qui est nouveau** : la Section 1 montre des logos d'outils reliés à un centre ; ici on voit le **travail fait dans** chaque outil, le même client d'un bout à l'autre.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que l'agent a traité le même client dans la messagerie, le CRM et l'agenda, sans qu'on change d'outil. »

---

## 5. Variante B : Le dernier outil branché
**Phrase-concept** : *Objet central* : la rangée du milieu d'un mur de tuiles d'applis génériques, autour de la pastille Nodal. *On voit* : les tuiles branchées en couleur, reliées à Nodal par un câble sous la rangée ; les rangées du haut et du bas grises et estompées ; le curseur « Vous » vient de brancher le CRM, une pilule dit « CRM connecté ». *Le contraste* : gris → couleur. *Ça prouve* : vos outils rejoignent un seul espace, en un clic.
**Référence** : `references/banque-nappe/img/figma-10-07.jpg` « Connecter des banques » (lien inconnu).
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-10-07 | 152 × 74 (2,05) | un mur de tuiles d'applis en 3 rangées, net au centre, estompé vers les bords et en haut / bas | 2,71 : 9 colonnes au lieu de 7 ; tuiles du milieu plus grandes que celles du haut et du bas (profondeur) | les vrais logos de banques, le fond sombre, le texte « Integrate with… », **les cases carrées derrière les tuiles** (carré dans un carré, refusé le 08/12) |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| 3 rangées de tuiles, l'extérieur dans l'ombre | oui : la structure | rangées haut / bas : outils pas encore branchés | tuiles d'icône 6110:778, 46 px, icône grise #9A948E, 11 à 45 % selon la distance au centre |
| rangée du milieu nette, logos en couleur | oui | les outils branchés | tuiles 6110:778, 60 px, icônes en couleur : Messagerie (envelope, bleu), Agenda (calendar-days, orange), Tableur (table-cells, vert), Compta (calculator, rose), CRM (user-group, ocre) ; nom dessous Medium 11 #707070 |
| emplacements carrés sombres derrière chaque tuile | **non** : carré dans un carré | — | les tuiles se posent directement sur la section |
| texte en surimpression | non : c'est de la copie | — | — |
| — | ajout | Nodal au centre de la rangée | pastille de marque 6110:767, 76 px, lueur bleue dessous |
| — | ajout | le moment : on branche le CRM | curseur nommé 6110:786 « Vous » + pilule blanche à pastille 6245:461 « CRM connecté » |

**Composition** : point focal (82 %, 50 %) sur la tuile CRM · rangées haut et bas en fondu vers les bords · rien coupé · profondeur : câble → tuiles du fond → rangée du milieu → curseur et pilule · un seul accent : le segment actif bleu entre Compta et CRM.

**Fiche de construction**
| Plan | Élément | Contenu | Position | Taille | Opacité | Matériau de la DA |
|---|---|---|---|---|---|---|
| 0 | Fond | — | — | — | — | aucun (remplissage de 6304:1128 retiré, ancienne illustration masquée) |
| 1 | Câble | — | y 210, de x 233 à 905 | 1,5 px | 100 % | câble droit 6110:764 sous les tuiles ; **segment actif 6175:443** de x 793 à 905 |
| 2 | Rangées haut / bas | sans nom | centres x 121 + 112 × n (n = 0 à 8), y 92 et 328 | tuiles 46 px | 11 → 45 % | tuile d'icône 6110:778, icônes grises (chat-bubble-left-right, folder, phone, document-text, envelope, calendar-days…) |
| 3 | Rangée du milieu | Messagerie · Agenda · [Nodal] · Tableur · Compta · CRM ; tuiles des bouts grises à 25-45 % | y 210 | tuiles 60 px | 100 % sauf bouts | tuile 6110:778, une couleur d'icône par outil |
| 3 | Nodal | — | (569, 210) | 76 px | 100 % | pastille de marque 6110:767 |
| 4 | Curseur | « Vous » | bas-droit de la tuile CRM (925, 232) | — | 100 % | **curseur nommé 6110:786**, vert #22B45E |
| 4 | Pilule | « CRM connecté » | x 853, y 276 | ≈ 140 × 30 | 100 % | **pilule blanche à pastille 6245:461** (état posé à côté d'un objet, hors interface) |

**Structure** : `structures/08-12-07-A-B.svg`
**Textes exacts** : Messagerie · Agenda · Tableur · Compta · CRM · Vous · CRM connecté
**Ce qui est nouveau** : la rangée de logos bombés de la DA (6175:437) montre l'éventail ; ici, on voit lesquels sont branchés et le geste de brancher.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que mes outils se branchent à Nodal, et que j'en ajoute un d'un clic. »

---

## 6. Variante C : Tout dans Nodal
**Phrase-concept** : *Objet central* : quatre grandes tuiles d'outils (Messagerie, Tableur, Agenda, Compta) posées devant l'espace Nodal. *On voit* : derrière, le panneau Nodal estompé (sa colonne de menu sable, ses lignes) ; sous les tuiles, un seul tracé arrondi qui les réunit. *Le contraste* : les outils, d'habitude chacun dans sa fenêtre, sont dans le même espace. *Ça prouve* : tout se retrouve au même endroit.
**Référence** : `references/banque-nappe/img/figma-10-02.jpg` « Synchroniser la comptabilité » (lien inconnu).
| id | Proportions | Ce qu'on reprend | Ce qu'on adapte | Ce qu'on laisse |
|---|---|---|---|---|
| figma-10-02 | 175 × 73 (2,40) | un panneau d'appli large et estompé, avec sa colonne d'icônes à gauche et des lignes ; trois grandes tuiles d'applis nettes posées devant, au centre | 2,71 : 4 tuiles au lieu de 3, panneau de 840 de large | les vrais logos (QuickBooks, Xero, Sage), le fond sombre, le texte |

**De l'image à notre illustration**
| Dans la référence | On garde ? | Devient chez nous | Comment le représenter |
|---|---|---|---|
| panneau sombre à lignes, estompé | oui | l'espace Nodal | carte blanche flottante 840 × 300 à 55 % ; colonne de menu à fond propre #EEE7DF à 50 % (R44) avec « Nodal » et 5 pastilles plates grises ; lignes squelette à droite |
| 3 grandes tuiles de logos en couleur | oui, génériques | 4 outils | tuiles d'icône 6110:778 agrandies à 84 px (composant entier), icônes en couleur : envelope bleu, table-cells vert, calendar-days orange, calculator rose ; nom dessous Medium 11,5 #595959 |
| — | ajout | ce qui les réunit | **un seul tracé arrondi** (R42) sous les 4 tuiles, y 300, coins rayon 7 ; segment actif 6175:443 sur la portion Tableur → Agenda |

**Composition** : point focal (50 %, 50 %) · le panneau en fond à 55 % · tout entier · profondeur : panneau → tracé → tuiles · un seul accent : le segment actif.

**Fiche de construction**
| Plan | Élément | Contenu | Position | Taille | Opacité | Matériau |
|---|---|---|---|---|---|---|
| 0 | Fond | — | — | — | — | aucun |
| 1 | Panneau Nodal | « Nodal » ; lignes squelette | x 150, y 60 | 840 × 300 | 55 % | carte blanche flottante ; panneau de menu #EEE7DF à 50 %, 210 px (R44) ; pastilles plates 6264:409 grises ; rangées squelette 6110:781 |
| 2 | Tracé | — | descentes x 400, 520, 640, 760 de y 258 à 300, barre y 300 | 1 px | 100 % | tracé unique DA/Câble #CECBCA, coins arrondis (R42) ; segment actif 6175:443 de x 520 à 640 |
| 3 | Tuiles | Messagerie · Tableur · Agenda · Compta | centres (400 / 520 / 640 / 760, 210) | 84 px | 100 % | tuile d'icône 6110:778, une couleur d'icône par outil |

Le panneau contient le menu, des lignes et, devant, les tuiles : ce n'est pas une case qui ne contient qu'une case.
**Structure** : `structures/08-12-07-A-C.svg`
**Textes exacts** : Nodal · Messagerie · Tableur · Agenda · Compta
**Ce qui est nouveau** : aucune illustration de la Section 1 ne pose des outils devant l'appli elle-même.
**Test des 3 secondes** : « En regardant seulement l'image, on comprend que mes outils sont réunis dans Nodal. »

---

## Contrôle (les 6 variantes)
- Ni la phrase du titre ni l'image du mot : 04-A n'a plus de grille ; 07-A A et C ne sont pas un centre entouré de logos ; 07-A B s'en approche le plus (c'est pourquoi elle n'est pas recommandée).
- Aucun carré dans un carré : 04-A n'a que des disques 6295:411 et des pilules ; 07-A B pose les tuiles sans emplacement derrière ; les cartes de 07-A contiennent toutes plusieurs éléments.
- Aucun violet, un seul bleu (#4FB4F2 ; #01A3E3 seulement dans un tag bleu, qui n'est pas utilisé ici).
- Curseurs : tous en curseur nommé 6110:786.
- Tags : tous dans la section 6264:216 (gris rond qui tourne 6264:241, gris coche 6264:237) ; la pilule « CRM connecté » est la pièce 6245:461. Aucun tag inventé.
- Icônes selon leur place (R41) : disques en couleur pour les agents séparés ; tuiles 6110:778 pour les outils ; pastilles plates grises dans les cartes.
- Liens tout au fond, sous les cartes et leurs ombres (R26) ; un seul tracé arrondi en 07-A C (R42).
- 07-A sans fond, 04-A avec son fond de case ; 40 px de marge partout, aucune ombre coupée.
- Une référence par variante, de la Nappe, ni retirée ni déjà prise pour Nodal : 29-05, 32-03, 47-01 (04-A) ; 34-02, 10-07, 10-02 (07-A).
- Pas d'avatar inventé, pas de vrai logo de marque, pas de chiffre de résultat.

## Après livraison
- Utilisations à noter sur la page « Références · Ruff » pour les références retenues, une fois que Louis a choisi (pas noté ici : rien n'est encore retenu).

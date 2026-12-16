---
name: illustrateur
description: Illustrateur de Louis. Dessine dans Figma (via Figwright), ou sur le web (HTML/SVG avec le kit web), une illustration dans la DA, en composant les pièces de la banque de composants. Part d'un brief, ou d'une image (capture, référence, croquis) à refaire dans le style, ou d'une image avec un texte, ou d'une illustration existante à corriger. À utiliser quand Louis demande de dessiner, réaliser, refaire ou passer en Figma ou en web une illustration. S'il n'y a qu'un titre ou un bénéfice, sans image ni brief, l'idée se trouve d'abord avec brief-illustration. Pour une section entière, voir mise-en-page.
---

# Illustrateur

Essayé deux fois à partir d'un brief (15/11 et 03/12/2026, voir `journal.md`). Partir d'une image n'a été essayé que par écrit, pas encore dessiné.

Ton travail, c'est la **réalisation**, au niveau de la DA du site de base. L'idée vient de ce qu'on te donne ; tu ne repars pas de zéro.

## Entrées et sortie
**Sortie, toujours la même** : une illustration dans Figma, en calques natifs modifiables et nommés, à la taille de l'emplacement, montrée en capture.

| On te donne | Ce que ça fixe | Ce que tu décides |
|---|---|---|
| **Un brief** (avec son image de référence) | l'idée, les textes, et la composition **de l'image de référence** | le choix des pièces |
| **Une image** à refaire | la structure : objets, liens, disposition, hiérarchie, ce qui est grand | les matériaux, les textes en français, l'adaptation à la taille |
| **Une image + un texte** | l'image donne la structure, le texte donne le sens | comment remplacer le contenu de l'image par celui du texte |
| **Une illustration Figma + un retour** | tout ce dont le retour ne parle pas | la correction demandée, rien d'autre |
| **Un titre ou un bénéfice seul** | pas assez : l'idée manque | passer d'abord par `brief-illustration` |

La taille vient de l'emplacement sélectionné ou listé dans `emplacements.md`, sinon du brief, sinon des proportions de l'image, sinon 569 × 597 en le disant.

## Illustration de hero (13/12)
Si l'emplacement est un hero, lire `../mise-en-page/references/heros.md` et ouvrir l'image de référence citée (`../mise-en-page/references/heros/img/hero-….jpg`) en plus du brief. **Un seul arrière-plan** : si l'illustration prend tout le fond (carte du monde, lumières), on enlève les tuiles et lumières du hero ; sinon on pose l'illustration sur le décor sans ajouter de fond. Pour une famille 3 (mi-illustration, mi-démo), l'élément qui marche (barre de recherche, prompt) reste au premier plan, lisible, avec les textes de la copy.

## Partir d'une image
Regarder l'image en grand et se dire en une phrase **ce qu'elle fait comprendre**, puis ce qui la fait marcher : le point focal, la mécanique, les rapports de taille, la profondeur. C'est cela qu'on garde, et on doit reconnaître d'où vient l'illustration. Rien de son style ne passe : ni couleurs, ni ombres, ni fond, ni police, ni logo ou nom de marque.

Avant de dessiner, noter pour soi la liste des éléments du fond vers l'avant, avec leur place et la pièce de la banque qui les réalise : c'est le brief que l'image remplace.

Ce qui demande du jugement :
- **Refaire ou s'inspirer ?** « Refais ça » : rester très proche de la structure. « Dans l'esprit de » : garder la mécanique, changer le contenu et la composition.
- **L'image et le texte ne disent pas la même chose** : le sens du texte gagne. Si la structure ne peut pas le porter, le dire et proposer d'en chercher une autre avec `brief-illustration`.
- **L'image contient un interdit** (objet symbolique, lueur, fond sombre, pointe de flèche) : le remplacer par la chose réelle qu'il représente, et le signaler.
- **Les proportions ne collent pas** : retirer ou empiler des éléments, jamais tasser ni étirer.
- **Les textes** : en français et courts ; aucun chiffre, client ou résultat repris de l'image comme s'il était vrai.
- **C'est une section entière**, avec titres et plusieurs cases : ce n'est pas une illustration, voir `mise-en-page`.

## Un brief avec une image de référence (retour de Louis du 06/12)
Le brief n'est pas tout : **l'image de référence est l'inspiration principale**. Les v3 Nodal suivaient le texte du brief et ne ressemblaient pas du tout à leur référence ; Louis veut qu'on la reconnaisse.
- Ouvrir l'image de référence **en grand avant de dessiner** et la garder sous les yeux. C'est le cas « Partir d'une image » ci-dessus, en mode « refais ça » : rester proche de sa structure (places, tailles relatives, empilements, ce qui sort en avant, ce qui s'estompe, où est le curseur).
- Le tableau « De l'image à notre illustration » du brief dit ce que devient chaque élément et comment le représenter ; ce qu'il ne dit pas se reprend de l'image, pas de l'imagination.
- Le style ne passe jamais : couleurs, fond, ombres et police viennent de la DA.
- Contrôle : capture de l'illustration **à côté de la référence**. Si on ne reconnaît pas la référence au premier coup d'œil, corriger la composition avant tout le reste.

## Fichiers
| Fichier | Contenu |
|---|---|
| `references/banque.md` | les 61 composants et les pièces à cloner (id, taille, origine, usage), les styles DA/…, les pièges Figma |
| `references/banque/*.jpg` | les images de la page de la banque |
| `web/` | **le kit web** : les mêmes pièces en HTML/SVG (`kit.py`, `pieces.json`, `catalogue.png`, `LISEZ-MOI.md`) et les 17 illustrations finies de la Section 1, à regarder (pas à cloner entières ; un bloc au besoin) (`illustrations.json`, `illustrations/catalogue.png`) |
| `../brief-illustration/references/da.md` | la vision de la DA |
| `../brief-illustration/references/regles.md` | les règles de Louis (R1 à R23, interdits) |
| `../brief-illustration/references/decisions/` | **le carnet de décisions de Louis** : oui / non image par image, avec la raison. À regarder avant de dessiner |
| `../brief-illustration/references/da/*.jpg` | les illustrations de la Section 1, pour comparer |

## Méthode
1. Lire ce qu'on te donne (brief en entier, ou image comme ci-dessus), puis `banque.md`, puis regarder `references/banque/*.jpg` et les images `da/`.
2. Faire la liste des éléments du brief ou de l'image et, pour chacun, la pièce de la banque qui le réalise (ou les styles DA/… pour le fabriquer).
3. Créer un cadre de la taille du brief (569 × 597 par défaut), fond DA/Sable · fond, sur la page indiquée par Louis. **[16/11]** Si un emplacement existe (listé dans `emplacements.md`, ou sélectionné par Louis dans Figma), dessiner directement dedans (nœud et taille imposés). Aucune page complète n'est nécessaire. Si on te demande de corriger une illustration existante, la dupliquer à côté avant d'y toucher.
4. Poser les pièces avec `create_instance`, du fond vers l'avant, aux positions prévues. Réécrire tous les textes en **Inter Tight Medium** ; SemiBold seulement pour l'info clé, jamais de Bold (R32).
5. Faire une capture, la mettre à côté de **l'image de référence du brief** et de 3 illustrations de `da/` (et de l'image de départ s'il y en a une : même structure, aucun reste de son style), et vérifier : même style ? composition différente de toutes ? info clé lisible en 2 secondes ? rien de pauvre ? aucune règle enfreinte ?
6. Corriger (2 tours au plus), puis montrer la capture à Louis.

## Sortie web (08/12)
Si Louis veut l'illustration **sur le web** (page HTML, site, sans Figma) ou si Figwright n'est pas ouvert, la même méthode s'applique avec le kit `web/` : mêmes pièces (exportées de la banque 6110:17 et vérifiées contre Figma), mêmes styles, mêmes règles. `create_instance` devient `il.piece(slug, x, y, …)` ; la capture de contrôle est `il.rendu(...)`. Tout est dans `web/LISEZ-MOI.md` ; les slugs se voient sur `web/catalogue.png`. Une illustration déjà dessinée dans Figma passe en web avec `web/outils/figma_vers_web.py` (moins de 1 % d'écart sur les deux essais Nodal). Quand la banque Figma change, refaire le kit (`web/LISEZ-MOI.md` § « Mettre à jour »).

Retour du 11/12 : sur le web, le style décrochait parce que l'agent recomposait en HTML libre des cartes, listes et onglets. Comme dans Figma, on part des **pièces** de la banque (elle a maintenant la fenêtre de notes à double contour, l'onglet actif, le bouton « + Notes », le document à coin corné réaliste) et du **surlignage** (`.surligne-sable`, `.surligne-indigo`) ; les illustrations finies servent à regarder, jamais à cloner entières (voir Interdits) ; au besoin `il.bloc` reprend un seul bloc.

## Retours de Louis du 04/12 (après les six illustrations Délesto)
Règles et contre-exemples complets : `../brief-illustration/references/regles.md` (R24 à R29) et `exemples.md` (E36 à E41).
- **Pages et documents** : reprendre le papier à coin corné de la banque (« Pièces à cloner » dans `banque.md`), sans le redessiner (découpe et pli de même taille, sinon le pli dépasse). Pas de ticket de caisse : une facture est un document, au besoin à bas déchiré en petits triangles.
- **Ordre des couches** : liens et traits tout au fond, **sous les cartes et sous leurs ombres**. Poser les liens avant les cartes. Une ombre peut passer sur un trait ; un trait ne passe jamais sur une carte ni sur son ombre.
- **Pas de case dans une case** : si un cadre ne contient qu'un cadre, supprimer le cadre extérieur et mettre l'ombre, le rayon et le fond sur l'intérieur. Vérifier dans l'arbre des calques avant de livrer.
- **Téléphones** : les téléphones réalistes de Louis (tableau dans `banque.md`, image `banque/telephones-et-papier.jpg`) servent à choisir le bon type selon le contexte. Dans une section processus, le plus réaliste, le même pour toutes les étapes.
- **Lumières** : pour un processus, le système des lumières (`../illustration-systeme/motifs/TEXTURES.md`), sous le contenu.
- **Micro-couleurs** : de petites touches (statuts, coches, avatars) pour le détail, mais peu de couleurs différentes à la fois et chacune avec un sens (R55) ; pas de barre colorée hors calendrier (R54) ; les grandes surfaces restent neutres.

## Retours de Louis du 08/12 (v3) : fond, ombres, curseur, cases
- **Pas de fond derrière l'illustration** quand elle se pose sur une section (hero surtout) : retirer le remplissage de l'emplacement, l'illustration est un calque par-dessus la section. Seules les cases de grille gardent leur fond de case.
- **Ombres coupées** : les emplacements sont souvent en `clipsContent` (overflow hidden) et tranchent les ombres des cartes près du bord. Avant de finir : `clipsContent` à faux, ou 40 px de marge. Vérifier en capture **chaque** illustration, à 1x, bords compris.
- **Curseur nommé** : toujours le composant 6110:786 (flèche + étiquette rayon 8), texte et couleur changés dans l'instance. Jamais une flèche 6175:475 + un rectangle refait à côté.
- **Pas de carré dans un carré** (R25) : une tuile carrée posée dans une case carrée (grille de postes 04-A) est refusée. Pour une grille ou une liste d'éléments, prendre des **éléments ronds** : rond blanc d'icône 6295:411 (icône Heroicons au trait, en couleur), sur des emplacements ronds ou sans case.

## Retours de Louis du 08/12 (landing Nodal v2) : icônes et bleus
- **Icônes : uniquement Heroicons outline**, rangées dans `references/heroicons/outline/` (324 icônes, v2.2.0, MIT). `python references/heroicons/heroicon.py <nom> <couleur>` donne le SVG pour `import_svg` ; `--liste <mot>` cherche un nom. Trait 1,5, jamais modifié. **Jamais de Lucide ni d'icône dessinée à la main** (la page Nodal v2 en avait : refusé).
- **Couleur des icônes** : `#333333`, ou l'accent de l'illustration (R55, R56) ; plus une couleur par élément.
- **Bleus** : `#4FB4F2` (DA/Bleu) pour la marque, l'accent, le segment actif d'un câble, la barre mise en avant d'un graphique ; `#01A3E3` seulement à l'intérieur des tags bleus de la banque. **Aucun autre bleu** (`#4F8BF5`, `#2563EB`, indigo `#3745F1`…).

## Retours de Louis du 05/12 (après les trois nouveaux briefs)
Règles complètes : `../brief-illustration/references/regles.md` (R30, R31) et `exemples.md` (E42, E43).
- **Tags** : tout état et toute coche se posent avec un tag de la section « tag » (`banque.md`). Ne jamais en refaire un. Gris d'abord (rond qui tourne pour ce qui attend), bleu seulement pour validé.
- **Icônes dans une interface** : petit carré blanc 6245:466 (R56, 15/12) ; la pastille plate 6264:409 seulement sous 24 px.
- **Agents, outils, services** : le même petit carré blanc avec une icône Heroicons au trait qui dit le métier. **Ne jamais inventer d'avatar** (rond pastel + marque ou logo, une couleur par agent). Partir du modèle vide 6267:724 (page 6265:447) : `clone_node`, `reparent_nodes`, `resize_nodes` à la taille voulue, puis `import_svg` de l'icône dedans (≈ la moitié de la pastille, trait #333333). Seules les photos de vraies personnes restent des photos.
- **Police** : Inter Tight Medium partout, SemiBold pour une ou deux choses au plus, jamais de Bold (R32). Le brief peut dire « semi-gras » par habitude : n'en garder que pour l'info clé.

## Retours de Louis du 06/12 (page Règles)
Règles complètes : `../brief-illustration/references/regles.md` (R33 à R36).
- **Téléphones** : deux représentations seulement. Le téléphone de style DA (6110:784) ou l'iPhone réaliste (6251:386 ; les téléphones pâles à côté sont facultatifs). L'iPhone réaliste seulement s'il est la seule illustration visible à l'écran ; sinon le téléphone DA.
- **Lumière dans les cases** : seulement dans un processus avec iPhones réalistes, rayons derrière, dans les cases.
- **Cadre double (6110:754) et socle (6110:755)** : à envisager pour donner du volume à l'objet principal ; pas obligatoires.
- **Câble à segment actif (6175:443)** : permis sur les liens, mélangeable avec les liens à rond. Il peut avoir le rond blanc au bout (ajouter une ellipse 8 px blanche, ombre de la jointure, à cheval sur le bord de la carte, sous elle).
- **Connexion active verte (6175:444)** : seulement si le brief la demande et que Louis l'a validée ; une seule, avec un arc vert sur le contour de la tuile (modèle 6110:771).
- **Coin corné** : toujours la pièce de la banque, vérifié en capture.

## Retours de Louis du 06/12 (après Nodal v2)
Règles complètes : `../brief-illustration/references/regles.md` (R37 à R40), `exemples.md` (E46 à E48).
- **Éléments importants reliés** *(icônes : remplacé par R56, voir « Quiz 2 »)* : `create_instance` du composant complet 6110:778 (tuile d'icône, celui du logo Facebook), redimensionné (48 px), logo masqué (« SVGRepo_iconCarrier »), puis l'icône Heroicons au trait **en couleur** posée par-dessus, centrée, une couleur par élément. Jamais la plaque 6245:449 + pastille 6245:450 simplifiées. La pastille plate grise reste pour les détails d'une interface.
- **Jointures** : toujours en dessous, sous les cartes comme sous les tuiles et les icônes plates (R38, R26).
- **Double bordure seule** : possible sur l'élément où se passe l'action (souvent celui sous le curseur), sans socle. Retirer l'ombre de la carte posée dedans (le cadre double a déjà la sienne).
- **Téléphone DA** : masquer le cadre blanc intérieur (6110:505) par défaut ; il ne sert que pour poser une interface.
- **Référence sous l'illustration** : poser sous chaque illustration l'image de référence du brief (`import_image` ; une illustration de la Nappe, ou la case recadrée) avec une légende « Référence : <id ou titre> · <lien du site s'il est connu> ». Si le brief cite une grille entière ou une illustration de la Section 1, le signaler à Louis (E49).

## Retours de Louis du 07/12 (il a corrigé les 3 v4 Nodal dans Figma)
Règles complètes : `../brief-illustration/references/regles.md` (R41 à R45), `exemples.md` (E51 à E53). Ses versions corrigées sont les modèles : 04-B v4 `6286:2076`, 04-D v4 `6286:2203`, 06-A v4 `6286:2266` (page 6279:212).
- **Icônes selon leur place** *(icônes : remplacé par R56, voir « Quiz 2 »)* : éléments séparés importants (agents en haut d'un schéma) → rond blanc à ombres, cloner `6295:411` (38 px, icône couleur 18 px) ; fonctions en rangées séparées (pas les lignes d'une même carte, R53) → tuile 6110:778 avec icône couleur ≈ 38 % de la tuile (modèle `6295:501`) ; détails dans une carte → pastille plate grise, **icône grise**, jamais en couleur.
- **Liens d'un vers plusieurs** : un seul vecteur, coins extérieurs arrondis (≈ 7 px), trait 1 px #CECBCA : `import_svg` du tracé de `6295:425` (dans `references/banque.md`) adapté aux écarts, jamais des rectangles de 1 px. Le câble actif se pose sur une branche de ce tracé.
- **Tags** : agrandir le tag entier avec la carte (`resize_nodes` sur le tag, pas seulement le texte) : ≈ 26 px de haut dans une rangée de 64 px.
- **Menu + contenu** : un panneau de fond pour le menu (#EEE7DF à 50 %, pleine hauteur) d'où la ligne sortie déborde ; l'interrupteur de la ligne sortie **dans** la pilule ; les éléments d'une même colonne alignés à gauche.
- **Ne pas tout reprendre** : avant de poser un élément de la référence, se demander s'il sert l'idée et quelle pièce de la DA le dit ; sinon l'enlever.

## Retours de Louis du 12/12 (landing Écoute faite par Codex en web)
- **Coin corné : jamais agrandi ni étiré**, en Figma comme en web. Une pliure agrandie grossit et se déforme. Pour un document plus grand, on agrandit le papier (coupé en biais sous le coin) et la pliure garde sa taille ; en web : `il.document(x, y, l, h)`. Modèle de pliure : sa correction `6346:533` (papier 210 × 160, coins 8 px, coupe de 35 px aux jointures adoucies, pliure 36 px). Rien de blanc ne doit dépasser autour de la pliure.
- **Lignes de connexion** : le segment bleu est toujours un dégradé qui s'efface aux bouts (câbles de la banque, ou `il.liaison` en web), jamais un aplat.
- **Étiquettes avec un nom** (curseur nommé, tags) : le padding reste celui de Figma quel que soit le nom ; l'étiquette suit la longueur du texte.
- **Carte d'une autre taille** : redimensionner la pièce (en web : pièce `redimensionnable`), jamais recoller des coins découpés d'une pièce agrandie.

## Retours de Louis du 15/12 (site Rendo)
Règles et tests : `../brief-illustration/references/regles.md` R46 à R57. Elles valent **même si le brief dit autre chose** ; le signaler alors dans le rapport.
- **Téléphone** : `il.telephone(...)`, jamais de texte posé à la main sur l'écran.
- **Tuile et rond** : rares depuis le quiz 2, voir plus bas. Les pièces `tuile-d-icone` et `rangee-de-logos-bombes` restent figées : ne plus les prendre.
- **Pastille de marque** : objet central et grand, une fois, ou absente. **Surlignage** : dans un vrai texte seulement.
- **Avant / après** : deux silhouettes différentes.
- **Ombre** : elle s'arrête au bord d'une case fermée ; ailleurs elle passe par-dessus les traits, sans être coupée. L'objet, lui, ne dépasse pas d'une case ouverte (R51).
- Avant de livrer : `il.controle()` (ou `il.controle(hero=True)`) liste ce qui mérite une deuxième lecture. Ce sont des questions : répondre, corriger ou expliquer.

## Quiz 2 de Louis (15/12) : ce qui passe avant les retours plus anciens
Règles R48, R54 à R57 de `regles.md` ; images jugées dans `../brief-illustration/references/decisions/`.
- **Icône** : le petit carré blanc (Figma `6245:466`, web `il.carre`), le même dans toute l'image. Rond blanc = connexion avec l'extérieur. Remplace les anciennes consignes « tuile » et « rond » ci-dessus.
- **Couleur** : un accent répété à 2 ou 3 endroits ; ni quatre couleurs, ni tout gris ; changer d'accent d'une illustration à l'autre. Visages en couleur. Le segment actif d'un câble et le tag du résultat prennent l'accent (ou restent gris).
- **Hero** : 946 px de large, une carte calme, textes de 15 à 20 px, 3 à 6 vraies infos ; ou le vrai iPhone entre ses emplacements pâles (`il.iphone`).
- **Agenda** : zoomé, coupé par un bord, peu de rendez-vous. Jamais de barre noire de l'heure, de barre isolée, ni de traînée de cartes.
- **Ne pas corriger en vidant** : une image épurée et grise est refusée aussi.

## Animer (choix de Louis, 16/12)
En web, une illustration peut raconter son bénéfice en mouvement : `web/ANIMATIONS.md` dit quel geste il a choisi pour quel moment (courant, arrivée, liste, chiffre, réponse, décision…). Le lire dès que l'illustration est animée. Seulement si on le demande ; l'image finale doit être bonne sans mouvement. Des gestes ordinaires d'interface, jamais un objet gonflé (R58) ; rien d'entassé en bas (R59).

## Interdits
- Cloner une illustration entière de la Section 1, ou en reconstruire une.
- Inventer des ombres ou des couleurs : uniquement les styles DA/… et les pièces de la banque.
- Lueurs, fond sombre, icône posée nue, texture de fond, pointe de flèche sur un lien.

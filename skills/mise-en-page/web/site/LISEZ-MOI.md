# Système web : de vraies pages (12/12)

Retour de Louis sur la landing Écoute faite en collant les exports Figma : « comme si c'était juste un export Figma dégueulasse ». Rien n'était pensé pour le web : tout en position absolue, largeur figée, `zoom` pour le mobile, vingt boutons, traits qui s'arrêtent, doubles bordures, FAQ qui ne ressemble pas, pied collé au noir, aucune animation.

Ce dossier est la base pour livrer une **vraie page web** dans la DA (famille R de la banque de sections). Les fiches Figma restent la référence visuelle (`../sections/<code>.png`) ; on reprend leur DA, pas leurs coordonnées.

## Fichiers
| Fichier | Rôle |
|---|---|
| `site_web.py` | composer une page (sections prêtes, règles tenues par le code, captures) |
| `site.css` | le système : variables de la DA, cadre et rails, séparateurs, typo, boutons, sections, pied, animations, responsive |
| `site.js` | menu mobile, lien actif, apparitions au défilement, FAQ animée, illustrations à l'échelle de leur case |
| `assets/` | tuiles bleues et lumières du hero (R2) et de l'appel final (R8) |

## Composer
```python
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/mise-en-page/web/site')); import site_web as site
s = site.Site('Écoute', cta=('Essayer la démo', '#appel'))       # L'appel principal, un seul pour la page
s.nav([('Produit', '#produit'), ('Exemples', '#exemples'), ('FAQ', '#faq')], lien_discret=('Se connecter', '#'))
s.hero(badge='…', titre='…', texte='…', secondaire=('Voir les exemples', '#exemples'), illustration=illu)   # kit.Illu
s.separateur('bande')                                             # là où la DA montre une bande hachurée
s.bento('exemples', surtitre='…', titre='…', texte='…', cases=[dict(icone='inbox', etiquette='Collecte', titre='…', texte='…', illustration=illu)])
s.cartes('produit', surtitre='…', titre='…', cartes=[dict(titre='…', texte='…')] * 3)
s.faq('faq', titre='…', texte='…', questions=[('…', '…')], contact='…', contact_bouton=('Écrire à l’équipe', 'mailto:…'), avatars=site.avatars())
s.appel(surtitre='…', titre='…', texte='…', secondaire=('Lire la FAQ', '#faq'))   # secondaire blanc
s.pied(titre='…', description='…', colonnes={'Produit': [('…', '#')]}, mentions=[('Mentions légales', '#')], copyright='© 2026 …',
       statut='…', lettre=('La lettre du mardi', '…'))
s.ecrire('sortie/index.html')              # un seul fichier : polices, images, illustrations, CSS et JS intégrés
s.captures('sortie/captures')              # 1440, 900, 390 (Playwright), signale tout débordement en largeur
```
Une section qui n'existe pas encore : `s.html(fragment)` avec les classes du système (`.section`, `.c`, `.entete`, `.h2`, `.btn`…), en flux normal. Si elle doit resservir, l'ajouter comme méthode de `site_web.py` avec son CSS.

## Les règles (tenues par le code, à garder en écrivant du neuf)
1. **Flux normal.** Flex et grid ; jamais `position:absolute` pour placer du contenu. L'absolu ne sert qu'aux décors (tuiles, lumières, jointures) et à l'intérieur des illustrations du kit.
2. **Responsive de 320 à 1440.** Typo en `clamp()`, grilles qui passent à une colonne (bento et cartes sous 760 px, pied en 2 puis 1 colonne), menu burger sous 1000 px. Une grande illustration ne descend pas sous son échelle mini sur téléphone : elle est recadrée sur son foyer (`hero(..., echelle_mini=.6, foyer=x)`), ses textes restent lisibles. Contrôle aux trois largeurs à chaque livraison.
3. **Un seul appel principal**, le même texte partout (nav, hero, appel final : 2 à 4 fois). Toute autre action est un bouton secondaire (un au plus par section, jamais deux fois le même) ou un lien. `Site` refuse un deuxième appel principal ; `verifier()` signale le reste.
4. **Les traits (modèle botwise.framer.website).** Rails pleins continus sur toute la page claire. Tout trait horizontal est **plein**, **d'un bord à l'autre de la fenêtre** (plus de tirets depuis le 13/12, sauf dans le pied). Les traits intérieurs (colonnes, lignes de liste) sont pleins et vont d'un trait horizontal à l'autre. Une grille est encadrée de deux bandes hachurées de 15 px. Jointures de 8 px aux croisements des colonnes avec les bandes, et sur les rails sous la bande du bas. Jamais deux bordures collées.
5. **FAQ (R7)** : en-tête centré, ligne, colonne de 920 px avec ses deux traits verticaux jusqu'à la ligne de fin ; questions en `<details>`, une ouverte à la fois, la question ouverte sur fond blanc, chevron bleu, rangée de contact en bas (un bouton secondaire, pas d'appel principal).
6. **Pied (R9)** : un vide de la hauteur d'une section avant le pied sombre (les rails continuent dedans) ; rails sombres, traits intérieurs en tirets, la ligne du bas va d'un rail à l'autre. Pas d'appel principal dans le pied.
7. **Animations sobres** : titres h1/h2 lettre par lettre (flou 10 px → net, 10 px plus bas, 18 ms entre lettres), blocs en fondu + glissement de 16 px + flou 6 px, chevron des boutons qui sort à droite pendant qu'une copie entre par la gauche, fond du bouton principal qui passe au bleu ; à l'origine : glissement de 18 px à l'entrée à l'écran (décalée de 90 ms entre voisins), boutons qui se soulèvent, flèche qui avance, FAQ qui se déplie. Tout est coupé si l'utilisateur a réduit les animations, et tout reste visible sans JS.
8. **Accessibilité et texte** : un seul `h1`, des `h2` par section, `h3` dans les cartes ; liens et boutons au clavier (focus bleu) ; espaces insécables du français posés automatiquement (avant : ; ? ! », après «).
9. **Illustrations** : celles du kit (`kit.Illu`) se posent telles quelles dans une case à leur proportion et sont mises à l'échelle de la case (jamais recadrées en desktop, jamais déformées).


## Retour de Louis du 12/12 (2e tour) : « ça ne ressemble pas au Figma »
La v1 avait été réécrite à l'œil : boutons de 46 px au lieu de 47, nav de 72 au lieu de 87, rails continus partout, jointures cerclées partout, pied sans son bas, ombres d'illustrations coupées, bandes inventées. **Règle : chaque composant reprend les valeurs de l'export de sa fiche** (`../sections/<code>.html`, exact au pixel), jamais une estimation. La v2 est faite ainsi :
- **Nav (R1)** : 87 px posée sur le haut du hero, rails, trait plein en bas sur toute la page, « Se connecter » en bouton sable, appel principal sans icône, lien actif bleu souligné de 1,6 px.
- **Hero (R2)** : badge à 87 px, h1 48 px à 28 px dessous, boutons à 47 px ; décor (tuiles, lumières) de 713 px **entre les rails, et les rails s'arrêtent là** ; trait plein sous le décor ; illustration à cheval ; trait plein en fin de section. Appel principal avec la flèche.
- **Grilles (L10)** : bande hachurée en haut et en bas (traits pleins entre les rails, tirets 4/4 qui s'effacent sur 96 px au-delà, hachures « \ » fines), traits intérieurs simples, **jointure blanche de 8 px seulement là où un trait intérieur touche une bande** ; texte des cases à 40 px du bord ; illustrations dont l'ombre déborde (aucun `overflow:hidden`).
- **FAQ (R7)** : rails sur toute la section, trait entre les rails sous l'en-tête, colonne de 946 px, lignes de 75 px, question ouverte sur blanc avec un trait doux sous la question, chevron bleu bas → haut, rangée de contact de 95 px (4 portraits de la fiche, phrase, secondaire sable + appel principal), trait plein de fin.
- **Appel final (R8)** : boîte #F3F0ED de 505 px d'un rail à l'autre, traits haut et bas, tuiles et lumières, titre 54 px, texte clair, secondaire **blanc** + appel principal à chevron.
- **Pied (R9)** : 120 px de vide avant ; rails #333 sur toute la hauteur ; titre 40 px et lettre ; grille 372 / 256 / 256 / 256 en tirets 5/5 (dessus, colonnes, sous les titres de colonnes) ; lien actif blanc avec barre bleue ; appel principal blanc à lueur sous la marque ; bande légale pleine de 93 px d'un rail à l'autre avec séparateurs ; **52 px de fond sombre en dessous**.
- **Entre deux sections** : 120 px de vide, comme `page.espace()` ; chaque section porte ses propres traits (pas de trait automatique).

## Relevé du site de base en ligne (botwise.framer.website, 12/12, 3e tour)
Louis veut un rendu « aussi propre que le site ». Relevé au DOM et au pixel (Playwright) puis reporté dans le système :
- **Traits horizontaux** : tous pleins, #D6D0C8 (plus de tirets depuis le 13/12), sur toute la largeur de la fenêtre (0 → 1440), jamais arrêtés aux rails. Classe `.trait` (l'ancienne `.trait-plein` est gardée comme alias).
- **Rails** : #D6D0C8 plein, continus de la nav au pied (`.page::before`) ; le décor du hero n'a plus ses propres rails.
- **Bande** (« In-Section » du site) : 15 px, traits pleins en haut et en bas d'un bord à l'autre, hachures « \ » fines (10 % d'encre) seulement entre les rails.
- **Jointures** (« Variant 1 » du site) : 8 × 8, blanc, mêmes 4 ombres grises ; au croisement des colonnes avec les bandes (haut et bas), et sur les deux rails juste sous la bande du bas.
- **Boutons** : 47 px, padding 12/16 (12/13/12/18 avec icône), Inter 500 15 px −0,3 px ; icône chevron plein 22 px. Survol : principal #1A1A1A → bleu, reflet intérieur qui s'éteint ; secondaire #EEEAE6 avec trait #D6D0C8 → #E5E1DC ; l'icône sort à droite et sa copie entre par la gauche (`.btn__icone`, deux SVG).
- **Apparitions** : les titres arrivent lettre par lettre (opacité 0, translateY 10 px, blur 10 px → net) ; `site.js` découpe h1/h2 en `.mot > .l`, garde `aria-label`, ne coupe jamais un mot. Coupé si animations réduites.
- **Barre de navigation (Botwise + retour de Louis)** : 87 px, fond sable plein, rails dedans, trait en bas. Logo à 20 px du rail, liens **juste après le logo** (40 px, pas centrés), boutons à droite à 20 px du rail. Liens Inter 500 15 px dans une boîte de 35 px (6 px de chaque côté, 8 px entre eux). **Survol et lien actif : texte bleu + barre bleue de 2 px arrondie en bas** (demande de Louis ; sur Botwise le survol ne fait que bleuir). Boutons : secondaire sable à trait (« Join Waitlist ») + principal noir (« Contact Us ») ; **au survol ils foncent** (#E2DDD7, #000) au lieu de passer au bleu. La barre se cache quand on descend (après 120 px) et revient dès qu'on remonte ou qu'on tabule dedans.
- **Deux formes de barre de navigation**, au choix par `s.nav(liens, lien_discret, forme=...)` :
  - `forme='souligne'` (par défaut, Botwise) : liens à gauche après le logo, survol et lien actif en bleu avec une barre de 2 px dessous.
  - `forme='pastille'` (Figma « Règles de design », nœud 6360:4827, landing Nodal) : liens dans une gélule sable au centre (#F4F2EF, trait #F0ECE9, rayon 41, 53 px, 6 px autour), liens 8 / 16 px avec 5 px entre eux (37 px de texte à texte), **pastille blanche** de 39 px (ombres 0 2 2 rgba(0,0,0,.10) + 0 1 1 rgba(0,0,0,.05)) sous le lien actif. Au survol (et au clavier), la pastille **glisse** sous le lien visé en 0,45 s puis revient au lien de la section lue ; en haut de page elle est sous le premier lien. Logo à 47 px du rail, boutons à 31 px, « Se connecter » #EFEBE7 trait #EBE5E0. Sans JS, le lien actif porte la pastille lui-même. Sous 1000 px : menu burger normal, sans gélule.
  - Choisir `pastille` pour une marque produit / SaaS sobre, 3 à 5 liens courts ; `souligne` quand il y a plus de texte dans les liens ou pour coller au site Botwise.
- **FAQ / appel** : trait plein pleine largeur sous l'en-tête et en fin de FAQ ; traits pleins pleine largeur au-dessus et au-dessous de la boîte d'appel.

## Composant : fenêtre de navigateur (`site.Fenetre`)
Source : Figma « Règles de design », nœud 6360:4795 (« Fenêtre de site (6075:389) », 754 × 435). Sert à montrer une vidéo, une capture, une illustration du kit ou du HTML dans un faux navigateur (hero, case de bento, section libre).
```python
f = site.Fenetre('demo.mp4', titre='Nodal', largeur=754, hauteur=520)   # ou .png/.jpg/.webp/.svg, un kit.Illu, ou '<div>…</div>'
s.hero(titre, texte, illustration=f)          # dans le hero : suit la largeur, jamais recadrée
s.html(f.html(largeur_max=900))               # ailleurs, version libre (hauteur fixe) ; f.html(proportion=True) pour garder le ratio
```
- **La hauteur (et la largeur) ne changent que l'écran et les contours.** L'onglet (188,6 px, à 76,5 px du bord, haut à 7,25 px), les trois points (10,37 px, 7,25 px entre eux, #FA4141 / #F5AA14 / #0CA26D) et le titre (Inter 500 13 px #262626, à 88 px) gardent leur taille et leur place.
- Fond : #F6F3F1 + grain, trait #D6D0C8, le tout à 50 %, rayons 17,14 en haut et 25,06 en bas. Contour corps + onglet d'une seule pièce (#DAD5CD, 1,24 px, corps à 40,4 px du haut, 5,3 / 6,2 / 6 px des bords, rayon 21,1 ; onglet rayon 8,57 avec congés de raccord) : tracé en SVG par `chemin_fenetre(w, h)` et redessiné par `site.js` à la taille réelle.
- Écran : 11 px des bords, 46 px du haut, rayon 15,83, trait #DEDAD3. Vidéo en boucle, muette, `playsinline` (`affiche=` pour l'image d'attente) ; image en `cover` (`cadrage='contain'` sinon) ; une illustration du kit y est mise à l'échelle et centrée.
- Taille mini 320 × 120. Sur téléphone (hero) la fenêtre suit la largeur avec son ratio, l'onglet reste à taille réelle.
- Page d'essai : `python essai_fenetre.py sortie.html` (curseurs hauteur / largeur, titre, choix d'une image ou d'une vidéo à soi ; la ligne Python correspondante s'affiche dessous).

## Composant : réservation d'un appel (`site.Reservation`, 13/12)
Hero famille 2 (`../../references/heros.md`) : la page sert à réserver, on montre le calendrier et il marche.
```python
resa = site.Reservation(qui='Camille', role='Équipe Nodal', titre='Démo Nodal', duree='30 min', lieu='Visio, lien envoyé par e-mail',
                        points=['…', '…', '…'], portrait=site.avatars(1)[0], action=None)   # action = URL de réservation du client
s.hero(titre, texte, badge='…', illustration=resa, boutons=False)   # ou s.html(resa.html()) dans une section
```
- Carte blanche rayon 20, trait #EBE5E0 ; 3 colonnes : qui (sable) · mois · créneaux. Jours ouvrés dans les `semaines` à venir, fériés fixes français exclus, jour choisi en pastille noire, créneau choisi en bleu, créneaux qui arrivent en cascade.
- Parcours : jour → créneau → « Continuer » → nom + e-mail pro → « C'est réservé » + récapitulatif → « Changer de créneau ». Rien n'est envoyé : sans `action`, c'est une démo locale (le dire au client) ; avec `action`, on part vers son outil avec `date` et `heure`.
- Sous 900 px : « qui » passe en bandeau ; sous 600 px : une colonne, créneaux en grille de 3.

## Avant / après (L24) et étapes à onglets (L20), 15/12
```python
s.avant_apres('journee', 'Titre', surtitre='…', texte='…',
    avant=dict(etiquette='Sans Rendo', titre='…', texte='…', illustration=a),                    # 570 × 395
    apres=dict(etiquette='Avec Rendo', icone='check-circle', titre='…', texte='…', illustration=b),
    lumieres=True, etiquettes=True)      # deux outils, pas des obligations ; pas de lueur sans étiquettes, lumieres=False si les côtés ne s'opposent pas (R50)
s.etapes('mise-en-route', 'Titre', [dict(icone='link', onglet='Brancher', titre='…', texte='…', illustration=None), …], illustration=il, auto=6, barre='bas')   # auto : avance seul, la barre se remplit ('bas', 'fond', 'icone') ; une illustration par étape possible ; 569 × 442
```
La case de droite des étapes est colorée, donc fermée (`case--fermee`) : objets et ombres s'arrêtent au bord. Mettre la même classe sur toute case libre (`s.html`) qui a sa propre couleur (R51).

## Gabarit : article de blog SEO (`s.article`, 13/12)
Hero famille 5 (« spécial ») : pas de visuel, le contenu est le sujet. Ordre de page : `nav(..., actif='Blog')` → `article(...)` → `faq(...)` → `appel(...)` → `pied(...)`.
```python
s.article(titre, chapo, categorie, (nom, role, photo), '2026-12-10', '10 décembre 2026', '7 min', contenu,
          fil=(('Accueil', '/'), ('Blog', '/blog')), url='https://…/blog/slug', image_partage=None)
# contenu : ('h2', ancre, texte) · ('h3', texte) · ('p', html) · ('liste', [html]) · ('etapes', [(titre, html)])
#           ('encadre', titre, html) · ('tableau', [entêtes], [[cellules]]) · ('figure', illu_du_kit, légende) · ('appel', titre, texte)
```
- En-tête centré sous la nav (87 px d'air) : fil d'Ariane, badge de catégorie, **un seul h1**, chapô, auteur · date · temps de lecture ; un seul trait plein dessous.
- Corps entre les rails : sommaire collant 270 px (généré depuis les h2, suit la lecture, barre bleue) | trait | texte 680 px, 17 px / 1,7. Barre de lecture bleue de 2 px en haut.
- Un seul encart `appel` par article (l'appel principal de la page). Les figures viennent de l'illustrateur (kit web), dans une case sable.
- SEO généré : `<title>` et description (`Site(titre_page=…, description=…)`, viser ≤ 60 et ≈ 155 caractères), canonical, Open Graph, JSON-LD `BlogPosting` + `BreadcrumbList` + `FAQPage` (repris de `faq`).
- Copy : vraies règles et sources, **aucun chiffre ni statistique inventés** ; 5 à 7 h2 qui répondent chacun à une question qu'on tape dans Google.

## Hero : règles fixes (retours de Louis du 13/12, ne jamais refaire autrement)
Référence : landing Nodal v3, Figma 6360:4601.
1. **Textures générées par le script, jamais dessinées ni prises en fichier figé** : `site.textures_hero()` appelle `illustration-systeme/motifs/tuiles.py` (`panneau(419, 713, …, apercu=True)`, gauche à −20 px, droite à −40 px) et pose les barres de lumière (ombres de store `illustration-systeme/motifs/donnees/lumiere-hero-*.png`, exportées de 6360:4731 / 4732, 66 % compris). Vérifié contre Figma : écart moyen ≈ 1 niveau sur 255. Si une illustration prend tout le fond : `hero(decor=False)` (un seul arrière-plan, `../../references/heros.md`).
2. **Le hero commence sous la nav** : 87 px d'air entre le trait de la nav et le badge.
3. **Rails pleins #D6D0C8 bien visibles**, par-dessus les tuiles, sur la hauteur du décor (713 px).
4. **Un seul trait horizontal**, plein, sous le décor, d'un bord à l'autre. L'objet du hero (fenêtre, réservation…) est à cheval dessus. **Jamais de deuxième trait sous l'objet**, et les rails s'arrêtent avec le décor : rien ne coupe en deux la zone de l'objet.
5. **Traits pleins, pas de pointillés** (page claire) : `.trait` et les bords de `.bande` sont pleins. Seul le pied garde ses tirets 5/5.
6. **Logo** : le vrai logo du client, nu, à côté du nom : `Site(..., logo='chemin/logo.svg')`. Nodal : `assets/logo-nodal.svg` (Figma 6360:4593). La pastille bleue générique ne sert que s'il n'y a pas de logo.

## Contrôle obligatoire : superposer à la fiche
Avant de livrer, capture desktop 1440 de chaque section posée **à côté de `../sections/<code>.png`** (même échelle) et corriger tout écart de taille, de place, de trait ou de bouton. Puis 900 et 390 (rien ne déborde, menu et FAQ marchent). Ne pas s'arrêter au premier rendu : reprendre jusqu'à ce que les deux images se confondent (hors contenu).

## Vérifié le 12/12
Landing Écoute refaite avec ce système : aucune largeur ne déborde à 1440, 900 et 390 ; menu mobile, ancres, FAQ, apparitions testés dans Chrome, aucune erreur dans la console.

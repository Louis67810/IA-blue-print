# Kit web de l'illustrateur

Une illustration web se compose avec les **mêmes pièces** que dans Figma (page 6110:17), mais en HTML/CSS/SVG. Chaque pièce a été exportée de Figma et reconvertie, puis comparée pixel par pixel au rendu Figma (`pieces.json` → `ecart_figma_pct`, planches dans le dossier de travail `verif/`) : 65 pièces sur 97 ont moins de 2 % de pixels différents, 83 moins de 4 %. Les plus hauts (tags, boutons, 4 à 8 %) sont de petites pièces où le lissage des lettres, décalé d'un demi-pixel, pèse lourd : à l'œil, c'est la même pièce.

Une illustration faite ici ressemble donc à une illustration faite dans Figma : c'est la même banque, les mêmes styles et les mêmes règles (`../SKILL.md`, `../../brief-illustration/references/regles.md`). Seul l'outil change : `create_instance` devient `il.piece(...)`, et `clone_node` d'un bloc devient `il.bloc(...)`.

**Retour du 11/12 (Tacito)** : les idées étaient bonnes, mais les illustrations web ne ressemblaient pas au style, parce que les agents refaisaient en HTML libre les cartes, listes, champs et onglets. La réponse est **dans les pièces**, pas dans les illustrations finies : la banque a maintenant aussi les morceaux d'interface qui manquaient (fenêtre de notes à double contour, feuille vide à double contour, onglet actif, bouton « + Notes », document à coin corné réaliste) et le **surlignage** (`.surligne-sable`, `.surligne-indigo`). Comme dans Figma, on ne clone pas une illustration de la Section 1 entière (interdit de `../SKILL.md`) : les illustrations finies servent à **regarder** comment le designer assemble, et à reprendre au besoin **un bloc** précis.

## Quand l'utiliser
- Louis veut l'illustration **sur le web** (une page HTML, un site, un aperçu sans Figma), ou Figwright n'est pas ouvert.
- Pour une page entière, voir `../../mise-en-page/web/LISEZ-MOI.md` : les sections viennent de là, et les illustrations de ce kit se posent dans leurs emplacements.

## Fichiers
| Fichier | Rôle |
|---|---|
| `navigateur.html` | **le site pour tout vérifier** : couleurs, ombres, textes, matières, pièces, illustrations finies (et leurs blocs), sections (dont les sombres), icônes. Chaque élément en Web / Figma / côte à côte / superposé / différence ; on clique un texte pour le changer, on masque un calque, on copie la ligne de code pour l'agent. Ouvrir avec `python outils/navigateur.py` (serveur local, port 8765) |
| `kit.py` | l'API : `Illu`, `illustration`, `bloc`, `piece`, `icone`, `texte`, `html`, `ecrire`, `rendu`, `liste`, `illustrations`, `blocs` |
| `illustrations.json` | les 17 illustrations finies du site de base (Section 1, 6002:4, et les 3 écrans « How it works ») : slug, titre, nœud Figma, taille, écart avec Figma, textes, et leurs **blocs** (cartes, rangées, panneaux, socles…) avec position, taille et textes |
| `illustrations/catalogue.png` | les 17 illustrations avec leur slug : **la regarder en premier** |
| `illustrations/<slug>.html`, `illustrations/sous/` | chaque illustration convertie (textes en vrai HTML, le reste en SVG ou PNG de Figma) |
| `pieces.json` | les 97 pièces : slug, nom, famille, nœud Figma, taille, rendu (`html` = textes modifiables, `svg`, `png`), débord d'ombre, textes et calques modifiables, écart avec Figma |
| `catalogue.png` | toutes les pièces avec leur slug, par famille : **la regarder avant de composer** |
| `pieces/<slug>.html/.svg/.png` | chaque pièce (le .png est le rendu Figma x2, pour comparer) |
| `kit.css` | polices (Inter Tight, Inter), couleurs `--da-*`, ombres `--ombre-*`, rôles de texte `.t-titre-ligne`, `.t-secondaire`, `.t-micro`, `.t-chiffre-cle`, `.t-mono`, matières `.carte`, `.rangee`, `.pilule`, `.creux`, `.squelette`, `.trait`, surlignage `.surligne-sable`, `.surligne-indigo`, texte de liste `.t-liste` |
| `polices/` | Inter Tight et Inter (variables) |
| `outils/` | la chaîne d'export et de vérification (voir « Mettre à jour ») |

## Composer
```python
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
il = kit.Illu(569, 597)                                   # taille de l'emplacement
il.piece('cadre-double', 40, 60, taille=(380, 420))       # du fond vers l'avant, coordonnées Figma (coin haut gauche, sans l'ombre)
il.document(120, 110, 220, 270)                           # devis, facture, synthèse : la pliure garde sa taille
il.liaison(283, 122, 52)                                  # connexion droite entre deux blocs (trait + segment bleu en dégradé)
il.piece('tag-bleu-coche', 300, 120, textes={'60+': 'Payée'})
il.piece('curseur-nomme', 330, 140, textes={'Hugo': 'Julie'})
il.icone('envelope', 52, 80, 16, '#333333')               # Heroicons outline seulement
il.texte('Facture F-4471', 80, 110, role='titre-ligne')
il.ecrire('sortie/illu.html')                             # page autonome
il.rendu('sortie/illu.png')                               # capture Chrome x2 pour contrôler
```
- **Ordre des calques** = ordre des appels, comme dans Figma.
- `textes={ancien: nouveau}` prend le texte exact ou le nom du calque ; une erreur liste les textes possibles. Tous les textes restent en Inter Tight Medium (R32).
- `styles={calque: 'css'}` recolore ou ajuste un calque nommé ; `masquer=[calque]` le cache. Les noms sont dans `pieces.json` → `calques`.
- `taille=(l, h)` ou `echelle=k` agrandit toute la pièce, ombres comprises (comme redimensionner l'instance). Ne pas étirer une pièce dans un seul sens si elle a des coins ou des icônes.
  - **Pièces redimensionnables** (`"redimensionnable": true`, ex. `feuille-double-contour`) : `taille` change vraiment leur largeur et hauteur, arrondis, contour et ombres gardent leur taille. Une carte, une pilule ou une feuille d'une autre taille se fait comme ça, **jamais** en recollant quatre coins découpés d'une pièce agrandie (les coins débordent).
  - **Coins cornés : jamais agrandis ni étirés** (Louis, 12/12). `document-coin-corne`, `coin-corne-haut`, `coin-corne-bas` refusent `taille` et `echelle` > 1 : une pliure agrandie grossit et se déforme. Pour un document d'une autre taille : `il.document(x, y, largeur, hauteur)` (130 × 140 minimum, 210 × 160 par défaut), le papier s'adapte, la pliure reste à sa taille Figma. Modèle : la correction de Louis du 12/12, Figma `6346:533` (coins 8 px, petite coupe de 35 px, pliure de 36 px) ; le contenu (lignes, textes) se pose par-dessus.
- **Lignes de connexion** : toujours les câbles de la banque (`cable-avec-segment-actif`, `connexion-active-verte`, `cable-droit`…) ou `il.liaison(x, y, longueur, sens='v'|'h')` pour une ligne droite. Le segment actif est un **dégradé** bleu qui s'efface aux deux bouts, comme dans Figma ; jamais un aplat bleu dessiné à la main.
- **Curseur nommé** : l'étiquette verte suit la longueur du nom (padding fixe), `textes={'Hugo': 'Vous'}`.
- **Surligner** (fenêtre de notes 6019:267) : dans un vrai texte à lire (notes, compte rendu, contrat), jamais dans un message d'une ligne (R46), une bande sable `#F1DCC6` ou indigo `rgba(130,140,247,.28)` derrière quelques mots fait ressortir l'info clé sans ajouter d'objet. Rare sur une page : la plupart des illustrations n'en ont pas.
  ```python
  il.html('<p class="t-liste">Valider le <span class="surligne-sable">devis Martin</span> avant vendredi</p>', 180, 210, 220)
  ```
- **Illustrations finies : pour regarder, pas pour cloner.** `kit.illustrations()` les liste, `illustrations/catalogue.png` les montre. On y lit comment le designer assemble (rapports de taille, densité, profondeur). On n'en pose **jamais** une entière (`il.illustration` reste là pour comparer avec Figma). Au besoin, `il.bloc(slug, nom, x, y, textes=…)` reprend **un seul bloc** (une rangée, un panneau) à la place voulue ; mais d'abord chercher la pièce dans `pieces.json`, qui est mieux vérifiée.
  - Les badges, tags et pilules s'élargissent avec leur nouveau texte, comme dans Figma. Un texte posé dans une boîte de largeur fixe ne s'élargit pas : garder des textes de longueur proche de l'original, ou ajuster avec `styles`.
  - Les textes de démonstration du template (anglais, « Shopify - Order #8421 ») sont **toujours** à remplacer ou masquer.
- `il.html(...)` sert pour la matière libre (cartes, lignes squelette, traits) **avec les classes et variables de `kit.css`**, jamais avec des valeurs inventées.

## Pièces à contenu variable (15/12)
```python
il.telephone(92, 60, hauteur=430, heure='18:02', date='Lundi 14 décembre',          # 385 px de large ; 505 = entier
             notification=dict(titre='Cabinet des Lilas', texte='Votre séance est demain à 9 h 30.', icone='calendar-days',
                               principal='Je confirme', secondaire='Déplacer'), deborde=40)   # deborde : la notification sort du téléphone
il.telephone(92, 60, heure='14:05', contenu='<p class="t">…</p>')                    # contenu libre, sous la caméra
il.carre('phone', 100, 80, taille=40, couleur='#333333')    # icône PAR DÉFAUT (6245:466, R56) ; il.carre_flux(...) : le même en fragment, pour une rangée flex
il.tag('Posé', 'bleu-coche', 1.5)                         # fragment : un tag agrandi dans une rangée flex
il.iphone(333, 0, largeur=280, hauteur=440, heure='10:42', contenu=html, voisins=True)   # vrai téléphone + emplacements pâles, hero ou image isolée
il.tuile('phone', 100, 80, taille=56, couleur='#F0803C')    # tuile 6110:778 : Heroicons ou logo (kit.logos())
il.rond('whatsapp', 300, 80, taille=52)                     # rond bombé 6175:437, seul ou en rangée
il.avatar(0, 100, 80, taille=56)                            # un seul portrait (0 à 3) ; gris=True pour un état passé
il = kit.Illu(569, 442, fermee=True)                        # case fermée : rien ne dépasse du bord (R51)
print(il.controle(hero=False))                              # pastille répétée, surlignage, hero trop chargé
```
`echelle=` agrandit le téléphone entier. Curseur nommé : le poser après, sur le bouton.

## Contrôler (comme dans Figma)
1. `il.rendu(...)`, puis regarder la capture **à côté de l'image de référence du brief** et de 3 images `../../brief-illustration/references/da/`.
2. Les mêmes questions qu'en Figma : la référence se reconnaît-elle ? l'info clé se lit-elle en 2 secondes ? aucune règle enfreinte (`regles.md`, en commençant par les plus récentes) ?
3. Deux tours de correction au plus, puis montrer la capture à Louis.

## Ce que le web rend différemment de Figma (déjà réglé dans le kit)
- **Modes de fusion** (grain de papier en soft-light) : Chrome les isole et le grain devient un voile gris. Les couches de grain à faible opacité sont retirées (`*.web.svg`, `figma_html.sans_fusion`), comme elles disparaissent sur le papier blanc dans Figma.
- **Effets que Chrome rend mal** (halos, ombres coupées en carré, dégradés, arrondis) : le morceau est servi en PNG x2 exporté de Figma (`choix.py` : plus de 1,5 % de pixels nettement différents, ou plus de 4 % un peu différents).
- **Calques retournés** (pointes d'infobulle, de bulle) : Figwright ne donne pas la symétrie, le calque tombait 8 px trop bas. `recale.py` le retrouve dans le rendu Figma de la pièce et corrige sa place.
- **Ombres** : CSS `blur` = rayon Figma ; flou de calque Figma = CSS `blur(rayon / 2)`.
- **Polices** : Inter Tight et Inter sont intégrées. Switzer (titres de certaines sections du template) et DM Mono ne sont pas sur ce PC : le web prend Inter et une police mono à la place. Pour un rendu exact, déposer `Switzer-Variable.ttf`, `DMMono-Medium.ttf`, `DMMono-Regular.ttf` dans `polices/` (déjà déclarées dans `kit.css`) ; le téléchargement attend l'accord de Louis.
- **Majuscules** : la casse Figma (`textCase`) devient `text-transform`.
- **Ombres coupées à l'export** : Figma coupe parfois l'image SVG avant la fin de l'ombre (la région du filtre dépasse l'image). L'image est agrandie jusqu'à cette région (`*.ombre.svg`, `figma_html.ombre_entiere`) : l'ombre se fond comme dans Figma au lieu de s'arrêter net.
- **Mode de fusion d'un calque** (grain en overlay posé sur une carte) : Figma ne le met pas dans l'export du calque ; il est remis en CSS (`mix-blend-mode`) sur le cadre de l'image.
- **Texte sur une ligne** : un texte qui tient sur une ligne dans Figma ne passe jamais à la ligne en HTML, même si le navigateur le mesure un peu plus large.
- **Flou d'arrière-plan** (voile flouté sur le fond d'appli) : l'export n'en garde que le voile ; le flou est remis en CSS (`backdrop-filter`).
- **Groupes tournés** (carte inclinée) : un groupe Figma n'a pas de repère à lui, ses enfants portent déjà la rotation ; elle n'est plus appliquée deux fois. Un calque tourné sans repère reconnaissable est centré sur son dessin mesuré.
- **Coins arrondis différents par coin** : écrits coin par coin en CSS.
- **Modes de fusion qui font partie du dessin** (hachures en color-dodge) : le SVG est recopié dans la page pour se mélanger au fond ; s'il contient un motif (`pattern`), que Figma exporte mal (taches), on garde le PNG de Figma.
- **Fond Figma + textes HTML** (`fond.py`, 11/12) : pour les pièces dont le rendu CSS s'écarte de Figma (iPhones, courbes, rangées, étiquette d'état, coin corné…), tout le visuel sans texte vient d'une image Figma (`pieces/fond/<slug>.png`, exportée avec les textes à opacité 0) ; la structure HTML et les textes restent vivants. Une pièce `"fond": true` dans `pieces.json` ne s'élargit pas : garder des textes de même longueur. Les pièces qui s'élargissent (`--hug:1` : tags, pilules, boutons) restent en CSS.
- **Pièces coupées par un parent** (iPhone dont on ne voit que le haut) : la pièce web est coupée au même endroit (`clip-path`).
- **Coins cornés seuls** (`coin-corne-haut`, `coin-corne-bas`) : le carré sable qui cachait le papier sous la pliure est retiré ; derrière la pliure c'est transparent. À poser sur un papier coupé en biais ; pour un document entier, prendre `document-coin-corne`. Le « document à pli plat » est retiré du kit (11/12).
- **Pièces refaites à la main** (`outils/manuel/<slug>.html`, 12/12) : en CSS propre (flex, padding) quand une image figée les empêchait de suivre leur texte ou leur taille : `curseur-nomme` (l'étiquette suit le nom), `feuille-double-contour` (redimensionnable). `construit_kit.py` les reprend telles quelles et `fond.py` ne les touche pas.
- **Captures** : faites avec le rendu GPU de Chrome, comme un vrai navigateur (le rendu logiciel perd des morceaux de grandes ombres superposées).

## Passer n'importe quel nœud Figma en web (illustration déjà dessinée, section, page)
`outils/figma_vers_web.py` convertit un nœud entier et le vérifie :
1. `design_diff(nodeId, rootDir=<dossier>)` (Figwright) écrit `<dossier>/.figwright/snapshots/<id>.json`.
2. `python figma_vers_web.py liste <snapshot>` donne les lots d'ids sans texte à exporter **deux fois** dans `<dossier>/sous` : `save_screenshots` format SVG, puis PNG scale 2. Un lot qui échoue « no visible layers » contient un calque vide : le couper en deux jusqu'à le trouver, et le sauter.
3. `save_screenshots([nodeId], format PNG, scale 2)` du nœud entier : la vérité.
4. `python figma_vers_web.py construit <snapshot> <dossier> <sortie.html> <verite.png>` écrit la page et la planche « FIGMA | HTML | ÉCARTS ». Viser moins de 1 % de pixels différents ; au-delà, regarder la planche.
Testé sur les illustrations Nodal 04-B (0,77 %) et facture (0,56 %), puis sur les 17 illustrations de la Section 1 (0,3 à 4,4 %).
5. Pour les ranger dans la banque : `python outils/construit_illustrations.py <dossier> <noms.json>` (`noms.json` : `{"6002-360": {"slug": …, "titre": …}}`, `scores.json` du dossier = écarts). Ajouter ainsi une illustration que Louis valide dans Figma.

## Mettre à jour quand Louis change la banque Figma
Dans un dossier de travail (ex. `C:/temp/webkit`) :
1. `design_diff` des sections de la banque (6110:18 à 22, 6175:385 à 388, tags 6264:216) et des pièces isolées (liste dans `outils/pieces.py`, `EXTRAS`).
2. `python outils/liste_exports.py` → exporter en SVG dans `export/svg` (pièces) et `export/sous` (sous-parties sans texte), et en PNG x2 dans `export/png`.
3. `python outils/mesure.py`, puis `python outils/decalage.py` (placement des SVG), `python outils/recale.py` (calques retournés), `python outils/choix.py export/sous`, `python outils/construit_kit.py` (pièces, `pieces.json`), `python outils/fond.py` (fonds Figma ; relancer `verifie.py` après ; il faut d’abord exporter dans `export/fond` chaque pièce html avec ses textes à opacité 0, puis remettre les opacités), `python outils/verifie.py` (comparaison, planches et scores dans le dossier « verif »), `python outils/tokens.py` (`kit.css`), `python outils/catalogue.py`.
4. Regarder les planches de `verif/` des pièces au-dessus de 3 %.

## Animer
Voir `ANIMATIONS.md` (`il.courant`, `il.contour`, `il.temps`, `il.bascule`, script `anim.js` ajouté tout seul).

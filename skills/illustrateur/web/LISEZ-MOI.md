# Kit web de l'illustrateur

Une illustration web se compose avec les **mêmes pièces** que dans Figma (page 6110:17), mais en HTML/CSS/SVG. Chaque pièce a été exportée de Figma et reconvertie, puis comparée pixel par pixel au rendu Figma (`pieces.json` → `ecart_figma_pct`, planches dans le dossier de travail `verif/`) : 65 pièces sur 97 ont moins de 2 % de pixels différents, 83 moins de 4 %. Les plus hauts (tags, boutons, 4 à 8 %) sont de petites pièces où le lissage des lettres, décalé d'un demi-pixel, pèse lourd : à l'œil, c'est la même pièce.

Une illustration faite ici ressemble donc à une illustration faite dans Figma : c'est la même banque, les mêmes styles et les mêmes règles (`../SKILL.md`, `../../brief-illustration/references/regles.md`). Seul l'outil change : `create_instance` devient `il.piece(...)`, et `clone_node` d'une illustration de la Section 1 devient `il.illustration(...)` ou `il.bloc(...)`.

**Retour du 11/12 (Tacito)** : les idées étaient bonnes, mais les illustrations web ne ressemblaient pas au style. Cause : les agents n'avaient que les petites pièces et refaisaient en HTML libre les cartes, listes, champs et onglets. Dans Figma, l'illustrateur clone surtout des **morceaux d'illustrations finies**. C'est maintenant possible ici aussi : **partir d'une illustration finie ou de ses blocs, et n'écrire du HTML libre qu'en dernier recours.**

## Quand l'utiliser
- Louis veut l'illustration **sur le web** (une page HTML, un site, un aperçu sans Figma), ou Figwright n'est pas ouvert.
- Pour une page entière, voir `../../mise-en-page/web/LISEZ-MOI.md` : les sections viennent de là, et les illustrations de ce kit se posent dans leurs emplacements.

## Fichiers
| Fichier | Rôle |
|---|---|
| `kit.py` | l'API : `Illu`, `illustration`, `bloc`, `piece`, `icone`, `texte`, `html`, `ecrire`, `rendu`, `liste`, `illustrations`, `blocs` |
| `illustrations.json` | les 17 illustrations finies du site de base (Section 1, 6002:4, et les 3 écrans « How it works ») : slug, titre, nœud Figma, taille, écart avec Figma, textes, et leurs **blocs** (cartes, rangées, panneaux, socles…) avec position, taille et textes |
| `illustrations/catalogue.png` | les 17 illustrations avec leur slug : **la regarder en premier** |
| `illustrations/<slug>.html`, `illustrations/sous/` | chaque illustration convertie (textes en vrai HTML, le reste en SVG ou PNG de Figma) |
| `pieces.json` | les 97 pièces : slug, nom, famille, nœud Figma, taille, rendu (`html` = textes modifiables, `svg`, `png`), débord d'ombre, textes et calques modifiables, écart avec Figma |
| `catalogue.png` | toutes les pièces avec leur slug, par famille : **la regarder avant de composer** |
| `pieces/<slug>.html/.svg/.png` | chaque pièce (le .png est le rendu Figma x2, pour comparer) |
| `kit.css` | polices (Inter Tight, Inter), couleurs `--da-*`, ombres `--ombre-*`, rôles de texte `.t-titre-ligne`, `.t-secondaire`, `.t-micro`, `.t-chiffre-cle`, `.t-mono`, matières `.carte`, `.rangee`, `.pilule`, `.creux`, `.squelette`, `.trait` |
| `polices/` | Inter Tight et Inter (variables) |
| `outils/` | la chaîne d'export et de vérification (voir « Mettre à jour ») |

## Composer
```python
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
il = kit.Illu(569, 597)                                   # taille de l'emplacement
il.piece('cadre-double', 40, 60, taille=(380, 420))       # du fond vers l'avant, coordonnées Figma (coin haut gauche, sans l'ombre)
il.piece('document-pli-plat', 120, 110)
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
- **Illustrations finies d'abord.** `kit.illustrations()` les liste, `kit.blocs(slug, niveau)` donne leurs blocs (id, nom, x, y, taille, textes).
  - `il.illustration('boite-de-reception-sur-socle', textes={'6002:614': 'Rechercher un contrat', …})` pose l'illustration entière : on change ses textes (par texte exact, nom de calque ou **id Figma**, utile quand un texte revient plusieurs fois), on masque ou restyle ses calques.
  - `il.bloc('document-de-notes', 'Carte audio', 260, 380, textes={'Point hebdo': 'Revue des contrats'})` reprend un seul bloc (une carte, une rangée, un panneau) à la place voulue, ombres comprises. C'est le `clone_node` de Figma.
  - Les badges, tags et pilules s'élargissent avec leur nouveau texte, comme dans Figma. Un texte posé dans une boîte de largeur fixe ne s'élargit pas : garder des textes de longueur proche de l'original, ou ajuster avec `styles`.
  - Les textes de démonstration du template (anglais, « Shopify - Order #8421 ») sont **toujours** à remplacer ou masquer : le fond d'appli flouté peut garder ses textes, il est illisible.
- `il.html(...)` sert pour la matière libre (cartes, lignes squelette, traits) **avec les classes et variables de `kit.css`**, jamais avec des valeurs inventées.

## Contrôler (comme dans Figma)
1. `il.rendu(...)`, puis regarder la capture **à côté de l'image de référence du brief** et de 3 images `../../brief-illustration/references/da/`.
2. Les mêmes questions qu'en Figma : la référence se reconnaît-elle ? l'info clé se lit-elle en 2 secondes ? aucune règle enfreinte (R1 à R36) ?
3. Deux tours de correction au plus, puis montrer la capture à Louis.

## Ce que le web rend différemment de Figma (déjà réglé dans le kit)
- **Modes de fusion** (grain de papier en soft-light) : Chrome les isole et le grain devient un voile gris. Les couches de grain à faible opacité sont retirées (`*.web.svg`, `figma_html.sans_fusion`), comme elles disparaissent sur le papier blanc dans Figma.
- **Effets que Chrome rend mal** (halos, textures) : la pièce est servie en PNG x2 exporté de Figma (`choix.py`, seuil 1,5 %).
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
3. `python outils/mesure.py`, puis `python outils/decalage.py` (placement des SVG), `python outils/verifie.py` (comparaison, planches et scores dans le dossier « verif »), `python outils/construit_kit.py` (pièces, `pieces.json`), `python outils/tokens.py` (`kit.css`), `python outils/catalogue.py`.
4. Regarder les planches de `verif/` des pièces au-dessus de 3 %.

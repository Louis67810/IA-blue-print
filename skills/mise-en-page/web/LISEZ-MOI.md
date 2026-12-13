# Pages web avec la banque de sections (08/12)

> **12/12 : pour livrer un vrai site, utiliser `site/site_web.py` (`site/LISEZ-MOI.md`)** : flux normal, responsive, un seul appel principal, traits propres, FAQ, pied, animations. Ce dossier (`page.py`, copies exactes des fiches en absolu à 1440) ne sert plus qu'à comparer une section à sa fiche Figma.

La phase B de `mise-en-page`, mais en HTML au lieu de Figma. Les fiches de la banque de sections (page Figma 6182:5, voir `../references/banque-sections.md`) sont exportées ici : chaque section est **la copie exacte** de sa fiche, convertie en HTML/CSS/SVG par le convertisseur du kit d'illustration (`../../illustrateur/web/outils/figma_vers_web.py`), puis comparée pixel par pixel au rendu Figma.

## Fichiers
| Fichier | Rôle |
|---|---|
| `page.py` | composer une page (voir plus bas) |
| `sections.json` | une entrée par section : `code`, `titre`, `fiche` et `figma` (nœuds), `largeur`, `hauteur`, `ecart_figma_pct`, `manques`, `textes` (tous les textes avec leur calque), `calques` (les calques nommés sur 3 niveaux, avec position et taille) |
| `sections/<code>.html` | le fragment HTML de la section |
| `sections/<code>.png` | le rendu Figma ×2 (la vérité, pour comparer) |
| `sections/sous/` | les SVG et PNG des parties sans texte |
| `outils/` | refaire l'export (voir la fin) |

Les codes sont le début du titre de la fiche : **R1…R9** (landing Escale corrigée par Louis, fait foi), **L03…L82** (banque « Bon Layout »). Quand une fiche a plusieurs sections, elles prennent une lettre (L74a, L74b, L74c…). `page.liste()` ou `page.liste('R')` les donne avec leur taille et leur écart.

## Composer une page
```python
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/mise-en-page/web')); import page
p = page.Page('Nodal')                                   # 1440 de large, fond #F7F5F3, rails à 150 et 1289
p.section('R1', textes={'Escale': 'Nodal'})              # textes : ancien texte (ou nom / id du calque) -> nouveau
p.section('R2', textes={...},
          illustrations={'<calque de l’emplacement>': 'sortie/04-A.html'})  # le calque est vidé, l'illustration posée dedans
p.espace(120)                                            # vide entre deux sections : 110 à 150
p.section('L10', masquer=['<calque>'], styles={'<calque>': 'background:#4FB4F2'})
p.section('R9')                                          # pied de page
p.ecrire('sortie/page.html')                             # page autonome (images et polices intégrées)
p.rendu('sortie/page.png')                               # capture pleine page, à regarder comme un get_screenshot
```
- Les noms de calques et les textes de chaque section sont dans `sections.json` (`textes`, `calques`). Un texte ou un calque introuvable lève une erreur qui liste ce qui existe.
- Une illustration vient de `illustrateur` en web : un objet `kit.Illu` ou le fichier `.html` qu'il a écrit (`../../illustrateur/web/LISEZ-MOI.md`).
- **On ne refait jamais une section ou un item à la main en CSS.** S'il manque une section, on la convertit depuis Figma (fin de ce fichier).
- Les règles de la phase B (`../SKILL.md`) restent les mêmes : couleurs, pas de tags inventés, bandes hachurées seulement où la fiche les montre, emplacements sans fond sur le hero.

## Ce que le web rend un peu autrement
- **Polices** : Inter Tight et Inter sont intégrées. **Switzer** (titres de certaines sections L) et **DM Mono** ne sont pas sur ce PC : le web prend Inter et une police mono à la place. Pour un rendu exact, déposer `Switzer-Variable.ttf`, `DMMono-Medium.ttf` et `DMMono-Regular.ttf` dans `../../illustrateur/web/polices/` (le téléchargement attend l'accord de Louis), puis refaire l'export.
- **Grain en fusion** (calques « New Project », bruit en overlay ou soft-light) : le web isole les modes de fusion dans une image, il les enlève donc (`*.web.svg`). Ce grain est très léger dans une vraie page ; le reste de la section est identique.
- **Ce qui déborde du cadre** : Figma exporte la boîte de rendu entière, et pose le grain en fusion sur du vide, ce qui donne une grande zone grise qui n'existe pas dans une vraie page. L'écart est donc mesuré **sur le cadre de la section** ; l'écart sur toute la boîte est affiché à part quand il diffère.
- Le texte est du vrai texte HTML : l'anticrénelage diffère d'un demi-pixel, ce qui fait l'essentiel des écarts restants.

## Écarts mesurés
`ecart_figma_pct` = pourcentage de pixels qui diffèrent nettement (seuil 40/255) entre le rendu Figma ×2 et la capture du HTML ×2, sur le cadre de la section. Sous 3 %, la différence ne se voit pas à l'œil (texte, grain). Le tableau est en fin de fichier.

## Refaire l'export (quand la banque de sections change dans Figma)
Dans un dossier de travail (ex. `C:/temp/webkit/sections`) :
1. Figwright : `design_diff(<fiche>, rootDir=<dossier>)` pour chaque fiche de la page 6182:5 → `.figwright/snapshots/`.
2. `python outils/decoupe.py` : trouve les sections de chaque fiche (enfants sans texte ≥ 700 de large, sauf les images de référence), écrit `snap/<id>.json`, `sections.json` et `a_exporter.json` (les nœuds sans texte à exporter).
3. Figwright : `save_screenshots` en SVG des ids de `a_exporter.json` dans `sous/` (un lot échoue entier si un nœud est vide : couper le lot en deux pour le trouver), puis `python outils/risque.py` et `save_screenshots` en PNG ×2 des SVG risqués (filtre, masque, motif, fusion, image). Le rendu ×2 de chaque section va dans `verite/<id>.png`.
4. `python outils/tout.py` : convertit chaque section et la compare (planches `html/<id>-planche.png` : FIGMA | HTML | ÉCARTS, à regarder pour les écarts au-dessus de 3 %).
5. `python <ce dossier>/outils/construit_sections.py` (depuis le dossier de travail) : écrit `sections/`, `sections.json`.

## Écarts par section
### Tableau (39 sections, 34 sous 3 %, maximum 5.72 %)
L24 (hachures fines, décalées d'un demi-pixel) et L73 (cartes de plan décalées d'un pixel) sont identiques à l'œil.

| Code | Section | Taille | Écart Figma |
|---|---|---|---|
| R1 | 01 · Navigation | 1440 × 87 | 1.35 % |
| R2 | 02 · Hero (corrigé par Louis) | 1440 × 1121 | 1.46 % |
| R6 | 06 · Démo (formulaire + preuve) | 1440 × 800 | 2.53 % |
| R7 | 07 · FAQ | 1440 × 957 | 3.07 % |
| R8 | 08 · Appel final | 1139 × 505 | 2.61 % |
| R9 | 09 · Pied de page (sombre) | 1440 × 825 | 1.74 % |
| L03 | Hero avec formulaire court | 1141 × 810 | 1.91 % |
| L04 | Hero « page intérieure » avec grande photo cadrée | 1141 × 1216 | 1.11 % |
| L10 | Bento 2 × 2 à traits | 1139 × 1303 | 1.7 % |
| L12 | Trois cartes 380 × 528 + démo pleine largeur + chiffres | 1139 × 1342 | 2.36 % |
| L13 | Trois écrans de téléphone coupés | 1140 × 741 | 2.97 % |
| L15 | Liste d'avantages à gauche + illustration à droite (dans une case) | 1140 × 744 | 2.01 % |
| L20 | Onglets d'étapes + carte coupée en 2 | 1140 × 760 | 1.58 % |
| L24 | Avant / après sur une même ligne | 1139 × 719 | 5.72 % |
| L30 | Rangée de chiffres seule | 1139 × 133 | 1.49 % |
| L31 | Croissance : courbe avec logos posés dessus | 1141 × 685 | 2.17 % |
| L32 | Tableau comparatif | 1139 × 923 | 1.92 % |
| L33 | Témoignage en deux moitiés | 1141 × 410 | 2.06 % |
| L34 | Bande de cartes témoignages | 1440 × 509.01 | 2.21 % |
| L40 | Grille de tuiles d'intégration | 1140 × 511 | 2.82 % |
| L41 | Tuiles d'applis en perspective + barre d'appel | 1460 × 1108 | 2.82 % |
| L42 | Bandeau d'icônes rondes + 3 cartes texte | 1460 × 944 | 3.24 % |
| L43 | Pays / langues qui défilent | 1138 × 661 | 1.31 % |
| L51 | FAQ | 1140 × 918 | 3.07 % |
| L60 | Tarifs à 3 cartes | 1140 × 2426 | 1.23 % |
| L61 | Bannière indigo | 1140 × 295 | 2.06 % |
| L62 | Appel final sur carte sable | 1139 × 505 | 2.61 % |
| L63 | Formulaire + preuve à côté | 1141 × 1214 | 1.48 % |
| L70 | Frise verticale | 1139 × 1658 | 1.45 % |
| L71 | Culture : carte indigo + photos inclinées | 1138 × 754 | 1.43 % |
| L73 | Présence mondiale : 2 cartes plan + adresse | 1140 × 664.26 | 4.91 % |
| L74a | Blog : 3 cartes article / liste d'articles | 1139 × 851 | 1.95 % |
| L74b | Blog : 3 cartes article / liste d'articles | 1139 × 1245 | 2.91 % |
| L74c | Blog : 3 cartes article / liste d'articles | 1140 × 1025 | 1.84 % |
| L75a | Article / texte légal en colonne 794 | 794 × 2450.41 | 2.29 % |
| L75b | Article / texte légal en colonne 794 | 794 × 2622 | 2.35 % |
| L80 | Navigation | 1440 × 87 | 2.84 % |
| L81 | Pied de page | 1440 × 599 | 0.44 % |
| L82 | 404 | 946 × 312 | 1.84 % |

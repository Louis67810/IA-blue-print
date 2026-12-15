---
name: mise-en-page
description: Metteur en page de Louis. Transforme une demande ou un brief client en contenu de page (phase A : plan, une idée par section, layout choisi dans une grande banque avec pour / contre, textes exacts), puis en sections propres dans Figma via Figwright ou en page web (phase B : grille 12 colonnes, traits, jointures, bandes, items clonés du template, emplacements d'illustration séparés). Sait aussi « refaire cette section » à partir d'une capture ou d'une référence. À utiliser quand Louis demande une page, une landing, une mise en page, une structure, un fil de fer, des sections, ou de refaire une section. Les illustrations ne sont jamais dessinées ici : elles passent par brief-illustration puis illustrateur.
---

# Mise en page (contenu → sections)

Premier maillon de la chaîne de Louis :

```
① mise-en-page   phase A : demande → contenu            ⏸ Louis valide
                 phase B : contenu → sections Figma      ⏸ Louis valide
                 sort : la page en fil de fer + emplacements.md
② brief-illustration   un brief par emplacement (format imposé, voisins connus)   ⏸ Louis choisit
③ illustrateur          dessine chaque brief dans son emplacement
④ contrôle DA           relit la page entière (pour l'instant : la grille §« Contrôle » ci-dessous)
```

**Chaque maillon s'utilise aussi seul** : la chaîne entière ne sert que pour une page qui part de rien. Copie déjà écrite → phase B ; une seule section → « Une seule section » plus bas ; illustrations manquantes → directement ②.

Ce skill ne dessine **aucune illustration**. Il pose des emplacements nommés à la bonne taille.

## Entrées et sorties
| On te donne | Tu rends | Partie |
|---|---|---|
| un sujet, une demande, un brief client | le contenu : plan, textes, emplacements | phase A |
| un site ou une page à reprendre | le contenu corrigé ; garder ce qui marche | phase A |
| la copie d'une page | les sections dans Figma et `emplacements.md` | phase B |
| la copie d'une section | cette section dans Figma | « Une seule section » |
| une capture ou une section existante | la section refaite dans la DA | « Refaire une section » |
| une page à ajouter à un site | la page, cohérente avec le site | phase A, « Ajouter une page » |

S'arrêter à la sortie demandée : qui veut des textes ne reçoit pas une maquette.

## Fichiers
| Fichier | Contenu |
|---|---|
| `references/heros.md` | **[13/12] le hero d'après ce que la page sert à faire** : 5 familles (vidéo dans le navigateur, le fondamental montré tel quel, mi-illustration mi-démo, illustration pure, hero spécial), quelle famille pour quelle page, un seul arrière-plan, ce que la copy écrit. Images : `references/heros/img/`, aussi sur « Références · Ruff », catégorie Heros |
| `references/contenu.md` | phase A : méthode, forme de l'idée → layouts, rythme, longueurs mesurées, grille de relecture (Louis l'enrichira) |
| `references/banque-sections-projet.md` | **[01/12] les 28 sections « bon pour ce projet » de la banque en ligne de Louis**, décrites par leur STRUCTURE (pas le style, pas les détails). Images : `apercus/banque-projet/`. À lire pour trouver la structure d'une section : partir de ce qu'elle doit faire, prendre UNE référence qui colle et la suivre de près. Les sections « j'aime » et rejetées ne servent pas |
| `../brief-illustration/references/plateforme-references.md` | la page « Références · Ruff » : sections **retirées** par Louis (à ne plus prendre) et compteur d'**utilisations** à tenir | avant de prendre une section de référence, puis une fois la section posée |
| `references/banque-sections.md` | **[27/11] la banque de sections dans Figma** (page « Banque · sections (27/11) », 6182:5) : une fiche par layout avec la vraie section à côté (template, landing Escale corrigée par Louis = famille R qui fait foi, banque « Bon Layout »). Regarder `apercus/banque-sections/*.jpg` avant de choisir un layout |
| `references/layouts.md` | **la banque de layouts** : ~55 fiches (heros, bénéfices, fonctionnalités, preuves, intégrations, sécurité, offres, contenu) avec structure, contenu, illustrations, pour / contre, source |
| `references/grille-et-items.md` | phase B : grille, rails, traits, jointures, bandes hachurées, espacements, typo, boutons, **chaque item** avec ses mesures et son nœud Figma, emplacements d'illustration, décors |
| `references/anatomie/<type>.md` | chaque section du template **découpée en items** (blocs, textes par rôle, boutons, traits, jointures, icônes, décors, emplacements d'illustration), avec nœuds et mesures. `.json` = la même chose pour un script |
| `references/anatomie/hero-corrige-louis.md` | la landing « Escale » corrigée par Louis (6058:801) : **fait foi** quand elle diffère du template |
| `references/apercus/template/*.png` | aperçu de chaque type de section ; `_planche.png` = tout d'un coup |
| `references/apercus/bon-layout/*.jpg` | la banque « Bon Layout » de Louis (page Inspiration 6086:185) |
| `gabarits/contenu.md`, `gabarits/emplacements.md` | les formes exactes des sorties |
| `outils/anatomie.py` | refait le découpage à partir d'un snapshot Figwright (voir « Ajouter une section à la banque ») |
| `web/` | **[08/12] la phase B en page web** : `page.py` (composer), `sections.json` + `sections/<code>.html` (la banque de sections exportée et vérifiée), `LISEZ-MOI.md` (mode d'emploi, scores, refaire l'export), `outils/` |
| `journal-des-retours.md` | chaque retour de Louis → règle → fichier |

Fichiers d'autres skills à connaître : `../illustration-systeme/pages/grille.md` (grille, palette, ressources à cloner), `../illustration-systeme/pages/grammaire.md` (ordre des sections par type de page), `../illustration-systeme/motifs/README.md` (lumières, ombre de store, motifs), `../illustration-systeme/retours/` (retours de Louis sur les landings).

## Figma
Fichier « Botwise — AI-First SaaS Template (Copy) ». Figwright doit être ouvert **dans ce fichier** (`get_metadata` : vérifier le nom ; sinon demander à Louis d'ouvrir le plugin dans le bon fichier). Template : page Design (1:8). Banque Bon Layout : page Inspiration, 6086:185. Banque de composants d'illustration : page 6110:17. Banque de sections : page 6182:5.

## Phase A : contenu
Suivre `references/contenu.md` §2. Sortie : `sorties/<projet>/contenu.md` selon `gabarits/contenu.md`. Points durs :
- une section = une idée, écrite (« Le lecteur retient : … ») ;
- le layout se **choisit** dans `layouts.md` en comparant 2 ou 3 fiches (pour / contre) ; écrire pourquoi ; **regarder la vraie section** dans `banque-sections.md` (images `apercus/banque-sections/`, ou la fiche Figma) avant de valider le choix ;
- les textes respectent les longueurs mesurées ; aucune preuve inventée présentée comme vraie ;
- la page n'est pas plate : au moins 6 layouts, alternance de densité et de forme.
- la page a la longueur de sa matière : une section sans contenu réel (témoignage, tarifs, intégrations inconnus) ne se met pas « à remplir » par habitude. La laisser de côté et dire ce qui permettrait de l'ajouter ;
- fonctions, délais et promesses comptent comme des preuves : ne pas les inventer dans un titre ;
- ce qui manque devient une proposition marquée comme telle (sujets, textes, action), pas une liste de questions. Une ou deux questions au plus, celles qui changent la page. Ne pas demander la permission de proposer (« j'en propose trois ? ») : proposer. Les détails (nom de la page Figma, lien dans le menu) se décident seuls et se signalent.

**Ajouter une page à un site existant** (blog, article, tarifs, contact) : reprendre la navigation, le pied de page, le ton et les boutons du site, et ne concevoir que ce qui est nouveau. Les ordres habituels sont dans `../illustration-systeme/pages/grammaire.md` ; une petite page n'a pas besoin de 6 layouts. Pour un **blog** : proposer tout de suite 4 à 6 sujets avec titre et résumé, tirés des problèmes de la cible, marqués « proposition ». Un sujet d'article est une idée, pas une preuve inventée ; seuls les auteurs, dates et chiffres attendent Louis. Dire aussi que le blog a deux modèles, la liste et la page d'article, et par lequel commencer.

Puis **s'arrêter** et montrer le plan à Louis.

## Phase B : structure dans Figma
1. Créer une page Figma « Test · <projet> (<date>) » et un cadre 1440 de fond `#F7F5F3`, avec la grille 12 colonnes (marge 150, gouttière 20) et les deux rails.
2. Pour chaque section, **regarder d'abord la référence visuelle** (retour du 10/12) : l'image `web/sections/<code>.png` (le rendu exact de la section de la fiche, une image par section ; L74a, L74b… quand une fiche en a plusieurs) et, dans Figma, `get_screenshot` de la section posée dans la fiche. On reproduit ce qu'on voit : proportions, place des blocs, traits, jointures, densité, alignements. L'anatomie dit *comment* c'est fait, l'image dit *à quoi ça doit ressembler*. Puis ouvrir `anatomie/<type>.md` du layout choisi et la reproduire **item par item** :
   - cloner les items (en-tête, cartes, rangée de chiffres, onglets…) **depuis la copie posée dans la fiche de la banque de sections** (page 6182:5, fiche `6182:NN` de `banque-sections.md`), par leurs nœuds (`clone_node` + `reparent_nodes`), jamais une section entière quand la landing doit être nouvelle (règle du 08/11). **Jamais depuis les nœuds d'origine du template** (`4001:…`, `6001:…`, `6027:…` cités en « Source » ou « Section(s) de référence ») ni depuis une ancienne page de test : ils gardent l'ancien indigo. Voir l'encadré « Couleurs » ci-dessous ;
   - poser les traits `#D6D0C8` et une **jointure ronde** (6077:11) à chaque croisement. **Bande hachurée** : seulement là où la fiche de la banque en montre une, au même endroit ; jamais par défaut entre toutes les sections, jamais dans une section, ni collée à une bannière ou au pied de page (retour du 08/12) ;
   - respecter les espacements (en-tête → grille 60, surtitre → titre 8, titre → intro 16) et les rôles typo de `grille-et-items.md` §2 ;
   - écrire les textes de `contenu.md` (Inter ; recréer les textes Switzer / Inter Tight) ;
   - à la place de chaque illustration : un **emplacement** gris nommé `Illustration · L × H · <n°>-<lettre> · <bénéfice>` à la taille exacte du layout.
3. Décors (motifs, lumière, bandes) : cloner les nœuds de `grille-et-items.md` §6. **Tuiles bleues et barres de lumière : uniquement avec les outils de `../illustration-systeme/motifs/TEXTURES.md`** (taille exacte de l'emplacement, jamais un cadre étiré). Pas de section sombre au milieu.
4. `get_screenshot` de la page entière ; vérifier avec le Contrôle ci-dessous ; corriger (2 tours au plus). **Comparer chaque section à sa référence** : capture de la section construite à côté de `web/sections/<code>.png`, et corriger ce qui s'en écarte sans raison (une différence voulue par le contenu se dit dans `emplacements.md`).
   **Pour Louis** : sur la page de test, poser à droite de chaque section (x = 1440 + 160) un clone de la section de la fiche, nommé `Référence · <code>`, verrouillé (`lock_nodes`), pour qu'il compare d'un coup d'œil. Ne jamais cloner d'items depuis ces copies.

**Ressources de composants (retour du 08/12)** : la mise en page a accès à **toute la banque de composants d'illustration** (page Figma 6110:17, index `../illustrateur/references/banque.md`). Tout ce qui est un composant (curseur nommé **6110:786**, flèche seule 6175:475, tags, boutons, cadre double, rond blanc d'icône 6295:411…) se prend là par `create_instance` ou `clone_node`, jamais refait à la main (une flèche + un rectangle orange posés à côté ne font pas un curseur nommé).

**Emplacements et ombres (retour du 08/12)**
- Un emplacement d'illustration posé sur une section (surtout le **hero**, avec ses tuiles et sa lumière) **n'a pas de fond** : l'illustration se pose directement sur la section, comme un calque par-dessus. Pas de carré sable ou gris derrière, pas de texte posé « sur un carré ». Le gris de l'emplacement ne sert qu'en phase B, il s'enlève quand on dessine. Seules les cases de grille déjà dessinées par la fiche (bento, case gauche/droite) gardent leur fond de case.
- **Ombres coupées** : un cadre en `clipsContent` (overflow hidden) coupe les ombres des cartes posées près du bord. Mettre `clipsContent` à faux sur l'emplacement, ou laisser au moins 40 px entre une carte à ombre et le bord. Couper par le bord seulement quand c'est voulu (carte qui sort du cadre), et vérifier en capture qu'aucune ombre n'est tranchée net.

**Couleurs, fenêtre, tags (retours de Louis du 08/12, page Nodal)**
- **Plus aucun violet / indigo** (`#3745F1`, `#3746F1`, `#303CE2`, `#828CF7`, dégradés indigo) : ni surtitre, ni logo, ni onglet actif, ni chevron de FAQ, ni bannière, ni logotype du pied de page. Le bleu de marque est **`#4FB4F2`** (DA/Bleu). Le seul autre bleu permis est celui des tags « validé » de la banque d'illustrations (`#01A3E3`). Aucun autre bleu inventé (`#4F8BF5`, `#2563EB`…). Après avoir construit, chercher ces couleurs dans la page et les remplacer.
- **Article de blog SEO en web (13/12)** : gabarit `s.article` (en-tête centré sans visuel, sommaire collant, texte 680 px, encadrés, tableaux, figures de l'illustrateur, schéma SEO). Détail : `web/site/LISEZ-MOI.md`.
- **Emplacements, ce que la copy dit et ne dit pas (15/12)** : pour chaque emplacement, dire si la case est fermée, ouverte ou sans case (R51) et le contraste attendu. **Ne jamais imposer un « vocabulaire commun » d'objets à toutes les illustrations** (c'est ce qui a mis la pastille de marque et le surlignage partout sur Rendo) : on partage les prénoms, les dates et le métier, pas les pièces. Dire laquelle, s'il y en a une, a le produit pour sujet : elle seule porte la pastille (R47).
- **Avant / après** et **étapes à onglets** en web : `s.avant_apres(...)` et `s.etapes(...)`. `s.verifier()` signale une pastille ou un surlignage trop présents sur la page.
- **Hero web, règles fixes (13/12)** : tuiles et lumières générées par le script (`site.textures_hero`), 87 px d'air sous la nav, rails pleins visibles, un seul trait plein sous le décor (pas de deuxième trait sous l'objet), pas de pointillés, vrai logo du client (`Site(logo=…)`). Détail : `web/site/LISEZ-MOI.md`.
- **Le hero se choisit d'après la page** (`references/heros.md`, 13/12) : une vidéo va toujours dans la fenêtre de navigateur (`site.Fenetre` en web) ; une page Offre, Réserver un appel, Devis ou Outil montre directement son objet, et il marche ; un seul arrière-plan (décor DA ou illustration de fond, jamais les deux).
- **Le hero n'a pas forcément de fenêtre de navigateur** (points rouge/jaune/vert + onglet). La garder seulement si l'illustration est vraiment « un site ou une appli ouverts ». Si l'illustration est une interface métier (une liste de devis, une carte), poser l'emplacement directement, sans cadre de navigateur.
- **Pas de tags ou pastilles inventés** : des pilules du type « Heures gagnées · Tâches bouclées · Agents actifs » posées sous un texte n'existent dans aucune section de la banque. Ne mettre que les items que la fiche montre (mini-cartes, chiffres, boutons). Si la fiche montre des mini-cartes, ce sont des cartes avec icône et phrase, pas des pilules.
- **Pied de page** : partir de R9 (6182:34) : marque bleue, pas de grand logotype indigo en bas. Les phrases de statut (« Tous les services fonctionnent », « Hébergé en France… ») ne restent que si le client les a données.
- **Icônes** des sections (avantages, onglets, mini-cartes) : Heroicons au trait, depuis `../illustrateur/references/heroicons/` (`python heroicon.py <nom> <couleur>`), en `#4FB4F2` ou en gris comme dans la fiche. Jamais une autre bibliothèque.
5. Écrire `sorties/<projet>/emplacements.md` (gabarit `gabarits/emplacements.md`) avec le nœud de chaque emplacement.
6. Montrer la capture et `emplacements.md` à Louis. La suite : `brief-illustration` (qui lit `emplacements.md`), puis `illustrateur`.

## Phase B en page web : un vrai site (12/12)
**Retour de Louis du 12/12** : une page faite en collant les exports Figma (`page.py`) n'est pas un site : tout en absolu, largeur figée à 1440, pas de responsive, CTA partout, traits qui s'arrêtent dans le vide, doubles bordures, FAQ qui ne ressemble pas, pied collé au noir, aucune animation. **Une page web se construit avec `web/site/site_web.py`** (mode d'emploi et règles : `web/site/LISEZ-MOI.md`) : HTML sémantique en flux normal (flex, grid), responsive de 320 à 1440, un seul appel principal répété, séparateurs posés par le système (un seul trait par jonction, jusqu'au bord ou sur une jointure), FAQ en vraie liste dépliante, vide avant le pied sombre, apparitions au défilement. La DA reste celle de la famille R (couleurs, typo, rails, bandes, boutons pilules) ; les illustrations du kit se posent dans les cases et suivent la largeur.
- **Fidélité au Figma (2e retour du 12/12)** : chaque composant web reprend les valeurs exactes de l'export de sa fiche (`web/sections/<code>.html`) : boutons 47 px, nav 87 px posée sur le hero, rails seulement là où la fiche en a, jointures seulement aux croisements intérieurs, pied avec sa bande légale et son fond. Jamais de valeur à l'œil. On compare chaque section à `web/sections/<code>.png` et on reprend jusqu'à ce que ça se confonde ; on ne s'arrête pas au premier rendu.
- **Propreté du site de base (3e retour du 12/12)** : le web suit aussi le site en ligne botwise.framer.website : traits horizontaux en tirets pleine largeur, rails continus, bandes de 15 px, jointures aux croisements, boutons à chevron glissant, titres lettre par lettre, barre de navigation Botwise (liens à gauche, survol bleu avec barre, boutons qui foncent, cachée en descendant). Deuxième forme de nav au choix : `forme='pastille'` (Figma 6360:4827, gélule avec pastille blanche qui glisse). Composant `site.Fenetre` (Figma 6360:4795) : fenêtre de navigateur pour une vidéo / capture / illustration ; changer la hauteur ne change que l'écran, jamais l'onglet. Détail et valeurs : `web/site/LISEZ-MOI.md`, « Relevé du site de base en ligne ».
- Contrôle web : `s.captures(dossier)` (1440, 900, 390) ; regarder les trois, vérifier qu'aucune largeur ne déborde, que le menu mobile et la FAQ marchent.
- `page.py` (ci-dessous) ne sert plus qu'à **comparer** une section à sa fiche Figma ou à sortir une maquette fixe, jamais pour livrer un site.

### Copie exacte des fiches (08/12, pour comparer)
La banque de sections (fiches 6182:5) est exportée et vérifiée dans `web/` : chaque section est la copie exacte de sa fiche, convertie en HTML/CSS/SVG, avec son écart mesuré contre le rendu Figma (`web/sections.json`). Mode d'emploi, codes et scores : `web/LISEZ-MOI.md`.
- **Composer** avec `web/page.py` : `Page(nom)` → `.section(code, textes=…, masquer=…, styles=…, illustrations=…)` → `.espace()` → `.ecrire()` → `.rendu()`. On pose les sections de la banque, on change leurs textes, on masque ou recolore des calques. C'est le pendant de « cloner les items depuis la fiche » : **jamais une section ou un item refait à la main en CSS**.
- Les règles de la phase B s'appliquent pareil : couleurs (plus d'indigo, bleu `#4FB4F2`), pas de tags inventés, bandes hachurées seulement là où la fiche en montre, R9 pour le pied de page, emplacements sans fond sur le hero.
- **Illustrations** : un emplacement = un calque nommé de la section ; `illustrations={'<calque>': 'sortie/04-A.html'}` y met l'illustration faite par `illustrateur` avec son kit web (`../illustrateur/web/`).
- **Contrôle** : `p.rendu('page.png')` puis regarder la capture avec le Contrôle ci-dessous, comme le `get_screenshot` de Figma.
- Une section qui manque dans `sections.json` se convertit depuis sa fiche Figma : `web/LISEZ-MOI.md` § « Refaire l'export ».

## Une seule section (la copie existe déjà)
Pour « fais-moi une section » quand Louis donne le texte. **Pas de phase A, pas de plan de page, pas de nouvelle page 1440 complète.** Les points ci-dessous sont des repères : passer ceux que la demande règle déjà, et changer l'ordre si l'idée d'image vient avant la structure.
1. **Partir de sa copie**, sans la remplacer en douce. Si elle est bonne, n'y pas toucher. Si c'est elle qui empêche la section de marcher (vague, trop longue, aucun bénéfice), le dire et proposer à côté une ou deux versions concrètes, puis avancer avec la meilleure en hypothèse.
2. **Trouver l'idée de structure** : écrire « cette section dit : … », puis prendre dans `banque-sections-projet.md` **une** référence qui colle à ce que la section doit faire ; la remonter avec la fiche la plus proche de `layouts.md`. Donner le choix et sa raison en une phrase, plus une autre possibilité.
3. **Construire** cette section seule, aux règles de la phase B (étape 2), dans la page que Louis indique, sinon dans un cadre 1440 à côté de son travail. Illustrations en emplacements, aux tailles exactes.
4. **Écrire `emplacements.md`** pour cette section seulement, s'il y a une illustration.
5. **Contrôle** : seulement ce qui concerne la section (grille, traits, typo, textes). Le rythme de la page ne s'applique pas, sauf si la page existe : regarder alors les deux sections voisines pour ne pas répéter leur forme.

Si la section est déjà construite et qu'il ne manque que les illustrations, ne rien refaire ici : aller à `brief-illustration`.

## Refaire une section (à partir d'une capture, d'une référence, d'une section existante)
1. **Découper** : lister chaque item (en-tête, cartes, chiffres, boutons, traits, illustrations) et leur ordre. Pour un nœud Figma : `design_diff(nodeId, rootDir=<dossier>)` écrit le snapshot complet sur le disque, puis `python outils/anatomie.py <dossier>/.figwright/snapshots <sortie>` (ajouter le type et l'id dans la liste `SECTIONS` du script).
2. **Trouver l'idée** : « cette section dit : … ». On garde l'idée et la structure, jamais le style de la référence.
3. **Associer** : chaque item → un item de `grille-et-items.md` ; la structure → une fiche de `layouts.md` (ou une nouvelle fiche « N » à faire valider).
4. **Réécrire** le contenu aux longueurs de `contenu.md` §5.
5. **Reconstruire** dans notre grille (phase B), illustrations en emplacements.

## Ajouter une section à la banque
Quand Louis ajoute une référence (page Inspiration, ses sites) : la découper (ci-dessus), ajouter son `anatomie/<type>.md`, son aperçu dans `apercus/`, et une fiche dans `layouts.md` avec **pour / contre** et la note de Louis s'il y en a une (les notes posées en texte sur les images se lisent avec `get_design_context` ; les commentaires Figma ne se lisent pas).

## Contrôle (page entière)
- [ ] Grille : contenu entre 150 et 1290, rails, traits `#D6D0C8`, jointures rondes à tous les croisements ; bandes hachurées seulement où la fiche de la banque en met.
- [ ] Couleurs : aucun violet / indigo nulle part (chercher `#3745F1`, `#3746F1`, `#303CE2`) ; un seul bleu de marque `#4FB4F2`.
- [ ] Rien d'inventé : pas de tags ou pilules absents de la fiche, pas de fenêtre de navigateur par habitude, icônes Heroicons.
- [ ] Hero centré, illustration en dessous ; aucun gauche/droite hors d'une case.
- [ ] Rythme : jamais deux layouts de même forme à la suite ; ≥ 6 layouts ; un bloc saturé ; seul le pied de page sombre.
- [ ] Typo : uniquement les rôles de `grille-et-items.md` §2 ; aucune taille inventée.
- [ ] Chaque section ressemble à sa référence (`web/sections/<code>.png`) : mêmes proportions, même place des blocs ; la référence est posée à côté, nommée et verrouillée.
- [ ] Textes : ceux de `contenu.md`, aux bonnes longueurs ; pas de texte qui déborde.
- [ ] Chaque illustration est un emplacement nommé, à la bonne taille, listé dans `emplacements.md`.
- [ ] Pas de lueur gratuite, pas de texture de fond inventée.

## Quand Louis donne un retour
1. L'écrire en règle avec sa nuance dans le bon fichier (`contenu.md`, `layouts.md` pour un pour / contre, `grille-et-items.md` pour une mesure).
2. L'ajouter à `journal-des-retours.md`.
3. Ne l'appliquer qu'aux cas qui lui ressemblent.

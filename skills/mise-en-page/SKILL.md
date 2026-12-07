---
name: mise-en-page
description: Metteur en page de Louis. Transforme une demande ou un brief client en contenu de page (phase A : plan, une idée par section, layout choisi dans une grande banque avec pour / contre, textes exacts), puis en sections propres dans Figma via Figwright (phase B : grille 12 colonnes, traits, jointures, bandes, items clonés du template, emplacements d'illustration séparés). Sait aussi « refaire cette section » à partir d'une capture ou d'une référence. À utiliser quand Louis demande une page, une landing, une mise en page, une structure, un fil de fer, des sections, ou de refaire une section. Les illustrations ne sont jamais dessinées ici : elles passent par brief-illustration puis illustrateur.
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
2. Pour chaque section, ouvrir `anatomie/<type>.md` du layout choisi et la reproduire **item par item** :
   - cloner les items du template (en-tête, cartes, rangée de chiffres, onglets…) par leurs nœuds (`clone_node` + `reparent_nodes`), jamais une section entière quand la landing doit être nouvelle (règle du 08/11) ;
   - poser les traits `#D6D0C8`, une **jointure ronde** (6077:11) à chaque croisement, la **bande hachurée** entre deux sections (6001:661 / 6001:665) ;
   - respecter les espacements (en-tête → grille 60, surtitre → titre 8, titre → intro 16) et les rôles typo de `grille-et-items.md` §2 ;
   - écrire les textes de `contenu.md` (Inter ; recréer les textes Switzer / Inter Tight) ;
   - à la place de chaque illustration : un **emplacement** gris nommé `Illustration · L × H · <n°>-<lettre> · <bénéfice>` à la taille exacte du layout.
3. Décors (motifs, lumière, bandes) : cloner les nœuds de `grille-et-items.md` §6. **Tuiles bleues et barres de lumière : uniquement avec les outils de `../illustration-systeme/motifs/TEXTURES.md`** (taille exacte de l'emplacement, jamais un cadre étiré). Pas de section sombre au milieu.
4. `get_screenshot` de la page entière ; vérifier avec le Contrôle ci-dessous ; corriger (2 tours au plus).
5. Écrire `sorties/<projet>/emplacements.md` (gabarit `gabarits/emplacements.md`) avec le nœud de chaque emplacement.
6. Montrer la capture et `emplacements.md` à Louis. La suite : `brief-illustration` (qui lit `emplacements.md`), puis `illustrateur`.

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
- [ ] Grille : contenu entre 150 et 1290, rails, traits `#D6D0C8`, jointures rondes à tous les croisements, bandes hachurées entre les sections.
- [ ] Hero centré, illustration en dessous ; aucun gauche/droite hors d'une case.
- [ ] Rythme : jamais deux layouts de même forme à la suite ; ≥ 6 layouts ; un bloc saturé ; seul le pied de page sombre.
- [ ] Typo : uniquement les rôles de `grille-et-items.md` §2 ; aucune taille inventée.
- [ ] Textes : ceux de `contenu.md`, aux bonnes longueurs ; pas de texte qui déborde.
- [ ] Chaque illustration est un emplacement nommé, à la bonne taille, listé dans `emplacements.md`.
- [ ] Pas de lueur gratuite, pas de texture de fond inventée.

## Quand Louis donne un retour
1. L'écrire en règle avec sa nuance dans le bon fichier (`contenu.md`, `layouts.md` pour un pour / contre, `grille-et-items.md` pour une mesure).
2. L'ajouter à `journal-des-retours.md`.
3. Ne l'appliquer qu'aux cas qui lui ressemblent.

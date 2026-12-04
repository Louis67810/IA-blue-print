# Composer un trajet quand aucun skill ne couvre la demande

Demande de Louis (02/12/2026) : si on lui demande un storyboard et qu'aucun skill n'existe, l'IA doit lire les skills, comprendre **comment ils règlent ce genre de problème**, et réutiliser les bons morceaux. « Pas de skill » n'est donc jamais une réponse finale.

## Le raisonnement commun à tous les skills
Chaque skill de Louis répond aux mêmes six questions. Un nouveau format aussi.

| Question | Où elle est le mieux résolue | Ce qu'on prend |
|---|---|---|
| **1. Comprendre** : pour qui, quel problème, quelle action, quelles preuves ? | `mise-en-page/references/contenu.md` §2, point 1 | la fiche : produit, cible, problème du lecteur, action voulue, preuves réelles. Ce qui manque se note, ne s'invente pas |
| **2. Raconter** : dans quel ordre ? | `contenu.md` §2, points 2 et 3 | la progression (promesse → problème → solution → preuve → action) ; **une unité = une idée**, écrite « On retient : … » |
| **3. Structurer** : quelle forme pour chaque unité ? | `contenu.md` §3 et §4 (page) ; `ruff-visuels-linkedin/SKILL.md` « Méthode », point 1 (suite de slides) ; `rendu-iso/SKILL.md` « Méthode », point 1 (étapes animées) | choisir la forme **selon l'idée**, pas par habitude ; varier le rythme. Si le format mêle texte et image (diapo, slide, e-mail), **monter aussi la mise en page de base** : `mise-en-page/SKILL.md` phase B étape 2 et `grille-et-items.md` (typo, items, traits), vrais textes, illustrations en emplacements vides nommés |
| **4. Trouver l'image** : comment montrer l'idée ? | `brief-illustration/references/methode/du-benefice-au-concept.md`, puis `mecaniques.md` | le bénéfice → le moment-preuve → le contraste → la mécanique ; plusieurs idées, notées |
| **5. Dessiner** : avec quelles pièces, quel style ? | `illustrateur/SKILL.md` et `illustrateur/references/banque.md` ; `brief-illustration/references/da.md` et `regles.md` | composer avec les pièces existantes, textes réels, style de la DA |
| **6. Contrôler** : est-ce bon ? | « Contrôle » de `brief-illustration`, `contenu.md` §6 ; pour un réseau, `posts-x/SKILL.md` « Règles transverses » | lisible en 3 secondes, une idée par unité, rien d'inventé |

## Méthode
1. **Nommer le livrable et son unité.** Page = section, carrousel = slide, storyboard = plan, présentation = diapo, e-mail = bloc, affiche = une seule unité.
2. **Dire ce que ce format a de différent** d'une page : le temps, le geste (glisser, défiler), la taille, la lecture à voix haute, l'absence de clic. C'est cette partie, et elle seule, qu'aucun skill ne donne.
3. **Passer les six questions.** Sauter celles que Louis a déjà réglées (copie fournie → 1 et 2 se lisent dans la copie, sans la réécrire). Pour chaque question gardée, **ouvrir vraiment le passage cité**, pas tout le skill, et écrire :
   - **Je prends** : la méthode utile ;
   - **Je traduis** : ce que cela devient dans ce format ;
   - **Je laisse** : les règles propres au format d'origine (largeurs, grille 12 colonnes, longueurs de texte, nombre de variantes…). Appliquer une règle de page à un autre format est l'erreur la plus probable.
4. **Compléter le trou** (point 2) avec des choix simples, marqués « **hypothèse** », pour que Louis puisse les corriger. Ne pas les présenter comme ses règles.
5. **Garder les interdits de Louis** quel que soit le format : pas d'objet symbolique, pas de mot-clé illustré, pas de lueur gratuite, aucune preuve inventée, une seule référence suivie de près. Ils sont dans `regles.md`.
6. **Avancer par paliers** : d'abord le plan écrit (questions 1 à 4 faites pour de vrai : la fiche, puis toutes les unités remplies avec leur idée, leur image et leurs textes) ⏸ ; puis **une seule unité dessinée** ⏸ ; puis le reste. Sans skill éprouvé, on ne produit pas vingt images d'un coup.
   **Format qui mêle texte et image** (pitch deck, présentation, carrousel, e-mail), quatre paliers : arguments et textes de chaque unité ⏸ ; mise en page de base avec emplacements vides ⏸ (une unité d'abord, puis toutes) ; idées d'illustration pour ces emplacements ⏸ ; dessin. Les idées d'image viennent **après** la mise en page, car la taille de l'emplacement les change. Pas d'illustration sur une unité qui s'en passe (chiffres, équipe, tableau).
7. **Garder ce qui marche.** Quand Louis a validé un premier résultat, proposer d'en faire un vrai skill avec le trajet et ses corrections. Ne pas le créer sans son accord.

Si un skill existant couvre la demande, ne pas composer : prendre ce skill. S'il n'en couvre qu'une partie, l'utiliser pour cette partie et composer le reste.

## Exemple travaillé : un storyboard dans Figma
Cet exemple montre **comment traduire**. Il ne remplace pas la lecture des passages : l'idée de chaque plan se trouve avec la vraie méthode, pas avec ce tableau.

**Unité** : le plan. **Différent d'une page** : le temps. Le spectateur ne choisit pas ce qu'il regarde, et chaque image dépend de la précédente.

| Étape | Je prends | Je traduis | Je laisse |
|---|---|---|---|
| 1. Comprendre | la fiche de `contenu.md` §2 | + où la vidéo est vue, sa durée, avec ou sans son | |
| 2. Raconter | la progression, une unité = une idée | la suite des moments : accroche → problème → déclencheur → résultat → action | surtitres, boutons, FAQ, offres |
| 3. Structurer | une forme selon l'idée, varier le rythme | pour chaque plan : durée, cadrage (large, moyen, gros plan), texte à l'écran, voix | les layouts L01 à L70, la grille 12 colonnes |
| 4. Trouver l'image | l'échelle en 6 marches de `brief-illustration` | le **contraste devient le mouvement** : l'état avant est le début du plan, le moment-preuve sa fin. Une mécanique pour un moment, pas une par image | 3 variantes par image ; « un objet n'apparaît qu'une fois » : ici le même objet **doit** revenir d'un plan à l'autre |
| 5. Dessiner | les pièces et le style d'`illustrateur` | un cadre par plan, posés côte à côte ; partir du plan précédent **cloné** et ne changer que ce qui bouge ; sous chaque cadre : durée, action, texte, voix, passage au plan suivant | le format 569 × 597 |
| 6. Contrôler | lisible en 3 secondes, une idée par plan | comprendre l'histoire **sans les notes**, en regardant seulement les cadres dans l'ordre ; la somme des durées tombe juste | le rythme de page |

**Hypothèses à faire valider** : format 16:9 en 1920 × 1080 (9:16 en 1080 × 1920 pour un réel ou une story), 6 à 10 plans pour 30 secondes, 2 à 5 secondes par plan.

**Livrable** : le storyboard, donc des images fixes et leurs notes. Pas une vidéo animée.

## Deuxième exemple : un pitch deck
**Unité** : la diapo. **Différent d'une page** : quelqu'un parle par-dessus (ou le deck est lu seul : à demander), et le lecteur est souvent un **investisseur**, pas le client final. Deux fiches donc : l'ICP du produit (il prouve que le problème est réel) et celui à qui on présente (ce qu'il doit croire pour dire oui).

| Étape | Je prends | Je traduis | Je laisse |
|---|---|---|---|
| 1. Comprendre | la fiche de `contenu.md` §2 | les deux fiches ci-dessus, puis la liste des **arguments**, chacun avec sa preuve réelle ou « à fournir » | |
| 2. Raconter | une unité = une idée | un argument par diapo ; le titre **dit l'argument** (« Les kinés perdent 4 h par semaine », si c'est vrai), pas le thème (« Problème ») | l'ordre d'une landing, les boutons |
| 3. Mettre en page | phase B de `mise-en-page`, typo et items | un cadre 1920 × 1080 par diapo, mêmes marges et même place du titre partout, tailles de texte agrandies, emplacements vides | largeur 1440, rails, bandes entre sections |
| 4. Trouver l'image | `brief-illustration` en entier, à la taille de l'emplacement | une idée par diapo qui en a besoin | |
| 5. Dessiner | `illustrateur` | dans l'emplacement | |
| 6. Contrôler | les contrôles des skills | lire **seulement les titres** à la suite : l'histoire tient debout | |

**Hypothèses à faire valider** : 10 à 12 diapos, 16:9. Marché, traction, équipe, montant demandé : jamais inventés, laissés « à fournir ».

## Autres formats, pour démarrer
| Demande | Unité | Différent | Au plus près |
|---|---|---|---|
| Script vidéo seul | plan | le temps, la voix | questions 1 et 2 seulement, puis le découpage en plans |
| Présentation (autre qu'un pitch) | diapo | quelqu'un parle par-dessus | `contenu.md` §2 pour l'histoire, `brief-illustration` pour les visuels |
| Carrousel d'un client autre que Ruff | slide | le geste de glisser, la première slide doit arrêter | ossatures de `ruff-visuels-linkedin` sans son style, puis questions 4 et 5 |
| Publicité, bannière, affiche | une image | une seconde d'attention | question 1, puis 4 et 5 ; pas de structure de page |
| E-mail | bloc | étroit, images parfois bloquées | questions 1 à 3 ; l'essentiel doit tenir en texte |

# Carte des savoir-faire

Une carte, pas un itinéraire. Elle dit où se trouve chaque savoir-faire et ce qui est fragile. L'ordre, le point d'entrée et ce qu'on utilise dépendent de la demande.

État au 03/12/2026. La liste des skills de la session fait foi : un skill peut être apparu ou avoir disparu depuis.

## Les fiches : ce que chacun accepte, ce qu'il rend
Chaque skill est une pièce avec des entrées et une sortie. On les relie quand la sortie de l'un est l'entrée qui manque à l'autre. Si une fiche et le SKILL.md se contredisent, le SKILL.md fait foi.

« Entrée » = l'un **ou** l'autre, sauf « + ». Le savoir-faire entre parenthèses peut servir hors du format du skill.

### `mise-en-page` · les textes
- **Entrée** : un sujet ou une demande ; un brief client ; un site ou une page à reprendre.
- **Sortie** : `contenu.md` : cible, plan, une idée par section, textes exacts, emplacements d'illustration avec leur bénéfice.
- **S'en servir quand** : il manque les mots ou l'ordre des idées.
- **Pas quand** : la copie est déjà bonne.
- (Comprendre une cible et faire avancer un lecteur : `mise-en-page/references/contenu.md` §2. Utile pour un deck, une vidéo, un e-mail.)

### `mise-en-page` · la structure
- **Entrée** : une copie (page ou section) ; une capture ou une section à refaire ; une section Figma sélectionnée.
- **Sortie** : sections réelles dans Figma, illustrations en emplacements vides à la bonne taille, et `emplacements.md`. **Ou en web** (08/12) : la même page en HTML avec la banque de sections convertie (`mise-en-page/web/page.py`, voir son `LISEZ-MOI.md`).
- **S'en servir quand** : les mots existent et il faut leur donner une forme.
- **Pas quand** : la section est déjà montée et il ne manque qu'une image.
- (Choisir une structure selon l'idée : `layouts.md`, `banque-sections-projet.md`.)

### `brief-illustration` · l'idée d'une image
- **Entrée** : une copie ; un bénéfice ; une section Figma (texte et taille lus dedans) ; l'un d'eux **+** une image que Louis veut comme référence.
- **Sortie** : un brief : 3 variantes écrites, éléments placés, textes exacts, schéma de structure. Rien de dessiné.
- **S'en servir quand** : on sait quoi dire, pas quoi montrer.
- **Pas quand** : l'image à suivre est déjà choisie et son sens est clair, ou le brief existe.
- (Transformer un bénéfice en moment visible : `references/methode/`. Utile pour un plan de vidéo, une affiche, une slide.)

### `illustrateur` · le dessin
- **Entrée** : un brief ; **une image** (capture, référence, croquis) à refaire dans la DA ; une image **+** un texte (l'image donne la structure, le texte donne le sens) ; une illustration Figma **+** un retour.
- **Sortie** : l'illustration dans Figma, en calques modifiables, à la taille demandée. **Ou en web** (08/12) : la même illustration en HTML/SVG avec les mêmes pièces (`illustrateur/web/kit.py`, voir son `LISEZ-MOI.md`), quand Louis la veut sur un site ou que Figma n'est pas ouvert.
- **S'en servir quand** : on sait quoi montrer et il faut le dessiner.
- **Pas quand** : il n'y a qu'un titre ou un bénéfice, sans image ni brief : l'idée manque, voir `brief-illustration`.

### `illustration-systeme` · textures, rendu HTML, bibliothèque
- **Entrée** : un cadre Figma à habiller (tuiles bleues, barres de lumière) ; une scène voulue en HTML ou en image.
- **Sortie** : textures posées à la taille exacte ; ou une scène HTML / PNG / SVG.
- **S'en servir quand** : il faut un décor de hero, ou une scène libre **hors** de Figma. Une illustration de la DA sur le web passe plutôt par `illustrateur` (kit web : mêmes pièces que Figma).
- **Pas quand** : on veut une illustration dans Figma : c'est `illustrateur`, qui peut venir chercher ici une technique.

### `ruff-visuels-linkedin` · visuels LinkedIn
- **Entrée** : un sujet ; le texte d'un post ; un site à analyser ou à comparer ; un visuel existant **+** un retour.
- **Sortie** : carrousel ou image de post dans Figma, exportés en PNG et PDF.
- **S'en servir quand** : c'est pour LinkedIn et pour Ruff.
- **Pas quand** : autre marque (prendre l'ossature, pas le style), ou X.
- (Raconter en slides selon le type de contenu ; captures de sites : `outils/`.)

### `posts-x` · posts X
- **Entrée** : un travail déjà fait (site en ligne, maquette, capture, illustration) ; un post à analyser ; des liens de référence.
- **Sortie** : concept, description ou fabrication du visuel, 3 légendes en anglais.
- **S'en servir quand** : il y a quelque chose à montrer sur X.
- **Pas quand** : il n'y a encore rien à montrer.
- (Trouver la tension qui arrête le regard : `posts-x/references/concepts.md`. Utile pour toute accroche.)

### `rendu-iso` · scène isométrique animée
- **Entrée** : le métier d'un client ; une image isométrique à animer.
- **Sortie** : une scène animée en HTML, et un bloc à coller dans un site. Pas de fichier vidéo.
- **S'en servir quand** : un métier ou un flux physique se raconte par un trajet, sur un site.
- **Pas quand** : il faut une illustration dans la DA, ou une vidéo montée.

### `framer` · site Framer
- **Entrée** : un projet Framer **+** ce qu'il faut y changer ou y construire ; une capture ou une maquette à y reproduire.
- **Sortie** : le site modifié, publié si Louis le demande.
- **S'en servir quand** : le travail doit vivre dans Framer.
- **Pas quand** : l'idée ou la maquette n'est pas encore décidée.

### Cas limites
- **Capture d'une section entière avec des images** : la section va à `mise-en-page`. Si Louis veut aussi les images, chaque image de la capture est déjà une entrée pour `illustrateur` ; pas besoin de passer par l'idée.
- **HTML : `illustration-systeme` ou `rendu-iso` ?** Un lieu ou un objet en volume, avec quelque chose qui circule : `rendu-iso`. Une carte ou une scène d'interface à plat : `illustration-systeme`.
- **Instagram ou autre réseau** : ossature de `ruff-visuels-linkedin`, charte du client, format du réseau.
- **D'un skill à l'autre, s'arrêter ou continuer ?** Entre l'idée et le dessin, montrer les pistes si plusieurs se valent. Si Louis a demandé le dessin et qu'une piste domine, l'annoncer et continuer.

### Ce qui manque
Pas sur ce PC : `ruff-design` (illustrations du site Ruff, à signaler si la demande en a besoin). Aucun skill ne **sort** un storyboard, une présentation, une affiche ou une identité de marque : on les fait en empruntant les savoir-faire entre parenthèses (voir `cas.md`). Une vidéo animée finie n'est pas faisable avec ces skills : le dire.

## Ce qui est fragile (ici, suivre les règles à la lettre)
Le chemin est libre, ces points ne le sont pas : ce sont des décisions de Louis ou des endroits où l'improvisation casse le travail.
- **Le style et les interdits** : `brief-illustration/references/da.md` et `regles.md`. **Les ouvrir dès qu'on décrit une image, même en mots** (storyboard, idée, affiche) : un interdit écrit finit dessiné. Les pièges qui reviennent : avion de papier pour « envoyé », coche pour « réussi », ampoule, cadenas, horloge. Montrer ce qui se passe vraiment à la place (le message arrive chez le client, le créneau se remplit). Entre autres : pas d'objet symbolique, pas de lueur gratuite, pas de section sombre au milieu d'une page. Le style Botwise vaut pour le projet en cours ; un autre client a sa propre charte.
- **Les références** : seulement les images et sections « bon pour ce projet », une seule par création, suivie de près. Mélanger plusieurs références donne un résultat mou. `banque-nappe` seulement si Louis la demande.
- **La vérité** : aucun chiffre, client, avis ou résultat inventé. Cela vaut aussi pour les **fonctions du produit, les délais et les promesses** (« prêt en une après-midi », « propose le créneau à un autre ») : partir de ce que Louis a dit que le produit fait. Une fonction qu'on suppose se signale à côté, et l'histoire ne doit pas reposer dessus. Ce qui manque s'écrit « à fournir ».
- **La copie de Louis** : on ne la remplace pas en douce. Si c'est elle le problème, le dire et **proposer mieux à côté** (une ou deux versions concrètes, sans preuve inventée), puis continuer avec sa préférée en hypothèse. Signaler sans proposer n'aide pas.
- **Figma** : vérifier qu'on est dans le bon fichier, cloner les vrais composants, ne rien supprimer du travail existant, textures uniquement avec leurs outils et à la taille exacte. Suivre la marche technique du skill concerné.
- **Web** : composer avec les pièces et sections du kit (`kit.py`, `page.py`), jamais refaire une pièce à la main en CSS ; contrôler avec la capture (`rendu`) comme dans Figma.
- **La taille de l'emplacement** : elle change l'idée elle-même. La connaître avant de chercher une image, quand l'image va dans une mise en page.

## Une page entière par plusieurs agents (Palier, 16/12)
Quand Louis demande une page complète « avec des agents », un agent neuf par rôle, l'un après l'autre : textes et mise en page, idées, dessin, assemblage. Chacun lit son skill et les fichiers du précédent. Ce qui a compté :
- **Relire entre deux agents** et compléter. Les textes étaient justes, mais il manquait la scène où tout se relie ; l'ajouter avant les idées a coûté dix lignes.
- **Rendre les images et les renvoyer à l'illustrateur** au moins une fois, instants de l'animation compris. C'est là qu'on voit les cartes vides au départ, les courants trop rapides, une image creuse parce qu'elle refuse tout exemple (un devis sans montant). Dans une **image**, un exemple fictif crédible est permis ; dans les textes de la page, non.
- Avec Codex, Chrome ne tourne pas dans son bac à sable : l'agent écrit, un autre rend les images. Consignes réutilisables : `../../mise-en-page/web/exemples/site-palier/prompts/`.

## Banques
- Illustrations : `brief-illustration/references/banque/` (statut `project` dans `index.json`).
- Sections : `mise-en-page/references/banque-sections-projet.md` (structure seulement).
- Posts X : `posts-x/references/`. LinkedIn : `ruff-visuels-linkedin/banque/`.

## Corrections de Louis
Ce sont des façons de penser à retenir, pas des règles à appliquer mot pour mot.
- Une landing qui part de rien mérite toute la chaîne. Une section dont la copie existe n'a besoin que de l'idée et du dessin.
- Un format sans skill n'est pas une impasse : regarder comment les autres skills règlent ce genre de problème et reprendre ce qui sert.
- « C'est trop protocole » : toutes les demandes ne passent pas par les mêmes étapes. Comprendre d'abord, mobiliser ensuite.
- 03/12 : chaque skill se choisit par ce qu'il accepte et ce qu'il rend, pas par sa place dans une chaîne. Le même skill peut recevoir des choses différentes : `illustrateur` part d'un brief **ou** d'une image.

# Carte des savoir-faire

Une carte, pas un itinéraire. Elle dit où se trouve chaque savoir-faire et ce qui est fragile. L'ordre, le point d'entrée et ce qu'on utilise dépendent de la demande.

État au 02/12/2026. La liste des skills de la session fait foi : un skill peut être apparu ou avoir disparu depuis.

## Ce que chaque skill sait vraiment
| Skill | Sa vraie force (souvent utile hors de son format) | Sa limite |
|---|---|---|
| `mise-en-page` | comprendre une cible et un problème, faire avancer un lecteur, donner une seule idée à chaque bloc (`references/contenu.md`) ; choisir une structure selon l'idée (`layouts.md`, `banque-sections-projet.md`) ; monter proprement dans Figma (phase B, `grille-et-items.md`) ; faire une section seule ou en refaire une | pensé pour une page web de 1440 ; ne dessine pas d'illustration |
| `brief-illustration` | transformer un bénéfice en image : le moment où il se produit, le contraste, la mécanique (`references/methode/`). C'est la méthode d'idée la plus solide de l'ensemble | n'ouvre pas Figma ; ses 3 variantes et son format bento sont pour des illustrations de site |
| `illustrateur` | dessiner dans Figma avec les pièces de la DA (`references/banque.md`) | version 0, peu testée ; a besoin d'une idée claire |
| `illustration-systeme` | scène ou carte directe, refaire une illustration d'après une capture, tuiles bleues et barres de lumière (`motifs/TEXTURES.md`) | gros skill : n'ouvrir que la partie utile |
| `ruff-visuels-linkedin` | raconter en slides (ossatures selon le contenu), composants réels, captures de sites (`outils/`) | style Ruff : pour un autre client, prendre l'ossature, pas le style |
| `posts-x` | trouver la tension qui arrête le regard, choisir un angle qui a déjà marché (`references/concepts.md`) ; utile pour toute accroche | légendes et formats propres à X |
| `rendu-iso` | raconter un métier par un trajet qui s'allume, scène animée pour un site | HTML, pas de vidéo montée |
| `framer` | modifier ou publier un site Framer | ne conçoit pas |

Pas sur ce PC : `ruff-design` (illustrations du site Ruff, à signaler si la demande en a besoin). Pas de skill dédié : storyboard, animation vidéo finie, présentation, affiche, identité de marque. Cela n'empêche pas de faire les formats fixes, voir `cas.md`. Une vidéo animée finie, elle, n'est pas faisable avec ces skills : le dire.

## Ce qui est fragile (ici, suivre les règles à la lettre)
Le chemin est libre, ces points ne le sont pas : ce sont des décisions de Louis ou des endroits où l'improvisation casse le travail.
- **Le style et les interdits** : `brief-illustration/references/da.md` et `regles.md`. **Les ouvrir dès qu'on décrit une image, même en mots** (storyboard, idée, affiche) : un interdit écrit finit dessiné. Les pièges qui reviennent : avion de papier pour « envoyé », coche pour « réussi », ampoule, cadenas, horloge. Montrer ce qui se passe vraiment à la place (le message arrive chez le client, le créneau se remplit). Entre autres : pas d'objet symbolique, pas de lueur gratuite, pas de section sombre au milieu d'une page. Le style Botwise vaut pour le projet en cours ; un autre client a sa propre charte.
- **Les références** : seulement les images et sections « bon pour ce projet », une seule par création, suivie de près. Mélanger plusieurs références donne un résultat mou. `banque-nappe` seulement si Louis la demande.
- **La vérité** : aucun chiffre, client, avis ou résultat inventé. Cela vaut aussi pour les **fonctions du produit, les délais et les promesses** (« prêt en une après-midi », « propose le créneau à un autre ») : partir de ce que Louis a dit que le produit fait. Une fonction qu'on suppose se signale à côté, et l'histoire ne doit pas reposer dessus. Ce qui manque s'écrit « à fournir ».
- **La copie de Louis** : on ne la remplace pas en douce. Si c'est elle le problème, le dire et **proposer mieux à côté** (une ou deux versions concrètes, sans preuve inventée), puis continuer avec sa préférée en hypothèse. Signaler sans proposer n'aide pas.
- **Figma** : vérifier qu'on est dans le bon fichier, cloner les vrais composants, ne rien supprimer du travail existant, textures uniquement avec leurs outils et à la taille exacte. Suivre la marche technique du skill concerné.
- **La taille de l'emplacement** : elle change l'idée elle-même. La connaître avant de chercher une image, quand l'image va dans une mise en page.

## Banques
- Illustrations : `brief-illustration/references/banque/` (statut `project` dans `index.json`).
- Sections : `mise-en-page/references/banque-sections-projet.md` (structure seulement).
- Posts X : `posts-x/references/`. LinkedIn : `ruff-visuels-linkedin/banque/`.

## Corrections de Louis
Ce sont des façons de penser à retenir, pas des règles à appliquer mot pour mot.
- Une landing qui part de rien mérite toute la chaîne. Une section dont la copie existe n'a besoin que de l'idée et du dessin.
- Un format sans skill n'est pas une impasse : regarder comment les autres skills règlent ce genre de problème et reprendre ce qui sert.
- « C'est trop protocole » : toutes les demandes ne passent pas par les mêmes étapes. Comprendre d'abord, mobiliser ensuite.

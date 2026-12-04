# Trajets (état au 02/12/2026)

## Les skills disponibles
| Skill | Fait | Ne fait pas | État |
|---|---|---|---|
| `mise-en-page` phase A | demande → plan de page, une idée par section, textes exacts | dessiner | en service |
| `mise-en-page` phase B | contenu → sections dans Figma, avec emplacements d'illustration vides ; refait une section d'après une capture | dessiner les illustrations | en service, Figma (Figwright) requis |
| `brief-illustration` | copie ou bénéfice → idées notées, 3 variantes, brief écrit, schéma de structure | dessiner, ouvrir Figma | en service. Sa méthode (bénéfice → idées → référence unique → contrôle) sert de **noyau** en attendant un noyau séparé |
| `illustrateur` | brief validé → illustration dans Figma, avec la banque de composants | trouver l'idée | version 0, peu testée, Figma requis |
| `illustration-systeme` | scène ou carte illustrée directe ; refaire une illustration d'après une capture ; outils de textures (`motifs/TEXTURES.md`) | page entière | en service |
| `ruff-visuels-linkedin` | carrousel LinkedIn, couverture, slide, post à image unique, au style Ruff | autre marque que Ruff, post X | en service, Figma requis |
| `posts-x` | post X / Twitter à partir d'un travail existant : concept, visuel, légende | post LinkedIn | en service |
| `rendu-iso` | scène isométrique animée pour un site (HTML à intégrer) | vidéo montée, storyboard | en service |
| `framer` | modifier ou publier un site dans Framer | concevoir la page | en service |
| script ou storyboard motion | plans, durées, mouvements | | pas de skill dédié : trajet composé (`composer.md`) |
| `ruff-design` | illustrations du site Ruff Agency | | **pas installé sur ce PC** : le signaler pour toute demande sur le site Ruff |

## Points d'entrée de la chaîne page
Quatre étapes qui marchent aussi **séparément** : ① textes (`mise-en-page` A), ② structure (`mise-en-page` B, ou « Une seule section »), ③ idées d'illustration (`brief-illustration`), ④ dessin (`illustrateur`).

| Louis a déjà | Il veut | Étapes |
|---|---|---|
| rien | une landing ou une page | ① ② ③ ④ |
| la copie de la page | la page | ② ③ ④ |
| la copie d'une section | **cette section seule** | ② « Une seule section » (idée de structure + construction), puis ③ ④ seulement si la section a une illustration |
| rien, juste le sujet d'une section | une section | écrire la copie de cette section (① limité à elle), puis ligne du dessus |
| une section construite, illustrations vides | les illustrations | ③ ④ |
| une copie ou un bénéfice | des idées | ③ |
| une copie ou un bénéfice | une illustration dessinée | ③ ④ |
| un brief validé | l'illustration | ④ |

## Les trajets types
| Demande | Trajet | Banque |
|---|---|---|
| Landing ou page complète | `mise-en-page` A → `mise-en-page` B → `brief-illustration` → `illustrateur` | sections, puis illustrations |
| Textes ou plan d'une page seulement | `mise-en-page` A | sections |
| Copie déjà écrite, à mettre en page | `mise-en-page` B, puis illustrations si demandées | sections |
| **Une seule section, copie fournie** | `mise-en-page`, partie « Une seule section » → `brief-illustration` → `illustrateur` s'il y a une illustration. Jamais la phase A | sections, puis illustrations |
| Refaire une section (capture ou sélection) | `mise-en-page`, partie « Refaire une section » | sections |
| Idées ou briefs d'illustration | `brief-illustration` | illustrations |
| Dessiner une illustration depuis un texte | `brief-illustration` → `illustrateur` | illustrations |
| Brief déjà validé, à dessiner | `illustrateur` | aucune |
| Refaire une illustration d'après une capture | `illustration-systeme` | aucune (la capture donne la structure) |
| Tuiles bleues ou barres de lumière d'un hero | `illustration-systeme`, uniquement `motifs/TEXTURES.md` | aucune |
| Carrousel ou post image LinkedIn Ruff | `ruff-visuels-linkedin` ; avec `brief-illustration` avant, pour l'idée seulement, si le message est abstrait | celle du skill |
| Post X | `posts-x` | celle du skill |
| Scène animée du métier d'un client, pour un site | `rendu-iso` | aucune |
| Storyboard, script vidéo | **composé**, voir `composer.md` (exemple travaillé) | illustrations |
| Vidéo animée finie | storyboard composé, puis l'animation elle-même : aucun skill ne la fait, le dire | illustrations |
| Pitch deck, présentation | **composé**, voir `composer.md` (exemple travaillé) : arguments et textes → mise en page de base → idées → dessin | sections (structure), puis illustrations |
| Tout autre format sans skill | **composé**, voir `composer.md` | selon l'étape |
| Modifier un site Framer en ligne | `framer` | aucune |
| Retour sur un travail livré | le skill qui l'a produit (il a son journal de retours) | celle du skill |

## Les banques
- **Illustrations** : `brief-illustration/references/banque/`, seulement `statut: project` dans `index.json`. Une deuxième banque, `references/banque-nappe/` (173 illustrations du site « Nappe » de Louis), ne sert que si Louis la demande.
- **Sections** : `mise-en-page/references/banque-sections-projet.md`, les 28 « bon pour ce projet ».
- Pas encore de banque commune de posts, de carrousels ou de motion.

Ces deux banques ont été triées pour le projet en cours (style Botwise). Pour un **autre client**, le dire : la structure reste utilisable, le style non.

## Pièges
- « Post » sans réseau : LinkedIn et X ont deux skills différents → c'est une vraie question à poser.
- « Une illustration animée » pour un site → `rendu-iso` si c'est une scène isométrique ou un métier ; une vidéo à monter → storyboard composé (`composer.md`).
- « Une image pour mon post » : le livrable est le post, pas l'illustration.
- « Refais ça » avec une capture : regarder si c'est une section entière (`mise-en-page`) ou une seule illustration (`illustration-systeme`).
- Carrousel pour un client autre que Ruff : `ruff-visuels-linkedin` clone le style Ruff → le signaler.

## Cas tranchés par Louis
Ajouter ici « demande → bon trajet » à chaque correction.
- 02/12 : « crée-moi une section » avec la copie déjà écrite → seulement l'idée et le dessin de cette section, pas la chaîne page entière.
- 02/12 : « crée un storyboard » sans skill dédié → lire les skills, comprendre leur méthode et composer : un peu du copy pour comprendre la cible, la structure, les bénéfices transformés en idées, puis le dessin.

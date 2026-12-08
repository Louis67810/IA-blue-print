# Les 8 skills

La version de travail de ces fiches (entrée, sortie, quand, pas quand) est dans [carte.md](../skills/aiguilleur/references/carte.md), que l'IA lit pour choisir. Ici : où sont les choses, et ce qui a vraiment été essayé au 04/12/2026.

| Skill | Ce qu'on lui donne → ce qu'il rend | Maturité |
|---|---|---|
| `aiguilleur` | une demande floue ou mélangée → le bon chemin, ou le travail fait en combinant les autres | testé par écrit sur 12 demandes, bon skill choisi à chaque fois |
| `mise-en-page` | une demande, une copie ou une capture → des textes, puis des sections dans Figma | testé sur plusieurs landings ; garde tendance à laisser des sections « à fournir » |
| `brief-illustration` | une copie ou un bénéfice → 3 variantes décrites, avec schéma | le plus travaillé, beaucoup de retours de Louis intégrés |
| `illustrateur` | un brief ou une image → l'illustration dans Figma | testé 2 fois depuis un brief, jamais dessiné depuis une image |
| `illustration-systeme` | un cadre ou une scène → des textures Figma, ou une illustration HTML | textures vérifiées au pixel ; partie HTML plus ancienne |
| `ruff-visuels-linkedin` | un sujet ou un post → un carrousel ou une image dans Figma, en PNG et PDF | utilisé sur 6 sujets (dossier `exemples/`) |
| `posts-x` | un travail fini → un concept, un visuel, 3 légendes en anglais | idées proposées, pas encore validées par Louis |
| `rendu-iso` | un métier → une scène isométrique animée en HTML | 4 exemples complets |

## aiguilleur
- `SKILL.md` : la façon de penser. `references/carte.md` : les fiches et les points fragiles. `references/cas.md` : des demandes variées et pourquoi leur chemin change.
- `archives/` : les versions précédentes, dont celle en protocole que Louis a refusée.

## mise-en-page
- `references/contenu.md` : écrire les textes (cible, une idée par section, longueurs).
- `references/layouts.md` : environ 55 structures avec pour et contre. `banque-sections-projet.md` : 28 sections choisies par Louis. `banque-sections.md` : les structures dans Figma.
- `references/grille-et-items.md` : les mesures exactes. `references/anatomie/` : chaque section du modèle découpée (`hero-corrige-louis.md` fait foi).
- `gabarits/` : la forme des fichiers rendus. `sorties/page-v3/` : l'exemple Délesto.
- `web/` (08/12) : la même phase B en page HTML. `page.py` pose les sections de la banque (exportées de Figma et vérifiées, `sections.json`, `sections/`), change leurs textes et y met les illustrations. Mode d'emploi et écarts mesurés : `web/LISEZ-MOI.md`.

## brief-illustration
- `references/methode/` : du bénéfice au concept. C'est la partie à soigner si les idées sont faibles.
- `references/da.md` (style), `regles.md` (règles de Louis), `exemples.md` (à éviter / à faire).
- `references/banque/` : 114 images, dont 37 « bon pour ce projet » (statut `project` dans `index.json`). `banque-nappe/` : 173 autres, seulement si Louis la demande. Ces images viennent d'autres créateurs : elles inspirent une structure, elles ne se republient pas.
- `gabarit-brief.md`, `journal-des-retours.md`, `sorties/`.

## illustrateur
- `references/banque.md` : les 64 composants Figma (ids, tailles, usages) et les styles. `references/banque/*.jpg` : leurs images.
- `journal.md` : pièces manquantes, pièges, écarts. À lire avant chaque dessin.
- `sorties/delesto-variantes-03-12/` : les derniers résultats.
- `web/` (08/12) : le kit pour dessiner en HTML/SVG. Les 97 pièces de la banque exportées de Figma (`pieces/`, `pieces.json`, `catalogue.png`), les styles de la DA (`kit.css`), les polices, `kit.py` pour composer et capturer, et `outils/figma_vers_web.py` qui convertit n'importe quel nœud Figma et le compare au rendu Figma. Mode d'emploi : `web/LISEZ-MOI.md`.

## illustration-systeme
Le plus gros et le plus ancien. Ce qui sert encore :
- `motifs/TEXTURES.md`, `tuiles.py`, `lumiere.py` : tuiles bleues et barres de lumière, à la bonne taille sans étirer.
- `pages/grille.md`, `pages/grammaire.md` : grille, palette et ordre des sections, cités par `mise-en-page`.
- `moteur/`, `styles/`, `catalogue/`, `bibliotheque/` : illustrations en HTML et SVG.
- `retours/` : retours de Louis sur les pages Escale et Pointé.

## ruff-visuels-linkedin
- `references/regles.md`, `references/journal-retours.md`, `banque/banque.json` (familles et composants).
- `outils/` : `fw.mjs` (parler à Figma par script), `kit.mjs` (briques), captures de sites, export PNG et PDF.
- `exemples/` : scripts des visuels déjà faits. À lire comme exemples, pas comme gabarits.

## posts-x
- `references/concepts.md` (concepts A à I), `benchmark.md` (posts mesurés), `idees-ruff.md` (idées déjà proposées).

## rendu-iso
- `kit/` (moteur), `references/`, `examples/` (4 scènes), `scripts/` (captures et contrôles). Dérivé du projet libre Anatomy ; sa licence MIT reste dans le dossier.

## Pas dans ce dépôt
- `framer` et `framer-code-components` : skills officiels de Framer, à installer depuis leur source.
- `ruff-design` : cité par certains skills pour le site Ruff, mais absent de l'ordinateur où ce dépôt a été fait.

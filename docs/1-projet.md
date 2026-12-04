# Le projet en clair

## Le but
Louis Staub dirige Ruff Agency et fait des sites. Il veut une IA capable de créer n'importe quel contenu visuel (page, section, illustration, carrousel, post, et plus tard storyboard ou présentation) au niveau d'un bon designer :
- **nouveau** : ni copie retouchée d'un modèle, ni carte blanche générique ;
- **cohérent** : on croit que le même designer a tout fait ;
- **utile** : chaque image montre le bénéfice que le lecteur imagine, pas un mot-clé ;
- **modifiable** : de vrais calques dans Figma, jamais une image collée.

La demande de départ est souvent incomplète. Comprendre ce que Louis veut fait partie du travail.

## L'idée centrale
Chaque skill est une **pièce avec des entrées et une sortie**. On les relie quand la sortie de l'un est ce qui manque à l'autre. On entre là où il manque quelque chose, et on sort dès que la demande est satisfaite.

```mermaid
flowchart TD
  D["Demande de Louis"] --> A{"aiguilleur<br/>que manque-t-il ?"}
  A -->|les mots| C["mise-en-page · textes"]
  A -->|la forme| S["mise-en-page · structure"]
  A -->|l'idée d'image| B["brief-illustration"]
  A -->|le dessin| I["illustrateur"]
  A -->|textures ou scène HTML| M["illustration-systeme"]
  A -->|LinkedIn| L["ruff-visuels-linkedin"]
  A -->|post X| X["posts-x"]
  A -->|scène animée d'un métier| R["rendu-iso"]
  C -->|contenu.md| S
  S -->|emplacements.md| B
  B -->|briefs.md et schémas| I
  I --> F["Illustration dans Figma"]
  S --> F2["Page dans Figma"]
  M -.->|textures, techniques| S
```

Des exemples de trajets, pas des procédures :

| Louis a | Il veut | Trajet |
|---|---|---|
| un sujet | une landing complète | textes → structure → briefs → dessin |
| la copie d'une section | cette section | sa structure, puis l'idée et le dessin s'il y a une image |
| un bénéfice | une illustration | brief → dessin |
| une image qui lui plaît | la même idée dans son style | dessin directement |
| un site fini | un post X | `posts-x` |
| un format sans skill (storyboard, deck) | ce format | l'aiguilleur emprunte la méthode des autres skills |

## Comment les skills se passent le travail
Par des fichiers, pour que chaque rôle puisse tourner dans une conversation neuve :

| Fichier | Écrit par | Lu par |
|---|---|---|
| `mise-en-page/sorties/<projet>/contenu.md` | les textes | la structure, les briefs |
| `mise-en-page/sorties/<projet>/emplacements.md` | la structure | les briefs, le dessin |
| `brief-illustration/sorties/<projet>/briefs.md` et `structures/*.svg` | les briefs | le dessin |
| `illustrateur/sorties/<projet>/*.png` et `illustrateur/journal.md` | le dessin | la relecture, les améliorations |

L'exemple le plus complet à suivre de bout en bout est la landing fictive **Délesto**, une IA qui décharge les artisans de l'administratif :
1. [les textes](../skills/mise-en-page/sorties/page-v3/contenu.md)
2. [les emplacements](../skills/mise-en-page/sorties/page-v3/emplacements.md)
3. [les briefs](../skills/brief-illustration/sorties/delesto-nappe/briefs.md)
4. [les illustrations](../skills/illustrateur/sorties/delesto-variantes-03-12/)

## Deux choses à ne pas mélanger
- **La méthode** (comment trouver une bonne idée) est générale et sert à tout format.
- **Le style**, appelé « DA » (direction artistique) dans les fichiers, dit à quoi ça ressemble : fond sable, cartes blanches épaisses, un seul accent bleu. Il vient du site modèle « Botwise » et vaut pour le projet en cours. Un autre client a sa propre charte.

## Autres endroits utiles
- `Louis67810/ia` : dépôt de la voix LinkedIn, des posts écrits et du système de marque Ruff. Il ne contient pas ces skills.
- `Louis67810/ruff-agency`, branche `skills-agents-ia` : ancienne sauvegarde d'une partie des skills. Ce dépôt-ci est plus récent.

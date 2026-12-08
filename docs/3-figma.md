# Figma

## L'outil : Figwright
Un serveur MCP local et un plugin Figma. Il lit et écrit dans le fichier ouvert. **Avant toute action** : `ping`, puis `get_metadata` pour vérifier le nom du fichier. Sans réponse, demander à Louis d'ouvrir le plugin Figwright dans le bon fichier.

## Le fichier principal
« Botwise — AI-First SaaS Template (Copy) ». Pages relevées le 03/12/2026 :

| Page | Id | Rôle |
|---|---|---|
| Design | `1:8` | le site modèle ; sa Section 1 (`6002:4`) contient les illustrations qui définissent le style |
| Banque · composants (15/11) | `6110:17` | les 64 pièces à instancier |
| Banque · sections (27/11) | `6182:5` | une fiche par structure, avec la vraie section |
| Banque · illustrations (28/11) | `6196:1592` | images d'inspiration |
| Inspiration | `6084:164` | références de structure de Louis |
| Test · landing Délesto (28/11) | `6204:2037` | la dernière landing de test |
| Illustrations · Délesto · variantes (03/12) | `6241:163` | les dernières illustrations |
| Illustrations · agents IA (15/11) | `6115:3` | le premier test de l'illustrateur |

Les autres pages « Test · … » sont d'anciens essais. Les visuels LinkedIn partent d'un autre ensemble, la « Section 1 » `5406:10804` décrite dans `ruff-visuels-linkedin`.

Les ids ne valent que dans leur fichier.

**Version web (08/12)** : la banque de composants (6110:17) et la banque de sections (6182:5) sont exportées en HTML/SVG dans `illustrateur/web/` et `mise-en-page/web/`. Quand la banque change dans Figma, refaire l'export (marche à suivre dans les deux `LISEZ-MOI.md`) ; sinon le web ne voit pas la modification.

## Le style en bref
- Fond sable `#F7F5F3`, variantes `#F3F0ED` et `#EFEBE7`. Traits `#D6D0C8`. Encre `#1A1A1A`. Texte `#595959`, secondaire `#707070`.
- **Bleu de marque : `#4FB4F2`** (style `DA/Bleu`), relevé le 03/12/2026. L'ancien indigo `#3745F1` reste dans des travaux et des fichiers plus vieux : ne pas le reprendre.
- Texte en Inter, surtitres en DM Mono.
- Page de 1440, contenu de 150 à 1290, 12 colonnes, gouttière de 20.

Le détail est dans [da.md](../skills/brief-illustration/references/da.md), [grille-et-items.md](../skills/mise-en-page/references/grille-et-items.md) et [banque.md](../skills/illustrateur/references/banque.md).

## Règles de travail
- Dessiner sur une **nouvelle page** ou dans un emplacement vide. Ne pas toucher aux travaux existants ; masquer plutôt que supprimer.
- **Un seul agent écrit à la fois** dans le fichier.
- Instancier les composants **en direct** (`create_instance`), jamais les recopier d'une ancienne illustration.
- Calques nommés en français, vrais textes, vraies frames.
- Finir par une capture et la regarder en grand.

## Pièges de Figwright
- `batch` accepte le déplacement relatif, la taille, les couleurs, la visibilité, le clonage. Il refuse `apply_style_to_node`, `set_position`, `reparent_nodes`, `reorder_nodes`, `set_mask` et `set_layout_props` : les faire un par un.
- Lots de 5 à 15 opérations, un à la fois. Un lot qui « expire » a pu être appliqué : vérifier avant de recommencer.
- On ne peut ni déplacer un enfant d'instance, ni ajouter du contenu dans une instance : poser par-dessus, ou détacher.
- Les contraintes `SCALE` étirent les pièces quand le parent change de taille.
- Les textes clonés en « Inter Tight » ne se modifient pas : les recréer en Inter.
- `import_svg` garde les textes Inter et les noms de calques, mais perd les ombres et les motifs : les reposer avec les styles `DA/…`.
- Figma refuse les images WebP à l'import.
- Dans un auto-layout, un élément reparenté doit passer en `layoutPositioning: ABSOLUTE` pour être placé librement.

La suite, plus précise, est dans le [journal de l'illustrateur](../skills/illustrateur/journal.md).

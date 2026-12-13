# Textures de hero : tuiles bleues et barres de lumière (outils du 30/11/2026)

Deux outils, pour les côtés des heros, les appels finaux, la 404, partout où Louis met ses tuiles et sa lumière.
Ils donnent **exactement** le rendu de ses cadres (comparé au pixel : écart moyen < 1 niveau sur 255, seul le tirage du
grain diffère) et **s'adaptent à la largeur sans rien étirer ni écraser**. Ne plus jamais redessiner ces textures à la main,
ni étirer un cadre de texture existant.

Fond propre : les cadres créés n'ont **aucun remplissage** (transparents). Les tuiles portent leur propre fond sable
(le fond de leurs modules) : passer `--fond=` à la couleur exacte de la section. La lumière multiplie ce qui est dessous :
la poser au-dessus du fond de la section, sous le contenu, jamais dans un cadre à fond blanc.

## Sources dans le Figma de Louis (page « Banque · sections (27/11) »)
| Source | Nœud | Rôle |
|---|---|---|
| Tuiles visibles à gauche | `6228:168` « Source · motif tuiles · gauche » (1600 × 2731, 8 modules) | panneau du côté gauche |
| Tuiles visibles à droite | `6230:5296` « Source · motif tuiles · droite » | panneau du côté droit (miroir) |
| Lumière du coin haut gauche | `6225:583` (miroir horizontal : son x est son bord DROIT visible) | cadre validé par Louis |
| Lumière du coin haut droit | `6225:581` (570 × 455) | cadre validé par Louis |

Les deux sources de tuiles sont **réglées pour qu'un redimensionnement rogne** (modules en contraintes MAX/MIN à gauche,
MIN/MIN à droite ; fondus intérieurs SCALE/STRETCH, fondu bas STRETCH/MAX). Un clone redimensionné à L × H est donc
directement le panneau : motif à taille réelle, fondus recalés, rien d'étiré.
Repères dans un clone C (numéro de nœud) : module k = C + 1 + 159 (k − 1) ; son « Fond » = module + 1 ; son « Fondu haut »
= module + 158 ; fondus intérieurs = C + 1273 à C + 1275 ; fondu bas = C + 1276.

Appliqué le 30/11 aux 8 sections sélectionnées par Louis (R2, R8, L03, L04, L40, L62, L63, 404) : anciens calques masqués
(pas supprimés), panneaux nommés « Tuiles · gauche/droite » et « Lumière · gauche/droite ».

## Poser tuiles et lumière dans une section (méthode rapide, 30/11)
1. `batch` : `clone_node` des sources nécessaires (tuiles G/D, lumières 583/581).
2. `reparent_nodes` vers le cadre de la section, `index 0`, liste [lumière D, lumière G, tuiles D, tuiles G]
   (ordre final de bas en haut : tuiles G, tuiles D, lumière G, lumière D ; tout sous le contenu).
3. **Si le cadre est en auto-layout** (`layout.mode` présent) : `set_layout_props layoutPositioning ABSOLUTE` sur chaque
   clone (appel seul, refusé en batch), sinon ils poussent le contenu. Puis relire les positions (`get_design_context`
   compact depth 1 du cadre).
4. `batch` : tuiles : `resize_nodes` (L, H = hauteur des modules, debut = 0 en posant le panneau au haut des modules),
   `move_nodes` (écart vers la cible), `set_visible false` sur le module n+1 s'il commence avant H
   (n = ceil((H − 400) / 333) + 1). Lumières : `resize_nodes` (570 s, 455 s) avec s = max(W/570, H/455), puis
   `set_constraints` de l'enfant (C + 1) MAX/MIN, puis `resize_nodes` (W, H), puis `move_nodes` (583 : x cible = bord
   gauche + W). Lumière G sur la moitié gauche de la zone, D sur la moitié droite.
5. **Fond** : mettre le « Fond » et les fondus à la couleur réelle derrière le panneau (sable `#F7F5F3`, sable foncé
   `#F3F0ED` des appels finaux, **blanc** si la section est transparente sur une fiche blanche). Sinon on voit des rectangles.
6. Masquer (`set_visible false`) les anciens panneaux et anciennes lumières ; capture de chaque section pour vérifier.

## Tuiles : créer une source (une fois par fichier et par côté)
```
python tuiles.py graine sortie [--cote=gauche|droite] [--fond=#F7F5F3]   -> sortie.svg (37 ko) + sortie.plan.json
import_svg (le SVG tel quel)
get_design_context(import, detail compact) -> carte.json
python tuiles.py source1 sortie.plan.json carte.json   -> {seuls: set_mask un par un, lot: batch}
python tuiles.py source2 sortie.plan.json resultats_du_lot.json carte.json -> batch (déplace les copies, clone le module)
python tuiles.py source3 sortie.plan.json resultats_du_lot.json            -> batch (place et nomme les modules)
reorder_nodes [Module 8 … Module 2] index 1, puis [Fondu intérieur 1-3, Fondu bas] tout en haut (appels seuls)
```
Contraintes Figwright apprises : `set_mask`, `set_position`, `reparent_nodes`, `reorder_nodes` sont refusés dans `batch` ;
on déplace avec `move_nodes` (écarts). Un clone se pose sur l'original, au-dessus dans l'ordre des calques.

## Lumière : un cadre L × H (3 appels)
```
python lumiere.py etape1 L H PARENT X Y --cote=droite|gauche   -> batch (cadre + clone)
reparent_nodes [clone] -> cadre, index 0
python lumiere.py etape2 L H resultats.json --cote=…           -> batch (fond vide, taille, place)
```
La source est agrandie dans ses proportions (s = max(L/570, H/455)) puis rognée, accrochée à son coin : les lames gardent
leur forme et leur épaisseur relative.

## Vérifier
`python tuiles.py L H sortie` écrit un aperçu navigateur exact (`sortie.apercu.svg`). Pour comparer à l'original :
`save_screenshots` à l'échelle 2 du panneau Figma et du cadre de Louis, puis écart moyen et carte des différences (PIL).

## En web (13/12/2026)
Le système web (`mise-en-page/web/site`) génère le décor du hero avec ces outils à chaque page : `site.textures_hero(hauteur, largeur_tuiles, fond)`
→ `tuiles.panneau(..., apercu=True)` en SVG (rendu navigateur exact) + `donnees/lumiere-hero-gauche.png` / `lumiere-hero-droite.png`
(ombres de store de la landing Nodal v3, Figma 6360:4732 / 6360:4731, opacité 66 % comprise, 660 × 714 à droite et 582 × 715 à gauche, accrochées
au coin haut). Ne plus utiliser de fichiers de tuiles figés pour un hero.

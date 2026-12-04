"""Barres de lumière de Louis (ombre de store floue, en MULTIPLY) à n'importe quelle taille, sans écraser ni étirer.

Sources (Figma de Louis, page « Banque · sections (27/11) ») : les deux cadres qu'il a validés le 30/11,
  6225:581  lumière qui tombe du coin haut droit  (cote='droite')
  6225:583  le même en miroir horizontal (Figma l'affiche « rotation −180 »), lumière du coin haut gauche (cote='gauche')
Chaque cadre fait 570 x 455 et contient un calque « Shadow Overlay » (image floue des lames, MULTIPLY, 30 %, tourné
de 163,9°, contraintes SCALE). On ne déforme jamais ce calque : on agrandit le cadre source dans les mêmes proportions
(s = max(L / 570, H / 455)), puis un cadre L x H le rogne. La lumière garde sa forme et son épaisseur relative,
quelle que soit la largeur ; elle reste accrochée à son coin.

    python lumiere.py etape1 L H PARENT X Y [--cote=droite|gauche]   -> lot : cadre + clone de la source
    reparent_nodes (appel seul, pas en lot) : le clone dans le cadre, index 0
    python lumiere.py etape2 L H RESULTATS [--cote=]                 -> lot : fond vide, taille, place

Fond : le cadre est transparent (aucun remplissage). La lumière multiplie ce qui est dessous : la poser AU-DESSUS du
fond de la section, sous le contenu. Ne pas la mettre dans un cadre qui a son propre fond blanc.
Dans un autre fichier Figma (sans ces sources) : importer `donnees/lumiere-lames.png` (import_image, FILL) dans un
rectangle 1140 x 843, MULTIPLY, opacité de remplissage 0,3, rotation 163,9°, dans un cadre 570 x 455 qui rogne,
calque en contraintes SCALE ; ce cadre devient la source.
"""
import json
import sys

SOURCES = {
    'droite': {'id': '6225:581', 'x': 9352.0, 'y': 2764.0, 'rotation': 0},
    'gauche': {'id': '6225:583', 'x': 9351.0, 'y': 2764.0, 'rotation': 180},
}
REF_L, REF_H = 570.0, 455.0


def echelle(L, H):
    return max(L / REF_L, H / REF_H)


def etape1(L, H, parent, x, y, cote='droite', nom='Lumière'):
    return [{'tool': 'create_frame', 'params': {'name': f'{nom} · {cote}', 'parentId': parent, 'x': x, 'y': y, 'width': L, 'height': H}},
            {'tool': 'clone_node', 'params': {'nodeId': SOURCES[cote]['id']}}]


def etape2(L, H, resultats, cote='droite'):
    cadre, clone = [r['nodeId'] for r in resultats['results']][:2]
    src = SOURCES[cote]
    s = echelle(L, H)
    w, h = REF_L * s, REF_H * s
    if src['rotation'] == 0:          # accroché en haut à droite
        x, y = L - w, 0
    else:                             # miroir horizontal : x, y désignent le coin HAUT DROIT visible ; accroché en haut à gauche
        x, y = w, 0
    return [{'tool': 'set_fills', 'params': {'nodeId': cadre, 'fills': []}},
            {'tool': 'resize_nodes', 'params': {'nodeIds': [clone], 'width': w, 'height': h}},
            {'tool': 'move_nodes', 'params': {'nodeIds': [clone], 'dx': x - src['x'], 'dy': y - src['y']}}]


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    a = sys.argv[1:]
    opt = dict(x[2:].split('=', 1) for x in a if x.startswith('--') and '=' in x)
    cote = opt.get('cote', 'droite')
    if a[0] == 'etape1':
        print(json.dumps(etape1(float(a[1]), float(a[2]), a[3], float(a[4]), float(a[5]), cote), ensure_ascii=False))
    elif a[0] == 'etape2':
        print(json.dumps(etape2(float(a[1]), float(a[2]), json.load(open(a[3], encoding='utf-8')), cote), ensure_ascii=False))

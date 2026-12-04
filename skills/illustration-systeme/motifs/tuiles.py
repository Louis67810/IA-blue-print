"""Motif de tuiles de Louis (côtés des heros, appels finaux), à n'importe quelle taille, sans rien étirer.

Source : Figma, page « Banque · sections (27/11) », panneau 6225:47 (hero R2 corrigé par Louis).
Tracés exacts dans `donnees/tuiles-louis.json` (relevés dans l'export SVG de Figma, voir `extrait_tuiles` plus bas).
Chaque tracé est une frise (gris : période 205,363 en haut, 211,674 en bas ; bleu : 219,428). On ne redimensionne
jamais : on pose des copies exactes du tracé, décalées de 3 périodes, chacune rognée par un cadre qui coupe au milieu
d'une tuile (bords droits, raccord invisible). Les modules (400 de haut) s'empilent tous les 333 px, comme chez Louis.

    python tuiles.py LARGEUR HAUTEUR sortie [--cote=gauche|droite] [--fond=#F7F5F3] [--accent=#4FB4F2]
                    [--trait=#DAD5CD] [--debut=-20] [--sans-fond] [--apercu]

  --cote    côté où le motif est visible (bord extérieur, contre le rail) ; il s'efface vers l'autre côté.
  --fond    couleur du fond de la section : les fondus vont vers elle (mettre la couleur exacte de la section).
  --sans-fond  pas de rectangle de fond (le motif et ses fondus seulement, posés sur la section).
  --debut   haut du premier module (−20 dans le hero de Louis).

Sorties :
  sortie.svg          à passer à `import_svg` (cadres, calques nommés)
  sortie.ops.json     réglages que l'import perd ; après import : `python tuiles.py ops sortie.ops.json carte.json`
                      (carte = get_design_context detail minimal du cadre importé) -> ops pour `batch`
  sortie.apercu.svg   (--apercu) même dessin rendu exactement par un navigateur, pour vérifier
"""
import base64
import json
import math
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
DONNEES = os.path.join(ICI, 'donnees', 'tuiles-louis.json')
BRUIT = os.path.join(ICI, 'donnees', 'bruit-96.png')      # extrait du grain d'origine (1920 x 1080), répété
REF_L, REF_H, PAS_V = 419.0, 400.0, 333.0
FONDUS_X = (39.7324, 75.8535, 99.6934)                    # débuts des 3 fondus horizontaux (fin = bord intérieur)
FONDU_HAUT, FONDU_BAS = 114.0, 185.0
FENETRE = 3                                               # périodes par copie
NOMBRE = r'-?\d*\.?\d+(?:e-?\d+)?'


# ---------- tracés ----------
def lire(d):
    """d -> sous-tracés ; chacun = [(lettre, [x, y, ...])] en absolu (H/V convertis en L)."""
    sous, cur, x, y = [], None, 0.0, 0.0
    for lettre, args in re.findall(r'([MLCHVZ])([^MLCHVZ]*)', d):
        v = [float(n) for n in re.findall(NOMBRE, args)]
        if lettre == 'M':
            cur = [('M', v[:2])]; sous.append(cur); x, y = v[0], v[1]
            for i in range(2, len(v), 2):
                cur.append(('L', v[i:i + 2])); x, y = v[i], v[i + 1]
        elif lettre == 'L':
            for i in range(0, len(v), 2):
                cur.append(('L', v[i:i + 2])); x, y = v[i], v[i + 1]
        elif lettre == 'H':
            for n in v:
                cur.append(('L', [n, y])); x = n
        elif lettre == 'V':
            for n in v:
                cur.append(('L', [x, n])); y = n
        elif lettre == 'C':
            for i in range(0, len(v), 6):
                cur.append(('C', v[i:i + 6])); x, y = v[i + 4], v[i + 5]
        elif lettre == 'Z':
            cur.append(('Z', []))
    return sous


def _f(n):
    return f'{n:.3f}'.rstrip('0').rstrip('.')


def ecrire(sous):
    return ''.join(l + ' '.join(_f(n) for n in v) for s in sous for l, v in s)


def transforme(sous, sx=1.0, dx=0.0, dy=0.0):
    return [[(l, [(sx * n + dx) if i % 2 == 0 else (n + dy) for i, n in enumerate(v)]) for l, v in s] for s in sous]


def bornes(sous):
    xs = [n for s in sous for _, v in s for i, n in enumerate(v) if i % 2 == 0]
    return min(xs), max(xs)


def fenetres(sous, P, x0, x1):
    """Copies du tracé décalées de FENETRE périodes, chacune avec sa fenêtre [g, d) qui coupe au milieu d'une tuile."""
    a, _ = bornes(sous)
    xc, pas = a + P / 4 + 5, FENETRE * P
    out = []
    for j in range(math.floor((x0 - xc) / pas), math.ceil((x1 - xc) / pas) + 1):
        g, d = xc + j * pas, xc + (j + 1) * pas
        if d <= x0 or g >= x1:
            continue
        out.append((j * pas, max(g, x0), min(d, x1)))
    return out


# ---------- composition ----------
def nb_modules(H, debut=-20.0):
    """Comme chez Louis : on empile des modules de 400 tous les 333 jusqu'à couvrir la hauteur."""
    return max(1, math.ceil((H - debut - REF_H) / PAS_V) + 1)


def panneau(L, H, cote='gauche', fond='#F7F5F3', accent='#4FB4F2', trait='#DAD5CD', debut=-20.0, avec_fond=True, apercu=False):
    g = json.load(open(DONNEES, encoding='utf-8'))
    sx, ox = (-1.0, L) if cote == 'droite' else (1.0, 0.0)    # miroir : x -> L - x
    X = lambda x: sx * x + ox
    dx = L - REF_L                                            # le bord intérieur (opaque) reste ancré
    defs, corps, ops = [], [], []
    bruit = base64.b64encode(open(BRUIT, 'rb').read()).decode()
    nb = 96
    defs.append(f'<image id="bruit" width="{nb}" height="{nb}" href="data:image/png;base64,{bruit}"/>')
    uid = [0]

    def nid(p):
        uid[0] += 1
        return f'{p}{uid[0]}'

    def boite(x0, x1):                                        # [x0, x1] en repère d'origine -> (x, largeur) à l'écran
        a, b = sorted((X(x0 + dx), X(x1 + dx)))
        return a, b - a

    def masque_def(d, inverse=False):
        mid = nid('m')
        fond_m = '<rect x="-9e4" y="-9e4" width="18e4" height="18e4" fill="white"/>' if inverse else ''
        defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-9e4" y="-9e4" width="18e4" height="18e4">'
                    f'{fond_m}<path d="{d}" fill="{"black" if inverse else "white"}"/></mask>')
        return mid

    n_mod = nb_modules(H, debut)
    for m in range(n_mod):
        y = debut + m * PAS_V
        dernier = m == n_mod - 1
        haut = min(REF_H, H - y) if dernier else PAS_V
        couches = []
        for bande in g['bandes']:
            cx0, cy0, cw, ch = bande['clip']
            bx0 = cx0 if cx0 > 0.5 else -dx - 1                 # la bande touche le bord extérieur : on la prolonge
            bx1 = cx0 + cw
            BX, BW = boite(bx0, bx1)
            el, masque = [], []
            for t in bande['traces']:
                sous = lire(t['d'])
                for k, (sh, wg, wd) in enumerate(fenetres(sous, t['periode'], bx0, bx1)):
                    d = ecrire(transforme(sous, sx, sx * (sh + dx) + ox, 0))
                    WX, WW = boite(wg, wd)
                    nom = f'{t["nom"]} {k + 1}'
                    if t['role'] == 'trait':
                        if apercu:
                            p = f'<path d="{d}" stroke="{trait}" stroke-width="2" mask="url(#{masque_def(d)})"/>'
                        else:
                            p = f'<path id="{nom}" d="{d}" stroke="{trait}" stroke-width="1"/>'
                            ops.append({'nom': nom, 'contour': trait, 'opacite': 1, 'alignement': 'INSIDE'})
                    elif t['role'] == 'halo':
                        if apercu:
                            p = f'<path d="{d}" stroke="{accent}" stroke-opacity="0.2" stroke-width="2" mask="url(#{masque_def(d, True)})"/>'
                        else:
                            p = f'<path id="{nom}" d="{d}" stroke="{accent}" stroke-opacity="0.2" stroke-width="1"/>'
                            ops.append({'nom': nom, 'contour': accent, 'opacite': .2, 'alignement': 'OUTSIDE'})
                    else:
                        masque.append(d)
                        if apercu:
                            p = (f'<path d="{d}" fill="{accent}" fill-opacity="0.1"/>'
                                 f'<path d="{d}" stroke="{accent}" stroke-opacity="0.1" stroke-width="2" mask="url(#{masque_def(d)})"/>')
                        else:
                            p = f'<path id="{nom}" d="{d}" fill="{accent}" fill-opacity="0.1" stroke="{accent}" stroke-opacity="0.1" stroke-width="1"/>'
                            ops.append({'nom': nom, 'contour': accent, 'opacite': .1, 'alignement': 'INSIDE'})
                    el.append(f'<svg id="{t["nom"]} · copie {k + 1}" x="{_f(WX)}" y="{_f(cy0)}" width="{_f(WW)}" height="{_f(ch)}" '
                              f'viewBox="{_f(WX)} {_f(cy0)} {_f(WW)} {_f(ch)}" overflow="hidden">{p}</svg>')
            # grain des tuiles : petites tuiles du bruit d'origine, OVERLAY 50 %, masquées par la forme des tuiles
            uses = ''.join(f'<use href="#bruit" x="{_f(BX + i * nb)}" y="{_f(cy0 + r * nb)}"/>'
                           for i in range(math.ceil(BW / nb) + 1) for r in range(math.ceil(ch / nb) + 1))
            dm = ''.join(masque)
            if apercu:
                el.append(f'<g opacity="0.5" style="mix-blend-mode:overlay"><g mask="url(#{masque_def(dm)})">{uses}</g></g>')
            else:
                el.append(f'<g id="Grain"><path id="Masque grain" d="{dm}" fill="#000000"/>{uses}</g>')
            couches.append(f'<svg id="{bande["nom"]}" x="{_f(BX)}" y="{_f(cy0)}" width="{_f(BW)}" height="{_f(ch)}" '
                           f'viewBox="{_f(BX)} {_f(cy0)} {_f(BW)} {_f(ch)}" overflow="hidden">{"".join(el)}</svg>')
        # fondus vers la couleur du fond, opaques au bord intérieur ; proportionnels à la largeur (comme l'original)
        f = []
        xi = X(L)                                             # bord intérieur à l'écran
        for i, a in enumerate(FONDUS_X):
            xa = X(a * L / REF_L)
            gid = nid('f')
            defs.append(f'<linearGradient id="{gid}" x1="{_f(xi)}" y1="0" x2="{_f(xa)}" y2="0" gradientUnits="userSpaceOnUse">'
                        f'<stop stop-color="{fond}"/><stop offset="1" stop-color="{fond}" stop-opacity="0"/></linearGradient>')
            f.append(f'<rect id="Fondu intérieur {i + 1}" x="{_f(min(xa, xi))}" y="0" width="{_f(abs(xi - xa))}" height="{_f(haut)}" fill="url(#{gid})"/>')
        gid = nid('f')
        defs.append(f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="{_f(FONDU_HAUT)}" gradientUnits="userSpaceOnUse">'
                    f'<stop stop-color="{fond}"/><stop offset="1" stop-color="{fond}" stop-opacity="0"/></linearGradient>')
        f.append(f'<rect id="Fondu haut" x="0" y="0" width="{_f(L)}" height="{_f(FONDU_HAUT)}" fill="url(#{gid})"/>')
        if dernier:
            yb = H - y - FONDU_BAS
            gid = nid('f')
            defs.append(f'<linearGradient id="{gid}" x1="0" y1="{_f(yb + FONDU_BAS)}" x2="0" y2="{_f(yb)}" gradientUnits="userSpaceOnUse">'
                        f'<stop stop-color="{fond}"/><stop offset="1" stop-color="{fond}" stop-opacity="0"/></linearGradient>')
            f.append(f'<rect id="Fondu bas" x="0" y="{_f(yb)}" width="{_f(L)}" height="{_f(FONDU_BAS)}" fill="url(#{gid})"/>')
        fd = f'<rect id="Fond" width="{_f(L)}" height="{_f(haut)}" fill="{fond}"/>' if avec_fond else ''
        corps.append(f'<svg id="Module {m + 1}" x="0" y="{_f(y)}" width="{_f(L)}" height="{_f(haut)}" viewBox="0 0 {_f(L)} {_f(haut)}" overflow="hidden">'
                     f'{fd}{"".join(couches)}{"".join(f)}</svg>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{_f(L)}" height="{_f(H)}" '
           f'viewBox="0 0 {_f(L)} {_f(H)}" fill="none"><defs>{"".join(defs)}</defs>{"".join(corps)}</svg>')
    if not apercu:
        svg = svg.replace(' href="', ' xlink:href="')
    return svg, ops


# ---------- Figma : une source par fichier, puis des panneaux rognés dans la source ----------
LARGEUR_SOURCE, MODULES_SOURCE = 1600.0, 8            # couvre un panneau de 1600 x 2711 (au-delà : refaire une source plus grande)
GRAD_H = [[-1, 0, 1], [0, 1, 0]]                       # opaque à droite -> transparent à gauche (repère du calque)
GRAD_H_INV = [[1, 0, 0], [0, 1, 0]]                    # opaque à gauche -> transparent à droite
GRAD_HAUT = [[0, 1, 0], [1, 0, 0]]                     # opaque en haut -> transparent en bas
GRAD_BAS = [[0, -1, 1], [1, 0, 0]]                     # opaque en bas -> transparent en haut


def _rgb(c):
    c = c.lstrip('#')
    return dict(zip('rgb', (int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))))


def _degrade(couleur, transfo):
    c = _rgb(couleur)
    return [{'type': 'GRADIENT_LINEAR', 'gradientTransform': transfo,
             'gradientStops': [{'position': 0, 'color': dict(c, a=1)}, {'position': 1, 'color': dict(c, a=0)}]}]


def graine(cote='gauche', fond='#F7F5F3', accent='#4FB4F2', trait='#DAD5CD', W=LARGEUR_SOURCE):
    """SVG léger d'UN module (une copie de chaque tracé) + le plan des copies à cloner ensuite dans Figma."""
    g = json.load(open(DONNEES, encoding='utf-8'))
    sx, ox = (-1.0, W) if cote == 'droite' else (1.0, 0.0)
    X = lambda x: sx * x + ox
    dx = W - REF_L
    nb = 96
    bruit = base64.b64encode(open(BRUIT, 'rb').read()).decode()
    plan = {'cote': cote, 'largeur': W, 'modules': MODULES_SOURCE, 'fond': fond, 'copies': {}}
    bandes = []
    for bande in g['bandes']:
        cx0, cy0, cw, ch = bande['clip']
        bx0 = cx0 if cx0 > 0.5 else -dx - 1
        bx1 = cx0 + cw
        a_, b_ = sorted((X(bx0 + dx), X(bx1 + dx)))
        el = []
        for t in bande['traces']:
            sous = lire(t['d'])
            fen = fenetres(sous, t['periode'], bx0, bx1)
            sh0 = fen[-1][0]                                  # la copie du bord intérieur ; les autres seront clonées
            xc = bornes(sous)[0] + t['periode'] / 4 + 5 + sh0
            w0, w1 = sorted((X(xc + dx), X(xc + FENETRE * t['periode'] + dx)))
            d = ecrire(transforme(sous, sx, sx * (sh0 + dx) + ox, 0))
            nom = f'{bande["nom"]} · {t["nom"]}'
            plan['copies'][nom] = [round(sx * (sh - sh0), 3) for sh, _, _ in fen[:-1]]
            if t['role'] == 'trait':
                p = f'<path id="{t["nom"]}" d="{d}" stroke="{trait}"/>'
            elif t['role'] == 'halo':
                p = f'<path id="{t["nom"]}" d="{d}" stroke="{accent}" stroke-opacity="0.2"/>'
            else:
                uses = ''.join(f'<use xlink:href="#bruit" x="{_f(w0 + i * nb)}" y="{_f(cy0 + r * nb)}"/>'
                               for i in range(math.ceil((w1 - w0) / nb)) for r in range(math.ceil(ch / nb)))
                p = (f'<path id="{t["nom"]}" d="{d}" fill="{accent}" fill-opacity="0.1" stroke="{accent}" stroke-opacity="0.1"/>'
                     f'<g id="Grain"><path id="Masque grain" d="{d}" fill="#000000"/>{uses}</g>')
            el.append(f'<svg id="{nom}" x="{_f(w0)}" y="{_f(cy0)}" width="{_f(w1 - w0)}" height="{_f(ch)}" '
                      f'viewBox="{_f(w0)} {_f(cy0)} {_f(w1 - w0)} {_f(ch)}" overflow="hidden">{p}</svg>')
        bandes.append(f'<svg id="{bande["nom"]}" x="{_f(a_)}" y="{_f(cy0)}" width="{_f(b_ - a_)}" height="{_f(ch)}" '
                      f'viewBox="{_f(a_)} {_f(cy0)} {_f(b_ - a_)} {_f(ch)}" overflow="hidden">{"".join(el)}</svg>')
    Ht = (MODULES_SOURCE - 1) * PAS_V + REF_H
    module = (f'<svg id="Module 1" x="0" y="0" width="{_f(W)}" height="{_f(REF_H)}" viewBox="0 0 {_f(W)} {_f(REF_H)}" overflow="hidden">'
              f'<rect id="Fond" width="{_f(W)}" height="{_f(REF_H)}" fill="{fond}"/>{"".join(bandes)}'
              f'<rect id="Fondu haut" width="{_f(W)}" height="{_f(FONDU_HAUT)}" fill="{fond}" fill-opacity="0.5"/></svg>')
    fondus = ''.join(f'<rect id="Fondu intérieur {i + 1}" width="100" height="100" fill="{fond}" fill-opacity="0.5"/>' for i in range(3))
    fondus += f'<rect id="Fondu bas" width="100" height="{_f(FONDU_BAS)}" fill="{fond}" fill-opacity="0.5"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{_f(W)}" height="{_f(Ht)}" '
           f'viewBox="0 0 {_f(W)} {_f(Ht)}" fill="none"><defs><image id="bruit" width="{nb}" height="{nb}" '
           f'xlink:href="data:image/png;base64,{bruit}"/></defs>{module}{fondus}</svg>')
    return svg, plan


def _noeuds(carte):
    def walk(n, parent):
        yield n, parent
        for c in n.get('children', []):
            yield from walk(c, n)
    racines = carte['nodes'] if 'nodes' in carte else [carte]
    return [x for r in racines for x in walk(r, None)]


def source_etape1(plan, carte):
    """Après import_svg de la graine. carte = get_design_context(id, detail compact). -> ops (réglages + clones)."""
    trait, accent = '#DAD5CD', '#4FB4F2'
    ops, attente, hors_lot = [], [], []
    for n, parent in _noeuds(carte):
        nom = n.get('name')
        if n.get('type') == 'VECTOR' and nom in ('Joints', 'Halo', 'Tuiles'):
            c, op, al = {'Joints': (trait, 1, 'INSIDE'), 'Halo': (accent, .2, 'OUTSIDE'), 'Tuiles': (accent, .1, 'INSIDE')}[nom]
            ops.append({'tool': 'set_strokes', 'params': {'nodeId': n['id'], 'strokeWeight': 1, 'strokeAlign': al,
                        'strokes': [{'type': 'SOLID', 'color': _rgb(c), 'opacity': op}]}})
        elif nom == 'Masque grain':                             # set_mask n'est pas accepté dans `batch` : appel seul
            hors_lot.append({'tool': 'set_mask', 'params': {'nodeId': n['id'], 'isMask': True, 'maskType': 'ALPHA'}})
        elif nom.startswith('Fondu intérieur') or nom == 'Fondu bas':
            ops.append({'tool': 'set_visible', 'params': {'nodeId': n['id'], 'visible': False}})
        elif nom == 'Grain':
            ops.append({'tool': 'set_blend_mode', 'params': {'nodeId': n['id'], 'blendMode': 'OVERLAY'}})
            ops.append({'tool': 'set_opacity', 'params': {'nodeId': n['id'], 'opacity': 0.5}})
        elif nom == 'Fondu haut':
            ops.append({'tool': 'set_fills', 'params': {'nodeId': n['id'], 'fills': _degrade(plan['fond'], GRAD_HAUT)}})
    for n, parent in _noeuds(carte):                          # les clones en dernier : ils héritent des réglages
        if n.get('name') in plan['copies']:
            for d in plan['copies'][n['name']]:
                attente.append({'source': n['id'], 'dx': d, 'nom': n['name']})
                ops.append({'tool': 'clone_node', 'params': {'nodeId': n['id']}})
    return hors_lot, ops, attente


def _ids(resultats, n):
    ids = [r['nodeId'] for r in resultats['results'] if r.get('nodeId')]
    return ids[-n:] if n else []


def source_etape2(plan, attente, resultats, carte):
    """resultats = sortie du batch de l'étape 1 (les clones sont à la fin). -> positions des copies, puis clones du module."""
    # set_position n'est pas accepté dans `batch` : on déplace d'un écart (le clone est posé sur l'original)
    ops = [{'tool': 'move_nodes', 'params': {'nodeIds': [i], 'dx': a['dx']}} for i, a in zip(_ids(resultats, len(attente)), attente)]
    mod = next(n for n, _ in _noeuds(carte) if n.get('name') == 'Module 1')
    ops += [{'tool': 'clone_node', 'params': {'nodeId': mod['id']}} for _ in range(plan['modules'] - 1)]
    return ops


def source_etape3(plan, resultats):
    """Les clones se posent AU-DESSUS de tout : ensuite, en appels seuls, reorder_nodes [Module 8 … Module 2] index 1
    puis [Fondu intérieur 1-3, Fondu bas] tout en haut (chaque module doit couvrir le précédent)."""
    ops = []
    for i, nid in enumerate(_ids(resultats, plan['modules'] - 1), 1):
        k = plan['modules'] - i + 1
        ops.append({'tool': 'move_nodes', 'params': {'nodeIds': [nid], 'dy': (k - 1) * PAS_V}})
        ops.append({'tool': 'rename_node', 'params': {'nodeId': nid, 'name': f'Module {k}'}})
    return ops


def panneau_etape1(L, H, source, parent, x, y, nom='Motif · tuiles'):
    return [{'tool': 'create_frame', 'params': {'name': nom, 'parentId': parent, 'x': x, 'y': y, 'width': L, 'height': H}},
            {'tool': 'clone_node', 'params': {'nodeId': source}}]


def panneau_reparent(resultats):
    """Après l'étape 1 : vider le fond du cadre et y ranger le clone de la source."""
    cadre, clone = [r['nodeId'] for r in resultats['results']][:2]
    return [{'tool': 'set_fills', 'params': {'nodeId': cadre, 'fills': []}},
            {'tool': 'reparent_nodes', 'params': {'nodeIds': [clone], 'newParentId': cadre, 'index': 0}}]


def panneau_etape2(L, H, plan, carte, fond=None, debut=-20.0):
    """carte = get_design_context(clone, detail compact, depth 1), le clone étant déjà dans le cadre du panneau."""
    racine = (carte['nodes'] if 'nodes' in carte else [carte])[0]
    W, droite = plan['largeur'], plan['cote'] == 'droite'
    if L > W or H - debut > (plan['modules'] - 1) * PAS_V + REF_H:
        raise SystemExit('Panneau plus grand que la source : refaire une source plus grande.')
    ox = 0 if droite else L - W                               # position de la source dans le panneau
    fond = fond or plan['fond']
    n = nb_modules(H, debut)
    ops = [{'tool': 'move_nodes', 'params': {'nodeIds': [racine['id']], 'dx': ox - racine['x'], 'dy': debut - racine['y']}}]
    for nd in racine.get('children', []):
        nm = nd.get('name', '')
        bouge = lambda x, y: {'tool': 'move_nodes', 'params': {'nodeIds': [nd['id']], 'dx': x - nd['x'], 'dy': y - nd['y']}}
        if nm.startswith('Module ') and int(nm.split()[1]) > n:
            ops.append({'tool': 'set_visible', 'params': {'nodeId': nd['id'], 'visible': False}})
        elif nm.startswith('Fondu intérieur '):
            a = FONDUS_X[int(nm.split()[-1]) - 1] * L / REF_L
            ops += [{'tool': 'resize_nodes', 'params': {'nodeIds': [nd['id']], 'width': L - a, 'height': H}},
                    bouge((0 if droite else a) - ox, -debut),
                    {'tool': 'set_fills', 'params': {'nodeId': nd['id'], 'fills': _degrade(fond, GRAD_H_INV if droite else GRAD_H)}},
                    {'tool': 'set_visible', 'params': {'nodeId': nd['id'], 'visible': True}}]
        elif nm == 'Fondu bas':
            ops += [{'tool': 'resize_nodes', 'params': {'nodeIds': [nd['id']], 'width': L, 'height': FONDU_BAS}},
                    bouge(-ox, H - FONDU_BAS - debut),
                    {'tool': 'set_fills', 'params': {'nodeId': nd['id'], 'fills': _degrade(fond, GRAD_BAS)}},
                    {'tool': 'set_visible', 'params': {'nodeId': nd['id'], 'visible': True}}]
    return ops


def extrait_tuiles(svg_figma):
    """Relève les tracés dans l'export SVG Figma du panneau 6225:47 (si Louis change le motif d'origine)."""
    s = open(svg_figma, encoding='utf-8').read()
    ds = re.findall(r' d="([^"]+)"', s)
    y20 = lambda d: ecrire(transforme(lire(d), 1, 0, 20))
    out = {'source': 'Figma 6225:47', 'module': [REF_L, REF_H], 'pas_vertical': PAS_V, 'bandes': []}
    for bid, nom, idx, clip, pg in (('h', 'Bande haute', (0, 2, 4), [0, 0, 419, 179], 205.363),
                                    ('b', 'Bande basse', (7, 9, 11), [-72.2415, 222, 419, 179], 211.674)):
        out['bandes'].append({'id': bid, 'nom': nom, 'clip': clip, 'traces': [
            {'role': 'trait', 'nom': 'Joints', 'periode': pg, 'd': y20(ds[idx[0]])},
            {'role': 'halo', 'nom': 'Halo', 'periode': 219.428, 'd': y20(ds[idx[1]])},
            {'role': 'tuile', 'nom': 'Tuiles', 'periode': 219.428, 'd': y20(ds[idx[2]])}]})
    json.dump(out, open(DONNEES, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    a = sys.argv[1:]
    J = lambda f: json.load(open(f, encoding='utf-8'))
    opt = dict(x[2:].split('=', 1) for x in a if x.startswith('--') and '=' in x)
    montre = lambda ops: print(json.dumps(ops, ensure_ascii=False))
    if a[0] == 'graine':                       # graine SORTIE [--cote=] [--fond=]
        svg, plan = graine(opt.get('cote', 'gauche'), opt.get('fond', '#F7F5F3'))
        open(a[1] + '.svg', 'w', encoding='utf-8').write(svg)
        json.dump(plan, open(a[1] + '.plan.json', 'w', encoding='utf-8'), ensure_ascii=False)
        print(a[1] + '.svg', len(svg) // 1024, 'ko')
    elif a[0] == 'source1':                    # source1 PLAN CARTE(compact) -> {seuls: appels un par un, lot: batch}
        seuls, ops, att = source_etape1(J(a[1]), J(a[2]))
        json.dump(att, open(a[1] + '.attente.json', 'w', encoding='utf-8'))
        montre({'seuls': seuls, 'lot': ops})
    elif a[0] == 'source2':                    # source2 PLAN RESULTATS CARTE
        montre(source_etape2(J(a[1]), J(a[1] + '.attente.json'), J(a[2]), J(a[3])))
    elif a[0] == 'source3':                    # source3 PLAN RESULTATS
        montre(source_etape3(J(a[1]), J(a[2])))
    elif a[0] == 'panneau1':                   # panneau1 L H SOURCE PARENT X Y
        montre(panneau_etape1(float(a[1]), float(a[2]), a[3], a[4], float(a[5]), float(a[6])))
    elif a[0] == 'rangement':                  # rangement RESULTATS(panneau1)
        montre(panneau_reparent(J(a[1])))
    elif a[0] == 'panneau2':                   # panneau2 L H PLAN CARTE [--fond=] [--debut=]
        montre(panneau_etape2(float(a[1]), float(a[2]), J(a[3]), J(a[4]), opt.get('fond'), float(opt.get('debut', -20))))
    else:                                      # aperçu navigateur : L H SORTIE [--cote=] [--fond=] ...
        L, H, sortie = float(a[0]), float(a[1]), a[2]
        kw = dict(cote=opt.get('cote', 'gauche'), fond=opt.get('fond', '#F7F5F3'), accent=opt.get('accent', '#4FB4F2'),
                  trait=opt.get('trait', '#DAD5CD'), debut=float(opt.get('debut', -20)), avec_fond='--sans-fond' not in a)
        open(sortie + '.apercu.svg', 'w', encoding='utf-8').write(panneau(L, H, apercu=True, **kw)[0])
        print(sortie + '.apercu.svg')

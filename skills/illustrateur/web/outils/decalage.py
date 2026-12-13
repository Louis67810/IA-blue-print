"""Décalage (dx, dy) entre l'origine d'un nœud Figma et l'origine de son SVG exporté.
Méthode : chaque forme dessinée dans le SVG est comparée aux calques du nœud (taille identique) ; le décalage
le plus voté gagne. Repli : la boîte de la géométrie si elle a la taille du nœud ; sinon 0."""
import json, collections

def descendants(n, ox=0, oy=0, out=None, racine=True):
    out = [] if out is None else out
    if not racine:
        if n.get('visible', True) is False: return out
        ox, oy = ox + n['x'], oy + n['y']
    if not n.get('rotation'):
        out.append((ox, oy, n['width'], n['height']))
        for c in n.get('children', []):
            descendants(c, ox, oy, out, False)
    return out

def tourne(boites, node):
    """Si le nœud est tourné, son export est déjà tourné : on tourne les boîtes de ses calques pareil,
    puis on les ramène au coin haut gauche de la boîte visuelle. Renvoie (boîtes, (mx, my))."""
    import math
    rot = node.get('rotation') or 0
    if not rot: return boites, (0, 0)
    w, h = node['width'], node['height']
    if abs(abs(rot) - 180) < 1:
        f = lambda x, y: (-x, y)  # miroir horizontal (Figma le note rotation 180)
    else:
        a = math.radians(rot)
        f = lambda x, y: (x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a))
    coins = [f(x, y) for x, y in ((0, 0), (w, 0), (0, h), (w, h))]
    mx, my = min(p[0] for p in coins), min(p[1] for p in coins)
    out = []
    for x, y, bw, bh in boites:
        pts = [f(px, py) for px, py in ((x, y), (x + bw, y), (x, y + bh), (x + bw, y + bh))]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        out.append((min(xs) - mx, min(ys) - my, max(xs) - min(xs), max(ys) - min(ys)))
    return out, (mx, my)

def decalage(node, m):
    W, H = m['W'], m['H']
    if abs(W - node['width']) < 1.01 and abs(H - node['height']) < 1.01 and not any(abs(e[2]-node['width'])<.5 and abs(e[3]-node['height'])<.5 for e in m.get('el', [])):
        pass
    votes = collections.Counter()
    noeuds, _ = tourne(descendants(node), node)
    for ex, ey, ew, eh in m.get('el', []):
        if ew < 2 and eh < 2: continue
        for nx, ny, nw, nh in noeuds:
            if abs(ew - nw) < .3 and abs(eh - nh) < .3:
                votes[(round(ex - nx, 1), round(ey - ny, 1))] += 1 + (nw * nh > 100)
    if votes:
        (dx, dy), v = votes.most_common(1)[0]
        if 0 <= dx <= W and 0 <= dy <= H:
            return dx, dy, 'formes', v
    if abs(m['w'] - node['width']) < 1 and abs(m['h'] - node['height']) < 1:
        return round(m['x'], 1), round(m['y'], 1), 'geometrie', 0
    if node.get('rotation'):
        # nœud tourné sans calque reconnaissable : on centre sa boîte visuelle tournée sur le dessin mesuré
        (b,), _ = tourne([(0, 0, node['width'], node['height'])], node)
        if abs(m['w'] - b[2]) < 6 and abs(m['h'] - b[3]) < 6:
            return round(m['x'] + m['w'] / 2 - b[2] / 2, 1), round(m['y'] + m['h'] / 2 - b[3] / 2, 1), 'tourne', 0
    return 0.0, 0.0, 'defaut', 0


if __name__ == '__main__':
    # Kit des pièces : depuis le dossier de travail, après mesure.py (export/bbox.json) → export/decalages.json.
    # Les placements corrigés par recale.py (méthode « recale ») sont gardés.
    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from pieces import charger
    idx = {}
    def reg(n):
        idx[n['id']] = n
        for c in n.get('children', []): reg(c)
    for d in charger().values(): reg(d['node'])
    B = json.load(open('export/bbox.json'))
    ancien = json.load(open('export/decalages.json')) if os.path.exists('export/decalages.json') else {}
    D = {}
    for f, m in B.items():
        if f.endswith(('.web.svg', '.ombre.svg')): continue
        i = f[:-4].replace('-', ':')
        if i not in idx: continue
        if ancien.get(i, {}).get('methode') == 'recale' and ancien[i]['W'] == m['W'] and ancien[i]['H'] == m['H']:
            D[i] = ancien[i]; continue
        dx, dy, meth, _ = decalage(idx[i], m)
        D[i] = dict(dx=dx, dy=dy, W=m['W'], H=m['H'], methode=meth, gx=round(m['x'], 2), gy=round(m['y'], 2))
    json.dump(D, open('export/decalages.json', 'w'), indent=0)
    print(len(D), dict(collections.Counter(v['methode'] for v in D.values())))

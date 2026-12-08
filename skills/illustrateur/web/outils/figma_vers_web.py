"""Passer n'importe quel nœud Figma (illustration, section, page) en HTML fidèle, en deux temps.

1) python figma_vers_web.py liste <snapshot.json>
   -> les lots d'ids à exporter DEUX fois dans <dossier>/sous : save_screenshots format SVG, puis format PNG scale 2
      (le PNG sert de vérité et de repli quand Chrome rend un SVG autrement que Figma : voir choix.py), 60 par lot.
      (Le snapshot vient de design_diff(nodeId, rootDir=<dossier>) : <dossier>/.figwright/snapshots/<id>.json.)
      Un lot qui échoue « no visible layers » : le couper en deux, un id vide se saute.
2) python figma_vers_web.py construit <snapshot.json> <dossier> <sortie.html> [verite.png]
   -> mesure les SVG dans Chrome, calcule leur placement, écrit la page HTML autonome (images intégrées),
      la rend en PNG x2 et, si on donne le PNG x2 exporté de Figma, écrit la planche Figma | HTML | écarts.
"""
import json, os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figma_html import Conv, deplie
from visible import peint
from mesure import mesure
from decalage import decalage

def charge(snap):
    ctx = json.load(open(snap, encoding='utf8'))['context']
    r = ctx['nodes'][0]
    a_verifier = deplie(r)
    if a_verifier: print("instances recopiées d'une autre taille (vérifier en capture) :", a_verifier)
    return r, ctx['globalVars']['styles']

def a_texte(n):
    return n['type'] == 'TEXT' or any(a_texte(c) for c in n.get('children', []) if c.get('visible', True))

def sous_arbres(n, st, out=None):
    out = [] if out is None else out
    for c in n.get('children', []):
        if c.get('visible', True) is False: continue
        if a_texte(c):
            if c['type'] != 'TEXT': sous_arbres(c, st, out)
        elif peint(c, st):
            out.append(c['id'])
    return out

def index(n, d=None):
    d = {} if d is None else d
    d[n['id']] = n
    for c in n.get('children', []): index(c, d)
    return d

def fragment(snap, dossier, src=None):
    """Le HTML (sans page autour) d'un nœud converti : (racine, html, manques).
    src(f) -> l'URL d'une image (par défaut : intégrée en base64)."""
    racine, st = charge(snap)
    sous = os.path.join(dossier, 'sous')
    if not os.path.exists(os.path.join(sous, 'choix.json')):
        from choix import choix
        choix(sous)
    idx = index(racine)
    fs = sorted(f for f in glob.glob(os.path.join(sous, '*.svg'))
                if not f.endswith('.web.svg') and os.path.basename(f)[:-4].replace('-', ':') in idx)
    cache_f = os.path.join(sous, 'mesures.json')
    cache = json.load(open(cache_f)) if os.path.exists(cache_f) else {}
    a_mesurer = [f for f in fs if os.path.basename(f) not in cache]
    for k in range(0, len(a_mesurer), 40):
        for f, m in mesure(a_mesurer[k:k + 40]).items(): cache[os.path.basename(f)] = m
    if a_mesurer: json.dump(cache, open(cache_f, 'w'))
    D = {}
    for f in fs:
        m = cache.get(os.path.basename(f))
        if not m: continue
        i = os.path.basename(f)[:-4].replace('-', ':')
        dx, dy, meth, _ = decalage(idx[i], m)
        D[i] = dict(dx=dx, dy=dy, W=m['W'], H=m['H'], gx=round(m['x'], 2), gy=round(m['y'], 2))
    c = Conv(st, D, sous, sous)
    if src: c.src = src
    else:
        import base64
        c.src = lambda f: ('data:image/png;base64,' if f.endswith('.png') else 'data:image/svg+xml;base64,') + base64.b64encode(open(f, 'rb').read()).decode()
    corps = c.noeud(racine).replace('position:relative;', 'position:absolute;left:0;top:0;', 1)
    return racine, corps, c.manque

def construit(snap, dossier, sortie, verite=None):
    racine, st = charge(snap)
    sous = os.path.join(dossier, 'sous')
    if not os.path.exists(os.path.join(sous, 'choix.json')):
        from choix import choix
        choix(sous)
    idx = index(racine)
    # on ne mesure que les SVG de ce nœud, et on garde les mesures (plusieurs sections partagent le dossier)
    fs = sorted(f for f in glob.glob(os.path.join(sous, '*.svg'))
                if not f.endswith('.web.svg') and os.path.basename(f)[:-4].replace('-', ':') in idx)
    cache_f = os.path.join(sous, 'mesures.json')
    cache = json.load(open(cache_f)) if os.path.exists(cache_f) else {}
    a_mesurer = [f for f in fs if os.path.basename(f) not in cache]
    for k in range(0, len(a_mesurer), 40):
        for f, m in mesure(a_mesurer[k:k + 40]).items(): cache[os.path.basename(f)] = m
    json.dump(cache, open(cache_f, 'w'))
    mes = {os.path.basename(f): cache[os.path.basename(f)] for f in fs if os.path.basename(f) in cache}
    D = {}
    for f, m in mes.items():
        i = f[:-4].replace('-', ':')
        if i in idx:
            dx, dy, meth, _ = decalage(idx[i], m)
            D[i] = dict(dx=dx, dy=dy, W=m['W'], H=m['H'], gx=round(m['x'], 2), gy=round(m['y'], 2))
    c = Conv(st, D, sous, sous)
    import base64
    c.src = lambda f: ('data:image/png;base64,' if f.endswith('.png') else 'data:image/svg+xml;base64,') + base64.b64encode(open(f, 'rb').read()).decode()
    corps = c.noeud(racine)
    kit = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    css = open(os.path.join(kit, 'kit.css'), encoding='utf8').read()
    import re
    sys.path.insert(0, kit)
    import kit as _K
    css = _K.css_autonome(css)
    page = (f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{racine.get("name","")}</title><style>{css}'
            f'body{{margin:0;background:#F7F5F3}} .t{{margin:0}} *{{box-sizing:border-box}}</style></head><body>'
            f'<div class="illu" style="position:relative;width:{racine["width"]}px;height:{racine["height"]}px">{corps.replace("position:relative;", "position:absolute;left:0;top:0;", 1)}</div></body></html>')
    open(sortie, 'w', encoding='utf8').write(page)
    print('HTML :', sortie, '| manques :', c.manque[:10])
    if verite:
        from PIL import Image, ImageChops, ImageDraw
        sys.path.insert(0, kit)
        import kit as K
        V = Image.open(verite)
        Vv = V.convert('RGBA'); b = Image.new('RGBA', V.size, (247, 245, 243, 255)); b.alpha_composite(Vv); Vf = b.convert('RGB')
        # Figma exporte la boîte de rendu (ombres, enfants qui débordent du cadre) : on rend la page avec une marge
        # puis on cherche le décalage qui aligne le mieux les deux images.
        fw, fh = racine['width'], racine['height']
        P = int(max(0, V.size[0] / 2 - fw, V.size[1] / 2 - fh)) + 40
        comp = sortie[:-5] + '-comparaison.html'
        open(comp, 'w', encoding='utf8').write(page.replace('body{margin:0;', f'body{{margin:0;padding:{P}px;', 1))
        png = sortie[:-5] + '.png'
        K.capture(comp, png, int(max(V.size[0] / 2, fw)) + 2 * P, int(max(V.size[1] / 2, fh)) + 2 * P, 2)
        Rg = Image.open(png).convert('RGB')
        q = 8
        Vs = Vf.resize((max(1, Vf.size[0] // q), max(1, Vf.size[1] // q)))
        def score(ox, oy, img, ref, k):
            box = (int((P - ox) * 2 / k), int((P - oy) * 2 / k))
            c = img.crop(box + (box[0] + ref.size[0], box[1] + ref.size[1]))
            h = ImageChops.difference(ref, c).convert('L').histogram()
            return sum(h[40:])
        Rs = Rg.resize((max(1, Rg.size[0] // q), max(1, Rg.size[1] // q)))
        cands = [(score(ox, oy, Rs, Vs, q), ox, oy) for ox in range(0, P + 1, 4) for oy in range(0, P + 1, 4)]
        _, bx, by = min(cands)
        _, bx, by = min((score(ox, oy, Rg, Vf, 1), ox, oy) for ox in range(max(0, bx - 4), min(P, bx + 4) + 1)
                        for oy in range(max(0, by - 4), min(P, by + 4) + 1))
        x0, y0 = int((P - bx) * 2), int((P - by) * 2)
        R = Rg.crop((x0, y0, x0 + V.size[0], y0 + V.size[1]))
        diff = ImageChops.difference(Vf, R).convert('L')
        h = diff.histogram(); tout = sum(h[40:]) / sum(h) * 100
        # Écart mesuré sur le cadre seul : ce qui déborde (grain en fusion posé sur du vide, que Figma exporte
        # en gris faute de fond) n'existe pas tel quel dans une vraie page.
        cad = (bx * 2, by * 2, min(V.size[0], bx * 2 + int(fw * 2)), min(V.size[1], by * 2 + int(fh * 2)))
        hc = diff.crop(cad).histogram(); fort = sum(hc[40:]) / max(1, sum(hc)) * 100
        if abs(tout - fort) > 0.5:
            print(f'écart sur toute la boîte de rendu : {round(tout, 2)} % (débordements compris)')
        pl =Image.new('RGB', (V.size[0] * 3 + 40, V.size[1] + 30), 'white')
        pl.paste(Vf, (0, 30)); pl.paste(R, (V.size[0] + 20, 30)); pl.paste(diff.point(lambda v: 255 if v > 40 else 0).convert('RGB'), (V.size[0] * 2 + 40, 30))
        ImageDraw.Draw(pl).text((4, 8), f'FIGMA | HTML | ECARTS  {round(fort, 2)} % de pixels differents', fill=(0, 0, 0))
        pl.save(sortie[:-5] + '-planche.png')
        print('écart :', round(fort, 2), '% ->', sortie[:-5] + '-planche.png')
        return fort

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'liste':
        r, st = charge(a[1]); ids = sous_arbres(r, st)
        print(len(ids), 'sous-arbres sans texte à exporter')
        for k in range(0, len(ids), 60): print(json.dumps(ids[k:k + 60]))
    else:
        construit(a[1], a[2], a[3], a[4] if len(a) > 4 else None)

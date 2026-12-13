"""Recale les images que decalage.py n'a placées que « par défaut » (calques retournés, pointes d'infobulle…).

Figwright ne donne pas la matrice des calques : un calque retourné (symétrie) garde des x / y qui ne disent pas
où il est dessiné. On le retrouve donc dans le rendu Figma de la pièce : on rend la pièce dans Chrome, on lit où
tombe chaque image douteuse, puis on cherche autour l'endroit où son PNG Figma colle le mieux au rendu Figma
de la pièce. La correction va dans export/decalages.json (méthode « recale »).
    python recale.py            (depuis le dossier de travail, après decalage.py, avant verifie.py)
"""
import json, os, re, subprocess, sys, tempfile, html as H
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from pieces import charger, a_du_texte
from figma_html import Conv
from verifie import police_css, CHROME, KIT, FOND

ICI = os.getcwd()
FENETRE = 24  # px x2 cherchés autour de la position actuelle


def rects(corps, dd, W, Hh, ids):
    js = ("<script>window.addEventListener('load',()=>{const r={};for(const i of " + json.dumps(ids) +
          "){const e=document.querySelector('[data-figma=\"'+i+'\"]');if(!e)continue;const m=e.querySelector('img,svg')||e;"
          "const b=m.getBoundingClientRect();r[i]=[b.x,b.y,b.width,b.height];}document.body.setAttribute('data-r',JSON.stringify(r));});</script>")
    page = f"""<html><head><style>{police_css('file:///' + os.path.join(KIT, 'polices').replace(os.sep, '/'))}
    body{{margin:0;background:rgb{FOND};}} .t{{margin:0}} *{{box-sizing:border-box}}</style></head>
    <body><div style="position:absolute;left:{dd['dx']}px;top:{dd['dy']}px">{corps}</div>{js}</body></html>"""
    f = os.path.join(tempfile.mkdtemp(), 'r.html'); open(f, 'w', encoding='utf8').write(page)
    out = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--allow-file-access-from-files', f'--user-data-dir={tempfile.mkdtemp()}',
                          f'--window-size={max(W, 50)},{max(Hh, 50)}', '--virtual-time-budget=3000', '--dump-dom', 'file:///' + f.replace(os.sep, '/')],
                         capture_output=True, timeout=120, text=True, encoding='utf8').stdout
    m = re.search(r'data-r="([^"]*)"', out)
    return json.loads(H.unescape(m.group(1))) if m else {}


def cherche(V, T, x0, y0):
    """Position (x2) où le PNG T (RGBA) colle le mieux à V (RGB, fond sable), autour de (x0, y0)."""
    a = T[..., 3:4] / 255.0
    if a.sum() < 20: return None
    tpl = T[..., :3] * a + np.array(FOND) * (1 - a)
    poids = (a[..., 0] > .5)
    th, tw = poids.shape
    best = None
    for dy in range(-FENETRE, FENETRE + 1):
        for dx in range(-FENETRE, FENETRE + 1):
            x, y = x0 + dx, y0 + dy
            if x < 0 or y < 0 or x + tw > V.shape[1] or y + th > V.shape[0]: continue
            e = np.abs(V[y:y + th, x:x + tw] - tpl)[poids].mean()
            if best is None or e < best[0]: best = (e, dx, dy)
    return best


def main():
    P = charger()
    D = json.load(open(os.path.join(ICI, 'export/decalages.json')))
    douteux = {k for k, v in D.items() if v.get('methode') in ('defaut', 'tourne')}
    for i, d in P.items():
        n = d['node']
        if not a_du_texte(n): continue  # pièce servie en une seule image : rien à recaler dedans
        ids = []
        def walk(m):
            if m['id'] in douteux and m['id'] != i: ids.append(m['id'])
            for c in m.get('children', []): walk(c)
        walk(n)
        if not ids: continue
        vrai = os.path.join(ICI, 'export/png', i.replace(':', '-') + '.png')
        if not os.path.exists(vrai): continue
        Vi = Image.open(vrai).convert('RGBA'); b = Image.new('RGBA', Vi.size, FOND + (255,)); b.alpha_composite(Vi)
        V = np.asarray(b.convert('RGB'), dtype=float)
        c = Conv(d['styles'], D, os.path.join(ICI, 'export/svg'), os.path.join(ICI, 'export/sous'))
        c.src = lambda f: 'file:///' + os.path.abspath(f).replace(os.sep, '/')
        dd = D.get(i, {'dx': 0, 'dy': 0})
        R = rects(c.noeud(n), dd, Vi.size[0] // 2, Vi.size[1] // 2, ids)
        for s in ids:
            png = os.path.join(ICI, 'export/sous', s.replace(':', '-') + '.png')
            if s not in R or not os.path.exists(png): continue
            T = np.asarray(Image.open(png).convert('RGBA'), dtype=float)
            x, y, w, h = R[s]
            # le PNG Figma du calque et l'image posée ont le même centre
            x0 = int(round((x + w / 2) * 2 - T.shape[1] / 2)); y0 = int(round((y + h / 2) * 2 - T.shape[0] / 2))
            r = cherche(V, T, x0, y0)
            if not r: continue
            e, kx, ky = r
            if (kx or ky) and e < 40:
                D[s]['dx'] = round(D[s]['dx'] - kx / 2, 1); D[s]['dy'] = round(D[s]['dy'] - ky / 2, 1)
                D[s]['methode'] = 'recale'
                print(d['slug'], s, 'déplacé de', kx / 2, ky / 2, 'écart', round(e, 1), flush=True)
            else:
                print(d['slug'], s, 'déjà en place', round(e, 1), flush=True)
    json.dump(D, open(os.path.join(ICI, 'export/decalages.json'), 'w'), indent=0)


if __name__ == '__main__':
    main()

"""Rend chaque pièce convertie en HTML dans Chrome (x2) et la compare au PNG exporté de Figma.
Écrit verif/<slug>.png (Figma | HTML | écarts) et verif/scores.json."""
import json, os, sys, subprocess, tempfile, glob
from PIL import Image, ImageChops, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from pieces import charger, a_du_texte
from figma_html import Conv
ICI = os.getcwd()  # dossier de travail (exports, snapshots)
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # illustrateur/web
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
FOND = (247, 245, 243)

def police_css(base):
    return f"""@font-face{{font-family:'Inter Tight';src:url('{base}/InterTight-VariableFont_wght.ttf');font-weight:100 900}}
@font-face{{font-family:'Inter';src:url('{base}/InterVariable.ttf');font-weight:100 900}}"""

def capture(html, out, w, h):
    f = os.path.join(tempfile.mkdtemp(), 'p.html'); open(f, 'w', encoding='utf8').write(html)
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    f'--user-data-dir={tempfile.mkdtemp()}', f'--window-size={w},{h}', '--force-device-scale-factor=2',
                    '--virtual-time-budget=4000', f'--screenshot={out}', 'file:///' + f.replace(os.sep, '/')], capture_output=True, timeout=120)

def sur_fond(im):
    im = im.convert('RGBA'); b = Image.new('RGBA', im.size, FOND + (255,)); b.alpha_composite(im); return b.convert('RGB')

def main(filtre=None):
    P = charger()
    D = json.load(open(os.path.join(ICI, 'export/decalages.json')))
    os.makedirs(os.path.join(ICI, 'verif'), exist_ok=True)
    scores = {}
    for i, d in P.items():
        if filtre and d['slug'] not in filtre and i not in filtre: continue
        n = d['node']
        c = Conv(d['styles'], D, os.path.join(ICI, 'export/svg'), os.path.join(ICI, 'export/sous'))
        c.src = lambda f: 'file:///' + os.path.abspath(f).replace(os.sep, '/')
        if a_du_texte(n): corps = c.noeud(n)
        else: corps = f'<div style="position:relative;width:{n["width"]}px;height:{n["height"]}px">{c.image(n)}</div>'
        dd = D.get(i, {'dx': 0, 'dy': 0, 'W': n['width'], 'H': n['height']})
        vrai = os.path.join(ICI, 'export/png', i.replace(':', '-') + '.png')
        if not os.path.exists(vrai): continue
        V = Image.open(vrai); W, Hh = V.size[0] // 2, V.size[1] // 2
        html = f"""<html><head><style>{police_css('file:///' + os.path.join(KIT,'polices').replace(os.sep,'/'))}
        body{{margin:0;background:rgb{FOND};}} .t{{margin:0}} *{{box-sizing:border-box}}</style></head>
        <body><div style="position:absolute;left:{dd['dx']}px;top:{dd['dy']}px">{corps}</div></body></html>"""
        out = os.path.join(ICI, 'verif', d['slug'] + '.html.png')
        capture(html, out, max(W, 50) + 0, max(Hh, 50) + 0)
        R = Image.open(out).convert('RGB').crop((0, 0, V.size[0], V.size[1]))
        Vf = sur_fond(V)
        diff = ImageChops.difference(Vf, R).convert('L')
        hist = diff.histogram(); tot = sum(hist)
        fort = sum(hist[40:]) / tot * 100
        moy = sum(k * v for k, v in enumerate(hist)) / tot / 2.55
        # écart fin : ombres coupées, halos carrés, dégradés, arrondis (invisibles au seuil 40)
        doux = sum(hist[8:]) / tot * 100
        scores[d['slug']] = dict(id=i, ecart_moyen=round(moy, 2), pixels_differents=round(fort, 2), ecart_fin=round(doux, 2), texte=a_du_texte(n), manque=c.manque)
        pl = Image.new('RGB', (V.size[0] * 3 + 40, V.size[1] + 30), 'white')
        pl.paste(Vf, (0, 30)); pl.paste(R, (V.size[0] + 20, 30)); pl.paste(diff.point(lambda v: 255 if v > 40 else min(200, v * 12) if v >= 8 else 0).convert('RGB'), (V.size[0] * 2 + 40, 30))
        ImageDraw.Draw(pl).text((4, 8), f"FIGMA | HTML | ECARTS  {d['slug']}  {round(fort,2)}% (fin {round(doux,2)}%)", fill=(0, 0, 0))
        pl.save(os.path.join(ICI, 'verif', d['slug'] + '.png')); os.remove(out)
        print(d['slug'], round(moy, 2), round(fort, 2), c.manque[:3], flush=True)
    anc = os.path.join(ICI, 'verif/scores.json')
    tout = json.load(open(anc)) if os.path.exists(anc) and filtre else {}
    tout.update(scores); json.dump(tout, open(anc, 'w'), indent=1, ensure_ascii=False)

if __name__ == '__main__':
    main(sys.argv[1:] or None)

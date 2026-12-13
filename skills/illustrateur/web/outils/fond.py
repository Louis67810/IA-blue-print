"""Fond Figma + textes HTML : la stratégie pour les pièces dont le web ne rend pas exactement les effets.

Le convertisseur traduit chaque calque en CSS. Les fonds plats, bordures et ombres simples passent au pixel près ;
certains effets de Figma n'ont pas d'équivalent CSS exact (ombres portées par un cadre sans fond, empilées ;
flous de calque ; dégradés tournés dans un masque…). Pour ces pièces, on prend l'image exacte de Figma pour tout
ce qui n'est pas du texte, et on garde la structure HTML (flex, padding, gap) et les vrais textes par-dessus.

Entrées (dossier de travail) : export/fond/<id>.png = la pièce exportée de Figma, textes à opacité 0
(même mise en page, seuls les textes manquent), export/decalages.json.
    python fond.py            -> mesure chaque pièce html, textes masqués, contre son fond Figma ;
                                 au-dessus du seuil, réécrit pieces/<slug>.html en mode « fond » (fond.json)
"""
import json, os, re, sys, tempfile
import numpy as np
from PIL import Image
ICI = os.getcwd()
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KIT)
import kit
SEUIL = 2.0       # % de pixels qui diffèrent de plus de 4/255 entre le fond web et le fond Figma (les anneaux d'ombre se voient dès 3-4)
FOND = (245, 243, 240)
VISUEL = re.compile(r'(?:background|box-shadow|border(?:-[a-z]+)?|filter|backdrop-filter|mix-blend-mode|outline):[^;"]*;?')


def rendu_sans_texte(frag, dd, png):
    page = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="kit.css"><style>'
            f'body{{margin:0;background:rgb{FOND}}} .t,.t *{{color:transparent!important;-webkit-text-fill-color:transparent!important}}'
            f'</style></head><body><div class="illu" style="position:absolute;left:{dd["dx"]}px;top:{dd["dy"]}px">{frag}</div></body></html>')
    f = os.path.join(KIT, '_fond_tmp.html')
    open(f, 'w', encoding='utf8').write(page)
    kit.capture(f, png, dd['W'], dd['H'])
    os.remove(f)


def ecart(a_png, b_png):
    a = Image.open(a_png).convert('RGBA'); f = Image.new('RGBA', a.size, FOND + (255,)); f.alpha_composite(a)
    A = np.asarray(f.convert('RGB'), dtype=int)
    B = np.asarray(Image.open(b_png).convert('RGB').resize(a.size), dtype=int)
    d = np.abs(A - B).max(2)
    return round(float((d > 4).mean() * 100), 2), round(float((d > 40).mean() * 100), 2)


def en_fond(frag, slug, dd):
    """Tout ce qui n'est pas du texte vient de l'image Figma ; la structure HTML et les textes restent."""
    frag = re.sub(r'<img\b[^>]*>', '', frag)
    frag = re.sub(r'<svg\b.*?</svg>', '', frag, flags=re.S)
    frag = re.sub(r'style="([^"]*)"', lambda m: 'style="' + VISUEL.sub('', m.group(1)) + '"', frag)
    img = (f'<img alt="" class="fond-figma" src="pieces/fond/{slug}.png" style="position:absolute;left:{-dd["dx"]}px;'
           f'top:{-dd["dy"]}px;width:{dd["W"]}px;height:{dd["H"]}px;max-width:none;pointer-events:none">')
    i = frag.index('>') + 1  # premier enfant de la racine : sous tout le reste
    return frag[:i] + img + frag[i:]


def main():
    P = json.load(open(os.path.join(KIT, 'pieces.json'), encoding='utf8'))
    D = json.load(open(os.path.join(ICI, 'export/decalages.json')))
    os.makedirs(os.path.join(KIT, 'pieces', 'fond'), exist_ok=True)
    res = {}
    tmp = tempfile.mkdtemp()
    for p in P:
        if p['rendu'] != 'html': continue
        vrai = os.path.join(ICI, 'export/fond', p['figma'].replace(':', '-') + '.png')
        if not os.path.exists(vrai): continue
        dd = D[p['figma']]
        frag = open(os.path.join(KIT, 'pieces', p['slug'] + '.html'), encoding='utf8').read()
        if 'fond-figma' in frag: continue
        racine = frag[:frag.index('>')]
        if 'data-manuel' in racine:
            continue  # pièce refaite à la main (outils/manuel) : elle suit son texte ou sa taille, jamais d'image figée
        if '--hug:1' in racine:
            continue  # tag, pilule, bouton qui s'élargit avec son texte : un fond figé l'en empêcherait, on reste en CSS
        png = os.path.join(tmp, p['slug'] + '.png')
        rendu_sans_texte(frag, dd, png)
        fin, fort = ecart(vrai, png)
        # ombres portées par un cadre sans fond (drop-shadow) et flous de calque : approximations CSS, jamais exactes
        approx = 'drop-shadow(' in frag or re.search(r'filter:[^;"]*blur\(', frag)
        mode = 'fond' if fin > SEUIL or (approx and fin > 0.3) else 'css'
        res[p['slug']] = {'fond_fin': fin, 'fond_fort': fort, 'mode': mode}
        if mode == 'fond':
            Image.open(vrai).save(os.path.join(KIT, 'pieces', 'fond', p['slug'] + '.png'), optimize=True)
            open(os.path.join(KIT, 'pieces', p['slug'] + '.html'), 'w', encoding='utf8').write(en_fond(frag, p['slug'], dd))
        print(p['slug'], fin, fort, mode, flush=True)
    for p in P:
        if p['slug'] in res:
            p['fond'] = res[p['slug']]['mode'] == 'fond'
            p['ecart_fond_pct'] = res[p['slug']]['fond_fin']
    json.dump(P, open(os.path.join(KIT, 'pieces.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    json.dump(res, open(os.path.join(ICI, 'fond_scores.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()

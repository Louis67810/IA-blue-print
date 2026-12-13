"""Pour chaque pièce sans texte exportée en SVG et en PNG x2 : Chrome rend-il le SVG comme Figma ?
Écrit <dossier>/choix.json {id: {"rendu": "svg"|"png", "ecart": %}}. Le PNG x2 est le rendu de Figma lui-même :
on le garde quand le SVG s'en écarte (textures, masques, flous, modes de fusion que Chrome rend autrement).
    python choix.py <dossier contenant les .svg et les .png>"""
import json, os, sys, glob, tempfile
from PIL import Image, ImageChops
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kit
from figma_html import sans_fusion

SEUIL = 1.5  # % de pixels nettement différents
SEUIL_FIN = 4  # % de pixels un peu différents (> 8/255) : ombres coupées en carré, halos, dégradés, arrondis
# calques que Figma a dû « récupérer » à l'export (coupés par leur parent) : leur PNG montre plus que ce qu'on voit
EXCLUS = 'choix_exclus.json'

def choix(dossier):
    res = {}
    exclus = set(json.load(open(os.path.join(dossier, EXCLUS)))) if os.path.exists(os.path.join(dossier, EXCLUS)) else set()
    svgs = sorted(g for g in glob.glob(os.path.join(dossier, '*.svg')) if not g.endswith(('.web.svg', '.ombre.svg')))
    for f in svgs:
        png = f[:-4] + '.png'
        if not os.path.exists(png): continue
        V = Image.open(png).convert('RGBA'); w, h = V.size[0] // 2, V.size[1] // 2
        if w < 1 or h < 1: continue
        page = os.path.join(tempfile.mkdtemp(), 'c.html')
        open(page, 'w', encoding='utf8').write(f'<html><body style="margin:0;background:#F7F5F3"><img src="file:///{os.path.abspath(f).replace(os.sep, "/")}" style="display:block;width:{w}px;height:{h}px"></body></html>')
        out = page[:-5] + '.png'
        kit.capture(page, out, max(w, 20), max(h, 20), 2)
        R = Image.open(out).convert('RGB').crop((0, 0, V.size[0], V.size[1]))
        b = Image.new('RGBA', V.size, (247, 245, 243, 255)); b.alpha_composite(V)
        d = ImageChops.difference(b.convert('RGB'), R).convert('L').histogram()
        e = round(sum(d[40:]) / max(1, sum(d)) * 100, 2)
        e_fin = round(sum(d[8:]) / max(1, sum(d)) * 100, 2)
        # Grain en mode de fusion : le PNG isolé de Figma le montre gris (posé sur du vide), il ne vaut pas mieux ;
        # le SVG est servi sans ce grain (figma_html.sans_fusion). Mais si sans_fusion n'a rien retiré, la fusion
        # fait partie du dessin (hachures en color-dodge…) : le SVG est alors recopié en ligne dans la page
        # (figma_html.enligne) pour se mélanger avec le fond ; l'écart mesuré ici, sur du vide, ne compte pas.
        fusion = 'mix-blend-mode' in open(f, encoding='utf8').read()
        motif = '<pattern' in open(f, encoding='utf8').read()  # Figma exporte mal les motifs (taches) : PNG
        grain = fusion and open(sans_fusion(f), encoding='utf8').read() != open(f, encoding='utf8').read()
        nid = os.path.basename(f)[:-4].replace('-', ':')
        mauvais = e > SEUIL or e_fin > SEUIL_FIN
        res[nid] = {'rendu': 'png' if mauvais and (not fusion or motif) and nid not in exclus else 'svg', 'ecart': e, 'ecart_fin': e_fin,
                                                           'fusion': fusion, 'grain': grain}
    json.dump(res, open(os.path.join(dossier, 'choix.json'), 'w'), indent=0)
    n = sum(1 for v in res.values() if v['rendu'] == 'png')
    print(f'{len(res)} pièces comparées, {n} passent en PNG (Chrome rend leur SVG autrement que Figma)')
    return res

if __name__ == '__main__':
    choix(sys.argv[1])

"""Construit le kit web à partir des exports Figma : kit/pieces/*, kit/pieces.json.
    python outils/construit_kit.py
Entrées : .figwright/snapshots (design_diff), export/svg, export/sous, export/png, export/decalages.json, verif/scores.json."""
import json, re, os, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from pieces import charger, a_du_texte
from figma_html import Conv, a_fusion, sans_fusion, ombre_entiere
ICI = os.getcwd()  # dossier de travail (exports, snapshots)
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # illustrateur/web
K = KIT

def textes(n, out=None):
    out = [] if out is None else out
    if n.get('visible', True) is False: return out
    if n['type'] == 'TEXT': out.append({'figma': n['id'], 'nom': n.get('name', ''), 'texte': n.get('characters', '')})
    for c in n.get('children', []): textes(c, out)
    return out

def calques(n, prof=0, out=None):
    """Calques nommés utiles pour masquer / recolorer (2 niveaux sous la racine)."""
    out = [] if out is None else out
    if prof and prof <= 3: out.append({'figma': n['id'], 'nom': n.get('name', ''), 'type': n['type']})
    if prof < 3:
        for c in n.get('children', []): calques(c, prof + 1, out)
    return out

def main():
    P = charger()
    D = json.load(open(os.path.join(ICI, 'export/decalages.json')))
    S = json.load(open(os.path.join(ICI, 'verif/scores.json'), encoding='utf8'))
    for d in ('pieces', 'pieces/sous'): os.makedirs(os.path.join(K, d), exist_ok=True)
    for f in os.listdir(os.path.join(ICI, 'export/sous')):
        shutil.copy(os.path.join(ICI, 'export/sous', f), os.path.join(K, 'pieces/sous', f))
    index = []
    for i, d in sorted(P.items(), key=lambda kv: (kv[1]['famille'], kv[1]['slug'])):
        n, slug = d['node'], d['slug']
        base = i.replace(':', '-')
        shutil.copy(os.path.join(ICI, 'export/svg', base + '.svg'), os.path.join(K, 'pieces', slug + '.svg'))
        shutil.copy(os.path.join(ICI, 'export/png', base + '.png'), os.path.join(K, 'pieces', slug + '.png'))
        dd = D.get(i, {'dx': 0, 'dy': 0, 'W': n['width'], 'H': n['height']})
        sc = S.get(slug, {})
        txt = a_du_texte(n)
        W, H = round(n['width'], 2), round(n['height'], 2)
        if txt:
            c = Conv(d['styles'], D, os.path.join(ICI, 'export/svg'), os.path.join(ICI, 'export/sous'))
            c.src = lambda f: 'pieces/sous/' + os.path.basename(f) if '/sous' in f.replace(os.sep, '/') else 'pieces/' + slug + '.svg'
            frag = c.noeud(n)
            frag = frag.replace('position:relative;', 'position:absolute;left:0;top:0;', 1)
            mode = 'html'
        else:
            # Pièce sans texte : l'export Figma tel quel (SVG, ou PNG x2 si Chrome rend mal ses effets)
            sv = os.path.join(ICI, 'export/svg', base + '.svg')
            fusion = a_fusion(sv)
            # grain retiré par sans_fusion : on garde le SVG ; fusion qui fait partie du dessin : on juge comme les autres
            grain = fusion and open(sans_fusion(sv), encoding='utf8').read() != open(sv, encoding='utf8').read()
            # écart fin : ombre coupée en carré, halo, arrondi, dégradé (invisibles au seuil 40) → PNG de Figma
            fichier = slug + ('.png' if (sc.get('pixels_differents', 0) > 3 or sc.get('ecart_fin', 0) > 3) and not grain else '.svg')
            pos = f'position:absolute;left:{-dd["dx"]}px;top:{-dd["dy"]}px;width:{dd["W"]}px;height:{dd["H"]}px'
            if fichier.endswith('.svg'):
                # grain en mode de fusion retiré (figma_html.sans_fusion), ombre prolongée si Figma l'a coupée
                g, l, h, r, b, sw, sh = ombre_entiere(sans_fusion(sv))
                kx, ky = dd['W'] / sw, dd['H'] / sh
                pos = (f'position:absolute;left:{round(-dd["dx"] - l * kx, 3)}px;top:{round(-dd["dy"] - h * ky, 3)}px;'
                       f'width:{round(dd["W"] + (l + r) * kx, 3)}px;height:{round(dd["H"] + (h + b) * ky, 3)}px')
                shutil.copy(g, os.path.join(K, 'pieces', slug + '.svg'))
                if slug.startswith('coin-corne-'):
                    # le carré sable (#F7F5F3) cachait le papier sous la pliure : opaque sur tout autre fond.
                    # On le retire : derrière la pliure c'est transparent ; le papier se coupe en biais (document-coin-corne)
                    cf = os.path.join(K, 'pieces', slug + '.svg')
                    t = re.sub(r'<path[^>]*fill="#F7F5F3"[^>]*/>', '', open(cf, encoding='utf8').read())
                    open(cf, 'w', encoding='utf8').write(t)
            dedans = f'<img alt="" src="pieces/{fichier}" style="{pos};max-width:none">'
            frag = (f'<div data-figma="{i}" data-nom="{n.get("name","")}" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px">{dedans}</div>')
            mode = 'png' if fichier.endswith('.png') else 'svg'
        # pièce coupée dans Figma par un cadre au-dessus (l'iPhone dont on ne voit que le haut) : l'export Figma est
        # plus petit que le calque ; on coupe la pièce web au même endroit, sinon on voit le bas de l'écran et le boîtier
        vis_l, vis_t, vis_r, vis_b = -dd['dx'], -dd['dy'], dd['W'] - dd['dx'], dd['H'] - dd['dy']
        if vis_r < n['width'] - 1 or vis_b < n['height'] - 1:
            clip = f'clip-path:polygon({vis_l}px {vis_t}px,{vis_r}px {vis_t}px,{vis_r}px {vis_b}px,{vis_l}px {vis_b}px);'
            frag = re.sub(r'(data-figma="' + re.escape(i) + r'"[^>]*?style=")', r'\1' + clip, frag, count=1)
            H = round(min(H, vis_b), 2); W = round(min(W, vis_r), 2)
        frag = frag.replace('data-figma="' + i + '"', f'data-piece="{slug}" data-figma="{i}"', 1)
        # pièces refaites à la main en CSS propre (flex, padding) : l'étiquette du curseur suit le nom,
        # la feuille se redimensionne sans s'étirer. Elles remplacent la conversion automatique.
        man = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'manuel', slug + '.html')
        if os.path.exists(man):
            frag, mode = open(man, encoding='utf8').read().strip(), 'html'
        open(os.path.join(K, 'pieces', slug + '.html'), 'w', encoding='utf8').write(frag)
        index.append(dict(slug=slug, nom=d['nom'], famille=d['famille'], figma=i, largeur=W, hauteur=H, rendu=mode,
                          debord={'gauche': dd['dx'], 'haut': dd['dy'], 'largeur_totale': dd['W'], 'hauteur_totale': dd['H']},
                          ecart_figma_pct=0.0 if mode == 'png' else sc.get('pixels_differents'),
                          ecart_fin_pct=0.0 if mode == 'png' else sc.get('ecart_fin'), textes=textes(n) if txt else [], calques=calques(n) if txt else []))
        if slug.startswith('coin-corne-') or slug == 'document-coin-corne':
            index[-1]['etirable'] = False      # kit.piece refuse taille / echelle > 1 : la pliure ne grossit jamais
        if os.path.exists(man):
            index[-1]['manuel'] = True
            if '--redim:1' in frag: index[-1]['redimensionnable'] = True
    # versions écrites pendant la conversion (sans grain, ombre prolongée)
    for f in os.listdir(os.path.join(ICI, 'export/sous')):
        if f.endswith(('.web.svg', '.ombre.svg')):
            shutil.copy(os.path.join(ICI, 'export/sous', f), os.path.join(K, 'pieces/sous', f))
    json.dump(index, open(os.path.join(K, 'pieces.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(len(index), 'pièces')

if __name__ == '__main__':
    main()

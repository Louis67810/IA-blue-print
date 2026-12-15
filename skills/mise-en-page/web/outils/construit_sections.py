"""Construit la banque de sections web (mise-en-page/web/sections/*) à partir des exports Figma.

À lancer depuis le dossier de travail qui contient :
  .figwright/snapshots/6182-NN.json   design_diff de chaque fiche de la banque (page 6182:5)
  snap/<section>.json, sections.json  écrits par decoupe.py (une entrée par section 1440 / 1140 d'une fiche)
  sous/*.svg (+ *.png x2 des morceaux à filtres, masques, textures)   save_screenshots
  verite/<section>.png                 rendu Figma x2 de chaque section
  scores.json                          écarts mesurés par tout.py (Figma | HTML)
    python <...>/mise-en-page/web/outils/construit_sections.py
"""
import json, os, re, shutil, sys

ICI = os.getcwd()
WEB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))           # mise-en-page/web
KIT = os.path.join(os.path.dirname(os.path.dirname(WEB)), 'illustrateur', 'web')
sys.path.insert(0, os.path.join(KIT, 'outils'))
from figma_vers_web import fragment  # noqa: E402


def textes(n, out=None):
    out = [] if out is None else out
    if n.get('visible', True) is False: return out
    if n['type'] == 'TEXT': out.append({'figma': n['id'], 'nom': n.get('name', ''), 'texte': n.get('characters', '')})
    for c in n.get('children', []): textes(c, out)
    return out


def calques(n, prof=0, out=None):
    out = [] if out is None else out
    if prof and prof <= 3 and n['type'] != 'TEXT':
        out.append({'figma': n['id'], 'nom': n.get('name', ''), 'type': n['type'], 'x': n.get('x'), 'y': n.get('y'),
                    'largeur': n.get('width'), 'hauteur': n.get('height')})
    if prof < 3:
        for c in n.get('children', []): calques(c, prof + 1, out)
    return out


def main():
    secs = [s for s in json.load(open('sections.json', encoding='utf8')) if s.get('section') and s['section'] != '6182:6122']
    scores = json.load(open('scores.json', encoding='utf8')) if os.path.exists('scores.json') else {}
    dest = os.path.join(WEB, 'sections')
    os.makedirs(os.path.join(dest, 'sous'), exist_ok=True)
    utiles = set()
    index, vus = [], {}
    for s in secs:
        code = s['titre'].split(' · ')[0].strip()
        vus[code] = vus.get(code, 0) + 1
        if sum(1 for t in secs if t['titre'] == s['titre']) > 1:
            code += 'abc'[vus[code] - 1]
        b = s['section'].replace(':', '-')
        racine, corps, manques = fragment(f'snap/{b}.json', '.', src=lambda f: (utiles.add(os.path.basename(f)), 'sous/' + os.path.basename(f))[1])
        corps = corps.replace(f'data-figma="{s["section"]}"', f'data-figma="{s["section"]}" data-section="{code}"', 1)
        open(os.path.join(dest, code + '.html'), 'w', encoding='utf8').write(corps)
        # posée sur le sable : un fond transparent s'affiche noir chez l'agent qui regarde la référence (15/12)
        from PIL import Image
        im = Image.open(f'verite/{b}.png').convert('RGBA'); fond = Image.new('RGBA', im.size, '#F7F5F3'); fond.alpha_composite(im)
        fond.convert('RGB').save(os.path.join(dest, code + '.png'))
        sc = scores.get(s['section'], {})
        index.append(dict(code=code, titre=s['titre'], fiche=s['fiche'], figma=s['section'], largeur=round(racine['width'], 2),
                          hauteur=round(racine['height'], 2), ecart_figma_pct=sc.get('ecart'), manques=manques[:10],
                          textes=textes(racine), calques=calques(racine)))
        print(code, s['section'], sc.get('ecart'), manques[:3])
    for f in utiles:
        shutil.copy(os.path.join('sous', f), os.path.join(dest, 'sous', f))
    json.dump(index, open(os.path.join(WEB, 'sections.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(len(index), 'sections,', len(utiles), 'images')


if __name__ == '__main__':
    main()

"""Banque d'illustrations web : les illustrations finies de Figma (Section 1, etc.), converties fidèlement,
à regarder (comment le designer assemble) et, au besoin, à reprendre par bloc (une rangée, un panneau) avec kit.Illu.bloc ; jamais à cloner entières.
    python construit_illustrations.py <dossier de travail> <noms.json>
Le dossier contient .figwright/snapshots/<id>.json (design_diff), sous/ (exports SVG + PNG x2 des sous-arbres
sans texte, voir figma_vers_web.py liste) et scores.json (écarts mesurés par figma_vers_web.construit).
noms.json : {"6002-360": {"slug": "...", "titre": "..."}, …}
Écrit illustrations/<slug>.html, illustrations/sous/*, illustrations.json dans illustrateur/web."""
import json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figma_vers_web import fragment
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def textes(n, out):
    if n.get('visible', True) is False: return out
    if n['type'] == 'TEXT': out.append(n.get('characters', ''))
    for c in n.get('children', []): textes(c, out)
    return out

def blocs(n, ox, oy, prof, out):
    """Les calques assez grands pour être repris seuls (cartes, rangées, panneaux), 4 niveaux sous la racine."""
    for c in n.get('children', []):
        if c.get('visible', True) is False: continue
        x, y = ox + c.get('x', 0), oy + c.get('y', 0)
        if c['type'] in ('FRAME', 'GROUP', 'INSTANCE', 'COMPONENT') and c['width'] >= 30 and c['height'] >= 20:
            out.append({'figma': c['id'], 'nom': c.get('name', ''), 'x': round(x, 1), 'y': round(y, 1),
                        'largeur': round(c['width'], 1), 'hauteur': round(c['height'], 1), 'niveau': prof,
                        'textes': textes(c, [])[:8]})
        if prof < 4:
            # les enfants d'un GROUP sont en coordonnées du parent du groupe
            gx, gy = (ox, oy) if c['type'] in ('GROUP', 'BOOLEAN_OPERATION') else (x, y)
            blocs(c, gx, gy, prof + 1, out)
    return out

def main(dossier, noms_f):
    noms = json.load(open(noms_f, encoding='utf8'))
    scores = json.load(open(os.path.join(dossier, 'scores.json')))
    os.makedirs(os.path.join(KIT, 'illustrations', 'sous'), exist_ok=True)
    idx_f = os.path.join(KIT, 'illustrations.json')
    index = {d['slug']: d for d in (json.load(open(idx_f, encoding='utf8')) if os.path.exists(idx_f) else [])}
    for base, info in noms.items():
        snap = os.path.join(dossier, '.figwright', 'snapshots', base + '.json')
        def src(f):
            nom = os.path.basename(f)
            shutil.copy(f, os.path.join(KIT, 'illustrations', 'sous', nom))
            return 'illustrations/sous/' + nom
        racine, corps, manque = fragment(snap, dossier, src)
        corps = corps.replace('<div ', f'<div data-illustration="{info["slug"]}" ', 1)
        open(os.path.join(KIT, 'illustrations', info['slug'] + '.html'), 'w', encoding='utf8').write(corps)
        index[info['slug']] = {'slug': info['slug'], 'titre': info['titre'], 'figma': racine['id'],
                               'largeur': round(racine['width'], 1), 'hauteur': round(racine['height'], 1),
                               'ecart_figma_pct': scores.get(base), 'textes': textes(racine, [])[:30],
                               'blocs': blocs(racine, 0, 0, 1, [])}
        print(info['slug'], len(index[info['slug']]['blocs']), 'blocs', 'manques :', manque)
    json.dump(sorted(index.values(), key=lambda d: d['slug']), open(idx_f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main(*sys.argv[1:3])

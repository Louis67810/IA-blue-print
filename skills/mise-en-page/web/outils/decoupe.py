import json, glob, os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web/outils'))
from figma_vers_web import sous_arbres
from figma_html import deplie
res = []; tous = []
for f in sorted(glob.glob('.figwright/snapshots/6182-*.json')):
    d = json.load(open(f, encoding='utf8')); ctx = d['context']; fiche = ctx['nodes'][0]
    st = ctx['globalVars']['styles']
    titre = next((c.get('characters', '') for c in fiche.get('children', []) if c['type'] == 'TEXT'), fiche['name'])
    secs = [c for c in fiche.get('children', []) if c['type'] != 'TEXT' and c.get('width', 0) >= 700 and c.get('visible', True) and not (c['type'] == 'RECTANGLE' and c['name'].startswith(('image', 'HJu')))]
    if fiche.get('width', 0) in (1440,) or (not secs and fiche['type'] != 'FRAME'): secs = [fiche]
    for s in secs:
        deplie(s)
        ids = sous_arbres(s, st)
        json.dump({'context': {'nodes': [s], 'globalVars': ctx['globalVars']}}, open(f'snap/{s["id"].replace(":", "-")}.json', 'w', encoding='utf8'), ensure_ascii=False)
        res.append(dict(fiche=fiche['id'], titre=titre, section=s['id'], nom=s['name'], w=s['width'], h=s['height'], n=len(ids)))
        tous += ids
    if not secs: res.append(dict(fiche=fiche['id'], titre=titre, section=None, w=fiche['width'], h=fiche['height'], enfants=[(c['type'], c.get('name','')[:25], c.get('width')) for c in fiche.get('children', [])][:6]))
json.dump(res, open('sections.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(tous, open('a_exporter.json', 'w'))
for r in res: print(r)
print(len([r for r in res if r.get('section')]), 'sections,', len(tous), 'morceaux')

import json, os, sys, traceback
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web/outils'))
from figma_vers_web import construit
S = [x for x in json.load(open('sections.json', encoding='utf8')) if x.get('section') and x['section'] != '6182:6122']
res = {}
for x in S:
    b = x['section'].replace(':', '-')
    try:
        e = construit(f'snap/{b}.json', '.', f'html/{b}.html', f'verite/{b}.png')
        res[x['section']] = dict(fiche=x['fiche'], titre=x['titre'], ecart=round(e, 2))
    except Exception as ex:
        traceback.print_exc(); res[x['section']] = dict(fiche=x['fiche'], titre=x['titre'], erreur=str(ex))
    json.dump(res, open('scores.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
for k, v in res.items(): print(k, v)

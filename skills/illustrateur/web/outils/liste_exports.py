import json, sys
sys.path.insert(0, 'outils')
from pieces import charger, a_du_texte
p = charger()
racines = list(p)
sous = []
def visible(n): return n.get('visible', True)
def walk(n):
    for c in n.get('children', []):
        if not visible(c): continue
        if a_du_texte(c):
            if c['type'] != 'TEXT': walk(c)
        else:
            sous.append(c['id'])
for i, d in p.items():
    if a_du_texte(d['node']): walk(d['node'])
json.dump({'racines': racines, 'sous': sous}, open('exports.json', 'w'))
print(len(racines), len(sous))
from visible import peint
idx = {}
def reg(n, st):
    idx[n['id']] = (n, st)
    for c in n.get('children', []): reg(c, st)
for i, d in p.items(): reg(d['node'], d['styles'])
ok = [s for s in sous if peint(*idx[s])]
vide = [s for s in sous if s not in ok]
json.dump({'racines': racines, 'sous': ok, 'vides': vide}, open('exports.json', 'w'))
print('ok', len(ok), 'vides', vide)
for k in range(0, len(ok), 60): print(json.dumps(ok[k:k+60]))

"""Ajoute au carnet les réponses d'un quiz de Louis, puis refait decisions.md.
python -X utf8 ajouter.py <dossier du quiz : cas.json + img/> <réponses.txt copiées par Louis> <nom du quiz>
python -X utf8 ajouter.py            # refait seulement decisions.md depuis decisions.json"""
import json, os, re, shutil, sys
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); J = os.path.join(ICI, 'decisions.json')
L = json.load(open(J, encoding='utf8')) if os.path.exists(J) else []
if len(sys.argv) > 3:
    dossier, rep, quiz = sys.argv[1:4]
    R = {}
    for l in open(rep, encoding='utf8'):
        m = re.match(r"- ([\w-]+) : (oui|non|ça dépend|pas répondu)(?: \[pourquoi : (.*?)\])?(?: \((.*)\))?\s*$", l)
        if m and (m[2] != 'pas répondu' or m[4]): R[m[1]] = (m[2].replace('pas répondu', 'à nuancer'), m[3] or '', m[4] or '')
    cas = json.load(open(os.path.join(dossier, 'cas.json'), encoding='utf8'))
    for serie, i, situation in cas:
        if i not in R: print('sans réponse :', i); continue
        im = Image.open(os.path.join(dossier, 'img', i + '.jpg')); im.thumbnail((900, 900)); im.save(os.path.join(ICI, 'img', i + '.jpg'), quality=82)
        vieux = next((d for d in L if d['id'] == i), {})
        L = [d for d in L if d['id'] != i] + [dict(id=i, quiz=quiz, serie=serie, situation=situation, reponse=R[i][0], raisons=R[i][1], note=R[i][2], lecture=vieux.get('lecture', ''))]
    json.dump(L, open(J, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
o = ['# Carnet de décisions de Louis', '',
     "Ce que Louis a accepté ou refusé, image par image. **Regarder les images de la série qui te concerne avant de dessiner**, et comparer les oui aux non : dans une série, une seule chose change à la fois, c'est elle qui explique la réponse.",
     "- **à nuancer** : il n'a pas coché oui ou non, il a écrit son avis. Le lire.",
     "- **Pourquoi (Louis)** : ses mots ou ses raisons cochées. **Lecture** : ce que nous en déduisons, donc moins sûr.",
     "- Ce sont des cas, pas une grille : une situation nouvelle se juge par la raison, pas par ressemblance de surface. Les règles écrites sont dans `../regles.md`.", '']
for s in dict.fromkeys(d['serie'] for d in L):
    o += [f'## {s}', '| Réponse | Situation | Pourquoi (Louis) | Lecture | Image |', '|---|---|---|---|---|']
    for d in sorted((d for d in L if d['serie'] == s), key=lambda d: ['oui', 'ça dépend', 'à nuancer', 'non'].index(d['reponse'])):
        o.append(f"| **{d['reponse']}** | {d['situation']} | {' ; '.join(x for x in (d['raisons'], d['note']) if x) or '—'} | {d['lecture'] or '—'} | `img/{d['id']}.jpg` |")
    o.append('')
open(os.path.join(ICI, 'decisions.md'), 'w', encoding='utf8').write('\n'.join(o)); print(len(L), 'décisions')

# 02-2 · « Il s'arrête à temps » (brief : briefs.md, référence Nappe figma-52-01)
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(569, 597, nom='02-2 · Il s’arrête à temps')
r = kit.Illu(569, 597, nom='Rangées')          # les rangées, posées dans un calque en fondu sur les bords

def icone(x, y, nom, op=1):
    svg = kit.Illu(16, 16).icone(nom, 0, 0, 16, '#333333').calques[-1]
    r.html(f'<div class="p" style="left:{x}px;top:{y}px;width:16px;height:16px;opacity:{op}">{svg}</div>')

# client, ligne grise, interrupteur, opacité, tag
RANGEES = [
    (0,    'Martin & Fils', 'F-2287 · relance prévue jeudi',  True,  .5),
    (-50,  'Garnier SAS',   'Virement reçu ce matin',         False, 1),
    (-110, 'Atelier Roux',  'F-2290 · relance envoyée',       True,  .5),
    (0,    'Bâti Nord',     'F-2294 · relance prévue lundi',  True,  .5),
]
for k, (dx, client, ligne, actif, op) in enumerate(RANGEES):
    y = 92 + k * 116
    # pilule de gauche : la relance et son interrupteur
    r.html(f'<div class="p rangee" style="left:{14+dx}px;top:{y}px;width:236px;height:64px;border-radius:20px;opacity:{op}"></div>')
    r.texte('Relances', 44 + dx, y + 23, role='titre-ligne', style=f'opacity:{op}')
    r.piece('interrupteur-active' if actif else 'interrupteur-desactive', 176 + dx, y + 18, echelle=1.15, opacite=op)
    # pilule de droite : le client
    r.html(f'<div class="p rangee" style="left:{266+dx}px;top:{y}px;width:330px;height:64px;border-radius:20px;opacity:{op}"></div>')
    r.piece('pastille-icone-vide', 282 + dx, y + 16, opacite=op)
    icone(290 + dx, y + 24, 'building-office', op)
    r.texte(client, 326 + dx, y + 14, role='titre-ligne', style=f'opacity:{op}')
    r.texte(ligne, 326 + dx, y + 34, role='secondaire', style=f'opacity:{op}')
    if not actif:
        r.piece('tag-bleu-coche', 472 + dx, y + 20, echelle=1.3, textes={'60+': 'Payée'})

il.html('<div class="p" style="left:0;top:0;width:569px;height:597px;'
        '-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 64px,#000 505px,transparent 569px);'
        'mask-image:linear-gradient(90deg,transparent 0,#000 64px,#000 505px,transparent 569px)">' + r.fragment() + '</div>')

il.ecrire(os.path.join(ICI, 'illu_2.html'))
il.rendu(os.path.join(ICI, 'illu_2.png'))
print('ok')

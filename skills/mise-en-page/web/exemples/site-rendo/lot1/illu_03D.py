# 03-D · « Le premier qui accepte reprend la place » (brief : briefs.md, référence Nappe figma-32-03)
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from commun_lot1 import kit, avatar
il = kit.Illu(569, 597, nom='03-D · Les trous se remplissent')

# Tout se pose dans un calque coupé au bord droit (les rangées sortent du cadre, comme dans la réf.), en fondu à droite
c = kit.Illu(569, 597)
# 1. fond : contour en écho autour du patient qui a accepté (les anneaux de la réf., R23), lignes très pâles
cx, cy = 111, 399
c.html('<div class="p" style="left:0;top:0;width:569px;height:597px"><svg width="569" height="597" style="position:absolute;left:0;top:0">'
       + ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#DCD6CF" stroke-width="1" opacity="{o}"/>'
                 for r, o in ((48, .9), (86, .6), (128, .4), (174, .25))) + '</svg></div>')
# 2. lien tout au fond : du patient qui a accepté jusqu'au créneau repris (segment actif)
c.liaison(116, 186, 192, sens='v')
# 3. le créneau du jeudi : l'ancien rendez-vous annulé derrière, le nouveau devant
c.html('<div class="p rangee" style="left:62px;top:26px;width:420px;height:120px;border-radius:16px;opacity:.5"></div>')
c.texte('16:00 · annulé ce matin', 86, 40, role='secondaire', style='font-size:17px;text-decoration:line-through;opacity:.8')
c.html('<div class="p carte" style="left:40px;top:72px;width:440px;height:112px;border-radius:16px"></div>')
c.texte('Jeudi 17 · 16:00 · Séance ostéo', 66, 90, role='secondaire', style='font-size:17px')
c.texte('Karim', 66, 122, role='titre-ligne', style='font-size:23px;font-weight:600')
c.piece('tag-bleu-coche', 350, 124, echelle=1.7, textes={'60+': 'Repris'})
# 4. la liste d'attente : trois rangées en quinconce, celle du milieu sortie (plus grande, à gauche)
c.texte('Liste d’attente', 184, 236, role='secondaire', style='font-size:17px')
def rangee(x, y, h, k, nom, ligne, op, tag=None):
    c.html(f'<div class="p rangee" style="left:{x}px;top:{y}px;width:{620-x}px;height:{h}px;border-radius:18px;opacity:{op}"></div>')
    a = 50 if h > 70 else 40
    avatar(c, k, x + 20, y + (h - a) / 2, a, op)
    c.texte(nom, x + 36 + a, y + (14 if ligne else (h - 26) / 2), role='titre-ligne', style=f'font-size:21px;opacity:{op}')
    if ligne: c.texte(ligne, x + 36 + a, y + 44, role='secondaire', style=f'font-size:17px;opacity:{op}')
    if tag: c.piece('tag-gris-en-cours', 420, y + (h - 29) / 2, echelle=1.6, textes={'60+': tag}, opacite=op)
rangee(184, 270, 64, 2, 'Léa', None, .55, 'Proposé')
rangee(66, 354, 90, 1, 'Karim', 'A accepté le créneau', 1)
rangee(184, 466, 64, 3, 'Anne', None, .55, 'Proposé')
il.html('<div class="p" style="left:0;top:0;width:569px;height:597px;'
        '-webkit-mask-image:linear-gradient(90deg,#000 0,#000 520px,transparent 569px);'
        'mask-image:linear-gradient(90deg,#000 0,#000 520px,transparent 569px)">' + c.fragment() + '</div>')

if __name__ == '__main__':
    il.ecrire(os.path.join(ICI, 'illu_03D.html'))
    il.rendu(os.path.join(ICI, 'illu_03D.png'))
    print('ok')

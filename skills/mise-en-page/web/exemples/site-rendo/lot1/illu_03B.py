# 03-B · « Le rendez-vous change de case » (brief : briefs.md, référence Nappe figma-26-01)
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from commun_lot1 import kit, icone
il = kit.Illu(569, 597, nom='03-B · Déplacer sans aller-retour')

X = (110, 336); L, H = 200, 100            # deux jours voisins seulement (pas la semaine : réservée à 04-A)
Y = [104, 218, 332, 446]
HEURES = ['9:00', '10:30', '14:00', '17:00']
# occupation : 'vide' (case creuse), 'pris' (rendez-vous d'un autre patient, illisible), 'ancien', 'nouveau'
GRILLE = {(0, 0): 'pris', (0, 1): 'ancien', (0, 2): 'pris', (0, 3): 'vide',
          (1, 0): 'vide', (1, 1): 'pris', (1, 2): 'pris', (1, 3): 'nouveau'}

# 1. en-têtes de jours et heures
il.texte('Mardi 15', X[0] + 4, 58, role='titre-ligne', style='font-size:20px')
il.texte('Mercredi 16', X[1] + 4, 58, role='titre-ligne', style='font-size:20px')
for k, h in enumerate(HEURES):
    il.texte(h, 40, Y[k] + 12, role='secondaire', style='font-size:17px')

# 2. le trajet, tout au fond (sous les cases) : un seul tracé arrondi dans l'allée entre les deux jours
xa, ya = X[0] + L, Y[1] + H / 2          # bord droit de l'ancienne case
xm = X[0] + L + 13                        # milieu de l'allée
xb, yb = X[1], Y[3] + H / 2              # bord gauche de la nouvelle case
d = f'M{xa} {ya}H{xm-7}a7 7 0 0 1 7 7V{yb-7}a7 7 0 0 0 7 7H{xb}'
il.html(f'<div class="p" style="left:0;top:0;width:569px;height:597px"><svg width="569" height="597" style="position:absolute;left:0;top:0;overflow:visible">'
        f'<defs><linearGradient id="trajet" x1="0" y1="{ya}" x2="0" y2="{yb}" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="#53B6F2" stop-opacity="0"/><stop offset=".55" stop-color="#53B6F2"/><stop offset="1" stop-color="#53B6F2" stop-opacity="0"/></linearGradient></defs>'
        f'<path d="{d}" fill="none" stroke="#CECBCA" stroke-width="1.5"/>'
        f'<path d="M{xm} {ya+20}V{yb-14}" fill="none" stroke="url(#trajet)" stroke-width="2.5" stroke-linecap="round"/></svg></div>')
for (cx, cy) in ((xa, ya), (xb, yb)):
    il.piece('jointure', cx - 4, cy - 4)

# 3. les cases
for (j, r), etat in GRILLE.items():
    x, y = X[j], Y[r]
    if etat == 'vide':
        il.html(f'<div class="p creux" style="left:{x}px;top:{y}px;width:{L}px;height:{H}px;border-radius:14px;opacity:.8"></div>')
    elif etat == 'pris':
        il.html(f'<div class="p rangee" style="left:{x}px;top:{y}px;width:{L}px;height:{H}px;border-radius:14px;opacity:.55"></div>')
        il.html(f'<div class="p squelette" style="left:{x+18}px;top:{y+26}px;width:96px;height:10px;opacity:.9"></div>')
        il.html(f'<div class="p squelette" style="left:{x+18}px;top:{y+50}px;width:132px;height:10px;opacity:.6"></div>')
    elif etat == 'ancien':   # la place quittée : contour pointillé, le rendez-vous en fantôme, « Libre »
        il.html(f'<div class="p" style="left:{x}px;top:{y}px;width:{L}px;height:{H}px;border-radius:14px;border:1.5px dashed var(--da-trait);box-sizing:border-box"></div>')
        il.texte('10:30 · Séance kiné', x + 18, y + 16, role='secondaire', style='font-size:17px;opacity:.4')
        il.texte('Sarah', x + 18, y + 42, role='titre-ligne', style='font-size:21px;opacity:.3;text-decoration:line-through;text-decoration-thickness:1.5px')
        il.piece('tag-gris-texte', x + 112, y + 44, echelle=1.6, textes={'60+': 'Libre'})
    else:                     # la nouvelle place : le bloc de rendez-vous mis en avant (double contour)
        il.piece('feuille-double-contour', x - 6, y - 6, taille=(L + 12, H + 12))
        il.texte('17:00 · Séance kiné', x + 18, y + 16, role='secondaire', style='font-size:17px')
        il.texte('Sarah', x + 18, y + 42, role='titre-ligne', style='font-size:22px;font-weight:600')
        il.piece('tag-bleu-coche', x + 96, y + 44, echelle=1.6, textes={'60+': 'Déplacé'})

if __name__ == '__main__':
    il.ecrire(os.path.join(ICI, 'illu_03B.html'))
    il.rendu(os.path.join(ICI, 'illu_03B.png'))
    print('ok')

# 05-A · « Sans Rendo » : le soir, la pile d'appels à rappeler déborde, demain a des trous.
# Brief : briefs.md (lot 3) · Référence Nappe : figma-35-07 · cadrage commun : commun.py (identique à 05-B)
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from commun import *

il = cadre('05-A · Sans Rendo')
b = kit.Illu(W, H)
entete(b)

# carte de gauche : la pile « À rappeler », qui déborde sous le bas de la carte (tons éteints, gris)
carte(b, LX, LY, LW, LH + 40, 'À rappeler', 'Ce soir, un par un')
b.piece('tag-gris-en-cours', LX + LW - 74, LY + 16, textes={'60+': 'En attente'})
APPELS = [('phone-x-mark', 'Appel manqué', '10 h 42'), ('microphone', 'Message vocal', '11 h 15'),
          ('phone-x-mark', 'Appel manqué', '12 h 03'), ('phone-x-mark', 'Appel manqué', '14 h 20'),
          ('microphone', 'Message vocal', '16 h 51'), ('phone-x-mark', 'Appel manqué', '17 h 38'),
          ('phone-x-mark', 'Appel manqué', '18 h 05')]
for k, (ic, t, h) in enumerate(APPELS):
    y = LY + 70 + k * 42
    pastille(b, LX + 14, y, ic, op=.85)
    b.texte(t, LX + 54, y + 8, role='titre-ligne', style='font-size:12.5px;color:#595959')
    b.texte(h, LX + LW - 52, y + 9, role='secondaire', style='font-size:11px')

# carte de droite : demain, à moitié posé, des créneaux libres et rien de confirmé
carte(b, RX, RY, RW, RH + 40, 'Demain · mercredi', 'Agenda du cabinet')
heures(b, .8)
rdv(b, 0, 'Séance ostéo', 'tag-gris-en-cours', 'À confirmer', op=.75)
libre(b, 1, .9)
rdv(b, 2, 'Suivi ostéo', 'tag-gris-en-cours', 'À confirmer', op=.75, ligne=70)
libre(b, 3, .9)
libre(b, 4, .9)
rdv(b, 5, 'Séance ostéo', 'tag-gris-en-cours', 'À confirmer', op=.75, ligne=64)

poser(il, b)
il.ecrire(os.path.join(ICI, 'illu_05A.html'))
il.rendu(os.path.join(ICI, 'illu_05A.png'))

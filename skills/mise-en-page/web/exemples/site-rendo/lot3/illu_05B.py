# 05-B · « Avec Rendo » : à 18 h 30, rien à rappeler, demain est plein et confirmé.
# Brief : briefs.md (lot 3) · Référence Nappe : figma-35-07 · cadrage commun : commun.py (identique à 05-A)
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from commun import *

il = cadre('05-B · Avec Rendo')
b = kit.Illu(W, H)
entete(b)

# carte de gauche : la même liste « À rappeler », vide ; Rendo (pastille de marque) a répondu à chaque appel
carte(b, LX, LY, LW, LH + 40, 'À rappeler', 'Ce soir')
b.piece('tag-gris-coche', LX + LW - 62, LY + 16, textes={'60+': 'À jour'})
cx = LX + LW / 2
b.piece('pastille-de-marque', cx - 22, LY + 104, echelle=44 / 56)
b.texte('Rien à rappeler', LX + 16, LY + 166, role='titre-ligne', largeur=LW - 32,
        style='font-size:14px;text-align:center')
b.texte('Rendo a répondu à chaque appel', LX + 16, LY + 188, role='secondaire', largeur=LW - 32,
        style='font-size:11.5px;text-align:center')
# les appels de la journée, réglés, en fantôme sous l'état vide
for k, (ic, t) in enumerate([('phone', 'Appel · posé demain 9 h'), ('chat-bubble-left', 'Message · déplacé')]):
    y = LY + 226 + k * 42
    pastille(b, LX + 14, y, ic, op=.4)
    b.texte(t, LX + 54, y + 9, role='secondaire', style='font-size:11.5px;opacity:.55')

# carte de droite : demain, chaque créneau pris et confirmé
carte(b, RX, RY, RW, RH + 40, 'Demain · mercredi', None)
b.html(f'<p class="p t-liste" style="left:{RX + 16}px;top:{RY + 36}px;margin:0;white-space:nowrap;font-size:11.5px;color:#707070">'
       'Complet,&nbsp; <span class="surligne-sable" style="color:#1A1A1A">tout est confirmé</span></p>')
heures(b)
for k, (t, l) in enumerate([('Séance ostéo', 86), ('Suivi ostéo', 70), ('Séance ostéo', 78),
                            ('Première séance', 92), ('Suivi ostéo', 66), ('Séance ostéo', 82)]):
    rdv(b, k, t, 'tag-bleu-coche', 'Confirmé', ligne=l)

poser(il, b)
il.ecrire(os.path.join(ICI, 'illu_05B.html'))
il.rendu(os.path.join(ICI, 'illu_05B.png'))

# 03-A · « Il décroche pendant votre séance » (brief : briefs.md, référence Nappe figma-04-01)
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from commun_lot1 import kit, icone, pastille, avatar, rendo
il = kit.Illu(569, 597, nom='03-A · Il répond à chaque appel')

# 1. la transcription de l'appel (grande carte en bas à gauche, coupée et fondue par le bas, comme la réf.)
t = kit.Illu(569, 597)
t.html('<div class="p carte" style="left:30px;top:236px;width:446px;height:420px"></div>')
def tour(y, qui, minute, texte, op=1, est_rendo=False):
    if est_rendo: rendo(t, 46, y - 6, 38, op)
    else: avatar(t, 0, 54, y - 3, 34, op)
    t.texte(qui, 104, y + 2, role='titre-ligne', style=f'font-size:19px;opacity:{op}')
    icone(t, 104 + (64 if est_rendo else 62), y + 6, 'play', '#707070', 16, op)
    t.texte(minute, 188, y + 3, role='secondaire', style=f'font-size:17px;opacity:{op}')
    t.html(f'<p class="p t-liste" style="left:56px;top:{y+40}px;margin:0;width:390px;font-size:18.5px;line-height:28px;'
           f'letter-spacing:-0.01em;color:#333333;opacity:{op}">{texte}</p>')
tour(290, 'Julien', '0:04', 'Bonjour, j’ai mal au dos depuis hier. Il me faudrait une séance cette semaine.')
tour(410, 'Rendo', '0:09', 'Je vous propose <span class="surligne-sable" style="line-height:28px">mardi à 9 h 30 ou jeudi à 18 h</span>. Lequel vous convient ?', est_rendo=True)
tour(530, 'Julien', '0:15', 'Jeudi, c’est parfait.', op=.6)
il.html('<div class="p" style="left:0;top:0;width:569px;height:597px;'
        '-webkit-mask-image:linear-gradient(180deg,#000 0,#000 500px,transparent 597px);'
        'mask-image:linear-gradient(180deg,#000 0,#000 500px,transparent 597px)">' + t.fragment() + '</div>')

# 2. la carte flottante en haut à droite (la carte « Magic » de la réf.) : l'appel, décroché par Rendo
il.html('<div class="p carte" style="left:248px;top:44px;width:296px;height:226px"></div>')
pastille(il, 270, 66, 'phone', taille=36)
il.texte('Appel entrant', 318, 72, role='titre-ligne', style='font-size:20px;font-weight:600')
il.html('<div class="p" style="left:248px;top:122px;width:296px;height:1px;background:var(--da-trait)"></div>')
il.texte('Décroché par', 270, 140, role='secondaire', style='font-size:17px')
il.html('<div class="p creux" style="left:268px;top:170px;width:256px;height:52px;border-radius:14px"></div>')
rendo(il, 274, 178, 34)
il.texte('Rendo', 324, 183, role='titre-ligne', style='font-size:19px')
il.piece('tag-gris-en-cours', 398, 180, echelle=1.75, textes={'60+': 'En ligne'})
il.texte('Vous : en séance', 270, 234, role='secondaire', style='font-size:17px;opacity:.55')

if __name__ == '__main__':
    il.ecrire(os.path.join(ICI, 'illu_03A.html'))
    il.rendu(os.path.join(ICI, 'illu_03A.png'))
    print('ok')

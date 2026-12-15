# 03-C · « Le rappel arrive la veille, il confirme » (brief : briefs.md, référence Nappe figma-48-01)
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from commun_lot1 import kit, icone, pastille
il = kit.Illu(569, 597, nom='03-C · Les rappels partent seuls')

# 1. le téléphone du patient (téléphone DA : d'autres illustrations sont visibles dans le bento, R33),
#    écran verrouillé sans cadre blanc intérieur (R40), qui descend en fondu vers le bas
t = kit.Illu(569, 597)
t.piece('telephone', 0, 80, textes={'9:41': '18:02'}, masquer=['6110:505'])
t.texte('Lundi 14 décembre', 0, 154, role='secondaire', largeur=569, style='font-size:18px;text-align:center;color:#595959')
t.texte('18:02', 0, 176, largeur=569, style='font-size:64px;line-height:72px;text-align:center;font-weight:500;letter-spacing:-0.03em;color:#1A1A1A')
il.html('<div class="p" style="left:0;top:0;width:569px;height:597px;'
        '-webkit-mask-image:linear-gradient(180deg,#000 0,#000 440px,transparent 590px);'
        'mask-image:linear-gradient(180deg,#000 0,#000 440px,transparent 590px)">' + t.fragment() + '</div>')

# 2. la notification de rappel, plus large que le téléphone et posée dessus (comme la réf.)
Y = 274
# carte de la pile, derrière (comme la réf.) : une notification plus ancienne, estompée
il.html(f'<div class="p carte" style="left:66px;top:{Y+30}px;width:437px;height:204px;opacity:.6"></div>')
il.html(f'<div class="p carte" style="left:40px;top:{Y}px;width:489px;height:218px"></div>')
pastille(il, 62, Y + 20, 'calendar-days', taille=38)
il.texte('Cabinet des Lilas', 112, Y + 27, role='titre-ligne', style='font-size:20px;font-weight:600')
il.texte('maintenant', 408, Y + 29, role='secondaire', style='font-size:17px')
il.html(f'<p class="p t-liste" style="left:64px;top:{Y+76}px;margin:0;width:440px;font-size:19px;line-height:29px;letter-spacing:-0.01em;color:#333333">'
        'M. Roux, votre séance de kiné est <span class="surligne-sable" style="line-height:29px">demain, mardi 15 à 9 h 30</span>, 12 rue des Lilas.</p>')
il.piece('bouton-noir', 62, Y + 146, echelle=1.08, textes={'Contact us': 'Je confirme'})
il.piece('bouton-sable', 232, Y + 146, echelle=1.08, textes={'Join Waitlist': 'Déplacer'}, opacite=.55)
# 3. le patient répond depuis la notification : curseur nommé sur « Je confirme » (coin bas droit, R17)
il.piece('curseur-nomme', 170, Y + 176, echelle=1.25, textes={'Hugo': 'M. Roux'})

if __name__ == '__main__':
    il.ecrire(os.path.join(ICI, 'illu_03C.html'))
    il.rendu(os.path.join(ICI, 'illu_03C.png'))
    print('ok')

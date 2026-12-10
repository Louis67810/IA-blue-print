# 04-D · Décision · « Le temps de renégocier » (568 × 398) — référence figma-55-02
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(568, 398, nom='04-D Décision')

def pastille(x, y, icone, t=28):
    il.piece('pastille-icone-vide', x, y, echelle=t / 32)
    il.icone(icone, x + t / 2 - 8, y + t / 2 - 8, 16, '#333333')

# 1. Offre actuelle : document à coin corné, pâle, derrière à gauche (légèrement plus bas, comme la référence)
il.piece('document-pli-plat', 58, 96, echelle=1.05, opacite=0.55,
         textes={'Devis': 'Contrat actuel', '2 480,00 €': '4 870,00 €', 'Cuisine Bernard': 'Maintenance clim'})

# 2. Carte de la nouvelle offre (objet central), devant, chevauche le document
cx, cy, cw, ch = 238, 54, 284, 282
il.html(f'<div class="p carte" data-calque="Carte Nouvelle offre" style="left:{cx}px;top:{cy}px;width:{cw}px;height:{ch}px"></div>')
pastille(cx + 22, cy + 22, 'wrench-screwdriver', 32)
il.texte('Nouvelle offre', cx + 64, cy + 22, role='titre-ligne')
il.texte('Froid Service', cx + 64, cy + 41, role='secondaire')

S = 240 / 177.352
def rangee(y, texte, icone, gras=False):
    st = {'order_svgrepo.com': 'visibility:hidden', '6110:226': 'display:none!important'}
    if gras: st['6110:225'] = 'font-weight:600!important'
    il.piece('rangee-bordee', cx + 22, y, echelle=S, textes={'Order Queries': texte}, styles=st)
    il.icone(icone, cx + 22 + 8.02 * S - 0.5, y + 9.03 * S - 0.5, 19, '#333333')
rangee(cy + 80, '4 120 € par an', 'banknotes', gras=True)
rangee(cy + 134, 'Sans reconduction tacite', 'arrow-path')

# 2d. Rangée d'action, en creux, sous le curseur
S2 = 240 / 218.658
ay = cy + 196
il.piece('rangee-active-creux-sable', cx + 22, ay, echelle=S2,
         textes={'Refund Requests': 'Appeler avant le 15 avril'},
         styles={'refund-2-fill_svgrepo.com': 'visibility:hidden', '6110:216': 'display:none!important'})
il.icone('phone', cx + 22 + 13.1 * S2, ay + 14.4 * S2, 18, '#333333')

# 3. Curseur nommé, coin bas droit de la rangée d'action (R17)
il.piece('curseur-nomme', cx + 22 + 240 - 34, ay + 34)

il.ecrire(os.path.join(ICI, '04-D.html'))
il.rendu(os.path.join(ICI, '04-D.png'))

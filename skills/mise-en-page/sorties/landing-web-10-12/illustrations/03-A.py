# 03-A · Avant · « Des dates que personne ne voit » (570 × 395, réf. figma-50-01)
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(569.5, 395, nom='03-A · Avant')

# 1. La boîte mail, pâle, qui fond vers le bas (tout à gauche de x 344 : la bande rouge occupe la droite)
fondu = 'mask-image:linear-gradient(to bottom,#000 0,#000 232px,transparent 330px);-webkit-mask-image:linear-gradient(to bottom,#000 0,#000 232px,transparent 330px)'
il.html(f'<div class="p carte" data-calque="Carte boîte mail" style="left:20px;top:28px;width:300px;height:330px;opacity:.85;{fondu}"></div>')
il.texte('Boîte de réception', 44, 50, role='titre-ligne')
il.piece('tag-orange-texte', 266, 50, echelle=1.15, textes={'60+': '248'},
         styles={'Frame 2147261321': 'background:var(--da-rouge-pale) !important', 'Description': 'color:var(--da-texte) !important'}, nom='Compteur 248')
il.html('<div class="p trait" data-calque="Filet" style="left:44px;top:78px;width:252px;height:1px;opacity:.6"></div>')

opac = [1, .9, .8, .6, .4]
for i, y in enumerate([92, 136, 180, 224, 268]):
    o = opac[i] * .85
    il.html(f'<div class="p" data-calque="Mail {i+1}" style="left:44px;top:{y}px;width:252px;height:36px;border-radius:12px;background:var(--da-sable-creux);opacity:{o}"></div>')
    il.piece('pastille-icone-vide', 50, y + 2, opacite=o, nom=f'Pastille mail {i+1}')
    if i == 1:   # le contrat, aussi pâle que les autres : il est enfoui
        il.icone('paper-clip', 58, y + 10, 16, '#333333'); il.calques[-1] = il.calques[-1].replace('line-height:0', f'line-height:0;opacity:{o}')
        il.texte('Assureur · Votre contrat 2024', 92, y + 4, role='secondaire', style=f'opacity:{o}')
        il.html(f'<div class="p squelette" style="left:92px;top:{y+21}px;width:150px;height:6px;opacity:{o}"></div>')
    else:
        il.icone('envelope', 58, y + 10, 16, '#333333'); il.calques[-1] = il.calques[-1].replace('line-height:0', f'line-height:0;opacity:{o}')
        l1, l2 = [(110, 170), None, (80, 150), (120, 160), (90, 170)][i]
        il.html(f'<div class="p squelette" style="left:92px;top:{y+9}px;width:{l1}px;height:8px;opacity:{o};background:#E2DCD5"></div>')
        il.html(f'<div class="p squelette" style="left:92px;top:{y+22}px;width:{l2}px;height:6px;opacity:{o}"></div>')

# 2. La facture du renouvellement, nette, devant (objet central)
il.piece('document-pli-plat', 180, 180, echelle=0.8, textes={'Devis': 'Facture', '2 480,00 €': '18 420,00 €', 'Cuisine Bernard': 'Renouvellement 2027'}, nom='Facture renouvellement')
# 3. L'alerte, seule touche rouge
il.piece('notification-d-alerte', 128, 236, textes={'Fraud Detected': 'Préavis dépassé', 'Cancel Order': 'Date limite : 30 juin'}, nom='Alerte préavis')

il.ecrire(os.path.join(ICI, '03-A.html'))
il.rendu(os.path.join(ICI, '03-A.png'))

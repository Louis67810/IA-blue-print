# 02-1 · « Un ton par client » (brief : briefs.md, référence Nappe figma-40-01)
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(569, 597, nom='02-1 · Un ton par client')

def pastille(x, y, icone, op=1):
    il.piece('pastille-icone-vide', x, y, opacite=op)
    il.html(f'<div class="p" style="left:{x+8}px;top:{y+8}px;opacity:{op}">' + kit.Illu(16, 16).icone(icone, 0, 0, 16, '#333333').calques[-1].replace('class="p"', 'class="p" ').replace('left:0px;top:0px', 'left:0;top:0') + '</div>')

# 1. la fenêtre de rédaction (double contour)
il.piece('feuille-double-contour', 50, 52, taille=(470, 450))
# 2. onglets de ton : deux estompés, « Ferme » actif
il.texte('Aimable', 78, 76, role='titre-ligne', style='color:#707070;opacity:.55')
il.texte('Courtois', 160, 76, role='titre-ligne', style='color:#707070;opacity:.55')
il.piece('onglet-actif', 240, 68, textes={'Résumé': 'Ferme'})
il.html('<div class="p" style="left:70px;top:114px;width:430px;height:1px;background:var(--da-trait)"></div>')
# 3. ligne « À » : le client et la raison du ton
il.texte('À', 76, 141, role='secondaire', style='font-size:13px')
pastille(98, 133, 'building-office')
il.texte('Bâti Nord', 138, 139, role='titre-ligne')
il.piece('tag-gris-point', 214, 140, textes={'60+': '3e retard en 6 mois'})
# 4. la carte du mail, qui déborde à droite
il.html('<div class="p carte" style="left:70px;top:186px;width:472px;height:226px"></div>')
il.texte('Facture F-2294 · troisième rappel', 94, 210, role='titre-ligne', style='font-size:15px;font-weight:600')
il.html('<p class="p t-liste" style="left:94px;top:244px;margin:0;width:420px;font-size:13px;line-height:20px">'
        'Bonjour Marc,<span style="display:block;margin-top:12px">Malgré nos deux rappels, la facture F-2294 reste impayée depuis le 4 novembre. '
        '<span class="surligne-sable" style="line-height:20px">Merci de la régler sous 8 jours</span> : sans règlement, '
        'nous devrons suspendre les prochaines livraisons.</span><span style="display:block;margin-top:12px">Cordialement,<br>Claire</span></p>')
# 5. bas estompé : pièce jointe et envoi
pastille(76, 440, 'paper-clip', .45)
il.texte('F-2294.pdf', 116, 448, role='secondaire', style='font-size:12px;opacity:.45')
il.piece('bouton-noir', 404, 436, echelle=.8, textes={'Contact us': 'Envoyer'}, opacite=.4)

il.ecrire(os.path.join(ICI, 'illu_1.html'))
il.rendu(os.path.join(ICI, 'illu_1.png'))
print('ok')

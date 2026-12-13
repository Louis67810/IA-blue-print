# A-1 · figure de l'article (brief : briefs.md, référence Nappe figma-41-01)
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(569, 520, nom='A-1 · Calendrier de relance')

# menu des étapes, estompé (le reste du calendrier)
def etape(y, icone, texte, op):
    il.html(f'<div class="p" style="left:40px;top:{y}px;opacity:{op}"></div>')
    il.piece('pastille-icone-vide', 40, y, opacite=op)
    il.icone(icone, 48, y + 8, 16, '#333333') if False else il.html(f'<div class="p" style="left:48px;top:{y+8}px;opacity:{op}">' + kit.Illu(16,16).icone(icone,0,0,16,'#333333').calques[-1] + '</div>')
    il.texte(texte, 84, y + 7, role='titre-ligne', style=f'font-size:16px;opacity:{op}')
etape(40, 'hand-raised', 'J-3 · Rappel amical', .45)
etape(178, 'exclamation-circle', 'J+10 · Relance ferme', .45)
etape(226, 'scale', 'J+21 · Mise en demeure', .3)

# l'étape active, sortie en avant
il.piece('rangee-active-creux-sable', 28, 98, echelle=1.4, textes={'Refund Requests': 'Relance courtoise', '34+': 'J+3'})
il.piece('interrupteur-active', 380, 110, echelle=1.1)
il.piece('curseur-nomme', 408, 128, textes={'Hugo': 'Vous'})

# le message prêt
il.piece('feuille-double-contour', 150, 288, taille=(380, 170))
il.texte('À : compta@garnier.fr', 172, 306, role='secondaire', style='font-size:12px')
il.texte('Facture F-2291 · petit rappel', 172, 326, role='titre-ligne', style='font-size:15px')
il.html('<p class="p t-liste" style="left:172px;top:352px;width:336px;font-size:13px;line-height:1.5;color:var(--da-texte)">'
        'Bonjour Claire, la facture F-2291 est arrivée à <span class="surligne-sable">échéance le 2 décembre</span>. '
        'Pouvez-vous nous dire quand le règlement est prévu ? Merci !</p>')

# la pilule : c'est programmé
il.piece('pilule-blanche', 196, 448, textes={'Prêt à relire · 18:30': 'Relance programmée · jeudi 9:00'})

il.ecrire(os.path.join(ICI, 'illu.html'))
il.rendu(os.path.join(ICI, 'illu.png'))
print('ok')

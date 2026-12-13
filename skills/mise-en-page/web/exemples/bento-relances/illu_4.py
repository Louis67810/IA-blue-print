# 02-4 · « Tout est tracé » (brief : briefs.md, référence Nappe figma-15-02)
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(569, 597, nom='02-4 · Tout est tracé')

def icone(x, y, nom, op=1):
    svg = kit.Illu(16, 16).icone(nom, 0, 0, 16, '#333333').calques[-1]
    il.html(f'<div class="p" style="left:{x}px;top:{y}px;width:16px;height:16px;opacity:{op}">{svg}</div>')

# 1. le fil, tout au fond (de l'avatar du client jusqu'à la dernière ligne)
il.liaison(88, 110, 348, sens='v', actif=False, jointures=False)
# 2. le client et sa phrase
il.piece('avatar-d-agent', 66, 66, echelle=44 / 56)
il.html('<div class="p rangee" style="left:128px;top:58px;width:400px;height:64px"></div>')
il.texte('« Nous n’avons reçu aucune relance. »', 148, 70, role='titre-ligne', style='font-size:15px')
il.texte('Marc · Atelier Roux · facture F-2290', 148, 93, role='secondaire', style='font-size:12px')

# 3. le fil daté : chaque envoi, l'ouverture, la réponse attendue
L = [
    ('plate', None, 'Relance aimable envoyée', 'Facture F-2290 · petit rappel', '4 nov. · 9:00', 1),
    ('vide', 'eye', None, 'Lue deux fois, depuis un ordinateur', '4 nov. · 14:12', 1),
    ('plate', None, 'Relance ferme envoyée', 'Facture F-2290 · deuxième rappel', '18 nov. · 9:00', 1),
    ('vide', 'chat-bubble-left', 'Réponse du client', 'en attente', None, .35),
]
for k, (sorte, ic, titre, ligne, date, op) in enumerate(L):
    y = 176 + k * 94
    il.html(f'<div class="p rangee" style="left:56px;top:{y}px;width:450px;height:66px;opacity:{op}"></div>')
    if sorte == 'plate':
        il.piece('pastille-icone-plate', 72, y + 17, opacite=op)
    else:
        il.piece('pastille-icone-vide', 72, y + 17, opacite=op)
        icone(80, y + 25, ic, op)
    if titre:
        il.texte(titre, 118, y + 14, role='titre-ligne', style=f'opacity:{op}')
    else:   # la ligne qui répond au client : l'ouverture, surlignée
        il.html(f'<p class="p t-liste" style="left:118px;top:{y+12}px;margin:0;font-size:14px;line-height:20px;color:#1A1A1A;white-space:nowrap">'
                'Ouverte par <span class="surligne-sable" style="line-height:20px">marc@atelier-roux.fr</span></p>')
    il.texte(ligne, 118, y + 36, role='secondaire', style=f'font-size:11.5px;opacity:{op}')
    if date:
        il.piece('tag-gris-texte', 404, y + 23, textes={'60+': date}, opacite=op)

il.ecrire(os.path.join(ICI, 'illu_4.html'))
il.rendu(os.path.join(ICI, 'illu_4.png'))
print('ok')

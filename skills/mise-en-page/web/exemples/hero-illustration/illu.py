# 01-A · hero « Agent de relances » (brief : briefs.md, référence hero-6359-47 Monochrome)
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(960, 440, nom='01-A · Relances')   # pas de fond : posée sur le décor du hero

# 1. liens au fond (sous les cartes et leurs ombres)
il.liaison(290, 200, 40, sens='h', actif=False)
il.liaison(630, 170, 40, sens='h', actif=True)

def rangee(x, y, w, client, facture, surligne=False):
    c = f'<span class="surligne-sable">{client}</span>' if surligne else client
    il.html(f'<div class="p rangee" style="left:{x}px;top:{y}px;width:{w}px;height:40px"></div>')
    il.html(f'<div class="p t-titre-ligne" style="left:{x+14}px;top:{y+5}px;font-size:13px;white-space:pre">{c}</div>')
    il.texte(facture, x + 14, y + 22, role='secondaire', style='font-size:10.5px')

# 2. carte gauche : la file des retards (grise)
il.piece('feuille-double-contour', 20, 40, taille=(270, 300))
il.icone('document-text', 40, 62, 16, '#333333')
il.texte('Factures en retard', 62, 62, role='titre-ligne')
L = [('Martin & Fils', 'F-2287', 'J+12'), ('Atelier Roux', 'F-2290', 'J+8'), ('Garnier SAS', 'F-2291', 'J+21'),
     ('Bâti Nord', 'F-2294', 'J+5'), ('Studio Lemaire', 'F-2296', 'J+3')]
for k, (cl, f, j) in enumerate(L):
    y = 96 + k * 46
    rangee(38, y, 234, cl, f)
    il.piece('tag-gris-texte', 228, y + 11, textes={'60+': j})

# 3. carte agent, plus basse : tout est relancé, une seule ligne à trancher
il.piece('feuille-double-contour', 330, 110, taille=(300, 310))
il.piece('pastille-de-marque', 348, 128, echelle=.5)
il.texte('Agent de relances', 390, 128, role='titre-ligne')
il.texte('Ce matin, 9:00', 390, 146, role='secondaire')
for k, (cl, f, j) in enumerate(L):
    y = 178 + k * 46
    exc = cl == 'Garnier SAS'
    rangee(348, y, 264, cl, f + (' · conteste le montant' if exc else ' · relance envoyée'), surligne=exc)
    if exc:
        il.piece('tag-orange-point', 540, y + 11, textes={'60+': 'À trancher'})
    else:
        il.piece('tag-bleu-coche', 546, y + 11, textes={'60+': 'Relancée'})

# 4. carte droite : la seule chose qui vous arrive (le seul accent)
il.piece('feuille-double-contour', 670, 40, taille=(270, 262))
il.icone('user-circle', 690, 62, 16, '#333333')
il.texte('Pour vous · 1 décision', 712, 62, role='titre-ligne')
# la facture qui remonte : rangée de la DA, pastille plate grise du client (le logo de démo de message-en-creux-sable est figé dans son fond)
il.html('<div class="p rangee" style="left:690px;top:96px;width:230px;height:54px"></div>')
il.piece('pastille-icone-plate', 702, 107)
il.icone('building-office', 710, 115, 16, '#333333')
il.texte('Garnier SAS · F-2291', 744, 105, role='titre-ligne')
il.texte('Conteste le montant · J+21', 744, 124, role='secondaire')
il.html('<p class="p t-liste" style="left:692px;top:162px;width:226px;font-size:13px;line-height:1.45;color:var(--da-texte)">'
        'L’agent propose un <span class="surligne-sable">échéancier en 3 fois</span>. On l’envoie ?</p>')
il.piece('bouton-noir', 690, 222, echelle=.8, textes={'Contact us': 'Valider'})
il.piece('curseur-nomme', 752, 238, textes={'Hugo': 'Vous'})

# 5. rangée de coches au-dessus du centre
for k, t in enumerate(['Au bon moment', 'Sur le bon ton', 'Tout est tracé']):
    il.piece('tag-gris-coche', 348 + k * 98, 64, textes={'60+': t})

il.ecrire(os.path.join(ICI, 'illu.html'))
il.rendu(os.path.join(ICI, 'illu.png'))
print('ok')

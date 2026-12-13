# 02-3 · « Rien à changer » (brief : briefs.md, référence Nappe figma-29-01)
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(569, 597, nom='02-3 · Rien à changer')

def icone(cible, x, y, nom, couleur='#333333', taille=16, op=1):
    svg = kit.Illu(taille, taille).icone(nom, 0, 0, taille, couleur).calques[-1]
    cible.html(f'<div class="p" style="left:{x}px;top:{y}px;width:{taille}px;height:{taille}px;opacity:{op}">{svg}</div>')

# 1. liens, tout au fond : trait entre les deux outils, tige active, arbre vers la boîte d'envoi
il.liaison(262, 90, 44, sens='h', actif=False, jointures=False)
il.liaison(284.5, 90, 70, sens='v', actif=True, jointures=False)
il.piece('lien-un-vers-plusieurs', 160, 160)
# 2. les deux outils du lecteur (acteurs reliés : tuile + icône en couleur, une couleur chacun)
il.piece('tuile-plaque-sable', 214, 66)
icone(il, 226, 78, 'envelope', '#9B6BF2', 24)
il.piece('tuile-plaque-sable', 306, 66)
icone(il, 318, 78, 'document-text', '#E8853D', 24)
il.texte('Votre boîte mail', 98, 83, role='secondaire', style='font-size:12px')
il.texte('Votre facturation', 372, 83, role='secondaire', style='font-size:12px')

# 3. la boîte « Envoyés » (en fondu vers le bas)
b = kit.Illu(569, 597)
b.html('<div class="p carte" style="left:64px;top:234px;width:441px;height:320px"></div>')
b.texte('Envoyés', 88, 256, role='titre-ligne', style='font-size:15px;font-weight:600')
b.html('<p class="p t-liste" style="left:158px;top:256px;margin:0;font-size:12px;white-space:nowrap;color:#707070">depuis '
       '<span class="surligne-sable" style="color:#1A1A1A">compta@menuiserie-vidal.fr</span></p>')
b.html('<div class="p" style="left:84px;top:290px;width:401px;height:1px;background:var(--da-trait)"></div>')
for x, t in ((88, 'Client'), (246, 'Mail'), (398, 'Facture')):
    b.texte(t, x, 302, role='micro', style='color:#707070')
R = [('Martin & Fils', 'Relance · 9 déc., 9:02'), ('Garnier SAS', 'Relance · 9 déc., 9:03'),
     ('Atelier Roux', 'Relance · 9 déc., 9:05'), ('Bâti Nord', 'Relance · 9 déc., 9:06')]
for k, (cl, m) in enumerate(R):
    y = 326 + k * 54
    b.piece('pastille-icone-vide', 86, y)
    icone(b, 94, y + 8, 'building-office')
    b.texte(cl, 128, y + 8, role='titre-ligne', style='font-size:13px')
    b.texte(m, 246, y + 9, role='secondaire', style='font-size:11.5px')
    b.piece('tag-gris-coche', 398, y + 7, textes={'60+': 'Relancée'})
il.html('<div class="p" style="left:0;top:0;width:569px;height:597px;'
        '-webkit-mask-image:linear-gradient(180deg,#000 0,#000 440px,transparent 560px);'
        'mask-image:linear-gradient(180deg,#000 0,#000 440px,transparent 560px)">' + b.fragment() + '</div>')

il.ecrire(os.path.join(ICI, 'illu_3.html'))
il.rendu(os.path.join(ICI, 'illu_3.png'))
print('ok')

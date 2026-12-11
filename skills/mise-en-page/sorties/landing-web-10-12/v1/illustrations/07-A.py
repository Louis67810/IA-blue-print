# 07-A · Registre · « Tous vos contrats, une seule liste »  (569 × 597, pas de fond)
# Référence : figma-35-06 (panneau de recherche : champ, onglets, rangées icône + titre + avatars + ligne d'état ;
# le panneau sort par la droite). Ici il sort aussi par le bas.
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

ICI = os.path.dirname(os.path.abspath(__file__))
W, H = 569, 597
il = kit.Illu(W, H, nom='07-A · Registre')
p = kit.Illu(W, H, nom='Panneau')
AUTO = 'width:auto!important'
TAG = {'tag-orange-texte': 'Frame 2147261321', 'tag-gris-texte': 'Frame 2147261320'}


def icone_plate(x, y, nom):
    p.piece('pastille-icone-vide', x, y)
    p.icone(nom, x + 8, y + 8, 16, '#333333')


# 1. Panneau du registre
p.html('<div class="p carte" data-calque="Registre" style="left:32px;top:48px;width:560px;height:580px"></div>')
# 1a. Recherche
p.html('<div class="p creux" data-calque="Recherche" style="left:56px;top:72px;width:489px;height:44px;border-radius:12px"></div>')
p.icone('magnifying-glass', 72, 86, 16, '#707070')
p.texte('Rechercher un contrat ou un fournisseur', 98, 85, role='secondaire', style='font-size:13px')
# 1b. Onglets de filtre, « Tous » souligné
x = 56
for i, nom in enumerate(['Tous', 'Assurances', 'Logiciels', 'Locations', 'Maintenance']):
    couleur = '#1A1A1A' if i == 0 else '#707070'
    p.html(f'<div class="p t t-secondaire" data-calque="Onglet {nom}" style="left:{x}px;top:136px;font-size:13px;color:{couleur};white-space:pre">{nom}</div>')
    if i == 0:
        p.html(f'<div class="p" data-calque="Soulignement" style="left:{x}px;top:164px;width:27px;height:2px;border-radius:2px;background:var(--da-encre)"></div>')
    x += {0: 27, 1: 68, 2: 56, 3: 59, 4: 80}[i] + 22
# 1c. Séparateur
p.html('<div class="p trait" style="left:32px;top:165px;width:560px;height:1px;opacity:.5"></div>')


def rangee(y, icone, nom, date, slug, type_, initiales=None, opacite=1):
    calques_avant = len(p.calques)
    icone_plate(56, y + 10, icone)
    av = ''
    if initiales:
        av = (f'<span class="rangee" style="width:22px;height:22px;border-radius:999px;display:inline-flex;align-items:center;'
              f'justify-content:center;font-size:9px;color:#595959">{initiales}</span>')
    p.html(f'<div class="p" data-calque="{nom}" style="left:100px;top:{y + 5}px;display:flex;gap:8px;align-items:center;height:22px">'
           f'<span class="t t-titre-ligne" style="white-space:pre">{nom}</span>{av}</div>')
    p.texte('Préavis avant le', 100, y + 31, role='secondaire', style='font-size:11px')
    p.piece(slug, 184, y + 29, echelle=1.15, textes={'60+': date}, styles={TAG[slug]: AUTO})
    p.texte('· ' + type_, 242, y + 31, role='secondaire', style='font-size:11px')
    if opacite < 1:   # la rangée entière s'estompe
        bloc = p.calques[calques_avant:]
        del p.calques[calques_avant:]
        p.html(f'<div class="p" data-calque="Rangée {nom} ({int(opacite*100)} %)" style="left:0;top:0;opacity:{opacite}">' + ''.join(bloc) + '</div>')


# 1d–1g. Ce trimestre (dates proches en orange)
p.texte('Ce trimestre', 56, 186, role='micro', style='font-size:11px;color:#707070')
rangee(206, 'printer', 'Location copieurs', '14 juin', 'tag-orange-texte', 'Locations', 'KB')
rangee(266, 'truck', 'Assurance flotte', '30 juin', 'tag-orange-texte', 'Assurances', 'LM')
rangee(326, 'computer-desktop', 'Logiciel de paie', '1er juil.', 'tag-orange-texte', 'Logiciels', 'SM')
# 1h–1i. Plus tard (gris, s'estompe)
p.html('<div class="p trait" style="left:56px;top:392px;width:536px;height:1px;opacity:.5"></div>')
p.texte('Plus tard', 56, 406, role='micro', style='font-size:11px;color:#707070')
rangee(426, 'wrench-screwdriver', 'Maintenance clim', '30 sept.', 'tag-gris-texte', 'Maintenance', opacite=0.8)
rangee(486, 'phone', 'Téléphonie', '2 nov.', 'tag-gris-texte', 'Télécoms', opacite=0.55)
rangee(546, 'building-office', 'Bail des bureaux', '31 déc.', 'tag-gris-texte', 'Locations', opacite=0.3)

# Le panneau sort par la droite et par le bas : coupé par le cadre
il.html(f'<div class="p" data-calque="Registre (coupé par le cadre)" style="left:0;top:0;width:{W}px;height:{H}px;overflow:hidden">'
        + p.fragment() + '</div>')

il.ecrire(os.path.join(ICI, '07-A.html'))
il.rendu(os.path.join(ICI, '07-A.png'))
print('ok')

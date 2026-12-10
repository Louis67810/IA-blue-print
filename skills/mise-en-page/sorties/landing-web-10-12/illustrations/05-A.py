# 05-A · Méthode, étape 01 · « Déposez vos contrats »  (569 × 442, fond sable de la case, pas dans l'illustration)
# Référence : figma-17-03 (fichier à gauche, lien, fiche à droite coupée par le bord droit et le bas).
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

ICI = os.path.dirname(os.path.abspath(__file__))
W, H = 569, 442
il = kit.Illu(W, H, nom='05-A · Déposez vos contrats')
AUTO = 'width:auto!important'
DOC_TEXTES = ['2 480,00 €', 'Titre devis', 'Cuisine Bernard']
ITM = "font-family:'Inter Tight'!important;font-weight:500!important"   # R32 : Inter Tight Medium


def icone_plate(cible, x, y, nom):
    cible.piece('pastille-icone-vide', x, y)
    cible.icone(nom, x + 8, y + 8, 16, '#333333')


# 1. Câble pile → fiche, tout au fond, ronds à cheval sur les bords (sous les cartes)
#    la pièce (37 × 78) tournée d'un quart de tour : part du bord gauche de la fiche, arrive au bord droit du PDF
il.piece('cable-avec-segment-actif', 262, 186, rotation=-90)
il.piece('jointure', 258, 182)
il.piece('jointure', 180, 219)

# 2. Pile de PDF : deux derrière, le premier net devant
il.piece('document-pli-plat', 54, 132, echelle=0.83, opacite=0.3, masquer=DOC_TEXTES, nom='PDF du fond')
il.piece('document-pli-plat', 44, 122, echelle=0.83, opacite=0.6, masquer=DOC_TEXTES, nom='PDF du milieu')
il.piece('document-pli-plat', 34, 112, echelle=0.83, nom='PDF de devant',
         textes={'2 480,00 €': 'Contrat', 'Titre devis': 'Bureau Pro Leasing', 'Cuisine Bernard': 'PDF · 12 pages'},
         styles={'2 480,00 €': ITM, 'Titre devis': ITM + ';' + AUTO, 'Cuisine Bernard': ITM + ';' + AUTO})

# 3. Fiche qui se remplit (objet central), coupée par le bord droit et le bas comme dans la référence
f = kit.Illu(W, H, nom='Fiche')
FX, FY = 262, 72
f.html(f'<div class="p carte" data-calque="Fiche" style="left:{FX}px;top:{FY}px;width:330px;height:400px"></div>')
f.texte('Location copieurs', 286, 96, role='titre-ligne', style='font-weight:600')
f.texte('Bureau Pro Leasing', 286, 117, role='secondaire', style='font-size:12px')
icone_plate(f, 512, 96, 'printer')
f.html('<div class="p trait" style="left:286px;top:146px;width:283px;height:1px;opacity:.5"></div>')

rangs = [
    ('Fournisseur', 'Bureau Pro Leasing', ('tag-bleu-coche', 'Validé', 'Frame 2147261316')),
    ('Échéance', '14 sept. 2027', ('tag-gris-point', 'À vérifier', 'Frame 2147261329')),
    ('Préavis', '3 mois', ('tag-gris-point', 'À vérifier', 'Frame 2147261329')),
    ('Montant annuel', None, None),
]
for i, (lib, val, tag) in enumerate(rangs):
    y = 147 + 52 * i
    f.texte(lib, 286, y + 9, role='secondaire', style='font-size:11px')
    if val:
        f.texte(val, 286, y + 25, role='titre-ligne', style='font-size:13px')
    else:
        f.piece('ligne-grise', 286, y + 31, taille=(110, 6))
    if tag:
        slug, txt, racine = tag
        f.piece(slug, 462, y + 16, echelle=1.2, textes={'60+': txt}, styles={racine: AUTO})
    f.html(f'<div class="p trait" style="left:286px;top:{y + 52}px;width:283px;height:1px;opacity:.5"></div>')

# 4. Lecture en cours
f.piece('pilule-de-statut-sans-marque', 270, 366, textes={'Botwise Generating Fast Reply...': 'Tacito lit le montant…'})

il.html(f'<div class="p" data-calque="Fiche (coupée par le cadre)" style="left:0;top:0;width:{W}px;height:{H}px;overflow:hidden">'
        + f.fragment() + '</div>')

il.ecrire(os.path.join(ICI, '05-A.html'))
il.rendu(os.path.join(ICI, '05-A.png'))
print('ok')

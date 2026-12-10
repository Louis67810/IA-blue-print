# 02-A · Hero · « Plus aucun contrat ne se renouvelle sans vous. »  (754 × 612, pas de fond)
# Référence : figma-60-02 (petite carte pâle détectée en haut, grande carte d'action dessous).
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(754, 612, nom='02-A · Hero')
AUTO = 'width:auto!important'   # un tag ou un bouton prend la largeur de son nouveau texte (comme l'auto-layout Figma)


def icone_plate(x, y, nom, cible=None):
    """Pastille ronde plate (modèle vide 6267:724) + icône Heroicons grise 16 px, centrée."""
    (cible or il).piece('pastille-icone-vide', x, y)
    (cible or il).icone(nom, x + 8, y + 8, 16, '#333333')


# 1. Lignes fines sous la carte (tout au fond)
il.piece('lignes-fines-en-eventail', 0, 466, echelle=0.94, opacite=0.6)

# 2. Câble actif contrat → alerte, sous les cartes, rond blanc à chaque bord de carte
il.piece('cable-avec-segment-actif', 377, 128)
il.piece('jointure', 373, 124)
il.piece('jointure', 377 + 37 - 4, 202)

# 3. Socle sous la carte d'alerte
il.piece('socle-patte', 186, 520, echelle=1.6)

# 4. Carte du contrat détecté (pâle, fondu vers le bas) : composée à part puis posée avec son fondu
c = kit.Illu(290, 124, nom='Contrat détecté')
c.html('<div class="p carte" style="left:0;top:0;width:290px;height:124px"></div>')
c.piece('tag-orange-point', 20, 20, textes={'60+': 'Reconduction tacite'}, echelle=1.2,
        styles={'Frame 2147261324': AUTO})
icone_plate(20, 48, 'document-text', c)
c.texte('Contrat_flotte_2024.pdf', 62, 55, role='titre-ligne', style='font-size:13px')
c.piece('ligne-grise', 20, 92, taille=(200, 6))
c.piece('ligne-grise', 20, 104, taille=(150, 6))
il.html('<div class="p" data-calque="Contrat détecté (70 %, fondu bas)" style="left:232px;top:4px;width:290px;height:124px;'
        'opacity:.7;-webkit-mask-image:linear-gradient(#000 55%,rgba(0,0,0,.25) 100%);mask-image:linear-gradient(#000 55%,rgba(0,0,0,.25) 100%)">'
        + c.fragment() + '</div>')

# 5. Carte d'alerte (objet central)
X, Y = 107, 206
il.html(f'<div class="p carte" data-calque="Carte d\'alerte" style="left:{X}px;top:{Y}px;width:540px;height:318px"></div>')
icone_plate(131, 230, 'bell')
il.texte('Préavis à envoyer avant le 30 juin', 173, 229, role='titre-ligne', style='font-size:16px;font-weight:600')
il.texte('Assurance flotte · échéance le 1er sept.', 173, 251, role='secondaire', style='font-size:12px')
il.html('<div class="p creux" data-calque="Panneau intérieur" style="left:131px;top:286px;width:492px;height:124px;border-radius:12px"></div>')
il.texte('18 420 € par an', 155, 304, role='chiffre-cle', style='font-size:28px;font-weight:500')
# responsable : avatar à initiales (pièce manquante → pastille vide + initiales)
il.html('<div class="p rangee" data-calque="Avatar LM" style="left:155px;top:358px;width:32px;height:32px;border-radius:999px"></div>')
il.texte('LM', 155, 367, style='width:32px;text-align:center;font-size:11px;color:#595959')
il.texte('Léa Martin, responsable', 197, 366, role='titre-ligne', style='font-size:12px;color:#595959')
il.piece('tag-gris-coche', 495, 363, echelle=1.2, textes={'60+': 'Dates vérifiées'},
         styles={'Frame 2147261319': AUTO})
# trois choix
il.piece('bouton-sable', 131, 440, textes={'Join Waitlist': 'Garder'})
il.piece('bouton-sable', 251, 440, textes={'Join Waitlist': 'Renégocier'}, styles={'Button': 'min-width:132px;' + AUTO})
il.piece('bouton-noir-chevron', 395, 438, textes={'Send message': 'Résilier'})
il.piece('tag-gris-coche', 549, 454, echelle=1.1, textes={'60+': 'Lettre prête'},
         styles={'Frame 2147261319': AUTO})

il.ecrire(os.path.join(ICI, '02-A.html'))
il.rendu(os.path.join(ICI, '02-A.png'))
print('ok')

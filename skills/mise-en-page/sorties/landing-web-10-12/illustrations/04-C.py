# 04-C · Équipe · « Un responsable par contrat » (568 × 398) — référence figma-03-04
# Section 1 : panneau de boite-de-reception-sur-socle (6002:608) ; orbites (pièce) derrière.
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(568, 398, nom='04-C Équipe')
BOITE = 'boite-de-reception-sur-socle'

# 1. Orbites, derrière, débordent des côtés
il.piece('orbites', 284 - 428 * 1.45 / 2, 80, echelle=1.45, opacite=0.4)

# 2. Le panneau (objet central)
E = 1.0
px, py = 284 - 299 * E / 2, 22
il.bloc(BOITE, '6002:608', px, py, echelle=E, textes={
    '6002:614': 'Contrats de Marc Dubois',
    '6002:622': 'Logiciel de paie', '6002:623': 'Repris par Sarah Martin', '6002:624': '1er avr.',
    '6002:627': 'Marc Dubois', '6002:629': 'Transféré',
    '6002:639': 'Maintenance clim', '6002:640': 'Reprise par Sarah Martin', '6002:641': '1er avr.',
    '6002:652': 'Location copieurs', '6002:653': 'Repris par Karim Benali', '6002:654': '1er avr.',
    '6002:659': 'Départ le 31 mars'},
    styles={'6002:618': 'visibility:hidden', '6002:635': 'visibility:hidden', '6002:645': 'visibility:hidden',
            '6002:656': 'visibility:hidden',
            '6002:627': 'color:#A6A6A6!important;text-decoration:line-through'})

# logos de canaux -> tuile blanche avec les initiales du nouveau responsable (pas de photo : demande de contenu.md)
for (tx, ty, ini) in [(153, 97.5, 'SM'), (153, 196.5, 'SM'), (153, 260.5, 'KB')]:   # places des logos, mesurées en capture
    t = 36.5
    il.piece('tuile-blanche-vide', tx, ty, echelle=t / 36)
    il.texte(ini, tx, ty + t / 2 - 8, largeur=t, style='font-size:12px;text-align:center;color:var(--da-texte)')
# icône du pied (marque masquée) : pastille plate + départ, gris
il.piece('pastille-icone-vide', 225.5, 328, echelle=22 / 32)
il.icone('arrow-right-start-on-rectangle', 229.5, 332, 14, '#333333')

il.ecrire(os.path.join(ICI, '04-C.html'))
il.rendu(os.path.join(ICI, '04-C.png'))

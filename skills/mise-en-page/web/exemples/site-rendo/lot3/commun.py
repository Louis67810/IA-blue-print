# Lot 3 · 05-A / 05-B : le cadrage commun aux deux états (même fenêtre, mêmes places), seul l'état change.
# Référence Nappe : figma-35-07 (fenêtre « Home » coupée par le cadre : titre, carte liste à gauche, carte agenda à droite, coupée).
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

W, H = 570, 395
# la fenêtre (double contour), qui descend sous le bas de l'image et s'y fond
FX, FY, FW, FH = 34, 26, 502, 420
# zone intérieure de la feuille : les deux cartes y sont coupées (l'agenda par le bord droit, comme la référence)
IX, IY, IW, IH = FX + 7, FY + 7, FW - 14, FH - 14
# carte de gauche « À rappeler » et carte de droite « Demain »
LX, LY, LW, LH = 58, 92, 206, 330
RX, RY, RW, RH = 280, 92, 300, 330
PAS = 50          # hauteur d'une heure dans l'agenda
HEURES = ['9 h', '10 h', '11 h', '14 h', '15 h', '16 h']


def ico(cible, nom, x, y, taille=16, couleur='#333333', op=1):
    svg = kit.Illu(taille, taille).icone(nom, 0, 0, taille, couleur).calques[-1]
    cible.html(f'<div class="p" style="left:{x}px;top:{y}px;width:{taille}px;height:{taille}px;opacity:{op}">{svg}</div>')


def pastille(cible, x, y, nom, op=1):
    cible.piece('pastille-icone-vide', x, y, opacite=op)
    ico(cible, nom, x + 8, y + 8, 16, '#333333', op)


def cadre(nom):
    """La fenêtre et l'en-tête, identiques dans les deux états."""
    il = kit.Illu(W, H, nom=nom)
    return il


def poser(il, b, fondu=(300, 392)):
    """Pose la fenêtre et son contenu b : contenu coupé par la feuille, l'ensemble fondu vers le bas."""
    f = kit.Illu(W, H)
    f.piece('feuille-double-contour', FX, FY, taille=(FW, FH))
    f.html(f'<div class="p" style="left:{IX}px;top:{IY}px;width:{IW}px;height:{IH}px;overflow:hidden;border-radius:10px">'
           f'<div class="p" style="left:{-IX}px;top:{-IY}px;width:{W}px;height:{H + 60}px">' + '\n'.join(b.calques) + '</div></div>')
    a, z = fondu
    il.html(f'<div class="p" style="left:-40px;top:-40px;width:{W + 80}px;height:{H + 40}px;'
            f'-webkit-mask-image:linear-gradient(180deg,#000 0,#000 {a + 40}px,transparent {z + 40}px);'
            f'mask-image:linear-gradient(180deg,#000 0,#000 {a + 40}px,transparent {z + 40}px)">'
            f'<div class="p" style="left:40px;top:40px;width:{W}px;height:{H}px">' + '\n'.join(f.calques) + '</div></div>')


def entete(b, op_titre=1):
    b.texte('Mardi, 18 h 30', LX + 2, 50, role='titre-ligne', style=f'font-size:16px;font-weight:600;opacity:{op_titre}')
    b.texte('Fin de journée au cabinet', LX + 126, 53, role='secondaire', style='font-size:12px')


def carte(b, x, y, w, h, titre, sous=None):
    """Carte intérieure à fin contour (comme les deux cartes de la référence), titre + ligne grise."""
    b.html(f'<div class="p" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:12px;'
           f'box-shadow:var(--ombre-rangee);border:1px solid #EEEAE5"></div>')
    b.texte(titre, x + 16, y + 16, role='titre-ligne', style='font-size:14px')
    if sous:
        b.texte(sous, x + 16, y + 36, role='secondaire', style='font-size:11.5px')
    b.html(f'<div class="p" style="left:{x + 16}px;top:{y + 58}px;width:{w - 16}px;height:1px;background:#EEEAE5"></div>')


def heures(b, op=1):
    for k, h in enumerate(HEURES):
        y = RY + 74 + k * PAS
        b.texte(h, RX + 16, y + 12, role='micro', style=f'color:#707070;font-size:10.5px;opacity:{op}')


def rdv(b, k, type_seance, tag, tag_texte, op=1, ligne=86):
    """Le bloc de rendez-vous du vocabulaire commun : heure (colonne) + prénom (ici non lisible : ligne squelette) + type de séance."""
    x, y = RX + 52, RY + 70 + k * PAS
    b.html(f'<div class="p rangee" style="left:{x}px;top:{y}px;width:260px;height:42px;opacity:{op}"></div>')
    b.texte(type_seance, x + 14, y + 7, role='titre-ligne', style=f'font-size:12.5px;opacity:{op}')
    b.html(f'<div class="p squelette" style="left:{x + 14}px;top:{y + 27}px;width:{ligne}px;height:6px;opacity:{op}"></div>')
    b.piece(tag, x + 122, y + 12, textes={'60+': tag_texte}, opacite=op)


def libre(b, k, op=1):
    """Créneau vide : contour pointillé, rien dedans (le trou de demain)."""
    x, y = RX + 52, RY + 70 + k * PAS
    b.html(f'<div class="p" style="left:{x}px;top:{y}px;width:260px;height:42px;border:1px dashed #D6D0C8;border-radius:12px;opacity:{op}"></div>')
    b.texte('Libre', x + 14, y + 13, role='secondaire', style=f'font-size:11.5px;color:#9A948E;opacity:{op}')

"""Landing Sillage : 03-A (les quatre outils se branchent) et 05-A (on active ses comptes).

    from illus_outils import outils, brancher       # chaque fonction rend un kit.Illu, rien n'est écrit à l'import
    python illus_outils.py                          # refait captures/03-A.png, 03-A-film.png, 05-A.png, 05-A-film.png

03-A : trois outils se relient en bleu, Gmail arrive en dernier par le fil électrique vert ; « Tout est branché ».
05-A : quatre rangées en escalier, les interrupteurs s'activent de haut en bas, « Vous » active Gmail.
"""
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

BLEU, VERT, ORANGE = '#4FB4F2', '#26E891', '#F0803C'


def _t(txt, px, coul='#1A1A1A', style=''):
    return f'<span class="t" style="font-size:{px}px;line-height:{round(px * 1.35)}px;color:{coul};white-space:nowrap;{style}">{txt}</span>'


# ---------------------------------------------------------------------------------------------- 03-A
def outils():
    il = kit.Illu(1140, 420, nom='03-A · Les quatre outils se branchent')
    CX, CY, R = 570, 154, 92                    # centre et rayon du plateau
    L, HC, RR = 330, 136, 32                    # cartes, rayon des ronds
    #        carte x, y · rond x, y · couloir du câble · arrivée y
    G1, G2, D1, D2 = (18, 34), (0, 246), (810, 8), (786, 262)
    ronds = {'shopify': (G1[0] + L, G1[1] + 28), 'whatsapp': (G2[0] + L, G2[1] + HC - 28),
             'instagram': (D1[0], D1[1] + 28), 'gmail': (D2[0], D2[1] + HC - 28)}
    voie = {'shopify': 428, 'whatsapp': 428, 'instagram': 712, 'gmail': 712}
    arrivee = {'shopify': CY - 24, 'instagram': CY - 24, 'whatsapp': CY + 24, 'gmail': CY + 24}

    def chemin(n):                              # part 40 px sous la carte : le bout du courant au repos reste caché
        (x, y), v, a = ronds[n], voie[n], arrivee[n]
        s, b, r = (1 if v < CX else -1), (1 if a > y else -1), 20
        return f'M{x - s * 40} {y}H{v - s * r}Q{v} {y} {v} {y + b * r}V{a - b * r}Q{v} {a} {v + s * r} {a}H{CX - s * 20}'

    # 1. les câbles, tout au fond : ils se tirent un par un, puis le courant passe
    tire = {'shopify': .1, 'whatsapp': .5, 'instagram': .9, 'gmail': 1.9}
    passe = {'shopify': .7, 'whatsapp': 1.1, 'instagram': 1.5}
    repos = {'shopify': 4.2, 'whatsapp': 4.9, 'instagram': 5.6}
    for n, t in tire.items():
        il.courant(chemin(n), '#CECBCA', 'trace', t=t, duree=.6, boucle=False, base=None, epaisseur=1)
    for n, t in passe.items():
        il.courant(chemin(n), BLEU, 'segment', t=t, duree=1.3, repos=repos[n], base=None, epaisseur=2.5, longueur=34)
    il.courant(chemin('gmail'), VERT, 'electrique', t=2.5, duree=1.1, repos=7, base=None, epaisseur=2.6, longueur=42)
    dx = (R ** 2 - 24 ** 2) ** .5
    for n in ronds:
        s = -1 if voie[n] < CX else 1
        with il.temps('fond', t=tire[n] + .45, d=.3):
            il.piece('jointure', CX + s * (dx + 1) - 4, arrivee[n] - 4)

    # 2. le centre : le plateau, la pastille de marque, le nom
    _plateau(il, CX, CY, R)
    # l'arrivée du courant de Gmail : deux arcs partent de l'entrée du câble et font le tour du plateau
    x0, y0 = CX + dx, CY + 24
    for sens in (1, 0):
        il.courant(f'M{x0:.2f} {y0}A{R} {R} 0 0 {sens} {2 * CX - x0:.2f} {2 * CY - y0}', VERT, 'trace', t=3.3, duree=.7, boucle=False, base=None, epaisseur=2.5)
    il.html(f'<div class="p" data-calque="Nom et état" style="left:{CX - 130}px;top:{CY + R + 30}px;width:260px;display:flex;flex-direction:column;align-items:center;gap:12px">'
            + _t('Sillage', 26, style='font-weight:600;letter-spacing:-.02em')
            + '<div class="centre">' + il.bascule(il.tag('Gmail à brancher', 'gris-point', 1.65), il.tag('Tout est branché', 'bleu-coche', 1.65), t=3.7)
            .replace('class="bascule"', 'class="bascule" style="justify-items:center"') + '</div></div>')

    # 3. les cartes, puis les ronds sur leur coin
    def carte(pos, nom, droite, corps):
        il.html(f'<div class="p carte" data-calque="{nom}" style="left:{pos[0]}px;top:{pos[1]}px;width:{L}px;height:{HC}px;border-radius:18px;'
                f'padding:18px 20px 18px {50 if droite else 20}px;display:flex;flex-direction:column;justify-content:space-between;align-items:flex-start">{corps}</div>')

    def tete(visuel, titre, sous):
        return f'<div style="display:flex;align-items:center;gap:12px">{visuel}<div style="display:flex;flex-direction:column">{_t(titre, 17)}{_t(sous, 14, "#707070")}</div></div>'

    def visage(n):
        return f'<img alt="" src="pieces/avatars/avatar-{n}.png" style="width:44px;height:44px;border-radius:50%;object-fit:cover">'

    def bulle(txt, plus=''):
        return f'<div style="background:#F3F0ED;border-radius:12px;height:44px;padding:0 14px;display:flex;align-items:center;{plus}">{txt}</div>'

    carte(G1, 'Shopify', False, tete(il.carre_flux('truck', 42, BLEU), 'Commande 1482 expédiée', 'Shopify, hier')
          + bulle(_t('Plaid en laine', 16, '#333333') + _t('Arrive demain', 15, '#707070'), 'width:100%;justify-content:space-between'))
    carte(G2, 'WhatsApp', False, tete(visage(2), 'Camille Roux', 'WhatsApp, 9&nbsp;h&nbsp;12') + bulle(_t('Où est mon plaid&nbsp;?', 16, '#333333')))
    carte(D1, 'Instagram', True, tete(visage(0), 'Hugo Martin', 'Instagram, 8&nbsp;h&nbsp;52') + bulle(_t('Je peux échanger ma chemise&nbsp;?', 16, '#333333')))
    carte(D2, 'Gmail', True, tete(visage(1), 'Mehdi Benali', 'Gmail, hier à 21&nbsp;h&nbsp;38') + bulle(_t('Je voudrais renvoyer le tablier', 16, '#333333')))
    for n, (x, y) in ronds.items():
        il.rond(n, x - RR, y - RR, 2 * RR)
    x, y = ronds['gmail']                       # le contour de Gmail s'allume avec celui de Sillage
    r = RR + 5
    for sens in (1, 0):
        il.courant(f'M{x - r} {y}A{r} {r} 0 0 {sens} {x + r} {y}', VERT, 'trace', t=3.3, duree=.6, boucle=False, base=None, epaisseur=2.5)
    return il


def _plateau(il, cx, cy, r):
    """La pastille de marque (6110:767) au centre de son plateau, redessinée en vectoriel : l'image du kit fait 56 px et serait floue ici."""
    def rond(q, css, dedans=''):
        return f'<div style="position:absolute;left:{r - q}px;top:{r - q}px;width:{2 * q}px;height:{2 * q}px;border-radius:50%;{css}">{dedans}</div>'
    etoile = ('<svg width="54" height="54" viewBox="-27 -27 54 54" style="display:block;margin:auto"><path fill="#74C6FD" '
              'd="M0-26C1.6-26 2-24.6 2.6-22.6C5.6-11.6 11.6-5.6 22.6-2.6C24.6-2 26-1.6 26 0S24.6 2 22.6 2.6C11.6 5.6 5.6 11.6 2.6 22.6C2 24.6 1.6 26 0 26S-2 24.6-2.6 22.6C-5.6 11.6-11.6 5.6-22.6 2.6C-24.6 2-26 1.6-26 0S-24.6-2-22.6-2.6C-11.6-5.6-5.6-11.6-2.6-22.6C-2-24.6-1.6-26 0-26Z"/></svg>')
    il.html(f'<div class="p" data-calque="Sillage" style="left:{cx - r}px;top:{cy - r}px;width:{2 * r}px;height:{2 * r}px">'
            + rond(r, 'background:#F7F5F3;box-shadow:inset 0 0 0 1px #D6D0C8,0 0 0 8px rgba(184,166,148,.1)')
            + rond(r - 9, 'background:#EFEBE7;box-shadow:inset 2px 3px 7px rgba(136,150,163,.38),inset -2px -2px 5px #fff')
            + rond(66, 'background:linear-gradient(#fff 45%,#CFE8F9);box-shadow:0 2px 2px rgba(8,67,103,.25),0 7px 7px rgba(8,67,103,.15),0 14px 14px rgba(8,67,103,.07),0 30px 26px rgba(79,180,242,.16)')
            + rond(56, 'background:#F1EEEB;box-shadow:inset 0 0 0 2px #D6D0C8')
            + rond(48, 'background:linear-gradient(#F3F1EF,#FEFEFE);border:2px solid #fff;box-shadow:0 2px 3px rgba(8,67,103,.3),0 6px 8px rgba(8,67,103,.14);display:flex;align-items:center', etoile)
            + '</div>')


# ---------------------------------------------------------------------------------------------- 05-A
def brancher():
    il = kit.Illu(569, 442, fermee=True, fond='#F4F0ED', nom='05-A · On active ses comptes')
    L, HR, PAS, X0, Y0, DX = 424, 78, 92, 106, 44, 20
    rangs = [('shopify', 'Shopify', 'Boutique Atelier Brume', .4), ('whatsapp', 'WhatsApp', 'Messages de vos clients', 1.0),
             ('instagram', 'Instagram', 'Messages privés', 1.6), ('gmail', 'Gmail', 'Boîte de réception', 3.1)]
    for i, (logo, nom, sous, t) in enumerate(rangs):
        x, y, fin = X0 - i * DX, Y0 + i * PAS, i == 3
        if fin: il.piece('feuille-double-contour', x, y, taille=(L, HR), nom='Rangée Gmail')
        else: il.html(f'<div class="p rangee" data-calque="Rangée {nom}" style="left:{x}px;top:{y}px;width:{L}px;height:{HR}px;border-radius:18px"></div>')
        il.rond(logo, x + 20, y + (HR - 44) / 2, 44)
        il.html(f'<div class="p" style="left:{x + 82}px;top:{y}px;height:{HR}px;display:flex;flex-direction:column;justify-content:center;gap:1px">{_t(nom, 19)}{_t(sous, 15, "#707070")}</div>')
        _interrupteur(il, x + L - 22 - 62, y + (HR - 32) / 2, t)
    # « Vous » arrive sur l'interrupteur de Gmail et appuie
    x, y = X0 - 3 * DX + L - 22 - 62 + 50, Y0 + 3 * PAS + HR / 2 + 8
    with il.temps('glisse', t=2.1, d=.8, dx=74, dy=-96):
        with il.temps('presse', t=2.95, centre=(x, y)):
            il.piece('curseur-nomme', x, y, echelle=1.2, textes={'Hugo': 'Vous'}, styles={'Étiquette': f'background:{ORANGE}'})
    return il


def _interrupteur(il, x, y, t):
    """L'interrupteur de la banque (6175:417), bouton et fond séparés pour qu'il bascule, à l'accent de l'image."""
    il.html(f'<div class="p" data-calque="Interrupteur" style="left:{x}px;top:{y}px;width:62px;height:32px;border-radius:16px;background:#D9D4CD">'
            f'<div data-a="fond" data-t="{t}" data-d=".35" style="position:absolute;inset:0;border-radius:16px;background:{ORANGE}"></div>'
            f'<div data-a="deplace" data-dx="-25" data-t="{t}" data-d=".4" style="position:absolute;left:27px;top:4.5px;width:31px;height:23px;border-radius:12px;background:linear-gradient(#F6F4F2,#fff 35%);'
            'box-shadow:0 1px 2px rgba(60,40,20,.28),0 4px 6px rgba(60,40,20,.16)"></div></div>')


if __name__ == '__main__':
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'captures'); os.makedirs(d, exist_ok=True)
    for code, f, inst in (('03-A', outils, (.1, .8, 1.5, 2.2, 2.9, 3.15, 3.6, 7)), ('05-A', brancher, (.1, .6, 1.8, 2.4, 2.95, 3.25, 3.4, 4.2))):
        il = f(); il.rendu(os.path.join(d, f'{code}.png')); il.film(os.path.join(d, f'{code}-film.png'), inst); print(code, il.controle())

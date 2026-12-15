"""Sillage · 02-A (hero 946 × 440, sans fond) et 05-C (569 × 442, case fermée). Importer : hero(), laisser_faire() -> kit.Illu.

Brief 02-A : la matinée de la boutique dans une grande carte. Quatre demandes en rangées égales, « En cours ». Trois passent à
« Réglé » avec leur suite ; les rangées se resserrent alors pour laisser la place à celle de Jeanne, qui s'ouvre sur deux boutons.
Brief 05-C : un téléphone posé, coupé par le bas de la case. Il s'allume, une seule notification, et c'est tout."""
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

NB = '\u00a0'
VERT = '#22B45E'


def _t(texte, taille, couleur='#1A1A1A', style=''):
    return (f'<span class="t" style="display:block;font-size:{taille}px;line-height:{round(taille * 1.3)}px;letter-spacing:-.015em;'
            f'color:{couleur};white-space:nowrap;{style}">{texte}</span>')


def _boite(x, y, w, h, style='', contenu='', classe='', nom=''):
    return f'<div class="p {classe}" data-calque="{nom}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{contenu}</div>'


def _regle(il, texte):
    """Tag vert de la banque ; son texte y est à 8,02 px au lieu des 9 px des autres tags : remis à 9."""
    return il.tag(texte, 'vert-coche').replace('font-size:8.022472381591797px', 'font-size:9px')


def hero():
    il = kit.Illu(946, 440, nom='02-A · Trois réglées, une vous attend')
    L, H, MG = 946, 396, 36                     # la carte ; l'ombre vit dessous
    R, Y0 = 58, 68                              # hauteur d'une rangée réglée, haut de la première
    XI, XD, XS = 270, 318, 598                  # colonnes : icône, demande, suite
    PY, PH = 252, 124                           # la rangée de Jeanne, ouverte
    OUVRE = 2.8                                 # les rangées se resserrent et Jeanne s'ouvre
    PAS = 79                                    # au départ : quatre rangées égales

    il.piece('feuille-double-contour', 0, 0, taille=(L, H), nom='Carte')
    il.html(_boite(MG, 26, L - 2 * MG, 24, 'display:flex;align-items:center;justify-content:space-between',
                   _t('Atelier Brume', 18) + _t(f'Mardi{NB}15 décembre, 9{NB}h{NB}41', 15, '#707070'), nom='En-tête'))

    def rangee(c, av, nom, icone, demande, etat, t):
        """Une rangée centrée sur c : visage, demande, état (qui change à t, collé à droite)."""
        il.avatar(av, MG, c - 20, taille=40)
        il.html(_boite(MG + 54, c - 14, 170, 28, 'display:flex;align-items:center', _t(nom, 17), nom=nom))
        il.carre(icone, XI, c - 16, taille=32, couleur=VERT)
        il.html(_boite(XD, c - 14, 300, 28, 'display:flex;align-items:center', _t(demande, 17), nom=demande))
        b = il.bascule(il.tag('En cours', 'gris-en-cours'), etat, t).replace('class="bascule"', 'class="bascule" style="justify-items:end"', 1)
        il.html(_boite(L - MG - 200, c - 16, 200, 32, 'display:flex;align-items:center;justify-content:flex-end', b, nom='État'))

    def centre_depart(k): return Y0 + 2 + PAS * (k + .5)

    demandes = [(2, 'Camille Roux', 'truck', f'Où est mon plaid{NB}?', 'Livraison prévue demain', .7),
                (0, 'Hugo Martin', 'arrows-right-left', 'Échanger une chemise, M contre L', 'Taille L en stock', 1.35),
                (1, 'Mehdi Benali', 'arrow-uturn-left', 'Renvoyer un tablier', 'Étiquette envoyée', 2.0)]
    for k, (av, nom, icone, demande, suite, t) in enumerate(demandes):
        c = Y0 + R * (k + .5)
        with il.temps('deplace', t=OUVRE, d=.8, dy=centre_depart(k) - PAS / 2 - (c - R / 2)):
            il.html(_boite(MG, c - R / 2, L - 2 * MG, 1, 'background:#ECE7E1', nom='Trait'))
        with il.temps('deplace', t=OUVRE, d=.8, dy=centre_depart(k) - c):
            rangee(c, av, nom, icone, demande, _regle(il, 'Réglé'), t)
            with il.temps('fond', t=t + .15):
                il.html(_boite(XS, c - 14, 200, 28, 'display:flex;align-items:center', _t(suite, 15, '#707070'), nom=suite))

    # Jeanne : la seule qui vous attend
    c = PY + 36
    with il.temps('fond', t=OUVRE + .5, d=.5):
        il.html(_boite(MG - 16, PY, L - 2 * MG + 32, PH, 'border-radius:16px', classe='rangee', nom='Rangée ouverte'))
    with il.temps('deplace', t=OUVRE, d=.8, dy=centre_depart(3) - c):
        # ce trait n'existe que rangée fermée : invisible dans l'image finale
        il.html(f'<div class="p" data-a="sort" data-dy="0" data-t="{OUVRE}" data-d=".3" data-calque="Trait" '
                f'style="left:{MG}px;top:{c - PAS / 2}px;width:{L - 2 * MG}px;height:1px;background:#ECE7E1;opacity:0"></div>')
        rangee(c, 3, 'Jeanne Morel', 'arrow-uturn-left', 'Retour demandé après 35 jours', il.tag('À vous de décider', 'gris-point'), OUVRE - .15)
    y = PY + PH - 16 - 42
    with il.temps('fond', t=OUVRE + .75):
        il.html(_boite(XD, y, 330, 42, 'display:flex;align-items:center', _t('Nappe en lin. Vos retours s’arrêtent à 30 jours.', 15, '#707070'), nom='Pourquoi'))
    with il.temps('monte', t=OUVRE + .85, d=.6, dy=10):
        il.html(_boite(L - MG - 240, y, 240, 42, 'display:flex;gap:8px;justify-content:flex-end',
                       il._flux('bouton-sable', {'Join Waitlist': 'Refuser'}, .9) + il._flux('bouton-noir', {'Contact us': 'Accepter'}, .9), nom='Vos choix'))
    return il


def laisser_faire():
    il = kit.Illu(569, 442, fermee=True, fond='#F4F0ED', nom='05-C · Une seule notification')
    K = 1.03
    texte = ('<span style="display:flex;align-items:center;gap:14px"><span style="flex:1"><span style="display:block;font-size:19px;line-height:25px;'
             'letter-spacing:-.02em;color:#1A1A1A">Une décision vous attend</span><span style="display:block;font-size:15.5px;line-height:22px;'
             'margin-top:2px;letter-spacing:-.015em;color:#707070">Jeanne voudrait renvoyer sa nappe.</span></span>'
             '<img alt="" src="pieces/avatars/avatar-3.png" style="width:50px;height:50px;border-radius:50%;object-fit:cover;flex-shrink:0"></span>')
    il.telephone((569 - 385 * K) / 2, 32, hauteur=505, heure='9:41', date='Mardi 15 décembre', echelle=K, fondu=0,
                 notification=dict(titre='Sillage', icone='hand-raised', couleur=VERT, texte=texte,
                                   bas=f'<span data-a="pop" data-t="2.2" style="display:block;transform-origin:0 50%">{_regle(il, "Le reste est réglé")}</span>'))
    s = il.calques[-1]

    def pose(avant, apres):
        nonlocal s
        assert s.count(avant) == 1, f'le kit a changé : {avant}'
        s = s.replace(avant, apres)
    # l'écran éteint : un voile sable sur l'écran, sous la date, la caméra reposée dessus ; il s'efface
    pose('<div style="position:absolute;left:0;top:47px;width:385px">',
         '<div data-a="sort" data-dy="0" data-t=".5" data-d=".7" style="position:absolute;left:8px;top:7px;width:369px;height:487px;border-radius:40px;background:#D9D1C8;opacity:0"></div>'
         '<img alt="" src="pieces/sous/6110-546.png" style="position:absolute;left:144.8px;top:19.5px;width:96px;height:28px;max-width:none">'
         '<div style="position:absolute;left:0;top:47px;width:385px">')
    pose('<div style="text-align:center;padding-top:16px">', '<div data-a="fond" data-t=".7" data-d=".6" style="text-align:center;padding-top:16px">')
    pose('<div class="carte" style="margin', '<div class="carte" data-a="glisse" data-dy="-22" data-t="1.7" style="margin')
    il.calques[-1] = s
    return il


if __name__ == '__main__':
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'captures')
    os.makedirs(d, exist_ok=True)
    for f, code, hr, inst in ((hero, '02-A', True, (.1, 1.05, 2.3, 3.05, 3.3, 3.5, 3.8, 4.6)), (laisser_faire, '05-C', False, (.1, .9, 1.4, 1.9, 2.1, 2.35, 2.6, 4))):
        il = f()
        il.rendu(os.path.join(d, code + '.png'))
        il.film(os.path.join(d, code + '-film.png'), inst)
        print(code, il.controle(hero=hr))

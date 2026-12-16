"""Palier · conversation WhatsApp et relais vers les artisans."""
from pathlib import Path
from _palier import kit, BLEU, GRIS, boite, texte, filet, contact, courant, joints, captures


def _telephone(mobile):
    largeur, tel = (380, 324) if mobile else (946, 300)
    il = kit.Illu(largeur, 440, nom='02-A · La nouvelle du chauffagiste')
    il.boucle = 3.1
    w = round(tel * .86)
    ecran = kit.Illu(w, 360)
    ecran.rond('whatsapp', 4, 3, 32)
    texte(ecran, 'Palier', 47, 8, 17, fort=True)
    filet(ecran, 0, 45, w)

    def bulle(y, l, h, mots, droite=False, fort=False):
        coin = '18px 18px 4px 18px' if droite else '18px 18px 18px 4px'
        fond = 'background:#22B45E1A;box-shadow:none;' if droite else ''
        boite(ecran, 'rangee', w-l if droite else 0, y, l, h,
              f'border-radius:{coin};{fond}display:flex;align-items:center;padding:0 11px;'
              f'font-size:{17 if mobile else 16}px;line-height:21px;letter-spacing:-.01em;'
              f'font-weight:{600 if fort else 500};white-space:nowrap', mots)

    with ecran.temps('deplace', t=1.7, d=.6, dy=32):
        bulle(60, w-12, 44, 'Ma chaudière ne démarre plus.', True)
        bulle(114, 208 if mobile else 196, 62, 'Avez-vous encore<br>de l’eau chaude ?')
        with ecran.temps('monte', t=.6, d=.5, dy=12):
            bulle(186, 168 if mobile else 160, 44, 'Non, plus du tout.', True)
        ecran.points(0, 240, t=1.1, fin=2.1)
        with ecran.temps('fond', t=2.3, d=.6):
            bulle(240, w-10, 50, 'J’ai contacté le chauffagiste.', fort=True)
    il.iphone((largeur-tel)//2, 0, largeur=tel, hauteur=440, heure='', voisins=not mobile,
              ecart=23, fondu=58, contenu=''.join(ecran.calques))
    return il


def hero():
    return _telephone(False)


def hero_mobile():
    return _telephone(True)


def _marque(il, x, y):
    il.piece('pastille-de-marque', x-44, y-44, taille=(88, 88))
    signe = Path(__file__).with_name('logo.svg').read_text(encoding='utf8')
    boite(il, '', x-29, y-29, 58, 58, 'background:white;border-radius:50%;display:grid;place-items:center',
          signe.replace('width="20" height="20"', 'width="34" height="34"'))
    texte(il, 'Palier', x-42, y+52, 18, BLEU, True, 'width:84px;text-align:center')


def _messages(il, mobile):
    demandes = ((0, 'gmail', 'Léo', 'Ça coule sous l’évier.'),
                (3, 'whatsapp', 'Inès', 'Ma chaudière ne démarre plus.'),
                (2, 'whatsapp', 'Nina', 'J’ai perdu ma clé.'))
    for i, (n, canal, nom, mots) in enumerate(demandes):
        if mobile:
            y = 20 + i*91
            boite(il, 'rangee', 20, y, 298, 73)
            il.avatar(n, 34, y+20, 34)
            il.rond(canal, 7, y-10, 30)
            texte(il, nom, 83, y+12, 16, GRIS)
            texte(il, mots, 83, y+39, 16)
        else:
            y = 42 + i*122
            boite(il, 'rangee', 36, y, 352, 92)
            il.avatar(n, 56, y+24, 44)
            il.rond(canal, 20, y-16, 38)
            texte(il, nom, 116, y+18, 16, GRIS)
            texte(il, mots, 116, y+46, 18)


def _artisans(il, x, y, l, mobile):
    marge = 18 if mobile else 26
    boite(il, 'carte', x, y, l, 312, 'border-radius:18px')
    texte(il, 'Vos artisans', x+marge, y+22, 21, fort=True)
    for i, (icone, metier) in enumerate((('wrench', 'Plombier'), ('fire', 'Chauffagiste'), ('key', 'Serrurier'))):
        haut = y+66+i*78
        filet(il, x+marge, haut, l-2*marge)
        # Avec l'anneau, le carré de 34 commence 4,84 px à gauche.
        il.carre(icone, x+marge+5, haut+22, 34)
        texte(il, metier, x+marge+56, haut+27, 17 if mobile else 19)
        contact(il, x+l-marge, haut+22, 4.9+i*.4)


def _relais(mobile):
    il = kit.Illu(380, 842, nom='02-B · Le relais mobile') if mobile else kit.Illu(1140, 420, nom='02-B · Le relais')
    # Les extrémités invisibles des passages se recouvrent légèrement.
    # L'arc termine son extinction à 6,7 s.
    il.boucle = .3
    if mobile:
        bras = ('M318 56.5H346Q370 56.5 370 80.5V258Q370 305 313 305',
                'M318 147.5H338Q353 147.5 353 162.5V266Q353 305 313 305',
                'M318 238.5H326Q336 238.5 336 248.5V282Q336 305 313 305')
        tronc, sortie = 'M313 305H215Q190 305 190 330V344', 'M190 470V508'
        centre, carte = (190, 388), (14, 508, 352)
        contacts = [(318, 56.5), (318, 147.5), (318, 238.5), (190, 344), (190, 508)]
        fixes = ('M264 305H225', 'M190 491V508')
    else:
        bras = ('M388 88H421Q453 88 453 120V178Q453 210 485 210',
                'M388 210H485',
                'M388 332H421Q453 332 453 300V242Q453 210 485 210')
        tronc, sortie = 'M485 210H558', 'M646 210H732'
        centre, carte = (602, 210), (732, 54, 380)
        contacts = [(388, 88), (388, 210), (388, 332), (558, 210), (646, 210), (732, 210)]
        fixes = ('M502 210H541', 'M706 210H732')
    for chemin in bras:
        courant(il, chemin, BLEU)
    courant(il, tronc, BLEU, t=1.5, epaisseur=4, longueur=54)
    courant(il, sortie, '#26E891', t=3, epaisseur=3, electrique=True)
    for chemin, couleur, t in zip(fixes, (BLEU, '#26E891'), (3, 4.6)):
        with il.temps('fond', t=t, d=.3):
            il.html(f'<svg class="p" width="{il.w}" height="{il.h}" style="inset:0">'
                    f'<path d="{chemin}" stroke="{couleur}" stroke-width="2.6" stroke-linecap="round"/></svg>')
    joints(il, *contacts)
    il.arrivee(*carte, 312, 18, t=4.6, depuis='haut' if mobile else 'gauche', part=33)
    _messages(il, mobile)
    _marque(il, *centre)
    _artisans(il, *carte, mobile)
    return il


def relais():
    return _relais(False)


def relais_mobile():
    return _relais(True)


if __name__ == '__main__':
    fil = (.2, .9, 1.5, 2, 2.5, 4)
    trajet = (.9, 2.45, 3.95, 5.2, 5.65, 6.6)
    captures(('02-A', hero, fil), ('02-A-mobile', hero_mobile, fil),
             ('02-B', relais, trajet), ('02-B-mobile', relais_mobile, trajet))

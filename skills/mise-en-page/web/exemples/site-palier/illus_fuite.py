"""04 · Une fuite, du premier mail à la proposition de passage."""
from _palier import (kit, BLEU, VERT, ORANGE, GRIS, BORD, boite, texte, filet,
                     etat, contact, courant, joints, captures)


def _scene(nom, repos=3):
    il = kit.Illu(569, 442, fermee=True, fond='#F4F0ED', nom=nom)
    il.boucle = repos
    return il


def _fondu(il, debut):
    boite(il, '', debut, 0, 569-debut, 442,
          'background:linear-gradient(to right,#F4F0ED00,#F4F0ED);pointer-events:none')


def email():
    il = _scene('04-A · Le mail de Léo', 3.5)
    boite(il, 'carte', 42, 76, 626, 421, 'border-radius:20px')
    il.rond('gmail', 70, 100, 40)
    texte(il, 'Réception', 126, 106, 20)
    texte(il, 'Palier', 241, 109, 17, GRIS)
    filet(il, 69, 160, 562)
    boite(il, 'creux', 493, 186, 150, 258, 'border-radius:14px;opacity:.35')
    for y in (204, 274, 344):
        boite(il, 'rangee', 508, y, 111, 48, 'opacity:.65')
        boite(il, 'squelette', 521, y+20, 72, 8)
    _fondu(il, 462)
    with il.temps('deplace', t=1.7, d=.8, dy=-98):
        boite(il, '', 69, 391, 398, 60, BORD+'opacity:.6')
        for y, l in ((405, 190), (423, 112)):
            boite(il, 'squelette', 88, y, l, 8)

    # Une partie basse coulissante, masquée derrière le haut fixe du courrier.
    with il.temps('monte', t=.6, d=.6, dy=20):
        il.html('<div class="p" style="inset:0;clip-path:inset(225px 0 0)">')
        with il.temps('deplace', t=1.7, d=.8, dy=-98):
            boite(il, '', 68, 182, 401, 182, BORD)
            # Le masque descend avec le bord. Le contre-mouvement conserve
            # au texte sa propre trajectoire, de 24 px vers le haut.
            il.html('<div class="p" style="inset:0;clip-path:inset(0 0 84px)">')
            with il.temps('deplace', t=1.7, d=.8, dy=98):
                filet(il, 88, 266, 361)
                with il.temps('monte', t=1.7, d=.8, dy=24):
                    texte(il, 'Bonjour,', 88, 286, 16, GRIS)
                    texte(il, 'Ça coule sous l’évier.', 88, 311, 22, fort=True)
            il.html('</div>')
        il.html('</div>')
        boite(il, '', 68, 182, 401, 67, BORD+'border-bottom:0;border-radius:14px 14px 0 0')
        il.avatar(0, 88, 202, 46)
        texte(il, 'Léo', 148, 199, 19, ORANGE)
        texte(il, 'Fuite dans la cuisine', 148, 226, 17, GRIS)
        boite(il, '', 406, 205, 36, 36, '', il.bascule(
            il.carre_flux('envelope', 36, ORANGE), il.carre_flux('envelope-open', 36, ORANGE),
            t=1.2, cote='centre'))
    return il


def precisions():
    il = _scene('04-B · Le siphon goutte', 3.3)
    boite(il, 'creux', 59, 67, 285, 53, 'border-radius:14px')
    il.rond('gmail', 73, 75, 32)
    texte(il, 'Ça coule sous l’évier.', 119, 80, 17, GRIS)
    with il.temps('glisse', t=0, d=.7, dx=-20):
        boite(il, 'rangee', 42, 110, 367, 95, 'background:rgba(255,255,255,.92)')
        il.carre('chat-bubble-left-right', 62, 137, 38, BLEU)
        texte(il, 'Palier', 118, 126, 16, GRIS)
        texte(il, 'Où voyez-vous les gouttes ?', 118, 154, 19)
    il.points(279, 303, t=.9, fin=1.9)
    with il.temps('glisse', t=2, d=.7, dx=22):
        boite(il, 'carte', 190, 254, 331, 108)
        texte(il, 'Léo', 279, 275, 17, BLEU)
        texte(il, 'Le siphon goutte.', 279, 304, 22, fort=True)
    with il.temps('fond', t=.65, d=.25):
        il.avatar(0, 211, 282, 50)
    return il


def plombier():
    il = _scene('04-C · Le détail arrive chez Marc', 2.3)
    for chemin in ('M120 144V161Q120 181 140 181H264Q284 181 284 201',
                   'M284 144V201',
                   'M448 144V161Q448 181 428 181H304Q284 181 284 201'):
        courant(il, chemin, VERT, longueur=46)
    courant(il, 'M284 201V236', VERT, t=1.55, epaisseur=3.6, longueur=65)
    joints(il, (120, 144), (284, 144), (448, 144), (284, 236))
    boite(il, 'rangee', 55, 58, 458, 86, 'background:rgba(255,255,255,.82)')
    il.avatar(0, 77, 81, 40)
    texte(il, 'Léo', 127, 89, 17)
    il.carre('home', 218, 84, 34)
    texte(il, 'Cuisine', 264, 89, 17)
    il.carre('chat-bubble-left', 371, 84, 34, VERT)
    texte(il, 'Siphon', 416, 89, 17)
    boite(il, 'carte', 102, 236, 364, 151)
    il.avatar(1, 122, 253, 49)
    texte(il, 'Marc', 186, 252, 19, VERT, True)
    texte(il, 'Votre plombier', 186, 278, 16, GRIS)
    filet(il, 122, 317, 324)
    contact(il, 446, 261, 3.2)
    with il.temps('monte', t=3.1, d=.6, dy=10):
        texte(il, 'Siphon de l’évier de cuisine', 122, 339, 21)
    return il


def creneau():
    il = _scene('04-D · À Léo de répondre')
    boite(il, 'carte', 227, 45, 396, 382, 'border-radius:20px')
    il.rond('gmail', 253, 70, 36)
    texte(il, 'Léo', 303, 75, 20)
    il.avatar(0, 485, 66, 44)
    filet(il, 251, 129, 310)
    _fondu(il, 529)
    il.avatar(1, 255, 152, 40)
    texte(il, 'Marc', 309, 149, 18)
    texte(il, 'Plombier', 309, 174, 16, GRIS)
    with il.temps('fond', t=.6, d=.5):
        etat(il, 538, 155, il.tag('Contacté', 'gris-coche', 1.8))
    with il.temps('fond', t=2.5, d=.5):
        boite(il, 'creux', 253, 348, 285, 54, 'border-radius:14px')
        il.carre('arrow-uturn-left', 266, 359, 32, ORANGE)
        texte(il, 'Répondre', 311, 364, 16, GRIS)

    with il.temps('monte', t=1.2, d=.8, dy=18):
        boite(il, 'rangee', 46, 209, 492, 122)
        il.carre('calendar-days', 74, 248, 44, ORANGE)
        texte(il, 'Marc peut passer', 140, 224, 16, GRIS)
        texte(il, 'Jeudi, entre 14 h et 16 h', 140, 252, 23, fort=True)
        texte(il, 'Ce créneau vous convient-il ?', 140, 290, 17, GRIS)
    return il


if __name__ == '__main__':
    captures(('04-A', email, (.2, .95, 1.5, 1.95, 2.2, 4)),
             ('04-B', precisions, (.2, .8, 1.5, 2.1, 2.4, 4)),
             ('04-C', plombier, (.1, .95, 2.5, 3.25, 3.55, 5)),
             ('04-D', creneau, (.3, 1, 1.55, 2.1, 2.7, 4)))

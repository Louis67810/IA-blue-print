"""03 · La clé perdue, de la relance à la notification."""
from _palier import kit, BLEU, ORANGE, GRIS, BORD, boite, texte, etat, captures


def avant():
    il = kit.Illu(570, 395, nom='03-A · La relance de Nina')
    il.boucle = 3.2
    boite(il, '', 126, 57, 296, 91, BORD+'opacity:.7')
    il.avatar(2, 142, 79, 40)
    texte(il, 'Nina', 196, 70, 16)
    texte(il, 'J’ai perdu ma clé.\nJe ne peux plus rentrer.', 196, 95, 17, GRIS)
    with il.temps('glisse', t=.6, d=.7, dx=-28):
        boite(il, 'rangee', 191, 222, 321, 106, 'opacity:.8')
        il.carre('paper-airplane', 208, 264, 34, ORANGE)
        texte(il, 'Vous au serrurier', 256, 257, 16, GRIS)
        texte(il, 'Pouvez-vous intervenir ?', 256, 283, 18)
    with il.temps('glisse', t=2.1, d=.7, dx=-32):
        boite(il, 'carte', 49, 157, 391, 90)
        il.avatar(2, 66, 180, 44)
        texte(il, 'Nina', 125, 174, 16)
        texte(il, 'Vous avez pu joindre le serrurier ?', 125, 201, 19)
        il.carre('chat-bubble-left-ellipsis', 387, 168, 28, ORANGE)
    return il


def apres():
    il = kit.Illu(570, 395, nom='03-B · La nouvelle arrive chez Nina')
    il.boucle = 3.6
    boite(il, 'rangee', 158, 91, 330, 78)
    il.carre('key', 181, 112, 36, BLEU)
    texte(il, 'Serrurier', 235, 118, 18)
    with il.temps('fond', t=.9, d=.5):
        etat(il, 470, 113, il.tag('Contacté', 'gris-coche', 1.8))
    with il.temps('monte', t=1.7, d=.7, dy=18):
        boite(il, 'carte', 61, 190, 448, 114)
        il.rond('whatsapp', 85, 223, 48)
        texte(il, 'Palier', 152, 215, 17, BLEU, True)
        texte(il, 'J’ai prévenu le serrurier.', 152, 247, 22, fort=True)
        il.avatar(2, 447, 228, 38)
    return il


if __name__ == '__main__':
    captures(('03-A', avant, (.2, .85, 1.5, 2.2, 2.55, 4)),
             ('03-B', apres, (.2, 1.1, 1.5, 1.85, 2.1, 4)))

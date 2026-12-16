"""05 · Le texte proposé et la décision laissée au gérant."""
from _palier import kit, BLEU, GRIS, ORANGE, BORD, boite, texte, filet, etat, captures


def _ligne(il, y, groupes):
    # Le curseur est attaché au dernier groupe visible, sans largeur dans le flux.
    ligne = ''
    for mots, debut, fin in groupes:
        duree = .2 if fin == 2.8 else .045
        ligne += (f'<span data-a="fond" data-t="{debut}" data-d=".11" style="position:relative">'
                  f'{mots}<i data-a="sort" data-t="{fin}" data-d="{duree}" data-dy="0" '
                  f'style="position:absolute;opacity:0;left:calc(100% + 2px);top:2px;'
                  f'width:2px;height:22px;background:{BLEU}"></i></span>')
    boite(il, '', 105, y, 394, 29, 'font-size:21px;line-height:29px;white-space:pre', ligne)


def quittance():
    il = kit.Illu(568, 398, nom='05-A · La réponse en brouillon')
    il.boucle = 3
    boite(il, '', 43, 62, 449, 119, BORD)
    il.rond('gmail', 63, 82, 38)
    texte(il, 'Quittance de loyer', 117, 78, 18, GRIS)
    texte(il, 'Pouvez-vous m’envoyer ma quittance ?', 117, 110, 17)
    with il.temps('monte', t=.5, d=.6, dy=16):
        boite(il, 'carte', 81, 151, 444, 184)
        il.carre('pencil-square', 108, 169, 36, BLEU)
        boite(il, '', 153, 175, 198, 22, 'font-size:17px;line-height:22px',
              f'Réponse de <span style="color:{BLEU}">Palier</span>')
        etat(il, 503, 171, il.tag('Brouillon', 'gris-point', 1.8))
        filet(il, 103, 221, 400)
    _ligne(il, 244, [('Bonjour,', 1.1, 1.4), (' pour quel', 1.4, 1.7), (' mois', 1.7, 1.9)])
    _ligne(il, 273, [('souhaitez-vous', 1.9, 2.24), (' la', 2.24, 2.41),
                     (' quittance', 2.41, 2.69), (' ?', 2.69, 2.8)])
    return il


def devis():
    il = kit.Illu(568, 398, nom='05-B · Votre accord est demandé')
    il.boucle = 2.43
    il.document(51, 30, largeur=285, hauteur=324)
    il.carre('document-currency-euro', 80, 55, 36, ORANGE)
    texte(il, 'Devis', 132, 60, 20, GRIS)
    filet(il, 75, 110, 237)
    texte(il, 'Montant', 75, 135, 17, GRIS)
    texte(il, '480 €', 175, 126, 28, fort=True, style='width:137px;text-align:right')
    texte(il, 'Votre limite : 300 €', 75, 173, 18)
    refuser = il._flux('bouton-sable', {'Join Waitlist': 'Refuser'}, 1.08)
    accepter = il._flux('bouton-noir', {'Contact us': 'Accepter'}, 1.08)
    choix = ('<span style="display:flex;align-items:center;gap:12px">' + refuser +
             '<span data-a="presse" data-t="3.1" data-d=".35">' + accepter + '</span></span>')
    with il.temps('glisse', t=1, d=.75, dx=-38):
        boite(il, 'carte', 183, 217, 345, 142)
        texte(il, 'Votre accord est demandé', 207, 240, 20, fort=True,
              style='width:297px;text-align:center')
        boite(il, '', 207, 281, 297, 52, 'display:grid;place-items:center',
              il.bascule(choix, il.tag('Accepté', 'gris-coche', 2), t=3.5, cote='centre'))
    with il.temps('sort', t=3.46, d=.35, dy=8):
        with il.temps('glisse', t=2.05, d=1, dx=48, dy=29):
            il.piece('curseur-nomme', 417, 312, echelle=1.16, textes={'Hugo': 'Vous'}, styles={'Étiquette': f'background:{ORANGE}'})
    return il


if __name__ == '__main__':
    captures(('05-A', quittance, (.25, .95, 1.5, 2.1, 2.65, 4)),
             ('05-B', devis, (.25, 1.55, 2.4, 3.24, 3.75, 5)))

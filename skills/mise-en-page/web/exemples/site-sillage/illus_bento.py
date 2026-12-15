"""Bento « Ce qu'il fait » de Sillage : 04-A suivi(), 04-B echange(), 04-C retour(), 04-D decision().
Chaque fonction rend un kit.Illu de 569 × 597 (case ouverte, sans fond). Rien n'est écrit à l'import ;
`python illus_bento.py` refait les captures."""
import os, sys
sys.dont_write_bytecode = True
_KIT = os.path.expanduser('~/.claude/skills/illustrateur/web')
if _KIT not in sys.path: sys.path.insert(0, _KIT)
import kit

W, H = 569, 597
ORANGE, PECHE, VIOLET, BLEU = '#F0803C', '#F6E6D6', '#9747FF', '#4FB4F2'
ENCRE, GRIS = '#1A1A1A', '#707070'


def _t(texte, taille, couleur=ENCRE, style=''):
    return (f'<span class="t" style="display:block;font-size:{taille}px;line-height:{round(taille * 1.3)}px;letter-spacing:-.02em;'
            f'color:{couleur};white-space:nowrap;{style}">{texte}</span>')


def _b(x, y, w, h, style='', contenu='', classe='', nom='', attrs=''):
    return f'<div class="p {classe}" data-calque="{nom}" {attrs} style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{contenu}</div>'


def _visage(n, taille):
    return (f'<img alt="" src="pieces/avatars/avatar-{n}.png" style="display:block;flex-shrink:0;width:{taille}px;height:{taille}px;'
            'border-radius:50%;object-fit:cover">')


# ---------------------------------------------------------------------------------------------------------------
def suivi():
    """04-A · Camille demande où est son plaid ; elle a sa date tout de suite. Zigzag de bulles, accent orange."""
    il = kit.Illu(W, H, nom='04-A · Camille a sa date')
    # 1. la question, à droite
    with il.temps('monte', t=.1, d=.6):
        il.html(_b(199, 34, 262, 72, f'border-radius:26px 26px 8px 26px;background:{PECHE};display:flex;align-items:center;justify-content:center',
                   _t('Où est mon plaid ?', 25), nom='Question de Camille'))
        il.avatar(2, 475, 39, 62)
    # 2. l'écriture : là seulement pendant l'animation
    pts = ''.join(f'<i data-a="fond" data-t="{1.05 + k * .2:.2f}" data-d=".3" style="width:11px;height:11px;border-radius:50%;background:{ORANGE}"></i>' for k in range(3))
    il.html(_b(28, 136, 104, 62, 'opacity:0', '<div class="rangee" data-a="pop" data-t=".8" data-d=".4" style="width:104px;height:62px;border-radius:24px 24px 24px 8px;'
               f'display:flex;align-items:center;justify-content:center;gap:9px">{pts}</div>', nom='Écriture', attrs='data-a="sort" data-dy="0" data-t="1.9" data-d=".2"'))
    # 3. la réponse et le trajet, à gauche
    X, Y, L, HB = 28, 136, 462, 322
    P, C = 32, 54
    xs = [X + P + 24, X + L / 2 - C / 2, X + L - P - 24 - C]      # les trois points
    yc = Y + 182
    with il.temps('monte', t=2.0, d=.6, dy=14):
        il.html(_b(X, Y, L, HB, 'border-radius:28px 28px 28px 8px', classe='carte', nom='Réponse'))
        il.html(_b(X + P, Y + 26, L - 2 * P, 110, '', _t('Bonjour Camille, votre plaid est en route.', 21, '#595959')
                   + _t('Livraison prévue demain,<br>mercredi 16 décembre.', 29, style='margin-top:8px;line-height:37px;font-weight:600'), nom='Texte'))
        il.html(_b(xs[0] + C / 2, yc + C / 2 - 2.5, xs[2] - xs[0], 5, 'border-radius:3px;background:#ECE7E1', nom='Trajet'))
        il.html(_b(xs[0] + C / 2, yc + C / 2 - 2.5, xs[1] - xs[0], 5, f'border-radius:3px;background:{ORANGE}', nom='Trajet fait', attrs='data-a="remplit" data-t="2.9" data-d=".9"'))
        il.carre('cube', xs[0], yc, C, ORANGE)
        il.html(_b(xs[1], yc, C, C, '', kit.Illu.bascule(il.carre_flux('truck', C, '#8A8A8A'), il.carre_flux('truck', C, ORANGE), 3.65), nom='En route'))
        il.carre('home', xs[2], yc, C, '#8A8A8A')
        for x, a, b, col in ((xs[0], 'Expédié', 'Lundi', GRIS), (xs[1], 'En route', 'Aujourd’hui', ENCRE), (xs[2], 'Chez vous', 'Demain', GRIS)):
            il.html(_b(x + C / 2 - 70, yc + C + 14, 140, 54, 'display:flex;flex-direction:column;align-items:center', _t(a, 21, col) + _t(b, 18, GRIS), nom=a))
    # 4. elle est rassurée
    with il.temps('monte', t=4.2, d=.55):
        il.html(_b(318, 488, 143, 64, f'border-radius:26px 26px 8px 26px;background:{PECHE};display:flex;align-items:center;justify-content:center',
                   _t('Merci !', 25), nom='Merci'))
        il.avatar(2, 475, 489, 62)
    return il


# ---------------------------------------------------------------------------------------------------------------
def echange():
    """04-B · La taille passe de M à L, et L est en stock. Grand sélecteur horizontal, accent violet."""
    il = kit.Illu(W, H, nom='04-B · Hugo aura sa chemise en L')
    X, Y, L, HB = 22, 134, 525, 152                     # la bande
    cx = dict(S=80, M=188, L=346, XL=486)               # centres
    yc = Y + HB / 2
    il.html(_b(X, Y, L, HB, 'border-radius:36px;background:#EFEBE7', classe='creux', nom='Bande de tailles'))
    T = 100
    il.html(_b(cx['M'] - T / 2, yc - T / 2, T, T, 'border-radius:24px;background:#E6E0D9', classe='creux', nom='Ancienne taille'))
    # le choix : part de M, arrive sous la grande carte L
    with il.temps('deplace', t=.7, d=.85, dx=cx['M'] - cx['L']):
        il.html(_b(cx['L'] - T / 2, yc - T / 2, T, T, 'border-radius:24px;background:#fff;box-shadow:0 10px 22px rgba(96,65,36,.14),0 2px 4px rgba(96,65,36,.08)', nom='Choix'))
    for k in ('S', 'M', 'L', 'XL'):
        lettre = _t(k, 40, '#8A8580')
        if k == 'M': lettre = kit.Illu.bascule(_t(k, 40), lettre, .85)
        il.html(_b(cx[k] - T / 2, yc - T / 2, T, T, 'display:flex;align-items:center;justify-content:center' + (';opacity:0' if k == 'L' else ''), lettre, nom=k,
                   attrs='data-a="sort" data-dy="0" data-t="1.55" data-d=".12"' if k == 'L' else ''))   # le petit L s'efface sous le grand
    # L, bien plus grand
    GL, GH = 196, 264
    gx, gy = cx['L'] - GL / 2, yc - GH / 2
    with il.temps('pop', t=1.6, d=.6, centre=(cx['L'], yc)):
        il.piece('feuille-double-contour', gx, gy, taille=(GL, GH), nom='Taille choisie')
        il.html(_b(gx, gy + 26, GL, 150, 'display:flex;align-items:center;justify-content:center', _t('L', 148, style='line-height:150px;letter-spacing:0'), nom='L'))
    with il.temps('pop', t=2.6, centre=(cx['L'], gy + GH - 46)):
        il.html(_b(gx, gy + GH - 66, GL, 40, 'display:flex;justify-content:center', il.tag('En stock', 'violet-coche', 2.05), nom='En stock'))
    # Hugo et sa commande
    RX, RY, RL, RH = 62, 424, 445, 104
    il.html(_b(RX, RY, RL, RH, 'border-radius:26px;display:flex;align-items:center;gap:16px;padding:0 22px 0 18px',
               _visage(0, 68) + f'<div style="flex:1">{_t("Hugo Martin", 24, style="font-weight:600")}{_t("Chemise en lin, commande 1463", 18, GRIS)}</div>'
               + il.carre_flux('arrows-right-left', 46, VIOLET), 'rangee', 'Hugo et sa commande'))
    return il


# ---------------------------------------------------------------------------------------------------------------
def _codebarres(l, h):
    larg = [3, 1, 2, 4, 1, 3, 2, 1, 1, 4, 2, 3, 1, 2, 1, 4, 3, 1, 2, 2, 4, 1, 1, 3, 2, 4, 1, 2, 3, 1, 4, 2, 1, 3, 1, 2, 4, 2, 1, 3, 3, 1, 2, 4, 1, 2, 3, 1, 1, 4, 2, 3, 1, 2, 3]
    k, x, r = l / sum(larg), 0, ''
    for i, w in enumerate(larg):
        if i % 2 == 0: r += f'<rect x="{x * k:.2f}" width="{w * k:.2f}" height="{h}"/>'
        x += w
    return f'<svg width="{l}" height="{h}" viewBox="0 0 {l} {h}" fill="{ENCRE}" style="display:block">{r}</svg>'


def retour():
    """04-C · L'étiquette de retour de Mehdi, prête et envoyée. Une feuille en hauteur, seule, accent bleu."""
    il = kit.Illu(W, H, nom='04-C · Mehdi a son étiquette')
    il.n = 430                                          # le filtre d'ombre du document porte ce numéro : unique dans la page
    X, Y, L, HF = 84, 26, 401, 536
    P = 32
    avant, il.calques = il.calques, []
    il.document(X, Y, L, HF, nom='Étiquette de retour')
    il.html(_b(X + P, Y + 30, L - 2 * P, 78, 'display:flex;align-items:center;gap:16px',
               _visage(1, 76) + '<div>' + _t('Mehdi Benali', 24, style='font-weight:600;margin-bottom:6px')
               + kit.Illu.bascule(il.tag('En préparation', 'gris-en-cours', 1.75), il.tag('Étiquette envoyée', 'bleu-coche', 1.75), 2.6) + '</div>', nom='En-tête'))
    il.html(_b(X + P, Y + 134, L - 2 * P, 0, 'border-top:2px dashed #D6D0C8', nom='Découpe'))
    il.html(_b(X + P, Y + 160, L - 2 * P, 54, 'display:flex;align-items:center;justify-content:space-between',
               _t('Étiquette de retour', 28, style='font-weight:600') + '<div style="margin-right:7px">' + il.carre_flux('arrow-uturn-left', 48, BLEU) + '</div>', nom='Titre'))
    il.html(_b(X + P, Y + 238, L - 2 * P, 80, '', _t('Atelier Brume', 22)
               + '<div class="squelette" style="width:230px;height:10px;margin-top:12px"></div><div class="squelette" style="width:160px;height:10px;margin-top:10px"></div>', nom='Adresse'))
    il.html(_b(X + P, Y + 338, L - 2 * P, 58, '', _t('Commande 1458', 22) + _t('Tablier en coton', 20, GRIS), nom='Commande'))
    il.html(_b(X + P, Y + 416, L - 2 * P, 88, '', _codebarres(L - 2 * P, 88), nom='Code-barres'))
    feuille, il.calques = ''.join(il.calques), avant
    # La feuille se découvre de haut en bas : une fenêtre à bord fondu descend, son contenu compense et reste en place.
    # Contourne le kit, qui n'a pas d'effet « découvre ». La fenêtre dépasse l'ombre : rien n'est coupé dans l'image finale.
    M, HT = 150, H + 330
    fondu = 'linear-gradient(#000 calc(100% - 90px),transparent)'
    mvt = 'data-a="deplace" data-t=".15" data-d="1.7"'
    il.html(f'<div class="p" data-a="monte" data-t=".15" data-dy="46" data-d="1.3" style="left:0;top:0;width:{W}px;height:{H}px;pointer-events:none">'
            f'<div class="p" {mvt} data-dy="{-HT + 90}" style="left:{-M}px;top:{-M}px;width:{W + 2 * M}px;height:{HT + M}px;overflow:hidden;-webkit-mask-image:{fondu};mask-image:{fondu}">'
            f'<div class="p" {mvt} data-dy="{HT - 90}" style="left:{M}px;top:{M}px;width:{W}px;height:{H}px">{feuille}</div></div></div>')
    return il


# ---------------------------------------------------------------------------------------------------------------
def decision():
    """04-D · Une seule demande sort du lot : deux lignes à lire, un clic. Carte nette devant une foule, accent vert."""
    il = kit.Illu(W, H, nom='04-D · Vous tranchez')
    cartes, HC, G = '', 88, 16
    for r in range(6):
        for c in range(-1, 3):
            x = c * 286 + (r * 118) % 286 - 20
            a, b = 100 + (r * 37 + c * 53) % 60, 130 + (r * 61 + c * 29) % 50
            cartes += _b(x, r * (HC + G) - 12, 270, HC, 'border-radius:20px;display:flex;align-items:center;gap:16px;padding:0 20px',
                         '<i style="width:46px;height:46px;border-radius:50%;background:#E3DCD4;flex-shrink:0"></i>'
                         f'<div><div class="squelette" style="width:{a}px;height:11px;background:#DDD5CC"></div><div class="squelette" style="width:{b}px;height:9px;margin-top:12px"></div></div>', 'rangee', 'Message')
    bord = ('-webkit-mask-image:linear-gradient(90deg,transparent,#000 22%,#000 78%,transparent),linear-gradient(transparent,#000 20%,#000 80%,transparent);-webkit-mask-composite:source-in;'
            'mask-image:linear-gradient(90deg,transparent,#000 22%,#000 78%,transparent),linear-gradient(transparent,#000 20%,#000 80%,transparent);mask-composite:intersect')
    il.html(f'<div class="p" data-calque="Foule de messages" style="left:0;top:0;width:{W}px;height:{H}px;{bord}">'
            f'<div class="p" data-a="fond" data-t=".7" data-d=".9" style="inset:0;opacity:1"><div class="p" style="inset:0;filter:blur(3.5px);opacity:.9">{cartes}</div></div>'
            f'<div class="p" data-a="sort" data-dy="0" data-t=".7" data-d=".9" style="inset:0;opacity:0">{cartes}</div></div>')
    X, Y, L, HB = 50, 132, 469, 316
    P = 30
    etat = kit.Illu.bascule(il.tag('À vous', 'gris-point', 1.75), il.tag('Accepté', 'vert-coche', 1.75), 3.2).replace('class="bascule"', 'class="bascule" style="justify-items:end"')
    noir = il._flux('bouton-noir', {'Contact us': 'Accepter'}, 1.5)
    sable = il._flux('bouton-sable', {'Join Waitlist': 'Refuser'}, 1.5)
    with il.temps('fond', t=.9, d=.4):                  # le papier d'abord : on ne lit jamais deux choses l'une sur l'autre
        il.piece('feuille-double-contour', X, Y, taille=(L, HB), nom='Demande de Jeanne')
    with il.temps('net', t=1.2, d=.7):
        il.html(_b(X + P, Y + 28, L - 2 * P, 72, 'display:flex;align-items:center;gap:16px',
                   _visage(3, 72) + f'<div style="flex:1"><div style="display:flex;align-items:center;justify-content:space-between">{_t("Jeanne Morel", 24, style="font-weight:600")}{etat}</div>'
                   + _t('Nappe en lin, commande 1398', 19, GRIS, 'margin-top:4px') + '</div>', nom='Jeanne'))
        il.html(_b(X + P, Y + 124, L - 2 * P, 72, '', _t('Reçue il y a 35 jours,<br>vos retours s’arrêtent à 30.', 26, style='line-height:35px'), nom='La raison'))
        il.html(_b(X + P, Y + HB - 94, L - 2 * P, 66, 'display:flex;align-items:center;gap:14px',
                   f'<div data-a="presse" data-t="3">{noir}</div>{sable}', nom='Choix'))
    with il.temps('glisse', t=2.0, d=.9, dx=150, dy=120):
        il.piece('curseur-nomme', X + P + 106, Y + HB - 40, echelle=1.5, textes={'Hugo': 'Vous'})
    return il


ILLUS = {'04-A': (suivi, (.05, .7, 1.5, 2.3, 3.4, 4.9)), '04-B': (echange, (.05, 1.1, 1.5, 1.7, 2.7, 4)),
         '04-C': (retour, (.1, .7, 1.0, 1.4, 2.0, 3.4)), '04-D': (decision, (.1, 1.1, 1.4, 2.3, 3.15, 4.2))}

if __name__ == '__main__':
    ici = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'captures'); os.makedirs(ici, exist_ok=True)
    voulu = sys.argv[1:] or list(ILLUS)
    for code in voulu:
        f, inst = ILLUS[code]; il = f()
        il.rendu(os.path.join(ici, code + '.png')); il.film(os.path.join(ici, code + '-film.png'), inst, colonnes=3)
        print(code, il.controle())
    # les quatre ensemble, à la taille de la page
    g = kit.Illu(1140, 1000, nom='Bento'); k = .67; cw, ch = 570, 500
    g.html('<div class="p" style="left:569.5px;top:0;width:1px;height:1000px;background:#E1DCD6"></div><div class="p" style="left:0;top:499.5px;width:1140px;height:1px;background:#E1DCD6"></div>')
    for i, (f, _) in enumerate(ILLUS.values()):
        g.html(f'<div class="p" style="left:{i % 2 * cw + (cw - W * k) / 2}px;top:{i // 2 * ch + (ch - H * k) / 2}px;width:{W}px;height:{H}px;transform-origin:0 0;transform:scale({k})">{f().fragment()}</div>')
    g.rendu(os.path.join(ici, 'bento.png'), echelle=1)

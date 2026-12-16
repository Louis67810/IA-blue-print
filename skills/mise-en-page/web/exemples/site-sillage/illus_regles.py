"""Sillage · 05-B (régler), 06-A (avant), 06-B (après). Trois fonctions qui rendent chacune un kit.Illu ; rien n'est écrit à l'import.
    python illus_regles.py   -> captures/05-B.png, 06-A.png, 06-B.png et leurs planches -film.png

Brief
05-B  Je choisis 30 jours, il s'y tiendra. Un grand nombre, la réglette dessous, la règle « Au-delà, me demander ». Accent violet.
      La poignée va de 14 à 30, le nombre suit exactement, puis l'interrupteur s'allume.
06-A  21 h, aucune réponse n'est partie. Un tas de bulles grises, de travers, qui monte à chaque message. Aucun accent.
06-B  Tout le monde a sa réponse. Les quatre mêmes visages, en couleur, trouvent leur place dans une bande ; un seul tag bleu."""
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

VIOLET = '#9747FF'
CAMILLE, HUGO, MEHDI, JEANNE = 2, 0, 1, 3


def _t(texte, taille, couleur='#1A1A1A', style=''):
    return (f'<span class="t" style="display:block;font-size:{taille}px;line-height:{round(taille * 1.25)}px;letter-spacing:-.02em;'
            f'color:{couleur};white-space:nowrap;{style}">{texte}</span>')


def _a(effet, t, d, **kw):
    return f'data-a="{effet}" data-t="{t}" data-d="{d}"' + ''.join(f' data-{k}="{v}"' for k, v in kw.items())


# ---------------------------------------------------------------------------------------------- 05-B
def regler():
    """05-B, version du 16/12 : le nombre défile, plus de réglette (« pas forcément nécessaire », R58)."""
    il = kit.Illu(569, 442, fermee=True, fond='#F4F0ED', nom='05-B · Retours acceptés pendant 30 jours')
    X, Y, L, HP, M = 46, 56, 477, 330, 32; NON, OUI = il._flux('interrupteur-desactive', echelle=1.25), il._flux('interrupteur-active', echelle=1.25)
    il.piece('feuille-double-contour', X, Y, taille=(L, HP))
    il.html(f'<div class="p" style="left:{X}px;top:{Y + 34}px;width:{L}px;display:flex;flex-direction:column;align-items:center;gap:4px">{_t("Retours acceptés pendant", 20, "#595959")}'
            f'<span style="display:flex;align-items:baseline;gap:10px">{il.defile(range(14, 31), 92, .8, 1.6)}<span class="t" style="font-size:30px;letter-spacing:-.03em;color:#707070;position:relative;top:-22px">jours</span></span></div>')
    il.html('<svg class="p" width="0" height="0" aria-hidden="true"><filter id="sillage-vert-en-violet" color-interpolation-filters="sRGB"><feColorMatrix values="'
            '.172 .656 .172 0 0  .465 .07 .465 0 0  -.209 1.418 -.209 0 0  0 0 0 1 0"/></filter></svg>')
    for k, (icone, txt, t) in enumerate((('arrows-right-left', 'Accepter les échanges', 2.8), ('hand-raised', 'Au-delà, me demander', 3.4))):
        y = Y + 190 + k * 66
        il.html(f'<div class="p" data-calque="{txt}" style="left:{X + M}px;top:{y}px;width:{L - 2 * M}px;height:66px;border-top:1px solid #EEEAE5;display:flex;align-items:center;gap:16px">'
                f'{il.carre_flux(icone, 40, VIOLET)}{_t(txt, 20, style="flex:1")}{il.bascule(NON, f"""<span style="display:block;filter:url(#sillage-vert-en-violet)">{OUI}</span>""", t=t)}</div>')
    return il


# ---------------------------------------------------------------------------------------------- 06-A
def avant():
    il = kit.Illu(570, 395, nom='06-A · À 21 h, les messages s’entassent')

    def bulle(x, y, l, angle, qui=None, meta='', texte='', op=1, h=68):
        """Un message resté sans réponse ; sans texte, des lignes grises."""
        if qui is None:
            tete = '<span style="width:42px;height:42px;border-radius:50%;background:var(--da-squelette);flex-shrink:0"></span>'
        else:
            tete = (f'<img alt="" src="pieces/avatars/avatar-{qui}.png" style="width:42px;height:42px;border-radius:50%;object-fit:cover;'
                    'flex-shrink:0;filter:grayscale(1);opacity:.85">')
        if texte:
            corps = f'<span>{_t(meta, 13, "#707070")}{_t(texte, 17, "#333333")}</span>'
        else:
            corps = ('<span style="flex:1"><i class="squelette" style="display:block;width:72%;height:8px"></i>'
                     '<i class="squelette" style="display:block;width:46%;height:8px;margin-top:10px;opacity:.75"></i></span>')
        return (f'<div class="p" style="left:{x}px;top:{y}px;width:{l}px;height:{h}px;transform:rotate({angle}deg);opacity:{op};border-radius:24px 24px 24px 7px;'
                'background:#fff;border:1px solid var(--da-squelette);box-shadow:0 8px 18px rgba(96,65,36,.13);display:flex;align-items:center;gap:12px;padding:0 20px 0 13px">'
                f'{tete}{corps}</div>')

    deja = [bulle(14, 322, 250, -4), bulle(304, 318, 250, 5), bulle(150, 330, 260, 2)]
    tombe = [bulle(326, 258, 226, -7, JEANNE),
             bulle(18, 266, 312, -4, MEHDI, 'Mehdi Benali · hier, 21 h 38', 'Je voudrais renvoyer le tablier'),
             bulle(14, 194, 212, -7),
             bulle(222, 200, 328, 6, HUGO, 'Hugo Martin · 8 h 52', 'Je peux échanger ma chemise ?'),
             bulle(54, 134, 264, -5, CAMILLE, 'Camille Roux · 9 h 12', 'Où est mon plaid ?'),
             bulle(330, 136, 196, -6),
             bulle(128, 62, 304, 4, HUGO, 'Hugo Martin · relance', 'Vous avez vu mon message ?')]
    # chaque message tombe sur le tas ; à l'impact, tout ce qui est dessous s'affaisse de 4 px
    tas = ''.join(deja)
    for k, b in enumerate(tombe):
        t = .3 + k * .5
        tas = (f'<div class="p temps" {_a("deplace", round(t + .24, 2), .3, dy=-4)}>{tas}</div>'
               f'<div class="p temps" {_a("glisse", round(t, 2), .5, dy=-70)}>{b}</div>')
    m = 'linear-gradient(#000 316px,transparent 393px)'
    il.html(f'<div class="p" data-calque="Tas de messages" style="left:0;top:0;width:570px;height:395px;-webkit-mask-image:{m};mask-image:{m}">{tas}</div>')
    return il


# ---------------------------------------------------------------------------------------------- 06-B
def apres():
    il = kit.Illu(570, 395, nom='06-B · À 21 h, tout est réglé')
    L, H, T, E = 518, 108, 68, 11               # bande ; portraits et écart
    X, Y = (570 - L) / 2, 158
    il.piece('feuille-double-contour', X, Y, taille=(L, H), styles={'Contour': 'border-radius:54px', 'Feuille': 'border-radius:49.5px'})
    gx = lambda i: X + 21 + i * (T + E)
    gy = Y + (H - T) / 2
    for i in range(4):                          # les places, visibles seulement avant l'arrivée des visages
        il.html(f'<div class="p creux" style="left:{gx(i) + 2}px;top:{gy + 2}px;width:{T - 4}px;height:{T - 4}px;border-radius:50%"></div>')
    for i, (qui, dx, dy) in enumerate([(CAMILLE, -6, 112), (HUGO, 26, -104), (MEHDI, 4, 118), (JEANNE, 46, -96)]):
        with il.temps('deplace', t=round(.5 + i * .4, 2), d=.8, dx=dx, dy=dy):
            il.html(f'<div class="p" data-calque="Client" style="left:{gx(i)}px;top:{gy}px;width:{T}px;height:{T}px;border-radius:50%;background:#fff;padding:3px;'
                    'box-shadow:0 8px 14px rgba(74,58,41,.14),0 1px 3px rgba(74,58,41,.14)">'
                    f'<img alt="" src="pieces/avatars/avatar-{qui}.png" style="width:100%;height:100%;border-radius:50%;object-fit:cover">'
                    f'<img {_a("sort", round(1.05 + i * .4, 2), .5, dy=0)} alt="" aria-hidden="true" src="pieces/avatars/avatar-{qui}.png" style="position:absolute;left:3px;top:3px;width:{T - 6}px;height:{T - 6}px;'
                    'border-radius:50%;object-fit:cover;filter:grayscale(1);opacity:0"></div>')     # gris comme dans 06-A, la couleur revient en prenant sa place
    x0 = gx(3) + T
    with il.temps('pop', t=2.8, centre=((x0 + X + L) / 2, Y + H / 2)):
        il.html(f'<div class="p" data-calque="Tout est réglé" style="left:{x0}px;top:{Y}px;width:{X + L - x0 - 2}px;height:{H}px;display:flex;align-items:center;justify-content:center">'
                f'{il.tag("Tout est réglé", "bleu-coche", 1.8)}</div>')
    return il


if __name__ == '__main__':
    C = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'captures')
    os.makedirs(C, exist_ok=True)
    for code, f, inst in (('05-B', regler, (.1, 1.2, 1.55, 1.9, 2.5, 4)), ('06-A', avant, (.1, .9, 1.7, 2.5, 3.1, 4.5)), ('06-B', apres, (.1, .9, 1.4, 2, 2.95, 4))):
        il = f()
        il.rendu(os.path.join(C, code + '.png')); il.film(os.path.join(C, code + '-film.png'), inst)
        print(code, il.controle())

"""Matières, typographie et sorties communes aux illustrations Palier."""
from pathlib import Path
import sys

WEB = Path.home() / '.claude/skills/illustrateur/web'
if str(WEB) not in sys.path:
    sys.path.insert(0, str(WEB))
_cache = sys.dont_write_bytecode
try:
    sys.dont_write_bytecode = True  # le dossier du kit reste en lecture seule
    import kit
finally:
    sys.dont_write_bytecode = _cache

BLEU, ORANGE, VERT = '#4FB4F2', '#F0803C', '#22B45E'
GRIS, ENCRE = '#595959', '#1A1A1A'
BORD = 'border:1px solid var(--da-trait);background:white;border-radius:14px;'


def boite(il, classe, x, y, l, h, style='', contenu='', attributs=''):
    il.html(f'<div class="p {classe}" {attributs} style="left:{x}px;top:{y}px;'
            f'width:{l}px;height:{h}px;{style}">{contenu}</div>')


def texte(il, message, x, y, corps, couleur=ENCRE, fort=False, style=''):
    il.texte(message, x, y, style=f'font-size:{corps}px;line-height:{corps+5}px;'
             f'font-weight:{600 if fort else 500};color:{couleur};letter-spacing:-.01em;{style}')


def filet(il, x, y, l):
    boite(il, 'trait', x, y, l, 1, 'opacity:.62')


def etat(il, droite, y, contenu):
    boite(il, '', droite-135, y, 135, 34,
          'display:flex;align-items:center;justify-content:flex-end', contenu)


def joints(il, *positions):
    for x, y in positions:
        il.piece('jointure', x-4, y-4, taille=(8, 8))


def captures(*scenes):
    dossier = Path(__file__).resolve().parent / 'captures'
    dossier.mkdir(exist_ok=True)
    for code, fonction, instants in scenes:
        il = fonction()
        il.rendu(str(dossier / f'{code}.png'))
        il.film(str(dossier / f'{code}-film.png'), instants, colonnes=3)
        print(code, il.controle(hero=code == '02-A'))


def contact(il, droite, y, t):
    avant = il.tag('À contacter', 'gris-point', 1.8)
    apres = il.tag('Prévenu', 'gris-coche', 1.8)
    etat(il, droite, y, il.bascule(avant, apres, t=t, cote='droite'))


def courant(il, chemin, couleur, t=0, epaisseur=2.6, electrique=False, longueur=38):
    """Le kit fait entrer et sortir la lueur hors du fil. Au repos, seul le câble reste."""
    import re
    il.courant(chemin, couleur, 'electrique' if electrique else 'segment', t=t,
               duree=1.9, boucle=False, epaisseur=epaisseur, longueur=longueur)
    il.calques[-1] = re.sub(r'stroke-dashoffset="[^"]+"', 'stroke-dashoffset="110"', il.calques[-1])

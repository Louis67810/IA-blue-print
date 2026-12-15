"""Aides communes à 03-B et 03-D : textes, tags en flux, câbles à segment actif."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

ICI = os.path.dirname(os.path.abspath(__file__))


def t(texte, taille, couleur='#1A1A1A', style=''):
    return (f'<span class="t" style="display:block;font-size:{taille}px;line-height:{round(taille * 1.25)}px;letter-spacing:-.02em;'
            f'color:{couleur};white-space:nowrap;{style}">{texte}</span>')


def boite(x, y, w, h, style='', contenu='', classe='', nom=''):
    return f'<div class="p {classe}" data-calque="{nom}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{contenu}</div>'


def tag(il, slug, texte, zoom=1.8):
    """Tag de la banque, agrandi en entier (R43), en flux."""
    return f'<div style="zoom:{zoom};flex-shrink:0;width:max-content">{il._flux(slug, {"60+": texte})}</div>'


def visage(n, taille):
    return (f'<img alt="" src="pieces/avatars/avatar-{n}.png" style="display:block;flex-shrink:0;width:{taille}px;height:{taille}px;'
            'border-radius:50%;object-fit:cover">')


def cable(il, d, actif=None, couleur='#53B6F2'):
    """Tracé arrondi sable (R42) et, par-dessus, un segment en dégradé qui s'efface aux deux bouts.
    actif = (x1, y1, x2, y2) : l'axe du dégradé, en px de l'illustration."""
    il.n += 1
    g = f'cable-{il.n}'
    s = ''
    if actif:
        x1, y1, x2, y2 = actif
        s = (f'<defs><linearGradient id="{g}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
             f'<stop offset="0" stop-color="{couleur}" stop-opacity="0"/><stop offset=".5" stop-color="{couleur}"/>'
             f'<stop offset="1" stop-color="{couleur}" stop-opacity="0"/></linearGradient></defs>'
             f'<path d="{d}" fill="none" stroke="url(#{g})" stroke-width="2"/>')
    il.html(f'<svg class="p" data-calque="Câble" style="left:0;top:0;overflow:visible" width="{il.w}" height="{il.h}">'
            f'<path d="{d}" fill="none" stroke="#CECBCA" stroke-width="1.2"/>{s}</svg>')


def sortir(il, nom):
    il.ecrire(os.path.join(ICI, nom + '.html'), fond_page='transparent')
    il.rendu(os.path.join(ICI, nom + '.png'))
    print(nom, il.controle())

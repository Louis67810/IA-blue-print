"""Petits outils communs à 02-A et 04-A : un seul avatar repris de la rangée de la banque, une boîte libre."""
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

CENTRES = [21, 71, 121, 170.8]   # centres des 4 portraits dans « avatars-photo-fond-couleur » (192 × 42)

def avatar(n, t):
    """Portrait n de la pièce avatars-photo-fond-couleur, rogné au rond, en flux."""
    k = t / 38.4
    return (f'<span style="display:block;position:relative;overflow:hidden;flex-shrink:0;width:{t}px;height:{t}px;border-radius:50%">'
            f'<img alt="" src="pieces/avatars-photo-fond-couleur.png" style="position:absolute;left:{t/2-CENTRES[n]*k:.1f}px;'
            f'top:{t/2-20.8*k:.1f}px;width:{192*k:.1f}px;height:{42*k:.1f}px;max-width:none"></span>')

def boite(x, y, w, h, style='', contenu='', classe='', nom=''):
    return f'<div class="p {classe}" data-calque="{nom}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{contenu}</div>'

def t(texte, taille, couleur='#1A1A1A', style=''):
    return (f'<span class="t" style="display:block;font-size:{taille}px;line-height:{round(taille*1.25)}px;letter-spacing:-.02em;'
            f'color:{couleur};white-space:nowrap;{style}">{texte}</span>')

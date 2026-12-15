# Aides communes 03-A / 03-C : tags à la taille de leur carte, avatars photo de la banque.
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

ICI = os.path.dirname(os.path.abspath(__file__))


def tag(il, slug, texte, zoom=1.8):
    """Tag de la banque, agrandi en entier (R43), à poser dans le flux d'une carte."""
    return f'<div style="zoom:{zoom};flex-shrink:0">{il._flux(slug, {"60+": texte})}</div>'


def avatar(k, taille):
    """Un des 4 visages de « avatars-photo-fond-couleur » (0 violet, 1 orange, 2 bleu canard, 3 jaune)."""
    z = taille / 42
    return (f'<div style="width:{taille}px;height:{taille}px;border-radius:50%;overflow:hidden;position:relative;flex-shrink:0">'
            f'<img alt="" src="pieces/avatars-photo-fond-couleur.svg" style="position:absolute;left:{-50 * k * z}px;top:0;'
            f'width:{192 * z}px;height:{42 * z}px;max-width:none"></div>')

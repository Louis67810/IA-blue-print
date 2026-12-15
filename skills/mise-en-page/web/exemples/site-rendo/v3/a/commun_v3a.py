# Aides communes 03-A / 03-C (v3) : le kit et les tags à la taille de leur carte.
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

ICI = os.path.dirname(os.path.abspath(__file__))


def tag(il, slug, texte, zoom=1.8):
    """Tag de la banque, agrandi en entier (R43), à poser dans le flux d'une carte."""
    return f'<div style="zoom:{zoom};flex-shrink:0">{il._flux(slug, {"60+": texte})}</div>'


def livrer(il, code):
    il.ecrire(os.path.join(ICI, f'illu_{code}.html'))
    il.rendu(os.path.join(ICI, f'illu_{code}.png'))
    print(code, il.controle())

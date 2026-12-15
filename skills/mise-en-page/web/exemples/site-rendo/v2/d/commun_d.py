# Aides communes 03-B / 03-D / 03-C-tel.
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

ICI = os.path.dirname(os.path.abspath(__file__))


def tag(il, slug, texte, zoom=1.8):
    """Tag de la banque, agrandi en entier (R43), à poser dans le flux d'une carte."""
    return f'<div style="zoom:{zoom};flex-shrink:0;width:max-content">{il._flux(slug, {"60+": texte})}</div>'


def sortir(il, nom):
    il.ecrire(os.path.join(ICI, nom + '.html'))
    il.rendu(os.path.join(ICI, nom + '.png'))
    print(nom, il.controle())

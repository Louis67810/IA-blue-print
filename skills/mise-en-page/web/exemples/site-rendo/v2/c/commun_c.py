"""Commun à 05-A et 05-B : les quatre mêmes patients, en gris dans l'avant, en couleur dans l'après."""
import base64, os, re, sys
WEB = os.path.expanduser('~/.claude/skills/illustrateur/web')
sys.path.insert(0, WEB); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
# avatar-N.png : les 4 portraits de la pièce « avatars-photo-fond-couleur », détourés un par un (x4)
PATIENTS = ['M. Perrin', 'M. Garnier', 'Mme Lenoir', 'Mme Roux']

def portrait(i, t, style=''):
    d = base64.b64encode(open(os.path.join(ICI, f'avatar-{i}.png'), 'rb').read()).decode()
    return f'<img alt="" src="data:image/png;base64,{d}" style="width:{t}px;height:{t}px;border-radius:50%;flex-shrink:0;{style}">'

def hero(nom, t, couleur='#333333'):
    s = open(os.path.join(kit.HERO, nom + '.svg'), encoding='utf8').read().replace('currentColor', couleur)
    return re.sub(r'<svg ', f'<svg width="{t}" height="{t}" style="display:block" ', s, count=1)

# Pièces communes du lot 1 (bento 03) : icônes en pastille, avatars de patients, pièce « Rendo », bloc de rendez-vous.
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit

def icone(il, x, y, nom, couleur='#333333', taille=16, op=1):
    """Icône Heroicons outline posée seule (dans une pastille déjà posée)."""
    svg = kit.Illu(taille, taille).icone(nom, 0, 0, taille, couleur).calques[-1]
    il.html(f'<div class="p" style="left:{x}px;top:{y}px;width:{taille}px;height:{taille}px;opacity:{op}">{svg}</div>')

def pastille(il, x, y, nom, op=1, taille=32):
    """Pastille plate grise (pastille-icone-vide) + icône au trait grise : détail d'interface (R31)."""
    k = taille / 32
    il.piece('pastille-icone-vide', x, y, echelle=k if k != 1 else None, opacite=op)
    t = round(16 * k)
    icone(il, x + (taille - t) / 2, y + (taille - t) / 2, nom, '#333333', t, op)

# avatars-photo-fond-couleur : 4 visages de 42 px espacés de 50 px (0 homme violet, 1 homme orange, 2 femme bleu canard, 3 femme jaune)
def avatar(il, k, x, y, taille=42, op=1):
    s = kit.Illu(42, 42)
    s.piece('avatars-photo-fond-couleur', -k * 50, 0)
    sc = taille / 42
    il.html(f'<div class="p" style="left:{x}px;top:{y}px;width:42px;height:42px;overflow:hidden;border-radius:50%;'
            f'transform-origin:0 0;transform:scale({sc});opacity:{op}">' + s.fragment() + '</div>')

def rendo(il, x, y, taille=56, op=None):
    """La pièce « Rendo » du vocabulaire commun : pastille de marque bleue du système."""
    il.piece('pastille-de-marque', x, y, echelle=taille / 56 if taille != 56 else None, opacite=op)

def rdv(il, x, y, l, h, heure, prenom, seance, op=1, cls='rangee', extra=''):
    """Bloc de rendez-vous du vocabulaire commun : heure + prénom + type de séance."""
    il.html(f'<div class="p {cls}" style="left:{x}px;top:{y}px;width:{l}px;height:{h}px;opacity:{op};{extra}"></div>')
    il.texte(heure + ' · ' + seance, x + 18, y + 14, role='secondaire', style=f'font-size:17px;opacity:{op}')
    il.texte(prenom, x + 18, y + 40, role='titre-ligne', style=f'font-size:21px;font-weight:600;opacity:{op}')

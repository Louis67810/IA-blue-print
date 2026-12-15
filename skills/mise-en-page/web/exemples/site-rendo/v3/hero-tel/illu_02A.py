"""02-A téléphone · Hero : à la sortie de séance, le téléphone montre que tout est déjà réglé. 946 × 440, sans fond."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit

il = kit.Illu(946, 440, nom='02-A · Tout est réglé')

L, ECART = 302, 20                               # 3 téléphones + 2 écarts = 946, soit les 10 colonnes
NB = '\u00a0'


def ligne(n, nom, demande, etat, premiere=False):
    tag = f'<div style="zoom:1.45;flex-shrink:0">{il._flux("tag-bleu-coche", {"60+": etat})}</div>'
    trait = '' if premiere else 'border-top:1px solid var(--da-squelette);'
    return (f'<div style="display:flex;align-items:center;gap:12px;height:70px;{trait}">'
            f'<img alt="" src="pieces/avatars/avatar-{n}.png" style="width:42px;height:42px;border-radius:50%;object-fit:cover;flex-shrink:0">'
            f'<div style="flex:1;min-width:0;white-space:nowrap"><div class="t" style="font-size:16px;line-height:20px;color:#1A1A1A">{nom}</div>'
            f'<div class="t" style="font-size:14px;line-height:19px;color:#707070">{demande.replace(" ", NB)}</div></div>{tag}</div>')


ecran = ('<div style="padding:16px 4px 0">'
         '<div class="t" style="font-size:20px;line-height:26px;font-weight:600;letter-spacing:-.02em;color:#1A1A1A">Tout est réglé</div>'
         f'<div class="t" style="font-size:15px;line-height:21px;color:#707070">Pendant votre séance de 10{NB}h</div></div>'
         '<div style="margin:10px 4px 0">'
         + ligne(2, 'Claire', 'Appel, 10 h 12', 'Posé', True)
         + ligne(0, 'Hugo', 'SMS, 10 h 26', 'Déplacé')
         + ligne(3, 'Léa', 'Appel, 10 h 41', 'Confirmé')
         + ligne(1, 'Julien', 'Appel, 10 h 53', 'Posé') + '</div>')

il.iphone((946 - L) / 2, 0, largeur=L, hauteur=440, heure='11:02', contenu=ecran, voisins=True, ecart=ECART)

if __name__ == '__main__':
    il.ecrire(os.path.join(ICI, 'illu_02A.html'), fond_page='transparent')
    il.rendu(os.path.join(ICI, 'illu_02A.png'))
    print(il.controle(hero=True))

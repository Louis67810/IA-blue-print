# 03-A · « Il répond à chaque appel » · réf. figma-20-01 (trois cartes empilées, celle du milieu sortie)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun_b import kit, tag, ICI

il = kit.Illu(569, 597, nom='03-A · Chaque appel finit par un créneau')


def voisine(y, l, h, titre, quand, op, contenu, couleur, fondu=''):
    """Carte voisine : plus étroite, plus pâle, en partie sous la carte du milieu."""
    x = (569 - l) / 2
    il.html(f'<div class="p" style="left:{x}px;top:{y}px;width:{l}px;height:{h}px;opacity:{op};{fondu}">'
            f'<div class="p rangee" style="inset:0;border-radius:18px"></div>'
            f'<div class="p" style="inset:0;padding:0 22px 0 78px;display:flex;align-items:center;justify-content:space-between">'
            f'<span class="t" style="font-size:20px;line-height:26px">{titre}</span>{tag(il, "tag-gris-coche", quand)}</div></div>')
    il.rond(contenu, x + 20, y + (h - 42) / 2, 42, couleur, opacite=op)


HAUT = '-webkit-mask-image:linear-gradient(transparent 5%,#000 95%);mask-image:linear-gradient(transparent 5%,#000 95%);'
BAS = '-webkit-mask-image:linear-gradient(#000 5%,transparent 95%);mask-image:linear-gradient(#000 5%,transparent 95%);'

# les extrémités : la pile continue
il.html(f'<div class="p rangee" style="left:124px;top:26px;width:321px;height:66px;border-radius:18px;opacity:.6;{HAUT}"></div>')
il.html(f'<div class="p rangee" style="left:124px;top:505px;width:321px;height:66px;border-radius:18px;opacity:.6;{BAS}"></div>')
voisine(106, 401, 84, 'Message d’Inès', 'Vendredi, 9 h', .88, 'whatsapp', '#333333')
voisine(407, 401, 84, 'Appel de Marc', 'Mercredi, 11 h', .88, 'phone', '#F0803C')

# la carte du milieu : l'appel de Julien
X, Y, L, HH = 34, 186, 501, 225
il.piece('feuille-double-contour', X, Y, taille=(L, HH))
il.tuile('phone', X + 30, Y + 30, 64, '#F0803C')
il.texte('Appel de Julien', X + 116, Y + 32, style='font-size:27px;line-height:34px;font-weight:600;letter-spacing:-.02em')
il.texte('Répondu pendant votre séance', X + 116, Y + 68, style='font-size:19px;line-height:26px;color:#707070')
ondes = [10, 18, 28, 14, 34, 22, 12, 26, 36, 18, 10, 24, 32, 16, 22, 34, 12]
barres = ''.join(f'<i style="width:4px;height:{o}px;border-radius:2px;background:#E1975E"></i>' for o in ondes)
il.html(f'<div class="p" style="left:{X + 30}px;top:{Y + 128}px;width:{L - 60}px;height:62px;display:flex;align-items:center;gap:18px">'
        f'<div style="flex:1;height:62px;border-radius:31px;background:#F6E6D6;display:flex;align-items:center;justify-content:space-between;padding:0 24px">{barres}</div>'
        f'{tag(il, "tag-bleu-coche", "Jeudi, 17 h", 2.5)}</div>')

if __name__ == '__main__':
    il.ecrire(os.path.join(ICI, 'illu_03A.html'))
    il.rendu(os.path.join(ICI, 'illu_03A.png'))
    print(il.controle())

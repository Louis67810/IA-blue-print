# 03-A · « Il répond à chaque appel » · réf. figma-20-01 (trois cartes empilées, celle du milieu sortie) · accent orange
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun_v3a import kit, tag, livrer

il = kit.Illu(569, 597, nom='03-A · Chaque appel finit par un créneau')

ORANGE, VOIX, PECHE = '#F0803C', '#E1975E', '#F6E6D6'   # icônes ; onde et son fond (valeurs du « oui » couleurs-orange-seul)
X, Y, L, HH = 34, 182, 501, 233            # carte du milieu
LV, HV = 421, 100                          # cartes voisines


def voisine(y, icone, titre, quand):
    """Carte voisine : plus étroite, plus pâle, glissée sous la carte du milieu."""
    il.html(f'<div class="p rangee" style="left:{(569 - LV) / 2}px;top:{y}px;width:{LV}px;height:{HV}px;border-radius:18px;opacity:.9;'
            f'padding:0 22px;display:flex;align-items:center;gap:16px">{il.carre_flux(icone, 44, ORANGE)}'
            f'<span class="t" style="flex:1;font-size:20px;line-height:26px">{titre}</span>{tag(il, "tag-gris-coche", quand)}</div>')


voisine(Y - HV + 4, 'chat-bubble-left-right', 'Message d’Inès', 'Vendredi, 9 h')
voisine(Y + HH - 4, 'phone', 'Appel de Marc', 'Mercredi, 11 h')

# la carte du milieu : l'appel de Julien. Une seule famille d'orange (icônes et voix), les créneaux en gris.
il.piece('feuille-double-contour', X, Y, taille=(L, HH))
il.carre('phone', X + 30, Y + 32, 60, ORANGE)
il.texte('Appel de Julien', X + 110, Y + 31, style='font-size:27px;line-height:34px;font-weight:600;letter-spacing:-.02em')
il.texte('Répondu pendant votre séance', X + 110, Y + 67, style='font-size:19px;line-height:26px;color:#707070')
ondes = [10, 18, 28, 14, 34, 22, 12, 26, 36, 18, 10, 24, 32, 16, 22, 34, 12]
barres = ''.join(f'<i style="width:4px;height:{o}px;border-radius:2px;background:{VOIX}"></i>' for o in ondes)
il.html(f'<div class="p" style="left:{X + 30}px;top:{Y + HH - 30 - 66}px;width:{L - 60}px;height:66px;display:flex;align-items:center;gap:18px">'
        f'<div style="flex:1;height:66px;border-radius:33px;background:{PECHE};display:flex;align-items:center;justify-content:space-between;padding:0 24px">{barres}</div>'
        f'{tag(il, "tag-gris-coche", "Jeudi, 17 h", 2.5)}</div>')

if __name__ == '__main__':
    livrer(il, '03A')

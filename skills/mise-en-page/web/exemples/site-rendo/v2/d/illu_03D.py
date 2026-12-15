# 03-D · « Les trous se remplissent » · réf. figma-30-04 (une carte, cinq colonnes, un repère au-dessus de chacune)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun_d import kit, tag, sortir

il = kit.Illu(569, 597, nom='03-D · La place de 14 h est reprise')

X, Y, L, H = 30, 122, 509, 370      # la journée
HC, YC = 272, Y + 74                # colonnes
PETIT, GRAND, E = 66, 161, 10

il.piece('feuille-double-contour', X, Y, taille=(L, H))
x = X + 22
for heure, c in (('11 h', '#E1975E'), ('13 h', '#A67FDB'), (None, None), ('15 h', '#E1975E'), ('16 h', '#6DBB8A')):
    if heure:
        il.texte(heure, x, Y + 28, largeur=PETIT, style='font-size:20px;line-height:26px;color:#707070;text-align:center')
        il.html(f'<div class="p" style="left:{x}px;top:{YC}px;width:{PETIT}px;height:{HC}px;border-radius:14px;background:#F3F0ED">'
                f'<div class="p" style="left:14px;right:14px;top:14px;height:5px;border-radius:3px;background:{c}"></div>'
                f'<div class="p" style="left:14px;width:38px;top:34px;height:9px;border-radius:5px;background:#DDD6CE"></div>'
                f'<div class="p" style="left:14px;width:30px;top:52px;height:9px;border-radius:5px;background:#E6E0D9"></div></div>')
        x += PETIT + E
    else:
        xt = x
        x += GRAND + E

# le trou de 14 h : l'empreinte de la séance annulée
il.html(f'<div class="p creux" style="left:{xt}px;top:{YC}px;width:{GRAND}px;height:{HC}px;border-radius:16px;background:#E9E3DC;'
        f'display:flex;align-items:flex-end;justify-content:center;padding-bottom:20px">{tag(il, "tag-gris-texte", "Annulée", 1.8)}</div>')
# Léa s'y glisse
YL, HL = 44, 290
il.html(f'<div class="p carte" style="left:{xt + 6}px;top:{YL}px;width:{GRAND - 12}px;height:{HL}px;border-radius:16px;padding:24px 0 22px;'
        f'display:flex;flex-direction:column;align-items:center;text-align:center">'
        f'<span class="t" style="font-size:40px;line-height:46px;font-weight:600;letter-spacing:-.03em">14 h</span>'
        f'<span class="t" style="margin-top:auto;font-size:27px;line-height:34px;letter-spacing:-.02em">Léa</span>'
        f'<span class="t" style="margin:4px 0 18px;font-size:18px;line-height:24px;color:#707070">attendait<br>une place</span>'
        f'{tag(il, "tag-bleu-coche", "Reprise", 1.9)}</div>')

if __name__ == '__main__':
    sortir(il, 'illu_03D')

# 03-B · « Déplacer sans aller-retour » · réf. figma-30-05 (un objet décollé de son empreinte, la traînée entre les deux)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun_d import kit, tag, sortir

il = kit.Illu(569, 597, nom='03-B · Le rendez-vous a changé de place')

L, H, R = 366, 212, 24
X0, Y0 = 48, 320            # l'ancienne place
X1, Y1 = 155, 48            # la nouvelle

# 1. l'ancienne place : une empreinte en creux, vide
il.html(f'<div class="p creux" style="left:{X0}px;top:{Y0}px;width:{L}px;height:{H}px;border-radius:{R}px;background:#EFEBE7"></div>')

# 2. la traînée : le même contour, de l'ancienne place à la nouvelle
N = 5
for i in range(1, N):
    k = i / N
    il.html(f'<div class="p" style="left:{X0 + (X1 - X0) * k:.1f}px;top:{Y0 + (Y1 - Y0) * k:.1f}px;width:{L}px;height:{H}px;border-radius:{R}px;'
            f'background:rgba(255,255,255,{.10 + .38 * k:.2f});border:1px solid rgba(206,203,202,{.45 + .5 * k:.2f})"></div>')
il.texte('Jeudi, 11 h', X0 + 30, Y0 + H - 43, style='font-size:24px;line-height:30px;letter-spacing:-.02em;color:#707070')

# 3. le rendez-vous, à sa nouvelle place
il.html(f'<div class="p carte" style="left:{X1}px;top:{Y1}px;width:{L}px;height:{H}px;border-radius:{R}px"></div>')
il.html(f'<div class="p" style="left:{X1 + 28}px;top:{Y1 + 30}px;width:6px;height:{H - 60}px;border-radius:3px;background:#E1975E"></div>')
il.html(f'<div class="p" style="left:{X1 + 56}px;top:{Y1 + 26}px;width:{L - 80}px">'
        f'<p class="t" style="font-size:22px;line-height:28px;color:#707070">Séance de Camille</p>'
        f'<p class="t" style="margin-top:4px;font-size:42px;line-height:50px;font-weight:600;letter-spacing:-.03em;white-space:nowrap">Vendredi, 16 h</p>'
        f'<div style="margin-top:20px">{tag(il, "tag-bleu-coche", "Déplacée", 2.1)}</div></div>')

if __name__ == '__main__':
    sortir(il, 'illu_03B')

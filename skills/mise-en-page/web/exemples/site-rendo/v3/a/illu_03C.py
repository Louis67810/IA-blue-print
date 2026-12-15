# 03-C · « Les rappels partent seuls » · réf. figma-26-02 (trois visages reliés à une seule pièce) · accent violet
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun_v3a import kit, tag, livrer

il = kit.Illu(569, 597, nom='03-C · La veille, chaque patient est prévenu')

VIOLET = '#9747FF'
CX = (102, 284.5, 467)                 # axes des trois patients
BAS_V, TAGS = 178, 219                 # bas commun des visages, haut commun des tags
BARRE, CARTE = 296, 350                # barre du lien, haut de la carte
HT_C, HT_M = 18 * 1.8, 18 * 2          # hauteur des tags (côtés, milieu)

# 1. liens, tout au fond : un seul tracé arrondi, puis le segment actif sur la branche de Paul
a, m, b = CX
il.html(f'<svg class="p" width="569" height="597" viewBox="0 0 569 597" style="left:0;top:0;overflow:visible">'
        f'<path d="M{a} {TAGS + HT_C + 4}V{BARRE - 14}A14 14 0 0 0 {a + 14} {BARRE}H{b - 14}A14 14 0 0 0 {b} {BARRE - 14}V{TAGS + HT_C + 4}" fill="none" stroke="#CECBCA"/></svg>')
il.liaison(m, TAGS + HT_M + 4, CARTE - TAGS - HT_M - 4, couleur=VIOLET)
for cx in (a, b):
    il.piece('jointure', cx - 4, TAGS + HT_C)

# 2. les patients de demain : Paul au milieu, plus grand
for cx, k, t, nom, slug, etat, z in (
        (a, 2, 98, 'Claire', 'tag-gris-coche', 'Prévenue', 1.8),
        (m, 1, 130, 'Paul', 'tag-violet-coche', 'Confirmé', 2),
        (b, 3, 98, 'Léa', 'tag-gris-coche', 'Prévenue', 1.8)):
    T = t + 10
    il.html(f'<div class="p" style="left:{cx - T / 2}px;top:{BAS_V - T}px;width:{T}px;height:{T}px;border-radius:50%;padding:5px;background:#fff;box-shadow:var(--ombre-rangee)">'
            f'<img alt="" src="pieces/avatars/avatar-{k}.png" style="width:{t}px;height:{t}px;border-radius:50%;object-fit:cover"></div>')
    il.html(f'<div class="p t" style="left:{cx - 80}px;top:{BAS_V + 7}px;width:160px;text-align:center;font-size:20px;line-height:26px">{nom}</div>')
    il.html(f'<div class="p" style="left:{cx - 90}px;top:{TAGS}px;width:180px;display:flex;justify-content:center">{tag(il, slug, etat, z)}</div>')

# 3. la pile de rappels : un par patient, celui de Paul devant
X, L, HH = 44, 481, 158
for d, dy, op in ((46, 34, .6), (23, 17, .85)):
    il.html(f'<div class="p rangee" style="left:{X + d}px;top:{CARTE + dy}px;width:{L - 2 * d}px;height:{HH}px;border-radius:18px;opacity:{op}"></div>')
il.html(f'<div class="p carte" style="left:{X}px;top:{CARTE}px;width:{L}px;height:{HH}px;border-radius:18px"></div>')
il.carre('bell', X + 28, CARTE + 30, 56, VIOLET)
il.html(f'<div class="p" style="left:{X + 104}px;top:{CARTE + 26}px;width:{L - 132}px">'
        f'<div style="display:flex;justify-content:space-between;font-size:19px;line-height:26px;color:#707070"><span>Cabinet des Lilas</span><span>Mardi, 18 h</span></div>'
        f'<p class="t" style="margin:12px 0 0;font-size:26px;line-height:34px;letter-spacing:-.02em">Bonjour Paul, votre séance<br>est demain à 10&nbsp;h.</p></div>')

if __name__ == '__main__':
    livrer(il, '03C')

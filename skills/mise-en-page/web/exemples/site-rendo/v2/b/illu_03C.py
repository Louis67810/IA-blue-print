# 03-C · « Les rappels partent seuls » · réf. figma-26-02 (trois visages reliés à une seule pièce)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun_b import kit, tag, avatar, ICI

il = kit.Illu(569, 597, nom='03-C · La veille, chaque patient est prévenu')

CX = (102, 284.5, 467)                 # axes des trois patients
BAS_C, BAS_M = 209, 213                # bas des tags (côtés, milieu)
BARRE, CARTE = 276, 336                # barre du lien, haut de la carte

# 1. liens, tout au fond : un seul tracé arrondi, puis le segment actif sur la branche du milieu
a, m, b = CX
il.html(f'<svg class="p" width="569" height="597" viewBox="0 0 569 597" style="left:0;top:0;overflow:visible">'
        f'<path d="M{a} {BAS_C + 4}V{BARRE - 14}A14 14 0 0 0 {a + 14} {BARRE}H{b - 14}A14 14 0 0 0 {b} {BARRE - 14}V{BAS_C + 4}" fill="none" stroke="#CECBCA"/></svg>')
il.liaison(m, BAS_M + 4, CARTE - BAS_M - 4)
for cx in (a, b):
    il.piece('jointure', cx - 4, BAS_C)

# 2. les patients : Paul au milieu, plus grand
for cx, k, t, haut, slug, etat, z in (
        (a, 2, 98, 55, 'tag-gris-coche', 'Prévenue', 1.8),
        (m, 1, 130, 23, 'tag-bleu-coche', 'Confirmé', 2),
        (b, 3, 98, 55, 'tag-gris-coche', 'Prévenue', 1.8)):
    il.html(f'<div class="p" style="left:{cx - 90}px;top:{haut}px;width:180px;display:flex;flex-direction:column;align-items:center">'
            f'<div style="border-radius:50%;padding:5px;background:#fff;box-shadow:var(--ombre-rangee)">{avatar(k, t)}</div>'
            f'<div style="margin-top:14px">{tag(il, slug, etat, z)}</div></div>')

# 3. la pile de rappels : un par patient, celui de Paul devant
X, L, HH = 44, 481, 154
for d, dy, op in ((46, 34, .6), (23, 17, .85)):
    il.html(f'<div class="p rangee" style="left:{X + d}px;top:{CARTE + dy}px;width:{L - 2 * d}px;height:{HH}px;border-radius:18px;opacity:{op}"></div>')
il.html(f'<div class="p carte" style="left:{X}px;top:{CARTE}px;width:{L}px;height:{HH}px;border-radius:18px"></div>')
il.tuile('bell', X + 30, CARTE + 28, 54, '#8B5CF6')
il.html(f'<div class="p" style="left:{X + 104}px;top:{CARTE + 24}px;width:{L - 134}px">'
        f'<div style="display:flex;justify-content:space-between"><span class="t" style="font-size:19px;line-height:26px;color:#707070">Cabinet des Lilas</span>'
        f'<span class="t" style="font-size:19px;line-height:26px;color:#707070">18 h 00</span></div>'
        f'<p class="t" style="margin:10px 0 0;font-size:26px;line-height:34px;letter-spacing:-.02em">Bonjour Paul, votre séance<br>est demain à 9&nbsp;h&nbsp;30.</p></div>')

if __name__ == '__main__':
    il.ecrire(os.path.join(ICI, 'illu_03C.html'))
    il.rendu(os.path.join(ICI, 'illu_03C.png'))
    print(il.controle())

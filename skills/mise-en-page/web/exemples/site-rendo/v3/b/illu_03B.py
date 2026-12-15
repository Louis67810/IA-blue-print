"""03-B · « Déplacer sans aller-retour » : la séance de Hugo a quitté jeudi 11 h, elle est vendredi 16 h. Réf. figma-31-02."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun_v3b import kit, t, boite, tag, visage, cable, sortir

il = kit.Illu(569, 597, nom='03-B · La séance a changé de jour')

JX, JY, JL, JH = 36, 24, 344, 262        # la page de jeudi
VX, VY, VL, VH = 120, 322, 396, 230      # la page de vendredi
HX = 76                                  # début des rendez-vous, après l'heure
RANG, E = 54, 8
CX = 462                                 # descente du câble

yt = JY + 68 + RANG + E + RANG / 2       # milieu de la place de 11 h
cable(il, f'M{JX + JL} {yt}H{CX - 18}Q{CX} {yt} {CX} {yt + 18}V{VY}', (CX, yt - 10, CX, VY), '#4FB4F2')
il.piece('jointure', JX + JL - 4, yt - 4).piece('jointure', CX - 4, VY - 4)


def page(x, y, l, h, jour, n):
    il.piece('feuille-double-contour', x, y, taille=(l, h), nom=f'{jour} {n}')
    il.html(boite(x + 24, y + 20, l - 48, 34, 'display:flex;align-items:baseline;gap:8px',
                  t(jour, 19, '#707070') + t(n, 25), nom=f'{jour} {n}'))


def heure(x, y, h, txt):
    il.html(boite(x + 24, y, 50, h, 'display:flex;align-items:center', t(txt, 18, '#707070'), nom=txt))


def rdv(x, y, l, txt):
    il.html(boite(x + HX, y, l - HX - 18, RANG, 'background:#F3F0ED;border-radius:12px;display:flex;align-items:center;padding-left:18px',
                  t(txt, 18, '#333333'), nom=txt))


page(JX, JY, JL, JH, 'Jeudi', 17)
y = JY + 68
heure(JX, y, RANG, '9&nbsp;h');  rdv(JX, y, JL, 'Jean Colin');  y += RANG + E
heure(JX, y, RANG, '11&nbsp;h')
il.html(boite(JX + HX, y, JL - HX - 18, RANG, 'border-radius:12px;background:#EFEBE7;display:flex;align-items:center;padding-left:18px',
              t('Libre', 18, '#707070'), 'creux', 'Ancienne place'))
y += RANG + E
heure(JX, y, RANG, '12&nbsp;h');  rdv(JX, y, JL, 'Anne Leroy')

page(VX, VY, VL, VH, 'Vendredi', 18)
y, G = VY + 64, 84
heure(VX, y, G, '16&nbsp;h')
il.html(boite(VX + HX, y, VL - HX + 14, G, 'border-radius:18px;display:flex;align-items:center;gap:14px;padding:0 18px 0 16px',
              visage(0, 54) + t('Hugo', 23, style='font-weight:600') + '<i style="flex:1"></i>' + tag(il, 'tag-bleu-coche', 'Déplacé', 1.85), 'carte', 'Séance de Hugo'))
y += G + E
heure(VX, y, RANG, '17&nbsp;h');  rdv(VX, y, VL, 'Nadia Roux')

if __name__ == '__main__':
    sortir(il, 'illu_03B')

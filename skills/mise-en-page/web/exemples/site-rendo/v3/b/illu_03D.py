"""03-D · « Les trous se remplissent » : Léa quitte la liste d'attente et prend la place de 14 h. Réf. figma-26-02."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun_v3b import kit, t, boite, tag, visage, cable, sortir

il = kit.Illu(569, 597, nom='03-D · La place de 14 h est reprise')
M = 284.5                                # axe de l'image
VERT = '#2AC44B'

# 1. ceux qui attendent ; la place de Léa est vide
AY, A, PAS = 66, 76, 124
il.html(boite(0, 26, 569, 24, 'text-align:center', t('Liste d’attente', 18, '#707070'), nom='Liste d’attente'))
FX, FY, FL, FH = 36, 262, 497, 290       # la journée
CY, CL, CH = 216, 178, 258               # la carte de Léa
bas = AY + A
for s in (-1, 1):
    cable(il, f'M{M + s * PAS} {bas}V{bas + 14}Q{M + s * PAS} {bas + 28} {M + s * (PAS - 14)} {bas + 28}H{M + s * 14}Q{M} {bas + 28} {M} {bas + 42}')
cable(il, f'M{M} {bas}V{CY}', (M, bas, M, CY), VERT)
il.piece('jointure', M - 4, CY - 4)
for n, s in ((1, -1), (2, 1)):
    il.avatar(n, M + s * PAS - A / 2, AY, A)
il.html(boite(M - A / 2, AY, A, A, 'border-radius:50%;background:#EFEBE7', classe='creux', nom='La place de Léa dans la liste'))

# 2. la journée : 13 h, 14 h, 15 h
il.piece('feuille-double-contour', FX, FY, taille=(FL, FH), nom='Mardi')
P, GAP = 20, 12
COL = (FL - 2 * P - 2 * GAP - CL - 12) / 2
BY, BH = FY + 64, FH - 64 - P
for x, h, nom in ((FX + P, '13&nbsp;h', 'Tom'), (FX + FL - P - COL, '15&nbsp;h', 'Sarah')):
    il.html(boite(x, FY + 24, COL, 28, 'display:flex;justify-content:center', t(h, 20, '#707070'), nom=h))
    il.html(boite(x, BY, COL, BH, 'background:#F3F0ED;border-radius:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px',
                  t(nom, 20, '#333333') + t('Séance', 17, '#707070'), nom=nom))
xc = M - (CL + 12) / 2
il.html(boite(xc, FY + P, CL + 12, FH - 2 * P, 'background:#E9E3DC;border-radius:18px;display:flex;align-items:flex-end;justify-content:center;padding-bottom:14px',
              tag(il, 'tag-gris-texte', 'Annulée', 1.8), 'creux', 'La place annulée'))

# 3. Léa la prend
il.html(boite(M - CL / 2, CY, CL, CH, 'border-radius:18px;display:flex;flex-direction:column;align-items:center;padding-top:22px',
              visage(3, 84) + t('Léa', 24, style='margin-top:12px;font-weight:600') + t('14&nbsp;h', 20, '#707070', 'margin:2px 0 16px')
              + tag(il, 'tag-vert-coche', 'Reprise', 1.95), 'carte', 'Séance de Léa'))

if __name__ == '__main__':
    sortir(il, 'illu_03D')

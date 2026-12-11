# 04-B · Dépenses · « Chaque euro à sa place » (568 × 398) — référence figma-10-03
# Section 1 : rangées de hub-messages-unifie (rangée sortie en creux 6018:134, rangées bordées 6018:109, petites rangées 6018:102).
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(568, 398, nom='04-B Dépenses')
HUB = 'hub-messages-unifie'
K = 1.15                     # même échelle pour toutes les rangées, comme dans le hub
X0 = 26                      # bord gauche de la rangée sortie ; les autres gardent les retraits du hub
X_MONTANT_FIN, X_BARRE, BARRE_MAX, X_DATE = 346, 360, 130, 502
GRIS_TAG = 'background:#F3F0ED!important'
GRIS_TXT = 'color:#595959!important'

def icone_gris(nom, x, y, t, op=1):
    il.icone(nom, x, y, t, '#333333')
    if op < 1: il.calques[-1] = il.calques[-1].replace('line-height:0', f'line-height:0;opacity:{op}')

def barre(y, montant, op, bleue=False):
    lg = round(BARRE_MAX * montant / 24180)
    coul = ';background:var(--da-bleu)' if bleue else ''
    il.html(f'<div class="p squelette" data-calque="Barre" style="left:{X_BARRE}px;top:{y - 4}px;width:{lg}px;height:8px;opacity:{op}{coul}"></div>')

# 1. Petit en-tête
il.texte('Par an · toutes les équipes', X0 + 6, 50, role='secondaire')

# 2. Rangées 2 à 6 (bordées puis petites, de plus en plus pâles)
rangs = [('6018:109', 22.51, 32.07, 'truck',              'Assurance flotte',  '18 420 €', 18420, '1er sept.', 1.0),
         ('6018:109', 22.51, 32.07, 'printer',            'Location copieurs', '9 360 €',   9360, '14 sept.',  0.9),
         ('6018:109', 22.51, 32.07, 'wrench-screwdriver', 'Maintenance clim',  '4 870 €',   4870, '31 déc.',   0.75),
         ('6018:102', 37.22, 27.06, 'phone',              'Téléphonie',        '3 215 €',   3215, '2 déc.',    0.55),
         ('6018:102', 37.22, 27.06, 'bolt',               'Énergie',           '2 940 €',   2940, '31 déc.',   0.35)]
y = 146
for (cle, dx, h, ico, nom, montant, v, date, op) in rangs:
    noms = {'6018:109': ('6018:111', '6018:116', '6018:117', '6018:118', 8.02, 9.03, 13.37),
            '6018:102': ('6018:104', '6018:106', '6018:107', '6018:108', 6.69, 7.53, 11.14)}[cle]
    ic, tx, tg, tgt, ix, iy, it = noms
    x = X0 + dx * K
    il.bloc(HUB, cle, x, y, echelle=K, opacite=op, textes={tx: nom},
            styles={ic: 'visibility:hidden', tg: 'display:none!important'})
    il.texte(montant, X_MONTANT_FIN - 90, y + h * K / 2 - 8, role='titre-ligne', largeur=90,
             style=f'font-size:13px;text-align:right;color:var(--da-texte);opacity:{op}')
    icone_gris(ico, x + ix * K, y + iy * K, round(it * K), op)
    barre(y + h * K / 2, v, op)
    il.texte(date, X_DATE, y + h * K / 2 - 7, role='secondaire', style=f'opacity:{op}')
    y += h * K + 9

# 3. Rangée sortie (objet central) : la rangée en creux du hub, en tête
ry = 80
il.bloc(HUB, '6018:134', X0, ry, echelle=K, textes={'6018:142': 'Logiciel de paie'},
        styles={'6018:138': 'visibility:hidden', '6018:143': 'display:none!important'})
il.texte('24 180 €', X_MONTANT_FIN - 100, ry + 45.7 * K / 2 - 10, role='titre-ligne', largeur=100,
         style='font-size:16px;font-weight:600;text-align:right')
icone_gris('computer-desktop', X0 + 13.15 * K, ry + 14.43 * K, round(16.1 * K))
barre(ry + 45.7 * K / 2, 24180, 1, bleue=True)
il.texte('1er janv.', X_DATE, ry + 45.7 * K / 2 - 7, role='secondaire')

il.ecrire(os.path.join(ICI, '04-B.html'))
il.rendu(os.path.join(ICI, '04-B.png'))

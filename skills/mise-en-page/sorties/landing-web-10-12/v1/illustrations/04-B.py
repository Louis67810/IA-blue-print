# 04-B · Dépenses · « Chaque euro à sa place » (568 × 398) — référence figma-10-03
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(568, 398, nom='04-B Dépenses')

X_ICO, X_NOM, X_MONTANT_FIN, X_BARRE, X_DATE = 40, 80, 292, 308, 492
BARRE_MAX = 172  # 24 180 € ; les autres proportionnelles

def pastille(x, y, icone, t=28):
    il.piece('pastille-icone-vide', x, y, echelle=t / 32)
    il.icone(icone, x + t / 2 - 8, y + t / 2 - 8, 16, '#333333')

# 1. Petit en-tête
il.texte('Par an · toutes les équipes', 40, 30, role='secondaire')

# 2. Rangées 2 à 6, de plus en plus pâles
rangs = [('truck', 'Assurance flotte', '18 420 €', 18420, '1er sept.', 1.0),
         ('printer', 'Location copieurs', '9 360 €', 9360, '14 sept.', 0.9),
         ('wrench-screwdriver', 'Maintenance clim', '4 870 €', 4870, '31 déc.', 0.75),
         ('phone', 'Téléphonie', '3 215 €', 3215, '2 déc.', 0.55),
         ('bolt', 'Énergie', '2 940 €', 2940, '31 déc.', 0.35)]
for i, (ico, nom, montant, v, date, op) in enumerate(rangs):
    y = 138 + i * 48
    lg = round(BARRE_MAX * v / 24180)
    il.html(f'<div class="p" data-calque="Rangée {nom}" style="left:0;top:{y}px;width:568px;height:28px;opacity:{op}">'
            f'<div class="p" style="left:{X_ICO}px;top:0;width:28px;height:28px;line-height:0"></div></div>')
    il.calques.pop()  # (le conteneur ne sert qu'à documenter ; on pose les pièces une à une avec leur opacité)
    il.piece('pastille-icone-vide', X_ICO + 2, y, echelle=28 / 32, opacite=op)
    il.icone(ico, X_ICO + 8, y + 6, 16, '#333333'); il.calques[-1] = il.calques[-1].replace('line-height:0', f'line-height:0;opacity:{op}')
    il.texte(nom, X_NOM, y + 6, role='titre-ligne', style=f'font-size:13px;opacity:{op}')
    il.texte(montant, X_MONTANT_FIN - 90, y + 6, role='titre-ligne', largeur=90, style=f'font-size:13px;text-align:right;color:var(--da-texte);opacity:{op}')
    il.html(f'<div class="p squelette" data-calque="Barre {nom}" style="left:{X_BARRE}px;top:{y + 10}px;width:{lg}px;height:8px;opacity:{op}"></div>')
    il.texte(date, X_DATE, y + 8, role='secondaire', style=f'opacity:{op}')

# 3. Rangée sortie (objet central) : en relief, barre bleue
ry, rh = 62, 58
il.html(f'<div class="p carte" data-calque="Rangée sortie" style="left:24px;top:{ry}px;width:520px;height:{rh}px;border-radius:14px"></div>')
pastille(X_ICO, ry + 13, 'computer-desktop', 32)
il.texte('Logiciel de paie', X_NOM, ry + 19, role='titre-ligne')
il.texte('24 180 €', X_MONTANT_FIN - 100, ry + 18, role='titre-ligne', largeur=100, style='font-size:16px;font-weight:600;text-align:right')
il.html(f'<div class="p squelette" data-calque="Barre bleue" style="left:{X_BARRE}px;top:{ry + 25}px;width:{BARRE_MAX}px;height:8px;background:var(--da-bleu)"></div>')
il.texte('1er janv.', X_DATE, ry + 22, role='secondaire')

il.ecrire(os.path.join(ICI, '04-B.html'))
il.rendu(os.path.join(ICI, '04-B.png'))

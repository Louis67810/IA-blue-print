"""04-A · L'agenda du cabinet, et Rendo qui y pose un rendez-vous. 569 × 442, case fermée : tout est coupé au bord."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from commun_a import kit, avatar, boite, t

il = kit.Illu(569, 442, nom="04-A · Dans votre agenda")
il.html('<div class="p" data-calque="Case fermée" style="left:0;top:0;width:569px;height:442px;overflow:hidden">')
X, Y = 44, 48
il.piece('feuille-double-contour', X, Y, taille=(640, 520), nom='Agenda du cabinet')
G, COL, H0, PX = X+64, 162, Y+78, 74            # gouttière des heures, colonne, 9 h, px par heure
for k, (j, n) in enumerate([('Mar.', 15), ('Mer.', 16), ('Jeu.', 17)]):
    x = G + k*COL
    il.html(boite(x, Y+5, 1, 520, 'background:#ECE7E1', nom='Colonne'))
    il.html(boite(x+14, Y+22, 120, 34, 'display:flex;align-items:baseline;gap:7px', t(j, 14, '#707070') + t(n, 24), nom=f'{j} {n}'))
for k in range(5):
    y = H0 + k*PX
    il.html(boite(X+5, y, 640, 1, 'background:#ECE7E1', nom='Heure'))
    il.html(boite(X+5, y+7, 48, 18, contenu=t(f'{9+k}\u00a0h', 13, '#707070', 'text-align:right'), nom=f'{9+k} h'))

def rdv(col, h, duree, nom, acte, c, op=1):
    x, y, hh = G + col*COL + 6, H0 + (h-9)*PX + 4, duree*PX - 7
    txt = t(nom, 14, '#333333') + (t(acte, 12, '#707070', 'margin-top:1px') if acte and hh > 40 else '')
    il.html(boite(x, y, COL-11, hh, f'background:#F3F0ED;border-radius:8px;padding:8px 10px 0 16px;overflow:hidden;opacity:{op}',
                  f'<i style="position:absolute;left:6px;top:8px;bottom:8px;width:3px;border-radius:3px;background:{c}"></i>{txt}', nom=nom))
O, V, G2 = '#E9A15B', '#A98BE0', '#6CBF8B'
rdv(0, 9, 1, 'Paul Girard', 'Séance', O);  rdv(0, 10, 1, 'Nadia Roux', 'Bilan', V);  rdv(0, 12, 1, 'Marc Petit', 'Séance', O)
rdv(1, 9, 1, 'Inès Faure', 'Séance', O);   rdv(1, 12, 1, 'Louise Morin', 'Bilan', V)
rdv(2, 9, 1.5, 'Jean Colin', 'Séance', G2);   rdv(2, 12, 1, 'Anne Leroy', 'Séance', O)

# le rendez-vous que Rendo pose : sort de la grille, à 10 h mercredi
x, y = G + COL - 28, H0 + PX + 6
il.piece('feuille-double-contour', x, y, taille=(226, 92), nom='Nouveau rendez-vous')
il.html(boite(x+20, y, 200, 92, 'display:flex;align-items:center;gap:12px', avatar(2, 46) + '<div>' + t('Claire Morel', 18, style='font-weight:600') + t('10\u00a0h\u00a0·\u00a0Bilan', 14, '#707070', 'margin-top:3px') + '</div>', nom='Claire Morel'))
il.piece('curseur-nomme', x+196, y+76, echelle=1.15, textes={'Hugo': 'Rendo'})
il.html('</div>')

if __name__ == '__main__':
    il.ecrire(os.path.join(ICI, 'illu_04A.html'), fond_page='#F3F0ED'); il.rendu(os.path.join(ICI, 'illu_04A.png'), fond_page='#F3F0ED', marge=0); print(il.controle())

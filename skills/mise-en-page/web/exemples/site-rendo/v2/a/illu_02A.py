"""02-A · Hero : une heure de séance, et Rendo qui règle les demandes dessous. 960 × 440, sans fond."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from commun_a import kit, avatar, boite, t

il = kit.Illu(960, 440, nom='02-A · Pendant votre séance')
X, Y, L, H = 70, 8, 820, 404                     # la feuille d'agenda
C0, PAS = 262, 280                               # 10 h, puis une demi-heure par pas
il.piece('feuille-double-contour', X, Y, taille=(L, H), nom='Agenda du jour')
il.html(boite(X+36, Y+24, 400, 34, contenu=t('Mardi 15 décembre', 26), nom='Date'))

# grille des heures, fondue en bas
fondu = '-webkit-mask-image:linear-gradient(#000 70%,transparent);mask-image:linear-gradient(#000 70%,transparent);'
for k, h in enumerate(['10 h', '10 h 30', '11 h']):
    x = C0 + k*PAS
    il.html(boite(x-50, Y+76, 100, 22, contenu=t(h.replace(' ', '\u00a0'), 17, '#707070', 'text-align:center'), nom=h))
    il.html(boite(x, Y+104, 1, 282, 'background:#E1DCD6;'+fondu, nom='Heure'))

# la séance : l'objet principal, sort de la feuille à gauche
il.piece('feuille-double-contour', 38, 122, taille=(C0+2*PAS-38+6, 116), nom='Séance en cours')
il.piece('avatar-d-agent', 62, 141, echelle=76/56)
il.html(boite(160, 122, 460, 116, 'display:flex;align-items:center', t('Vous êtes en séance', 42, style='font-weight:600;letter-spacing:-.03em'), nom='Séance'))

# maintenant : le trait de l'heure, posé sur la séance (comme dans la référence)
NOW = C0 + 2*187 + 1
il.html(boite(NOW, 100, 1.5, 270, 'background:linear-gradient(transparent,#1A1A1A 12%,#1A1A1A 80%,transparent)', nom='Maintenant'))
il.html(boite(NOW-5.5, 174, 12, 12, 'border-radius:50%;background:#fff;border:1.5px solid #1A1A1A', nom='Maintenant · point'))

# la rangée de Rendo
il.tuile('phone', 102, 283, taille=58, couleur='#F0803C')
il.html(boite(173, 283, 86, 58, 'display:flex;align-items:center', t('Rendo', 23), nom='Rendo'))
for k, (nom, p, tag, etat) in enumerate([('Claire', 2, 'tag-bleu-coche', 'Posé'), ('Hugo', 0, 'tag-bleu-coche', 'Déplacé'), ('Léa', 3, 'tag-gris-en-cours', 'En appel')]):
    x = C0 + 8 + k*187
    il.html(boite(x, 268, 174, 88, 'display:flex;align-items:flex-start;gap:11px;padding:17px 13px',
                  avatar(p, 54) + t(nom, 22, style='margin-top:-1px'), classe='rangee', nom=nom))
    il.piece(tag, x+78, 268+46, echelle=1.5, textes={'60+': etat})

if __name__ == '__main__':
    il.ecrire(os.path.join(ICI, 'illu_02A.html')); il.rendu(os.path.join(ICI, 'illu_02A.png')); print(il.controle(hero=True))

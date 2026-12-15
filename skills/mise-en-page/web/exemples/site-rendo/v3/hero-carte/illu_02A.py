"""02-A carte · Hero : une heure d'agenda, la séance en haut, les demandes réglées dessous. 946 × 440, sans fond."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

NB = '\u00a0'
BLEU = '#4FB4F2'
L, H = 946, 392                      # la carte : 10 colonnes ; l'ombre vit dessous
MG = 36                              # marge intérieure, la même à gauche et à droite
X0, PAS = 229, 227                   # 10 h, puis 20 minutes par colonne ; 11 h tombe à 910 = 946 - 36
G = 8                                # air entre un trait d'heure et ce qui est posé dans la colonne
SY, SH = 78, 68                      # la séance
CY, CH = 162, 194                    # les demandes

def boite(x, y, w, h, style='', contenu='', classe='', nom=''):
    return (f'<div class="p {classe}" data-calque="{nom}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{contenu}</div>')

def t(texte, taille, couleur='#1A1A1A', style=''):
    return (f'<span class="t" style="display:block;font-size:{taille}px;line-height:{round(taille * 1.3)}px;letter-spacing:-.015em;'
            f'color:{couleur};white-space:nowrap;{style}">{texte}</span>')

il = kit.Illu(946, 440, nom='02-A · Une heure de séance')
il.piece('feuille-double-contour', 0, 0, taille=(L, H), nom='Agenda du jour')

# l'heure : une colonne toutes les 20 minutes
il.html(boite(MG, 28, 180, 24, 'display:flex;align-items:center', t(f'Mardi{NB}15 décembre', 18), nom='Date'))
for k, h in enumerate(['10 h', '10 h 20', '10 h 40', '11 h']):
    x = X0 + k * PAS
    il.html(boite(x - 50, 28, 100, 24, 'display:flex;align-items:center;justify-content:center', t(h.replace(' ', NB), 15, '#707070'), nom=h))
    il.html(boite(x, 62, 1, H - 62 - 5, 'background:linear-gradient(#E1DCD6 82%,rgba(225,220,214,0))', nom='Trait d’heure'))

def qui(y, h, nom, role):
    il.html(boite(MG + 52, y, 130, h, 'display:flex;flex-direction:column;justify-content:center', t(nom, 17) + t(role, 15, '#707070'), nom=nom))

# vous : la séance, d'un bout à l'autre de l'heure
il.avatar(1, MG, SY + (SH - 40) / 2, taille=40)
qui(SY, SH, 'Vous', 'En séance')
il.html(boite(X0 + G, SY, 3 * PAS - 2 * G + 1, SH, 'background:var(--da-sable-creux);border-radius:14px;display:flex;align-items:center;padding:0 20px',
              t('Séance de Paul Girard', 17), nom='Séance'))
il.piece('tag-bleu-coche', 746, SY + (SH - 27) / 2, echelle=1.5, textes={'60+': 'Sans interruption'},
         styles={'Frame 2147261316': 'background:#CCEDFA'}, nom='Sans interruption')

# Rendo : pendant ce temps, trois demandes arrivées et réglées
il.carre('calendar-days', MG, CY + (CH - 40) / 2, taille=40, couleur=BLEU)
qui(CY, CH, 'Rendo', 'Tient l’agenda')
DEMANDES = [(2, 'phone', 'Claire Morel', 'Demande un bilan', 'Mercredi, 10 h'),
            (0, 'chat-bubble-left-right', 'Hugo Blanc', 'Déplace sa séance', 'Vendredi, 16 h'),
            (3, 'phone', 'Léa Simon', 'Demande où se garer', 'Répondu')]
for k, (av, ic, nom, veut, regle) in enumerate(DEMANDES):
    x = X0 + k * PAS + G + (k > 0) * .5
    w = PAS - 2 * G + 1
    il.html(boite(x, CY, w, CH, 'border-radius:14px', classe='rangee', nom=f'Demande · {nom}'))
    il.avatar(av, x + 20, CY + 20, taille=48)
    il.carre(ic, x + w - 20 - 32, CY + 28, taille=32, couleur=BLEU)
    il.html(boite(x + 20, CY + 84, w - 40, 46, '', t(nom, 17) + t(veut, 15, '#707070'), nom=nom))
    il.piece('tag-bleu-coche', x + 20, CY + CH - 20 - 27, echelle=1.5, textes={'60+': regle.replace(' ', NB)}, nom=regle)

if __name__ == '__main__':
    il.ecrire(os.path.join(ICI, 'illu_02A.html'))
    il.rendu(os.path.join(ICI, 'illu_02A.png'))
    print(il.controle(hero=True))

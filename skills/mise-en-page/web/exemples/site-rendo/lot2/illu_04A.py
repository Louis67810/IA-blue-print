# 04-A · Mise en route « rien à changer : Rendo écrit dans l'agenda que j'ai déjà »
# Brief : briefs.md (04-A, variante A recommandée) · référence figma-35-02 (fenêtre à onglets, colonnes de cartes)
# Image commune aux 3 onglets (Brancher, Régler, Laisser faire). Pas de logo d'agenda du marché, pas de prénom lisible.
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(569, 442, nom='04-A · Rendo dans votre agenda')

WX, WY, WW, WH = 24, 104, 520, 326          # la fenêtre de l'agenda du cabinet
CT = WY + 44                                 # haut de la zone de contenu (sous la barre)
COLS = [WX + 16 + k * 124 for k in range(4)]  # 4 jours visibles, le 5e coupé à droite
CW = 118

# ---------------------------------------------------------------- 1. le seul lien, tout au fond : Rendo → l'agenda entier
il.liaison(284, 66, WY - 66, sens='v', actif=True)

# ---------------------------------------------------------------- 2. Rendo, en haut (là où la référence a son titre)
il.piece('pastille-de-marque', 256 - 24, 6)   # l'image de la pièce a 24 px de halo à gauche
il.texte('Rendo', 324, 25, role='titre-ligne', style='font-size:13px;color:#595959')

# ---------------------------------------------------------------- 3. la fenêtre : l'agenda que le cabinet a déjà
il.piece('fenetre-de-navigateur', WX, WY, textes={'Onglet': 'Agenda du cabinet'},
         styles={'DA / Appareil / Fenêtre de navigateur': f'height:{WH}px !important'})
# onglets de vue, comme « List · Board · Calendar » de la référence ; la semaine est active (R13)
il.texte('Jour', WX + 22, CT + 16, role='secondaire', style='font-size:12.5px')
il.piece('onglet-actif', WX + 58, CT + 11, textes={'Résumé': 'Semaine'}, styles={'Résumé': 'font-size:11.5px !important;left:7px !important;top:5px !important'})
il.texte('Mois', WX + 142, CT + 16, role='secondaire', style='font-size:12.5px')
il.html(f'<div class="p" style="left:{WX}px;top:{CT + 46}px;width:{WW}px;height:1px;background:#EFEBE7"></div>')

# tout ce qui est dans la fenêtre est coupé par son bord (comme la colonne coupée de la référence)
il.html(f'<div class="p" data-calque="Contenu de l\'agenda" style="left:{WX}px;top:{CT + 47}px;width:{WW}px;'
        f'height:{WY + WH - CT - 47}px;overflow:hidden;border-radius:0 0 14px 14px">')
OX, OY = WX, CT + 47        # origine du conteneur

JOURS = [('Lun.', '14'), ('Mar.', '15'), ('Mer.', '16'), ('Jeu.', '17'), ('Ven.', '18')]
for k, (j, n) in enumerate(JOURS):
    x = WX + 16 + k * 124 - OX
    il.html(f'<div class="p" style="left:{x}px;top:12px;width:{CW}px;height:400px;border-radius:12px;background:#F7F5F3"></div>')
    il.texte(j, x + 12, 22, role='secondaire', style='font-size:11.5px')
    il.texte(n, x + 12, 37, role='titre-ligne', style='font-size:18px')


def rdv(k, y, heure, seance, rendo=False, opacite=1):
    """Bloc de rendez-vous (vocabulaire commun) : heure, type de séance, prénom en squelette (04-A : pas de prénom lisible).
    rendo=True : la petite marque « posé par Rendo », sinon identique à ceux du cabinet."""
    x = WX + 16 + k * 124 - OX + 6
    il.html(f'<div class="p rangee" style="left:{x}px;top:{y}px;width:{CW - 12}px;height:54px;opacity:{opacite}"></div>')
    il.texte(heure, x + 10, y + 8, role='secondaire', style=f'font-size:11px;opacity:{opacite}')
    il.texte(seance, x + 10, y + 22, role='titre-ligne', style=f'font-size:12px;opacity:{opacite}')
    il.html(f'<div class="p squelette" style="left:{x + 10}px;top:{y + 41}px;width:46px;height:5px;opacity:{opacite}"></div>')
    if rendo:
        il.piece('pastille-de-marque', x + CW - 12 - 24 - 7, y + 8, echelle=.29, opacite=opacite)


rdv(0, 70, '9:00', 'Bilan ortho')
rdv(0, 132, '14:30', 'Séance ortho', rendo=True)
rdv(0, 194, '17:00', 'Séance ortho', opacite=.5)
rdv(1, 70, '8:30', 'Séance ortho')
#   (Mar. 10:30 : le rendez-vous qui vient d'être posé, sorti en avant plus bas)
rdv(2, 70, '9:15', 'Séance ortho', rendo=True)
rdv(2, 132, '11:00', 'Bilan ortho')
rdv(3, 70, '10:00', 'Séance ortho')
rdv(3, 132, '15:45', 'Séance ortho', rendo=True)
rdv(3, 194, '18:00', 'Bilan ortho', opacite=.5)
rdv(4, 70, '9:00', 'Séance ortho')
rdv(4, 132, '13:30', 'Séance ortho', rendo=True)
il.html('</div>')

# fondu vers le blanc en bas de la fenêtre (le reste de la semaine)
il.html(f'<div class="p" style="left:{WX + 1}px;top:{WY + WH - 70}px;width:{WW - 2}px;height:69px;'
        'border-radius:0 0 14px 14px;background:linear-gradient(rgba(255,255,255,0),#fff)"></div>')

# ---------------------------------------------------------------- 4. le point focal : le rendez-vous que Rendo vient d'écrire
FX, FY = COLS[1] - 4, CT + 47 + 128
il.piece('feuille-double-contour', FX, FY, taille=(CW + 8, 82))
il.texte('10:30', FX + 16, FY + 13, role='secondaire', style='font-size:11px')
il.texte('Bilan ortho', FX + 16, FY + 27, role='titre-ligne', style='font-size:12.5px')
il.piece('pastille-de-marque', FX + CW + 8 - 34 - 7, FY + 11, echelle=.29)
il.piece('tag-bleu-coche', FX + 14, FY + 51, textes={'60+': 'Posé par Rendo'})

il.ecrire(os.path.join(ICI, 'illu_04A.html'))
il.rendu(os.path.join(ICI, 'illu_04A.png'))
print('ok 04-A')

# 04-C · Équipe · « Un responsable par contrat » (568 × 398) — référence figma-03-04
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(568, 398, nom='04-C Équipe')

def pastille(x, y, icone, t=28):
    il.piece('pastille-icone-vide', x, y, echelle=t / 32)
    il.icone(icone, x + t / 2 - 8, y + t / 2 - 8, 16, '#333333')

def avatar(x, y, initiales, t=24):           # pièce manquante : avatar à initiales (pastille vide + 2 lettres)
    il.piece('pastille-icone-vide', x, y, echelle=t / 32)
    il.texte(initiales, x, y + t / 2 - 6.5, largeur=t, style='font-size:9.5px;text-align:center;color:var(--da-texte)')

HUG = 'width:max-content!important;height:22px!important;padding:5px 9px 5px 4px!important'
def tag(slug, x, y, texte, racine):
    il.piece(slug, x, y, echelle=1.15, textes={'60+': texte}, styles={racine: 'width:max-content!important'})

# 1. Orbites, derrière, débordent des côtés
il.piece('orbites', 284 - 428 * 1.45 / 2, 70, echelle=1.45, opacite=0.4)

# 2. Carte
cx, cy, cw, ch = 114, 50, 340, 298
il.html(f'<div class="p carte" data-calque="Carte Contrats de Marc" style="left:{cx}px;top:{cy}px;width:{cw}px;height:{ch}px"></div>')
# 2a. En-tête
il.texte('Contrats de Marc Dubois', cx + 20, cy + 20, role='titre-ligne')
il.texte('Départ le 31 mars', cx + cw - 20 - 120, cy + 22, role='secondaire', largeur=120, style='text-align:right')
il.html(f'<div class="p trait" data-calque="Séparation" style="left:{cx}px;top:{cy + 52}px;width:{cw}px;height:1px"></div>')

lignes = [('computer-desktop', 'Logiciel de paie', 'SM', 'Sarah', 'tag-bleu-coche', '6264:225'),
          ('wrench-screwdriver', 'Maintenance clim', 'SM', 'Sarah', 'tag-gris-coche', '6264:237'),
          ('printer', 'Location copieurs', 'KB', 'Karim', 'tag-gris-coche', '6264:237')]
for i, (ico, nom, ini, prenom, tg, racine) in enumerate(lignes):
    y = cy + 66 + i * 52
    pastille(cx + 20, y + 8, ico)
    il.texte(nom, cx + 56, y + 14, role='titre-ligne', style='font-size:13px')
    avatar(cx + 172, y + 10, ini)
    il.texte(prenom, cx + 202, y + 15, role='titre-ligne', style='font-size:12px;color:var(--da-texte)')
    tag(tg, cx + cw - 20 - 72, y + 11, 'Transféré', racine)
    if i < 2:
        il.html(f'<div class="p trait" style="left:{cx + 20}px;top:{y + 51}px;width:{cw - 40}px;height:1px;opacity:.5"></div>')

# 2e. Rangée de Marc : en creux, pâle (comme « Archived »)
my = cy + ch - 66
il.html(f'<div class="p creux" data-calque="Rangée Marc" style="left:{cx + 12}px;top:{my}px;width:{cw - 24}px;height:52px;border-radius:12px;opacity:.6"></div>')
avatar(cx + 22, my + 12, 'MD', 28); il.calques[-2] = il.calques[-2].replace('style="left', 'style="opacity:.55;left', 1); il.calques[-1] = il.calques[-1].replace('style="left', 'style="opacity:.55;left', 1)
il.texte('Marc Dubois', cx + 58, my + 18, role='titre-ligne', style='font-size:13px;opacity:.45')
il.piece('tag-gris-texte', cx + cw - 20 - 86, my + 16, echelle=1.15, textes={'60+': 'Compte fermé'},
         styles={'6264:308': 'width:max-content!important'}, opacite=0.55)

il.ecrire(os.path.join(ICI, '04-C.html'))
il.rendu(os.path.join(ICI, '04-C.png'))

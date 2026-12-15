# 02-A · hero Rendo « les demandes se règlent sans moi, je ne donne que mon avis »
# Brief : briefs.md (02-A, variante A recommandée) · référence hero-6359-50 (Brandwise, structure seulement)
# Famille 4, illustration pure, posée sur le décor du hero : AUCUN fond.
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(960, 440, nom='02-A · Rendo, hero')

CX, CY = 480, 274          # centre de Rendo
X0, Y0, W0, H0 = CX - 150, 16, 300, 134   # la carte « Pour vous »
CABLE = 'stroke="#CECBCA" stroke-width="1" fill="none" stroke-linecap="round"'


def trace(d, x, y, w, h):
    """Lien d'un vers plusieurs : un seul tracé vectoriel aux coins arrondis (R42), tout au fond."""
    il.html(f'<div class="p" data-calque="Lien" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;line-height:0">'
            f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow:visible"><path d="{d}" {CABLE}/></svg></div>')


def ouvre(x, y, w, h, rot=0, opacite=1, nom='Groupe'):
    il.html(f'<div class="p" data-calque="{nom}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
            f'transform:rotate({rot}deg);transform-origin:50% 50%;opacity:{opacite}">')


def ferme():
    il.html('</div>')


# ---------------------------------------------------------------- 1. liens, tout au fond
# gauche : trois demandes qui se rejoignent vers Rendo (plusieurs → un)
trace('M0 0H78C85 0 88 3 88 10V64C88 71 91 74 98 74H192 '
      'M0 74H192 '
      'M0 150H78C85 150 88 147 88 140V84C88 77 91 74 98 74',
      260, CY - 74, 194, 152)
# droite : Rendo → rendez-vous posés (un → plusieurs)
trace('M0 74H62 M62 74H72C79 74 82 71 82 64V12C82 5 85 2 92 2H130 '
      'M62 74H130 '
      'M72 74C79 74 82 77 82 84V136C82 143 85 146 92 146H130',
      CX + 30, CY - 74, 132, 150)
# l'orbite discrète autour de Rendo (les anneaux de la référence)
il.piece('orbites', CX - 214, CY - 103, opacite=.5)
# le seul lien actif : Rendo → le praticien (votre avis)
il.liaison(CX, Y0 + H0, CY - 30 - (Y0 + H0), sens='v', actif=True)
il.piece('jointure', CX + 156, CY - 76).piece('jointure', CX + 156, CY - 4).piece('jointure', CX + 156, CY + 68)


# ---------------------------------------------------------------- 2. gauche : les demandes qui arrivent (en vrac)
def demande(x, y, rot, icone, titre, phrase, w=250, opacite=1):
    ouvre(x, y, w, 52, rot, opacite, nom='Demande · ' + titre)
    il.html(f'<div class="p rangee" style="left:0;top:0;width:{w}px;height:52px;border-radius:26px"></div>')
    il.piece('pastille-icone-vide', 10, 10)
    il.icone(icone, 18, 18, 16, '#333333')
    il.texte(titre, 52, 8, role='titre-ligne', style='font-size:13px')
    il.texte(phrase, 52, 27, role='secondaire', style='font-size:11.5px')
    ferme()


demande(-6, 104, -7, 'phone', 'Appel', '', w=150, opacite=.32)                       # demande lointaine, estompée
demande(48, CY - 100, 5, 'phone', 'Appel de Claire', 'Un créneau cette semaine ?')
demande(30, CY - 26, -3, 'chat-bubble-left-ellipsis', 'SMS de Hugo', 'Je peux décaler jeudi ?')
demande(52, CY + 50, 4, 'envelope', 'Message de Mme Petit', 'Je peux reprendre le sport ?')

# ---------------------------------------------------------------- 3. centre : Rendo
il.piece('pastille-de-marque', CX - 28 - 24, CY - 28)   # l'image de la pièce a 24 px de halo à gauche
il.texte('Rendo', CX - 19, CY + 36, role='titre-ligne', style='font-size:13px;color:#595959')


# ---------------------------------------------------------------- 4. droite : les rendez-vous posés (rangés)
def rendez_vous(x, y, jour, heure, prenom, seance, tag, tag_slug='tag-bleu-coche', opacite=1, w=262, tag_x=None):
    """Bloc de rendez-vous commun aux 3 lots : jour + heure | prénom + type de séance | tag d'état."""
    ouvre(x, y, w, 56, 0, opacite, nom=f'Rendez-vous · {prenom}')
    il.html(f'<div class="p rangee" style="left:0;top:0;width:{w}px;height:56px"></div>')
    il.texte(jour, 14, 10, role='secondaire', style='font-size:11px')
    il.texte(heure, 14, 26, role='titre-ligne', style='font-size:14px;font-weight:600')
    il.html('<div class="p" style="left:62px;top:12px;width:1px;height:32px;background:#ECE7E1"></div>')
    if prenom:
        il.texte(prenom, 76, 10, role='titre-ligne', style='font-size:13px')
    else:   # bloc sans prénom lisible : ligne forte squelette
        il.html('<div class="p squelette" style="left:76px;top:14px;width:54px;height:8px;background:#E3DDD6"></div>')
    if seance:
        il.texte(seance, 76, 28, role='secondaire', style='font-size:11.5px')
    else:
        il.html('<div class="p squelette" style="left:76px;top:33px;width:70px;height:6px"></div>')
    if tag:
        il.piece(tag_slug, tag_x or w - 78, 19, textes={'60+': tag})
    ferme()


rendez_vous(CX + 162, CY - 102, 'Mar.', '9:30', 'Claire', 'Séance kiné', 'Posé')
rendez_vous(CX + 162, CY - 28, 'Ven.', '8:45', 'Hugo', 'Séance ostéo', 'Déplacé')
rendez_vous(CX + 162, CY + 46, 'Lun.', '14:00', '', 'Détartrage', 'Rappel envoyé', tag_slug='tag-gris-coche', opacite=.55, tag_x=262 - 112)
rendez_vous(CX + 300, 96, 'Mer.', '11:15', '', '', None, opacite=.25, w=180)          # bloc lointain, coupé

# ---------------------------------------------------------------- 5. en haut : la seule chose qui vous arrive (le seul accent)
il.piece('feuille-double-contour', X0, Y0, taille=(W0, H0))
il.piece('pastille-icone-vide', X0 + 18, Y0 + 18)
il.icone('user', X0 + 26, Y0 + 26, 16, '#333333')
il.texte('Pour vous', X0 + 60, Y0 + 18, role='titre-ligne', style='font-size:14px')
il.texte('Pendant votre séance', X0 + 60, Y0 + 36, role='secondaire', style='font-size:11px')
il.piece('tag-orange-point', X0 + W0 - 100, Y0 + 24, textes={'60+': 'Votre avis'})
il.html(f'<p class="p t t-liste" style="left:{X0 + 20}px;top:{Y0 + 70}px;width:{W0 - 40}px;margin:0;font-size:13px;line-height:19px">'
        'Mme Petit : « Je peux <span class="surligne-sable">reprendre le sport</span> après mon entorse ? »</p>')

if True:
    il.ecrire(os.path.join(ICI, 'illu_02A.html'))
    il.rendu(os.path.join(ICI, 'illu_02A.png'))
    print('ok 02-A')

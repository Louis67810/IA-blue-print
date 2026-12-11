# 04-A · Alertes · « Prévenu avant la date limite » (568 × 398) — référence figma-48-01
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(568, 398, nom='04-A Alertes')

# 1. Téléphone DA, centré, coupé par le bas de la case ; cadre blanc intérieur masqué (R40)
E = 0.8
px, py = 56, 398 - round(442 * E)          # bas de la pièce = bas de la case
il.piece('telephone', px, py, echelle=E, masquer=['6110:505'])
# 1a. Date de l'écran verrouillé
il.texte('Lundi 29 janvier', 0, py + 70, role='secondaire', largeur=568,
         style='text-align:center;font-size:15px;color:var(--da-texte)')

# 2. Deux notifications derrière (pile, comme la référence), pâles
for k, (e, dy, op) in enumerate([(1.22, 26, 0.3), (1.32, 13, 0.5)]):
    il.piece('message-de-canal-borde', 284 - 251.93 * e / 2, 158 + 46.248 * 1.4 - 46.248 * e + dy, echelle=e, opacite=op,
             textes={'Order #5276': 'Abonnement CRM', 'Need help tracking my shipment.': 'Préavis à envoyer avant le 2 mai'},
             masquer=['Frame 2147260757'], styles={'Frame 2147260750': 'display:none!important'})

# 3. Notification (objet central) : débordante, tiers haut
S, ny = 1.4, 158
nx = 284 - 251.93 * S / 2
il.piece('message-de-canal-borde', nx, ny, echelle=S,
         textes={'Order #5276': 'Nettoyage des locaux', 'Need help tracking my shipment.': 'Préavis à envoyer avant le 14 mars'},
         masquer=['Frame 2147260757'])
# logo remplacé par la pastille plate + cloche bleue (seul accent)
lx, ly, lt = nx + 4.868 * S, ny + 6.085 * S, 34.078 * S
il.piece('pastille-icone-vide', lx, ly, echelle=lt / 32)
il.icone('bell', lx + lt / 2 - 12, ly + lt / 2 - 12, 24, '#4FB4F2')
# 3a. heure de la notification
il.texte('maintenant', nx + 251.93 * S - 84, ny + 14, role='secondaire', largeur=70,
         style='text-align:right;font-size:10px')

il.ecrire(os.path.join(ICI, '04-A.html'))
il.rendu(os.path.join(ICI, '04-A.png'))

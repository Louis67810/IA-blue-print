# 04-A · Alertes · « Prévenu avant la date limite » (568 × 398) — référence figma-48-01
# Section 1 : téléphone de telephone-conversation-ia (conversation masquée, R40) + pile de messages de reponse-rapide-chrono.
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(568, 398, nom='04-A Alertes')

# 1. Téléphone DA (illustration telephone-conversation-ia), centré, coupé par le bas ; écran blanc et conversation masqués
E = 0.8
px, py = 284 - 284.5 * E, 398 - 442 * E
il.illustration('telephone-conversation-ia', px, py, echelle=E, masquer=['4001:52158', '4001:52159'])
il.texte('Lundi 29 janvier', 0, py + 60, role='secondaire', largeur=568,
         style='text-align:center;font-size:15px;color:var(--da-texte)')

# 2. Pile de notifications (bloc 6018:300 de reponse-rapide-chrono) : la nouvelle devant, deux pâles derrière (opacités du bloc)
S = 1.85
bx, by = 284 - 182 * S / 2, 132 + 9 * S
il.bloc('reponse-rapide-chrono', '6018:300', bx, by, echelle=S,
        textes={'6018:325': 'Nettoyage des locaux', '6018:326': 'Préavis à envoyer avant le 14 mars',
                '6018:314': 'Abonnement CRM', '6018:315': 'Préavis avant le 2 mai',
                '6018:307': 'Location copieurs', '6018:308': 'Préavis avant le 14 juin'},
        masquer=['6018:317', '6018:310', '6018:303'])
# logos de canaux remplacés : pastille plate + icône Heroicons (cloche bleue devant = seul accent, gris derrière)
for (lx, ly, lt, ico, coul, op) in [(29.6, -3.87, 17.29, 'document-text', '#333333', 0.25),
                                     (20.22, 12.38, 19.94, 'document-text', '#333333', 0.5),
                                     (7.43, 35.86, 24.14, 'bell', '#4FB4F2', 1)]:
    x, y, t = bx + lx * S, by + ly * S, lt * S
    il.piece('pastille-icone-vide', x, y, echelle=t / 32, opacite=op)
    it = round(t * 0.55)
    il.icone(ico, x + (t - it) / 2, y + (t - it) / 2, it, coul)
    if op < 1: il.calques[-1] = il.calques[-1].replace('line-height:0', f'line-height:0;opacity:{op}')

il.ecrire(os.path.join(ICI, '04-A.html'))
il.rendu(os.path.join(ICI, '04-A.png'))

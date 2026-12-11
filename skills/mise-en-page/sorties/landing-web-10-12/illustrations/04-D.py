# 04-D · Décision · « Le temps de renégocier » (568 × 398) — référence figma-55-02
# Section 1 : fenêtre « Document » de document-de-notes (nouvelle offre), curseur Hugo d'exporter-et-partager ;
# pièce document-pli-plat pour le contrat actuel (R24).
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(568, 398, nom='04-D Décision')

# 1. Contrat actuel : document à coin corné, pâle, derrière à gauche
il.piece('document-pli-plat', 44, 104, echelle=1.05, opacite=0.55,
         textes={'Devis': 'Contrat actuel', '2 480,00 €': '4 870,00 €', 'Cuisine Bernard': 'Maintenance clim'})

# 2. Nouvelle offre (objet central) : la fenêtre de notes de la Section 1, devant, chevauche le document
E = 0.97
dx, dy = 220, 26
il.bloc('document-de-notes', 'Document', dx, dy, echelle=E, textes={
    '6019:275': 'Contrats', '6019:279': 'Offre', '6019:282': 'Devis', '6019:283': 'Historique',
    '6019:284': 'Froid Service', '6019:285': 'Nouvelle offre · reçue le 2 mars',
    '6019:291': 'Maintenance clim : 4 120 € par an, contre', '6019:292': '4 870 € pour le contrat actuel.',
    '6019:296': 'Sans reconduction tacite, résiliable à', '6019:297': 'chaque échéance.',
    '6019:303': 'Appeler Froid Service avant le 15 avril,', '6019:304': 'le préavis tombe le 30 avril.',
    }, masquer=['6019:305'])

# 3. Curseur Hugo (bloc d'exporter-et-partager), coin bas droit de la ligne surlignée (R17)
il.bloc('exporter-et-partager', 'Curseur Hugo', dx + 278 * E, dy + 270 * E)

il.ecrire(os.path.join(ICI, '04-D.html'))
il.rendu(os.path.join(ICI, '04-D.png'))

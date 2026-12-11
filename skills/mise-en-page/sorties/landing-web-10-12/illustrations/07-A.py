# 07-A · Registre · « Tous vos contrats, une seule liste »  (569 × 597, pas de fond)  · v2 (11/12)
# Idée (briefs.md) : le registre trié par date de préavis, l'urgent en haut, filtres et recherche.
# v2 : construit sur l'illustration finie de la Section 1 « boite-de-reception-sur-socle » (6002-360) :
#      panneau à cadre double sur socle, câbles fins, fond d'appli flouté. Seuls les textes changent.
# Référence du brief : figma-35-06 (recherche, filtres, rangées icône + titre + ligne d'état).
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(569, 597, nom='07-A · Registre')

ORANGE = 'color:#C8892A!important'
il.illustration('boite-de-reception-sur-socle', 0, 0, textes={
    # recherche et filtre
    '6002:614': 'Rechercher un contrat',
    '6002:664': 'Filtres',
    # rangée 1 (ouverte) : le préavis le plus proche
    '6002:622': 'Location copieurs',
    '6002:623': 'Préavis à envoyer · Locations',
    '6002:624': '14 juin',
    '6002:627': 'Ce trimestre',
    '6002:629': 'Karim',
    # rangée 2 : aussi ce trimestre
    '6002:639': 'Assurance flotte',
    '6002:640': 'Préavis à envoyer · Assurances',
    '6002:641': '30 juin',
    # rangée 3 : plus tard (l'icône « vérifié » de l'original dit : rien à faire pour l'instant)
    '6002:652': 'Maintenance clim',
    '6002:653': 'Préavis à envoyer · Maintenance',
    '6002:654': '30 sept.',
    # pied du panneau
    '6002:659': 'Classés par date de préavis',
}, styles={
    # « High Priority » rouge → « Ce trimestre » en orange (micro-couleur des dates proches, R29/R30)
    '6002:627': ORANGE,
    '6002:626': 'background:rgba(200,137,42,0.2)!important',
    '6002:624': ORANGE, '6002:641': ORANGE,
    '6002:654': 'transform:translateX(-14px)',
})

il.ecrire(os.path.join(ICI, '07-A.html'))
il.rendu(os.path.join(ICI, '07-A.png'))
print('ok')

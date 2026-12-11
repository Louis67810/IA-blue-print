# 03-A · Avant · « Des dates que personne ne voit » (570 × 395, réf. figma-50-01)
# Objet central : le panneau de boîte de réception de la Section 1 (boite-de-reception-sur-socle, bloc 6002:607).
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
S = 'boite-de-reception-sur-socle'
il = kit.Illu(569.5, 395, nom='03-A · Avant')

# 1. La boîte de réception, pâle, qui fond vers le bas (tout à gauche de x 344 : la bande rouge occupe la droite)
fondu = 'mask-image:linear-gradient(to bottom,#000 0,#000 62%,transparent 100%);-webkit-mask-image:linear-gradient(to bottom,#000 0,#000 62%,transparent 100%)'
il.bloc(S, '6002:607', 18, 14, opacite=.88, nom='Boîte de réception',
        textes={'6002:614': 'Rechercher',
                '6002:622': 'Fournisseur énergie · Relance', '6002:623': 'Votre facture de novembre est prête.', '6002:624': '2 j',
                '6002:639': 'Assureur flotte', '6002:640': 'Contrat 2024 en PDF.', '6002:641': '14 mois',
                '6002:652': 'Logiciel de paie · Infos', '6002:653': 'Nouvelles conditions générales.', '6002:654': '3 sem.',
                'High Priority': 'Pièce jointe : facture.pdf'},
        styles={'6002:607': fondu, '6002:627': 'color:var(--da-texte-secondaire) !important'},
        masquer=['6002:629', '6002:630', '6002:655', '6002:656', '6002:659', '6002:618', '6002:635', '6002:645'])
# le compteur, à la place des filtres (en haut à droite, comme le « 531 » de la référence)
il.piece('tag-orange-texte', 244, 36, echelle=1.2, opacite=.88, textes={'60+': '248 non lus'},
         styles={'Frame 2147261321': 'background:var(--da-rouge-pale) !important', 'Description': 'color:var(--da-texte) !important'}, nom='Compteur 248')
# icônes des mails : enveloppe grise, trombone pour le contrat (même pâleur que les autres)
for cy, ic in [(112, 'envelope'), (211, 'paper-clip'), (275, 'envelope')]:
    il.icone(ic, 51, cy - 8, 16, '#333333')

# 2. La facture du renouvellement, nette, devant (objet central de l'instant) + 3. l'alerte, seule touche rouge
il.piece('document-pli-plat', 214, 190, echelle=0.7, textes={'Devis': 'Facture', '2 480,00 €': '18 420,00 €', 'Cuisine Bernard': 'Renouvellement 2027'}, nom='Facture renouvellement')
il.piece('notification-d-alerte', 130, 234, textes={'Fraud Detected': 'Préavis dépassé', 'Cancel Order': 'Date limite : 30 juin'}, nom='Alerte préavis')

il.ecrire(os.path.join(ICI, '03-A.html'))
il.rendu(os.path.join(ICI, '03-A.png'))

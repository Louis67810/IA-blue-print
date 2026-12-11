# 02-A · Hero · « Plus aucun contrat ne se renouvelle sans vous. »  (754 × 612, pas de fond)  · v2 (11/12)
# Idée (briefs.md) : le contrat repéré en haut, pâle ; la carte « Préavis à envoyer avant le 30 juin » dessous,
# avec le montant, la responsable et trois choix.
# v2 : blocs de la Section 1 :
#   - « Fichier pdf » d'exporter-et-partager (6019-186) pour le contrat repéré ;
#   - « Notes » de reunion-enregistree (6019-357), carte à cadre double, pour la carte d'alerte ;
#   - socle (« Group » 6002:601) et câbles fins (6002:592) de boite-de-reception-sur-socle (6002-360).
# Pièces : câble avec segment actif + jointures, tag orange, boutons sable et noir.
# Référence du brief : figma-60-02 (petite carte pâle en haut, grande carte d'action dessous).
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(754, 612, nom='02-A · Hero')
K = 1.45                     # la carte « Notes » (304 × 199) agrandie entière → 441 × 289
CX, CY = 157, 243            # carte d'alerte

# 1. Câbles fins et socle, tout au fond
il.bloc('boite-de-reception-sur-socle', '6002:592', -25, 470, opacite=0.8)
il.bloc('boite-de-reception-sur-socle', '6002:601', 186, CY + 289 - 8, echelle=1.6)

# 2. Câble actif du contrat vers l'alerte, sous les cartes
il.piece('cable-avec-segment-actif', 377, 165)
il.piece('jointure', 373, 161)
il.piece('jointure', 410, 239)

# 3. Contrat repéré : carte « Fichier pdf », pâle, fondu vers le bas (bloc composé à part, ombre comprise)
c = kit.Illu(167, 199)
c.bloc('exporter-et-partager', 'Fichier pdf', 20, 20, textes={'Notes.pdf': 'Flotte_2024.pdf'})
il.html('<div class="p" data-calque="Contrat repéré (pâle, fondu bas)" style="left:293px;top:-14px;width:167px;height:199px;'
        'opacity:.75;-webkit-mask-image:linear-gradient(#000 55%,rgba(0,0,0,.3) 92%);mask-image:linear-gradient(#000 55%,rgba(0,0,0,.3) 92%)">'
        + c.fragment() + '</div>')
il.piece('tag-orange-point', 392, 16, echelle=1.2, textes={'60+': 'Reconduction tacite'})

# 4. Carte d'alerte : carte « Notes » à cadre double
il.bloc('reunion-enregistree', 'Notes', CX, CY, echelle=K, textes={
    'Notes': 'Préavis à envoyer avant le 30 juin',
    'Points clés': 'Assurance flotte · 18 420 € par an',
    'Les équipes veulent des résumés qui séparent': 'Échéance le 1er sept., reconduction tacite',
    'décisions et prochaines étapes.': 'd’un an si rien n’est envoyé.',
    'La précision de la transcription en direct est jugée': 'Responsable : Léa Martin · dates vérifiées',
    'essentielle.': ' ',
}, masquer=['Point clé 3'], styles={'Titre notes': 'font-weight:600!important'})

# 5. Les trois choix, à la place du dernier point
by = CY + round(162 * K)
il.piece('bouton-sable', CX + 30, by, textes={'Join Waitlist': 'Garder'})
il.piece('bouton-sable', CX + 122, by, textes={'Join Waitlist': 'Renégocier'})
il.piece('bouton-noir-chevron', CX + 240, by - 2, textes={'Send message': 'Résilier'})

il.ecrire(os.path.join(ICI, '02-A.html'))
il.rendu(os.path.join(ICI, '02-A.png'))
print('ok')

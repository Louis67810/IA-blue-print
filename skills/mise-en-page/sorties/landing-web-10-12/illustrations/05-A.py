# 05-A · Méthode, étape 01 · « Déposez vos contrats »  (569 × 442, fond sable de la case)  · v2 (11/12)
# Idée (briefs.md) : la pile de PDF reliée à une fiche qui se remplit ; une ligne encore en lecture.
# v2 : blocs de la Section 1 :
#   - « Fichier pdf » d'exporter-et-partager (6019-186) ×3 pour la pile de PDF ;
#   - « Document » de document-de-notes (6019-263) pour la fiche : les surlignages = les champs relevés ;
#   - « Câbles fins » de document-de-notes dessous.
# Pièces : câble avec segment actif + jointures, pilule de statut. Pas de HTML libre (seulement le cadre qui coupe).
# Référence du brief : figma-17-03 (fichier à gauche, lien, fiche à droite coupée par le bord).
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web'))
import kit

ICI = os.path.dirname(os.path.abspath(__file__))
W, H = 569, 442
il = kit.Illu(W, H, nom='05-A · Déposez vos contrats')
f = kit.Illu(W, H, nom='Contenu coupé par le cadre')

# 1. Câbles fins tout au fond, puis le câble actif PDF → fiche (ronds à cheval sur les bords, sous les cartes)
f.bloc('document-de-notes', 'Câbles fins', -40, 352, opacite=0.8)
f.piece('cable-avec-segment-actif', 245, 190, rotation=-90)
f.piece('jointure', 241, 186)
f.piece('jointure', 163, 223)

# 2. Pile de trois PDF (carte « Fichier pdf »), la première nette
f.bloc('exporter-et-partager', 'Fichier pdf', 60, 118, opacite=0.3, textes={'Notes.pdf': 'Devis.pdf'})
f.bloc('exporter-et-partager', 'Fichier pdf', 50, 128, opacite=0.6, textes={'Notes.pdf': 'Bail.pdf'})
f.bloc('exporter-et-partager', 'Fichier pdf', 40, 138, textes={'Notes.pdf': 'Copieurs.pdf'})

# 3. La fiche qui se remplit (fenêtre « Document »), coupée par le bord droit
f.bloc('document-de-notes', 'Document', 245, 36, textes={
    'Notes': 'Contrat',
    'Résumé': 'Fiche',
    'Transcription': 'PDF d’origine',
    'Point hebdo': 'Location copieurs',
    '27 janv. 2026 · 11 h 20': 'Bureau Pro Leasing · 12 pages',
    # champ relevé (surlignage sable)
    'Les participants ont du mal à suivre les actions': 'Fournisseur : Bureau Pro Leasing, 3 copieurs',
    'après les réunions, entre plusieurs outils.': 'en location pour le siège, sur trois ans.',
    'La prise de notes à la main distrait et fait rater des': 'Échéance : 14 sept. 2027, avec reconduction',
    'points clés.': 'tacite.',
    # champ relevé à vérifier (surlignage)
    'Les équipes préfèrent des résumés qui séparent': 'Préavis : 3 mois avant l’échéance, à envoyer',
    'décisions, risques et prochaines étapes.': 'avant le 14 juin 2027, à vérifier.',
    'Chaque action doit être attribuée dès la fin de la': 'Montant annuel :',
    'réunion.': ' ',
}, masquer=['Bouton notes'])

# 4. Lecture en cours, posée en avant comme la carte audio de l'original
f.piece('pilule-de-statut-sans-marque', 268, 352, textes={'Botwise Generating Fast Reply...': 'Tacito lit le montant…'})

il.html(f'<div class="p" data-calque="Contenu (coupé par le cadre)" style="left:0;top:0;width:{W}px;height:{H}px;overflow:hidden">'
        + f.fragment() + '</div>')
il.ecrire(os.path.join(ICI, '05-A.html'))
il.rendu(os.path.join(ICI, '05-A.png'))
print('ok')

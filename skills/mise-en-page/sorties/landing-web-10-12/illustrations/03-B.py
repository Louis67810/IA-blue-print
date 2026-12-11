# 03-B · Après · « Un registre qui prévient à temps » (570 × 395, réf. figma-42-01)
# Objet central : la fenêtre de document-de-notes (bloc « Document ») devenue fiche du contrat ;
# champs et pilule sortie = rangées de hub-messages-unifie (6018:109 bordée, 6018:134 active qui dépasse).
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
DOC, HUB = 'document-de-notes', 'hub-messages-unifie'
il = kit.Illu(569.5, 395, nom='03-B · Après')
X, Y, K = 250, 24, 0.9          # fiche : coin et échelle

# 1. La fiche du contrat
il.bloc(DOC, 'Document', X, Y, echelle=K, nom='Fiche Assurance flotte',
        textes={'6019:275': 'Contrat', '6019:279': 'Note', '6019:282': 'Fiche', '6019:283': 'Documents',
                '6019:284': 'Assurance flotte', '6019:285': '18 420 € par an · tacite reconduction'},
        masquer=['6019:286', '6019:293', '6019:298', '6019:305'])

CACHE = 'visibility:hidden'
def champ(x, y, libelle, valeur, icone, nom, opacite=None, largeur=216, dx=0):
    il.bloc(HUB, '6018:109', x, y, echelle=1.15, opacite=opacite, nom=nom, textes={'Order Queries': libelle},
            styles={'6018:109': f'width:{largeur}px !important', '6018:111': CACHE, '6018:117': CACHE})
    il.icone(icone, x + 12, y + 10.5, 16, '#333333') if icone else None
    if valeur:
        il.piece('tag-gris-texte', x + largeur * 1.15 - 70 + dx, y + 8, echelle=1.15, textes={'60+': valeur}, nom=f'Tag {valeur}')
champ(X + 24, Y + 146, 'Échéance', '1er sept.', 'calendar', 'Champ échéance')
champ(X + 24, Y + 256, 'Date limite de préavis', '30 juin', 'document-text', 'Champ date limite', dx=7)

# 2. La pilule du rappel, sortie de la fiche des deux côtés (point focal)
il.bloc(HUB, '6018:134', 228, Y + 190, echelle=1.25, nom='Pilule rappel',
        textes={'Refund Requests': 'Rappel à Léa · 16 mai'},
        styles={'6018:134': 'width:270px !important', '6018:135': 'width:262.8px !important', '6018:136': 'width:262.8px !important', '6018:138': CACHE, '6018:143': CACHE})
il.icone('bell', 250, Y + 209, 18, '#4FB4F2')
il.piece('tag-gris-en-cours', 488, Y + 208, echelle=1.2, textes={'60+': 'Prévu'}, nom='Tag Prévu')

# 3. Le responsable, sous la fiche, un peu plus pâle
champ(X, 348, 'Léa Martin, responsable', None, None, 'Bande responsable', opacite=.8, largeur=267)
il.piece('pastille-icone-vide', X + 7, 355, echelle=.72, opacite=.8, nom='Avatar LM')
il.texte('LM', X + 7, 361, style='width:23px;text-align:center;font-size:9px;color:var(--da-texte);opacity:.8')

il.ecrire(os.path.join(ICI, '03-B.html'))
il.rendu(os.path.join(ICI, '03-B.png'))

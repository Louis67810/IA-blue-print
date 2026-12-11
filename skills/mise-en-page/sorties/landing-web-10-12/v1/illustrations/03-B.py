# 03-B · Après · « Un registre qui prévient à temps » (570 × 395, réf. figma-42-01)
import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
ICI = os.path.dirname(os.path.abspath(__file__))
il = kit.Illu(569.5, 395, nom='03-B · Après')

# 1. Lien du rappel vers Léa : tout au fond, sous les cartes (la bande bleue occupe x 0–226)
il.piece('cable-avec-segment-actif', 236, 200, echelle=1.8, nom='Câble rappel → Léa')

# 2. La fiche du contrat
il.html('<div class="p carte" data-calque="Fiche Assurance flotte" style="left:262px;top:34px;width:270px;height:270px"></div>')
il.texte('Assurance flotte', 282, 52, role='titre-ligne', style='font-weight:600')
il.html('<div class="p trait" data-calque="Filet" style="left:282px;top:76px;width:230px;height:1px;opacity:.6"></div>')
for y, lab, val, gras in [(88, 'Échéance', '1er sept. · 18 420 € par an', False), (228, 'Date limite de préavis', '30 juin', True)]:
    il.html(f'<div class="p creux" data-calque="Champ {lab}" style="left:282px;top:{y}px;width:230px;height:52px;border-radius:12px"></div>')
    il.texte(lab, 296, y + 9, role='micro', style='color:var(--da-texte-secondaire)')
    il.texte(val, 296, y + 24, role='titre-ligne', style='font-weight:600' if gras else '')

# 3. La pilule du rappel, sortie de la fiche des deux côtés (point focal)
il.piece('pilule-blanche', 214, 159, echelle=1.2, textes={'Prêt à relire · 18:30': 'Rappel à Léa · 16 mai'},
         styles={'Frame 2147237437': 'width:276px !important', 'Frame 2147237438': 'visibility:hidden'}, nom='Pilule rappel')
il.piece('pastille-icone-vide', 219, 164, echelle=1.1, nom='Pastille cloche')
il.icone('bell', 227.5, 172.5, 18, '#4FB4F2')
il.piece('tag-gris-en-cours', 466, 170.5, echelle=1.2, textes={'60+': 'Prévu'}, styles={'Frame 2147261320': 'width:auto !important'}, nom='Tag Prévu')

# 4. Le responsable
il.html('<div class="p rangee" data-calque="Bande responsable" style="left:262px;top:318px;width:270px;height:50px;opacity:.8"></div>')
il.piece('pastille-icone-vide', 274, 327, opacite=.8, nom='Avatar LM')
il.texte('LM', 274, 336, style='width:32px;text-align:center;font-size:11px;color:var(--da-texte);opacity:.8')
il.texte('Léa Martin, responsable', 316, 335, role='secondaire', style='font-size:12px;color:var(--da-texte);opacity:.8')

il.ecrire(os.path.join(ICI, '03-B.html'))
il.rendu(os.path.join(ICI, '03-B.png'))

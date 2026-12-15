# 03-C · « Les rappels partent seuls », sur le téléphone du patient · réf. figma-48-01 · accent violet
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun_v3a import kit, livrer

il = kit.Illu(569, 597, nom='03-C · La veille, le patient a son rappel')
K = 1.12
il.telephone((569 - 385 * K) / 2, 30, hauteur=470, heure='18:00', date='Mardi 15 décembre', echelle=K, deborde=26, fondu=150,
             notification=dict(titre='Cabinet des Lilas', icone='bell', couleur='#9747FF', bas=il.tag('Séance confirmée', 'violet-coche', 1.75),
                               texte='<span style="display:block;font-size:22.5px;line-height:30px;letter-spacing:-.02em;color:#1A1A1A">Bonjour Paul, votre séance<br>est demain à 10&nbsp;h.</span>'))

if __name__ == '__main__':
    livrer(il, '03Ctel')

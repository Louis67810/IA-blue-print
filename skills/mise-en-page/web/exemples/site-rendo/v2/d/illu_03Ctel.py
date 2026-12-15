# 03-C-tel · « Les rappels partent seuls », sur le téléphone du patient · réf. figma-48-01 (la notification déborde du téléphone)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun_d import kit, sortir

il = kit.Illu(569, 597, nom='03-C · Le rappel, côté patient')
K = 1.16
il.telephone((569 - 385 * K) / 2, 22, hauteur=470, heure='18:00', date='Mardi 15 décembre', echelle=K, deborde=26, fondu=150,
             notification=dict(titre='Cabinet des Lilas', texte='<span style="display:block;font-size:22.5px;line-height:30px;letter-spacing:-.02em;color:#1A1A1A">Bonjour Paul, votre séance<br>est demain à 9 h 30.</span>',
                               icone='calendar-days', principal='Je confirme', secondaire='Déplacer'))

if __name__ == '__main__':
    sortir(il, 'illu_03Ctel')

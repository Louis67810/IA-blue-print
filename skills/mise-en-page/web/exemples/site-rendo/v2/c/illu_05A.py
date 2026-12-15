"""05-A · Sans Rendo : les appels manqués s'entassent de travers. Référence : figma-17-04."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun_c import kit, portrait, hero, PATIENTS
il = kit.Illu(570, 395, nom='Une pile d’appels manqués en désordre, à rappeler un par un')
L, H = 318, 62
ICO = {'Appel manqué': 'phone-x-mark', 'Message vocal': 'microphone', 'SMS': 'chat-bubble-left-ellipsis'}

def fiche(x, y, angle, patient=None, quoi='Appel manqué', heure='', opacite=1, alerte=False):
    """Une demande restée sans réponse. patient=None : fiche muette (lignes squelette)."""
    if patient is None:
        corps = ('<span style="width:38px;height:38px;border-radius:50%;background:var(--da-squelette);flex-shrink:0"></span>'
                 '<span style="flex:1"><i class="squelette" style="display:block;width:118px;height:8px"></i>'
                 '<i class="squelette" style="display:block;width:76px;height:6px;margin-top:9px;opacity:.75"></i></span>')
    else:
        corps = (portrait(patient, 38, 'filter:grayscale(1);opacity:.8')
                 + f'<span style="flex:1"><span class="t" style="display:block;font-size:15px;line-height:19px;color:#1A1A1A">{PATIENTS[patient]}</span>'
                 f'<span class="t" style="display:block;font-size:13px;line-height:17px;color:#707070">{quoi} · {heure}</span></span>')
    rouge = '#E5484D' if alerte else '#333333'
    corps += (f'<span style="width:32px;height:32px;border-radius:50%;background:var(--da-sable-creux);display:flex;align-items:center;'
              f'justify-content:center;flex-shrink:0">{hero(ICO[quoi], 16, rouge)}</span>')
    return (f'<div class="p" style="left:{x}px;top:{y}px;width:{L}px;height:{H}px;transform:rotate({angle}deg);opacity:{opacite}">'
            f'<div style="position:absolute;inset:0;border-radius:14px;background:#fff;border:1px solid var(--da-squelette);box-shadow:0 8px 18px rgba(96,65,36,.12);'
            f'display:flex;align-items:center;gap:12px;padding:0 14px 0 12px">{corps}</div></div>')

# du fond vers l'avant : le tas s'élargit vers le bas et sort des deux côtés
F = [fiche(-92, 306, -9, opacite=.75), fiche(348, 300, 11, quoi='SMS', opacite=.75),
     fiche(-70, 226, 8, quoi='Message vocal', opacite=.85), fiche(300, 226, -7, opacite=.85),
     fiche(150, 330, 4, quoi='SMS', opacite=.9),
     fiche(34, 276, -5, 1, 'Message vocal', '14 h 20'),
     fiche(196, 254, 8, 3, 'Appel manqué', '16 h 51'),
     fiche(62, 190, -8, 0, 'SMS', '12 h 03'),
     fiche(128, 118, 6, 2, 'Appel manqué', '17 h 38', alerte=True)]
il.html('<div class="p" data-calque="Tas d’appels" style="inset:0;-webkit-mask-image:linear-gradient(#000 300px,transparent 392px);'
        'mask-image:linear-gradient(#000 300px,transparent 392px)">' + ''.join(F) + '</div>')
if __name__ == '__main__':
    il.ecrire('illu_05A.html'); il.rendu('illu_05A.png'); print(il.controle())

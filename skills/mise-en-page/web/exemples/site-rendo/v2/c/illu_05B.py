"""05-B · Avec Rendo : plus rien à rappeler, il reste les patients de demain. Référence : figma-26-02."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun_c import kit, portrait
il = kit.Illu(570, 395, nom='Les patients de demain, alignés à leur heure : rien à rappeler')
X = [123, 231, 339, 447]; T = 64; Y = 72; Cx = 285        # centres des portraits
CY = 224; CL, CH = 264, 84                                 # carte
# liens : un seul tracé, coins de 8 px (R42), tout au fond
b = 196; h0 = Y + T + 36                                  # les liens partent sous l'heure
d = (f'M{X[0]} {h0}V{b-8}Q{X[0]} {b} {X[0]+8} {b}H{X[3]-8}Q{X[3]} {b} {X[3]} {b-8}V{h0}'
     f'M{X[1]} {h0}V{b}M{X[2]} {h0}V{b}M{Cx} {b}V{CY}')
il.html(f'<svg class="p" style="left:0;top:0;overflow:visible" width="570" height="395"><path d="{d}" fill="none" stroke="#CECBCA"/></svg>')
il.piece('jointure', Cx - 4, CY - 4)
for i, (x, h) in enumerate(zip(X, ['9 h', '10 h', '11 h', '14 h'])):
    il.html(f'<div class="p" data-calque="Patient {h}" style="left:{x-T/2}px;top:{Y}px;width:{T}px;height:{T}px;border-radius:50%;'
            f'box-shadow:0 10px 18px rgba(74,58,41,.14),0 2px 4px rgba(74,58,41,.12)">{portrait(i, T)}</div>')
    il.html(f'<div class="p t" style="left:{x-30}px;top:{Y+T+10}px;width:60px;text-align:center;'
            f'font-size:15px;line-height:20px;color:#595959">{h}</div>')
il.piece('feuille-double-contour', Cx - CL / 2, CY, taille=(CL, CH),          # ombre raccourcie : elle s'éteint avant le titre de la case (R51)
         styles={'Feuille': 'box-shadow:0 10px 22px rgba(96,65,36,.14),0 30px 34px rgba(96,65,36,.10) !important'})
il.html(f'<div class="p" style="left:{Cx-CL/2}px;top:{CY}px;width:{CL}px;height:{CH}px;display:flex;align-items:center;gap:14px;padding:0 22px">'
        '<img alt="" src="pieces/sous/6264-230.svg" style="width:34px;height:34px;flex-shrink:0">'   # la coche du tag bleu (R30)
        '<span><span class="t" style="display:block;font-size:20px;line-height:25px;font-weight:600;letter-spacing:-.02em;color:#1A1A1A">Demain est prêt</span>'
        '<span class="t" style="display:block;font-size:14px;line-height:19px;margin-top:2px;color:#707070">Mercredi 16 décembre</span></span></div>')
if __name__ == '__main__':
    il.ecrire('illu_05B.html'); il.rendu('illu_05B.png'); print(il.controle())

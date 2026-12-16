"""Hero 02-A, version téléphone (380 × 452) : mêmes personnes, mêmes états, sur deux lignes par rangée."""
import sys, os
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
def hero():
    il = kit.Illu(380, 452, nom='Quatre demandes du jour : trois réglées, une à décider')
    il.html('<div class="p carte" style="left:8px;top:0;width:364px;height:440px;border-radius:18px"></div>')
    il.html('<div class="p" style="left:26px;top:18px;width:328px;display:flex;justify-content:space-between;font-size:15px">Atelier Brume<span style="color:#777">9 h 41</span></div>')
    for k, (a, n, d) in enumerate(((2, 'Camille Roux', 'Où est mon plaid ?'), (0, 'Hugo Martin', 'Échanger une chemise'), (1, 'Mehdi Benali', 'Renvoyer un tablier'))):
        y = 52 + k * 72
        il.html(f'<div class="p" style="left:26px;top:{y}px;width:328px;height:72px;border-top:1px solid #E6E0DA;display:flex;align-items:center;gap:12px"><span style="width:42px"></span><span style="font-size:16px;line-height:1.35">{n}<br><span style="font-size:14px;color:#777">{d}</span></span>'
                f'<span style="margin-left:auto">{il.bascule(il.tag("En cours", "gris-en-cours"), il.tag("Réglé", "vert-coche"), .7 + k * .65, cote="droite")}</span></div>')
        il.avatar(a, 26, y + 15, 42)
    il.html('<div class="p" style="left:26px;top:268px;width:328px;height:1px;background:#E6E0DA"></div>'); il.avatar(3, 26, 290, 42)
    il.html('<div class="p" style="left:80px;top:289px;font-size:16px;line-height:1.35">Jeanne Morel<br><span style="font-size:14px;color:#777">Renvoyer une nappe, reçue il y a 35 jours</span></div>')
    bt = 'flex:1;height:44px;border-radius:30px;display:grid;place-items:center;font-size:15px'
    with il.temps('monte', t=2.9, dy=10): il.html(f'<div class="p" style="left:26px;top:362px;width:328px;display:flex;gap:10px"><span style="{bt};background:#F1EDE9">Refuser</span><span style="{bt};background:#1A1A1A;color:#fff">Accepter</span></div>')
    return il

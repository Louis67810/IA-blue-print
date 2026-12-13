# Schémas de placement (plans, pas des illustrations) des 4 cases, 569 x 597
import os
ICI = os.path.dirname(os.path.abspath(__file__))
def svg(nom, corps):
    s = ('<svg xmlns="http://www.w3.org/2000/svg" width="569" height="597" viewBox="0 0 569 597" font-family="Inter Tight, Inter, sans-serif">'
         '<rect width="569" height="597" fill="#F7F5F3"/>' + corps + '</svg>')
    open(os.path.join(ICI, nom), 'w', encoding='utf8').write(s)
R = lambda x,y,w,h,f='#fff',st='#D6D0C8',r=12,o=1: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{st}" opacity="{o}"/>'
T = lambda x,y,t,s=12,c='#1A1A1A',o=1: f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" opacity="{o}">{t}</text>'
B = lambda x,y,w,o=1: f'<rect x="{x}" y="{y}" width="{w}" height="7" rx="3.5" fill="#ECE7E1" opacity="{o}"/>'
ACC = '#4FB4F2'
# 02-1 · fenêtre à onglets de ton (réf. figma-40-01)
c = R(50,52,470,452,r=18) + T(74,90,'Aimable',12,'#707070',.5) + T(160,90,'Courtois',12,'#707070',.5)
c += R(246,66,74,32,'#fff',ACC,8) + T(262,87,'Ferme',13,ACC)
c += T(74,150,'À',12,'#707070') + '<circle cx="110" cy="146" r="14" fill="#F3F0ED"/>' + T(132,150,'Bâti Nord',13) + R(214,136,130,20,'#F3F0ED','none',10) + T(224,150,'3e retard en 6 mois',10,'#595959')
c += R(70,186,470,232,r=14) + T(94,220,'Facture F-2294 · troisième rappel',14) + B(94,240,380) + B(94,260,360)
c += f'<rect x="92" y="274" width="200" height="16" fill="#F1DCC6"/>' + T(96,286,'Merci de la régler sous 8 jours',11) + B(94,302,330) + B(94,330,120)
c += R(74,446,120,30,'#F3F0ED','none',15,.4) + R(400,444,96,34,'#1A1A1A','none',17,.4) + T(30,580,'Point focal : onglet « Ferme » + phrase surlignée',10,ACC)
svg('02-1.svg', c)
# 02-2 · rangées d'interrupteurs en quinconce (réf. figma-52-01)
c = ''
for k,(dx,cl,on) in enumerate([(0,'Martin & Fils',1),(-50,'Garnier SAS',0),(-110,'Atelier Roux',1),(0,'Bâti Nord',1)]):
    y = 74 + k*116; o = 1 if not on else .55
    c += R(20+dx,y,230,64,r=32,o=o) + T(48+dx,y+37,'Relances',13,'#1A1A1A',o)
    c += f'<rect x="{186+dx}" y="{y+21}" width="44" height="22" rx="11" fill="{"#22B45E" if on else "#D9D4CF"}" opacity="{o}"/>'
    c += R(266+dx,y,300,64,r=32,o=o) + f'<circle cx="{298+dx}" cy="{y+32}" r="16" fill="#F3F0ED" opacity="{o}"/>' + T(324+dx,y+30,cl,13,'#1A1A1A',o) + B(324+dx,y+40,120,o)
    if not on: c += R(470+dx,y+22,62,20,'#D6EEFB',ACC,10) + T(480+dx,y+36,'Payée',11,ACC)
c += '<rect x="0" y="0" width="60" height="597" fill="url(#g)"/><defs><linearGradient id="g"><stop offset="0" stop-color="#F7F5F3"/><stop offset="1" stop-color="#F7F5F3" stop-opacity="0"/></linearGradient></defs>'
c += T(30,580,'Point focal : Garnier, interrupteur coupé + « Payée » ; bords en fondu',10,ACC)
svg('02-2.svg', c)
# 02-3 · deux outils → arbre → Envoyés (réf. figma-29-01)
c = '<path d="M262 84H306" stroke="#CECBCA"/><path d="M284 84V196" stroke="#CECBCA"/><path d="M284 120V176" stroke="%s" stroke-width="1.5"/>' % ACC
c += '<path d="M160 248V239a7 7 0 0 1 7-7H401a7 7 0 0 1 7 7V248 M284 196V232 M243 232V248 M325 232V248" stroke="#CECBCA" fill="none"/>'
c += R(214,60,48,48,'#F3F0ED','#D6D0C8',12) + R(306,60,48,48,'#F3F0ED','#D6D0C8',12) + T(222,90,'mail',11,'#8B6CF0') + T(312,90,'fact.',11,'#E8853D')
c += T(150,132,'Votre boîte mail',10,'#707070') + T(330,132,'Votre facturation',10,'#707070')
c += R(64,248,441,300,r=16) + T(88,280,'Envoyés · depuis',13) + '<rect x="194" y="268" width="170" height="16" fill="#F1DCC6"/>' + T(198,280,'compta@menuiserie-vidal.fr',11)
c += T(88,310,'Client',9,'#707070') + T(250,310,'Mail',9,'#707070') + T(410,310,'Facture',9,'#707070')
for k,n in enumerate(['Martin & Fils','Garnier SAS','Atelier Roux','Bâti Nord']):
    y = 326+k*52; o = [1,1,.7,.35][k]
    c += f'<circle cx="104" cy="{y+16}" r="14" fill="#F3F0ED" opacity="{o}"/>' + T(126,y+20,n,12,'#1A1A1A',o) + B(250,y+13,120,o) + R(410,y+6,70,20,'#F3F0ED','none',10,o)
c += T(30,580,'Point focal : tige à segment actif + adresse surlignée ; table en fondu',10,ACC)
svg('02-3.svg', c)
# 02-4 · contestation → fil daté (réf. figma-15-02)
c = '<path d="M76 100V520" stroke="#CECBCA" stroke-dasharray="4 4"/>'
c += '<circle cx="76" cy="88" r="22" fill="#D9CBBE"/>' + R(116,58,400,64,r=14) + T(138,86,'Nous n’avons reçu aucune relance.',15) + T(138,106,'Marc · Atelier Roux · F-2290',11,'#707070')
ev = [('Relance aimable envoyée','4 nov.',1,0),('Ouverte par marc@atelier-roux.fr','4 nov. · 14:12',1,1),('Relance ferme envoyée','18 nov.',1,0),('Réponse du client','en attente',.35,0)]
for k,(t,d,o,f) in enumerate(ev):
    y = 186 + k*94
    c += R(60,y,440,64,r=12,o=o) + f'<circle cx="92" cy="{y+32}" r="16" fill="#F3F0ED" opacity="{o}"/>'
    if f: c += f'<rect x="196" y="{y+14}" width="182" height="16" fill="#F1DCC6"/>'
    c += T(120,y+27,t,13,'#1A1A1A',o) + B(120,y+38,180,o) + R(400,y+22,84,20,'#F3F0ED','none',10,o) + T(408,y+36,d,10,'#595959',o)
c += T(30,580,'Point focal : ligne « Ouverte par… » surlignée ; dernière ligne en fondu',10,ACC)
svg('02-4.svg', c)
print('ok')

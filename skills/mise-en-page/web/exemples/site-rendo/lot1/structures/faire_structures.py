# Schémas de placement (plans, pas des illustrations) des 4 cases du bento 03, 569 x 597
import os
ICI = os.path.dirname(os.path.abspath(__file__))
def svg(nom, corps):
    s = ('<svg xmlns="http://www.w3.org/2000/svg" width="569" height="597" viewBox="0 0 569 597" font-family="Inter Tight, Inter, sans-serif">'
         '<rect width="569" height="597" fill="#F7F5F3"/>' + corps + '</svg>')
    open(os.path.join(ICI, nom), 'w', encoding='utf8').write(s)
R = lambda x,y,w,h,f='#fff',st='#D6D0C8',r=12,o=1,d='': f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{st}" opacity="{o}" {d}/>'
T = lambda x,y,t,s=12,c='#1A1A1A',o=1: f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" opacity="{o}">{t}</text>'
B = lambda x,y,w,o=1: f'<rect x="{x}" y="{y}" width="{w}" height="8" rx="4" fill="#ECE7E1" opacity="{o}"/>'
C = lambda x,y,r,f='#F3F0ED',o=1,st='none': f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{st}" opacity="{o}"/>'
ACC = '#4FB4F2'
# 03-A · transcription + carte flottante « Appel entrant » (réf. figma-04-01)
c = R(30,236,446,361,r=16) + '<rect x="30" y="500" width="446" height="97" fill="url(#f)"/><defs><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7F5F3" stop-opacity="0"/><stop offset="1" stop-color="#F7F5F3"/></linearGradient></defs>'
for y,qui,o,hl in ((290,'Julien',1,0),(410,'Rendo',1,1),(530,'Julien',.5,0)):
    c += C(73,y+14,17,'#D6E0F5' if qui=='Rendo' else '#E3DAF3',o) + T(104,y+20,qui,16,'#1A1A1A',o) + T(170,y+20,'▷ 0:0x',13,'#707070',o)
    if hl: c += f'<rect x="200" y="{y+42}" width="236" height="22" fill="#F1DCC6"/>' + T(58,y+58,'Je vous propose mardi à 9 h 30 ou jeudi à 18 h.',15)
    else: c += B(58,y+46,370,o) + B(58,y+70,240,o)
c += R(248,44,296,226,r=16) + C(288,86,18) + T(318,92,'Appel entrant',17) + '<line x1="248" y1="122" x2="544" y2="122" stroke="#D6D0C8"/>'
c += T(270,156,'Décroché par',13,'#707070') + R(268,170,256,52,'#F3F0ED','none',14) + C(292,196,14,'#fff',1,ACC) + T(324,202,'Rendo',15) + R(400,184,100,24,'#F3F0ED','#D6D0C8',12) + T(410,201,'En ligne',11,'#595959')
c += T(270,252,'Vous : en séance',13,'#707070',.6) + T(24,588,'Point focal : « Décroché par Rendo » + les deux créneaux surlignés',10,ACC)
svg('03-A.svg', c)
# 03-B · grille de deux jours, un rendez-vous qui change de case (réf. figma-26-01)
c = T(114,78,'Mardi 15',16) + T(340,78,'Mercredi 16',16)
X=(110,336); Y=(104,218,332,446)
for k,h in enumerate(('9:00','10:30','14:00','17:00')): c += T(40,Y[k]+28,h,13,'#707070')
c += f'<path d="M310 268H316a7 7 0 0 1 7 7V489a7 7 0 0 0 7 7H336" fill="none" stroke="#CECBCA" stroke-width="1.5"/><path d="M323 290V480" stroke="{ACC}" stroke-width="2.5"/>'
G={(0,0):'p',(0,1):'a',(0,2):'p',(0,3):'v',(1,0):'v',(1,1):'p',(1,2):'p',(1,3):'n'}
for (j,r),e in G.items():
    x,y=X[j],Y[r]
    if e=='v': c += R(x,y,200,100,'#F3F0ED','none',14)
    elif e=='p': c += R(x,y,200,100,o=.55,r=14) + B(x+18,y+28,96,.9) + B(x+18,y+52,132,.6)
    elif e=='a': c += R(x,y,200,100,'none','#D6D0C8',14,1,'stroke-dasharray="5 4"') + T(x+18,y+32,'10:30 · Séance kiné',13,'#707070',.45) + T(x+18,y+64,'Sarah (barré)',16,'#1A1A1A',.35) + R(x+120,y+48,56,22,'#F3F0ED','none',11) + T(x+130,y+64,'Libre',12,'#595959')
    else: c += R(x-6,y-6,212,112,'#F3F0ED','#D6D0C8',18) + R(x,y,200,100,r=14) + T(x+18,y+32,'17:00 · Séance kiné',13,'#707070') + T(x+18,y+66,'Sarah',18) + R(x+96,y+48,90,24,'#D6EEFB',ACC,12) + T(x+108,y+65,'Déplacé',12,ACC)
c += T(24,588,'Point focal : Sarah en double contour (mer. 17:00) ; ancienne case en pointillé « Libre »',10,ACC)
svg('03-B.svg', c)
# 03-C · téléphone DA écran verrouillé + notification de rappel (réf. figma-48-01)
c = R(95,110,380,487,'#EFEBE7','#D6D0C8',48) + R(236,122,98,26,'#1A1A1A','none',13) + T(120,140,'18:02',12)
c += T(210,175,'Lundi 14 décembre',14,'#595959') + T(214,240,'18:02',56)
c += R(66,304,437,204,o=.6,r=16) + R(40,274,489,218,r=16) + C(81,313,19) + T(112,320,'Cabinet des Lilas',16) + T(408,320,'maintenant',12,'#707070')
c += '<rect x="230" y="353" width="190" height="24" fill="#F1DCC6"/>' + T(64,370,'M. Roux, votre séance de kiné est demain, mardi 15 à 9 h 30,',14) + T(64,398,'12 rue des Lilas.',14)
c += R(62,420,140,50,'#1A1A1A','none',25) + T(84,451,'Je confirme',14,'#fff') + R(232,420,116,50,'#EFEBE7','none',25,.55) + T(254,451,'Déplacer',14,'#595959',.6)
c += '<path d="M180 452l0 26 7-7 9 0z" fill="#1A1A1A"/>' + R(196,470,96,30,'#22B45E','#fff',15) + T(210,490,'M. Roux',13,'#fff')
c += T(24,588,'Point focal : « demain, mardi 15 à 9 h 30 » surligné + « Je confirme » sous le curseur',10,ACC)
svg('03-C.svg', c)
# 03-D · créneau repris en haut, liste d'attente en quinconce (réf. figma-32-03)
c = ''.join(C(111,399,r,'none',o,'#DCD6CF') for r,o in ((48,.9),(86,.6),(128,.4),(174,.25)))
c += f'<path d="M116 186V378" stroke="{ACC}" stroke-width="2"/>'
c += R(62,26,420,120,o=.5,r=16) + T(86,54,'16:00 · annulé ce matin (barré)',13,'#707070') + R(40,72,440,112,r=16) + T(66,104,'Jeudi 17 · 16:00 · Séance ostéo',13,'#707070') + T(66,146,'Karim',19)
c += R(350,124,96,28,'#D6EEFB',ACC,14) + T(370,143,'Repris',13,ACC) + T(184,252,'Liste d’attente',13,'#707070')
for x,y,h,n,o,tag in ((184,270,64,'Léa',.55,1),(66,354,90,'Karim',1,0),(184,466,64,'Anne',.55,1)):
    c += R(x,y,569-x,h,o=o,r=18) + C(x+20+(25 if h>70 else 20),y+h/2,25 if h>70 else 20,'#E3DAF3',o) + T(x+(86 if h>70 else 76),y+(h/2+6 if tag else 36),n,17,'#1A1A1A',o)
    if not tag: c += T(x+86,y+66,'A accepté le créneau',13,'#707070')
    else: c += R(420,y+18,100,28,'#F3F0ED','none',14,o) + T(436,y+37,'Proposé',12,'#595959',o)
c += T(24,588,'Point focal : « Karim · Repris » dans le créneau ; Karim sorti de la file, relié en bleu',10,ACC)
svg('03-D.svg', c)
print('ok')

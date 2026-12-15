import sys,os,json,pathlib,runpy
B=os.path.expanduser('~/.claude/skills/mise-en-page/web/site'); sys.path.insert(0,B); import site_web as site; kit=site.kit
R=os.path.abspath('../../site-rendo'); sys.dont_write_bytecode=True
def charge(p):
    f=os.path.join(R,p); sys.path.insert(0,os.path.dirname(f)); return runpy.run_path(f,run_name='x')['il']
C=[]; H=[]; I=[]
def q(serie,i,texte,il,hero=False): C.append((serie,i,texte)); (H if hero else I).append((i,il))
def ech(il,k):
    n=kit.Illu(round(il.w*k),round(il.h*k)); n.calques=[f'<div class="p" style="left:0;top:0;width:{il.w}px;height:{il.h}px;transform-origin:0 0;transform:scale({k})">'+''.join(il.calques)+'</div>']; return n
P=lambda x,y,w,h,st='',c='',cl='':f'<div class="p {cl}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{st}">{c}</div>'
def T(t,s,col='#1A1A1A',st=''): return f'<span class="t" style="display:block;white-space:nowrap;font-size:{s}px;line-height:{round(s*1.3)}px;letter-spacing:-.02em;color:{col};{st}">{t}</span>'
def tag(il,slug,t,z=1.5): return f'<div style="zoom:{z};flex-shrink:0;width:max-content">{il._flux(slug,{"60+":t})}</div>'
def av(n,t,gris=False,fond=None):
    return f'<img alt="" src="pieces/avatars/avatar-{n}.png" style="display:block;width:{t}px;height:{t}px;border-radius:50%;flex-shrink:0{";filter:grayscale(1)" if gris else ""}">'
G='#707070'; OR='#F0803C'; VI='#8B5CF6'; VE='#16A37B'; BL='#4FB4F2'
# ---------------- HERO
S1='Hero : la taille'; S2='Hero : ce qu’on montre'
def bande(fs=26,h=76,gras=600,visage=True,sort=True,equipe=True,tags=True):
    il=kit.Illu(960,440); X,Y,L=70,20,820; il.piece('feuille-double-contour',X,Y,taille=(L,360))
    il.html(P(X+32,Y+24,300,30,'',T('Mardi 15 décembre',20)))
    for k,hh in enumerate(['10&nbsp;h','10&nbsp;h&nbsp;30','11&nbsp;h']):
        x=262+k*270; il.html(P(x-50,Y+76,100,20,'text-align:center',T(hh,15,G))); il.html(P(x,Y+104,1,230,'background:#E1DCD6'))
    x0=44 if sort else X+32; y0=140; w=262+540-x0
    if sort: il.piece('feuille-double-contour',x0,y0,taille=(w,h))
    else: il.html(P(x0,y0,w,h,'border-radius:14px;background:#F3F0ED'))
    il.html(P(x0+20,y0,w-40,h,'display:flex;align-items:center;gap:14px',(av(1,h-28) if visage else '')+T('Vous êtes en séance',fs,st=f'font-weight:{gras}')))
    if equipe:
        for k,(n,a,tg,s) in enumerate([('Claire',2,'Posé','tag-bleu-coche'),('Hugo',0,'Déplacé','tag-bleu-coche'),('Léa',3,'En appel','tag-gris-en-cours')]):
            il.html(P(270+k*181,y0+h+34,168,66,'display:flex;align-items:center;gap:10px;padding:0 12px;box-sizing:border-box;border-radius:14px',(av(a,36) if visage else '')+T(n,17)+(f'<div style="margin-left:auto">{tag(il,s,t2,1.05)}</div>' if tags and (t2:=tg) else ''),'rangee'))
        il.html(P(X+32,y0+h+34,150,66,'display:flex;align-items:center',T('Rendo',18)))
    return il
gros=charge('v2/a/illu_02A.py')
q(S1,'hero-actuel','Taille de maintenant : très gros.',gros,True)
q(S1,'hero-80','La même, réduite de 20 %.',ech(gros,.8),True)
q(S1,'hero-65','La même, réduite de 35 %.',ech(gros,.65),True)
q(S1,'hero-large-textes-normaux','Aussi large, mais avec des textes de taille normale.',bande(),True)
q(S1,'hero-large-sans-relief','Aussi large, et la barre ne sort plus de la carte.',bande(fs=20,h=60,gras=500,sort=False),True)
ag=charge('v2/a/illu_04A.py')
def agenda(w,h):
    il=kit.Illu(w,h); il.html(P(0,0,w,h,'overflow:hidden;border-radius:20px 20px 0 0;background:#fff','')); 
    cols=5; cw=(w-60)/cols; noms=['Paul Girard','Inès Faure','Jean Colin','Nadia Roux','Marc Petit','Louise Morin','Anne Leroy','Hugo Blanc','Léa Simon','Tom Garnier']
    s=''
    for c,j in enumerate(['Lun. 14','Mar. 15','Mer. 16','Jeu. 17','Ven. 18']):
        x=60+c*cw; s+=P(x,0,1,h,'background:#EAE5DF')+P(x+14,18,cw,24,'',T(j,16))
        for r in range(5):
            if (c*3+r*2)%7 in(1,): continue
            s+=P(x+6,62+r*76,cw-12,68,'border-radius:10px;background:#F3F0ED;padding:10px 12px 0 20px;box-sizing:border-box',P(8,10,4,48,f'border-radius:2px;background:{["#E1975E","#A67FDB","#6DBB8A"][(c+r)%3]}')+T(noms[(c*2+r*3)%10],14)+T('Séance',12,G))
    for r in range(6): s+=P(0,58+r*76,w,1,'background:#EAE5DF')+P(12,64+r*76,40,16,'',T(f'{9+r}&nbsp;h',12,G))
    il.html(P(0,0,w,h,'border-radius:20px;background:#fff;overflow:hidden;box-shadow:var(--ombre-carte-flottante),0 0 0 1px #D6D0C8',s)); return il
q(S2,'hero-interface-entiere','Le vrai écran du produit, en entier.',agenda(960,440),True)
tel=kit.Illu(960,440); tel.telephone(287,0,hauteur=430,heure='10:42',date='Mardi 15 décembre',notification=dict(titre='Rendo',texte='Trois patients ont eu leur réponse pendant votre séance.',icone='calendar-days',quand='maintenant'),deborde=50)
q(S2,'hero-telephone','Un téléphone seul, avec une notification.',tel,True)
fl=kit.Illu(960,360)
fl.liaison(250,170,170,sens='h',actif=True); fl.liaison(540,170,170,sens='h',actif=True)
fl.tuile('phone',186,138,64,G); fl.tuile('calendar-days',710,138,64,G); fl.piece('pastille-de-marque',480-52*1.7,170-28*1.7,echelle=1.7)
q(S2,'hero-schema-marque','Un schéma simple : l’appel, Rendo au centre, l’agenda.',fl,True)
q(S2,'hero-sans-visages','La carte, sans aucun visage.',bande(visage=False),True)
q(S2,'hero-une-seule-info','La carte avec une seule info : rien sous la barre.',bande(equipe=False),True)
pl=agenda(960,440); pl.html(P(250,110,460,96,'border-radius:18px;display:flex;align-items:center;gap:16px;padding:0 24px;box-sizing:border-box',av(2,52)+f'<div>{T("Claire Morel",20,st="font-weight:600")}{T("Mercredi, 10 h",15,G)}</div><div style="margin-left:auto">{tag(pl,"tag-bleu-coche","Posé",1.5)}</div>','carte'))
q(S2,'hero-interface-plus-carte','L’écran du produit, avec une carte importante devant.',pl,True)
# ---------------- CARTE D'APPEL
def appel(tuile=OR,onde=('#E1975E','#F6E6D6'),tg='tag-bleu-coche',vois='rond',cv=('#333333',OR),lv='whatsapp',milieu='tuile',tv='tag-gris-coche',pile=True):
    il=kit.Illu(569,460)
    if pile:
        for y,n,qd,ic,co in((22,'Appel d’Inès' if lv=='phone' else 'Message d’Inès','Vendredi, 9 h',lv,cv[0]),(335,'Appel de Marc','Mercredi, 11 h','phone',cv[1])):
            il.html(P(84,y,401,84,'border-radius:18px;opacity:.9;display:flex;align-items:center;justify-content:space-between;box-sizing:border-box;padding:0 22px 0 '+('78px' if vois else '26px'),T(n,20)+(tag(il,tv,qd,1.6) if tv else T(qd,18,G)),'rangee'))
            if vois=='rond': il.rond(ic,104,y+21,42,co)
            if vois=='tuile': il.tuile(ic,104,y+21,42,co)
    X,Y=34,110; il.piece('feuille-double-contour',X,Y,taille=(501,222))
    d=116 if milieu else 30
    if milieu=='tuile': il.tuile('phone',X+30,Y+30,62,tuile)
    if milieu=='rond': il.rond('phone',X+32,Y+32,58,tuile)
    il.html(P(X+d,Y+30,380,70,'',T('Appel de Julien',26,st='font-weight:600')+T('Répondu pendant votre séance',18,G)))
    b=''.join(f'<i style="width:4px;height:{o}px;border-radius:2px;background:{onde[0]}"></i>' for o in [10,18,28,14,34,22,12,26,36,18,10,24,32,16,22,34,12]) if onde else ''
    il.html(P(X+30,Y+128,441,60,'display:flex;align-items:center;gap:18px',(f'<div style="flex:1;height:60px;border-radius:30px;background:{onde[1]};display:flex;align-items:center;justify-content:space-between;padding:0 24px">{b}</div>' if onde else '')+(tag(il,tg,'Jeudi, 17 h',2.3) if tg else T('Jeudi, 17 h',26,st='font-weight:600'))))
    return il
S3='Combien de couleurs ?'; GR=('#A39A90','#F3F0ED')
q(S3,'couleurs-actuel','Comme maintenant : orange, pêche, bleu et vert ensemble.',appel())
q(S3,'couleurs-bleu-seul','Tout en gris, seul le résultat est en bleu.',appel(tuile='#333333',onde=GR,cv=('#333333','#333333'),lv='chat-bubble-left-right'))
q(S3,'couleurs-bleu-et-onde','Bleu pour le résultat et pour la voix, le reste en gris.',appel(tuile='#333333',onde=(BL,'#E9F5FD'),cv=('#333333','#333333'),lv='chat-bubble-left-right'))
q(S3,'couleurs-orange-seul','Une seule couleur : l’orange de l’appel. Le résultat est gris.',appel(tg='tag-gris-coche',cv=('#333333','#333333'),lv='chat-bubble-left-right'))
q(S3,'couleurs-deux','Deux couleurs : l’icône orange et le résultat bleu.',appel(onde=GR,cv=('#333333','#333333'),lv='chat-bubble-left-right'))
q(S3,'couleurs-aucune','Aucune couleur du tout.',appel(tuile='#333333',onde=GR,tg='tag-gris-coche',cv=('#333333','#333333'),lv='chat-bubble-left-right'))
S4='Les icônes dans une même image'; N=dict(onde=GR,cv=('#333333','#333333'),tuile='#333333')
q(S4,'icones-relief-et-ronds','Un carré en relief au milieu, des ronds autour.',appel(**N,lv='phone'))
q(S4,'icones-meme-forme','La même forme partout : que des ronds.',appel(**N,lv='phone',milieu='rond'))
q(S4,'icones-milieu-seul','Une icône au milieu, aucune autour.',appel(**N,vois=None))
q(S4,'icones-aucune','Aucune icône, juste les textes.',appel(**N,vois=None,milieu=None))
q(S4,'icones-logo-et-trait','Un logo en couleur mélangé à des icônes grises.',appel(**N,milieu='rond'))
q(S4,'icones-carte-seule','La carte seule, sans les deux autres derrière.',appel(**N,pile=False))
# ---------------- BARRES / DÉPLACEMENT
S5='Barres, traces et gros textes'
def depl(barre=None,trace=True,fs=40,point=None,creux=True,fleche=False):
    il=kit.Illu(569,520); L,HH=366,(190 if fs>30 else 160); x0,y0,x1,y1=48,290,155,30
    if creux: il.html(P(x0,y0,L,HH,'border-radius:24px;background:#EFEBE7','', 'creux'))
    if trace:
        for i in range(1,5): k=i/5; il.html(P(x0+(x1-x0)*k,y0+(y1-y0)*k,L,HH,f'border-radius:24px;background:rgba(255,255,255,{.1+.38*k:.2f});border:1px solid rgba(206,203,202,{.45+.5*k:.2f});box-sizing:border-box'))
    elif creux: il.liaison(284,y1+HH,y0-y1-HH,actif=True)
    if creux: il.html(P(x0+28,y0+HH-46,200,30,'',T('Jeudi, 11&nbsp;h',22,G)))
    il.html(P(x1,y1,L,HH,'border-radius:24px','','carte')); d=56 if barre else 30
    if barre: il.html(P(x1+28,y1+28,6,HH-56,f'border-radius:3px;background:{barre}'))
    il.html(P(x1+d,y1,300,HH,'display:flex;flex-direction:column;justify-content:center',T('Séance de Camille',20,G)+T('Vendredi, 16&nbsp;h',fs,st='font-weight:600;margin-top:4px')+f'<div style="margin-top:16px">{tag(il,"tag-bleu-coche","Déplacée",1.8)}</div>'))
    return il
q(S5,'barre-grise','Une barre grise à gauche de la carte.',depl('#D6D0C8'))
q(S5,'barre-aucune','La même carte, sans barre.',depl())
q(S5,'trace-contours','Les contours qui montrent le trajet, avec un texte plus petit.',depl(fs=26))
q(S5,'trace-cable','Pas de contours : un simple câble entre les deux places.',depl(trace=False,fs=26))
def jour(cols,marque='barre'):
    il=kit.Illu(569,470); X,Y=30,90; il.piece('feuille-double-contour',X,Y,taille=(509,330)); x=X+22
    for h,c in zip(('11 h','13 h',None,'15 h','16 h'),cols):
        w=66 if h else 161
        if h:
            il.html(P(x,Y+26,w,26,'text-align:center',T(h.replace(' ','&nbsp;'),18,G)))
            m=P(14,14,38,5,f'border-radius:3px;background:{c}') if marque=='barre' and c else ''
            il.html(P(x,Y+70,w,236,f'border-radius:14px;background:{c if marque=="fond" and c else "#F3F0ED"}',m+P(14,34,38,9,'border-radius:5px;background:#DDD6CE')+P(14,52,30,9,'border-radius:5px;background:#E6E0D9')))
        else:
            xt=x; il.html(P(x,Y+70,w,236,'border-radius:16px;background:#E9E3DC','','creux'))
        x+=w+10
    il.html(P(xt+6,30,149,250,'border-radius:16px;display:flex;flex-direction:column;align-items:center;padding:22px 0;box-sizing:border-box',T('14&nbsp;h',30,st='font-weight:600')+f'<div style="margin-top:auto">{T("Léa",22)}</div><div style="margin-top:14px">{tag(il,"tag-bleu-coche","Reprise",1.6)}</div>','carte')); return il
q(S5,'colonnes-barres-couleur','Une journée en colonnes, avec de petites barres de couleur.',jour(['#E1975E','#A67FDB',None,'#E1975E','#6DBB8A']))
q(S5,'colonnes-neutres','La même journée, sans couleur.',jour([None]*5))
def sem(multi):
    il=ech(agenda(960,440),.78); 
    if not multi:
        for c in('#E1975E','#A67FDB','#6DBB8A'): il.calques=[z.replace(c,BL) for z in il.calques]
    return il
q(S5,'agenda-barres-plusieurs','Un vrai calendrier : barres de plusieurs couleurs.',sem(True)); q(S5,'agenda-barres-une','Un vrai calendrier : barres d’une seule couleur.',sem(False))
# ---------------- TAGS / VISAGES / LISTES
S6='Tags, visages et listes'
def gens(vis,tags,n=3):
    il=kit.Illu(720,300)
    for k,(nm,a) in enumerate([('Claire',2),('Hugo',0),('Léa',3)]):
        x=30+k*230; s={'c':av(a,84),'g':av(a,84,True),'u':av(a,84,k!=1)}.get(vis,''); t=tags[k]
        il.html(P(x,40,200,210,'border-radius:20px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px',s+T(nm,22)+(tag(il,t[0],t[1],1.5) if t[0] else T(t[1],16,G)),'carte'))
    return il
b,g='tag-bleu-coche','tag-gris-coche'
q(S6,'tags-tous-bleus','Trois états réglés : trois tags bleus.',gens('c',[(b,'Posé'),(b,'Déplacé'),(b,'Confirmé')]))
q(S6,'tags-un-bleu','Un seul tag bleu, les autres gris.',gens('c',[(g,'Posé'),(b,'Déplacé'),(g,'Confirmé')]))
q(S6,'tags-texte-simple','Pas de tag : l’état en simple texte gris.',gens('c',[(None,'Posé'),(None,'Déplacé'),(None,'Confirmé')]))
q(S6,'visages-gris','Tous les visages en gris.',gens('g',[(g,'Posé'),(b,'Déplacé'),(g,'Confirmé')]))
q(S6,'visages-un-couleur','Un seul visage en couleur, celui qui compte.',gens('u',[(g,'Posé'),(b,'Déplacé'),(g,'Confirmé')]))
def liste(co,sep=True):
    il=kit.Illu(569,360)
    for k,(ic,t) in enumerate([('phone','Répondre aux appels'),('arrows-right-left','Déplacer'),('bell','Rappeler')]):
        y=24+k*106; il.html(P(84,y,401,88,'border-radius:18px;display:flex;align-items:center;padding-left:90px;box-sizing:border-box',T(t,20),'rangee')); il.tuile(ic,106,y+18,52,co[k])
    return il
q(S6,'liste-tuiles-couleurs','Une carte par ligne, une couleur d’icône par ligne.',liste([OR,VI,VE]))
q(S6,'liste-tuiles-grises','Une carte par ligne, icônes toutes grises.',liste(['#333333']*3))
q(S6,'liste-tuiles-une-couleur','Une carte par ligne, icônes toutes de la même couleur.',liste([BL]*3))
json.dump(C,open('cas.json','w',encoding='utf8'),ensure_ascii=False)
from playwright.sync_api import sync_playwright
from PIL import Image
FIG='.nav{position:relative!important}.pied,footer{display:none!important}[data-anim]{opacity:1!important;transform:none!important}'
with sync_playwright() as pw:
    br=pw.chromium.launch(channel='chrome'); t=br.new_page(viewport={'width':1440,'height':1000}); t.emulate_media(reduced_motion='reduce')
    for i,il in H:
        s=site.Site('Rendo',cta=('Essayer Rendo','#')); s.nav([('Ce qu’il fait','#a'),('Questions','#b')],forme='pastille')
        s.hero('Votre agenda se tient pendant que vous soignez.','Rendo répond à vos patients, tient votre agenda et ne vous dérange que pour ce qui demande votre avis.',badge='Agent IA pour cabinets de santé',secondaire=('Voir une démo','#d'),illustration=il,decor=True)
        s.pied('x','x',{'a':[('a','#')]},[('a','#')],'x'); s.ecrire('_h.html'); t.goto(pathlib.Path('_h.html').resolve().as_uri()); t.add_style_tag(content=FIG); t.wait_for_timeout(700)
        t.screenshot(path='_p.png',clip=dict(x=100,y=0,width=1240,height=1000)); Image.open('_p.png').convert('RGB').save(f'img/{i}.jpg',quality=86)
    br.close()
for i,il in I:
    il.rendu('_p.png',echelle=1.6); Image.open('_p.png').convert('RGB').save(f'img/{i}.jpg',quality=88)
for f in('_p.png','_h.html'): os.path.exists(f) and os.remove(f)
SC='./'
def planche(ids,f,W,n):
    ims=[Image.open(f'img/{i}.jpg') for i in ids]; ims=[m.resize((W-10,int(m.height*(W-10)/m.width))) for m in ims]; y=0; L=[]
    for k in range(0,len(ims),n): L.append((y,ims[k:k+n])); y+=max(m.height for m in ims[k:k+n])+10
    o=Image.new('RGB',(W*n,y),'#888'); [o.paste(m,(j*W,yy)) for yy,r in L for j,m in enumerate(r)]; o.save(SC+f,quality=88)
planche([i for i,_ in H],'p1.jpg',500,4); planche([i for i,_ in I],'p2.jpg',400,5); print(len(H),len(I))

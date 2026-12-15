import sys,os,re,json,base64,pathlib
sys.path.insert(0,os.path.expanduser('~/.claude/skills/mise-en-page/web/site')); import site_web as site; kit=site.kit
s=site.Site('Rendo',cta=('Essayer','#'))
K=lambda w=640,h=420:kit.Illu(w,h)
C=[]      # (groupe, id, question, html)
def sc(g,i,q,h): C.append((g,i,q)); s.html(f'<div class="sc" id="sc-{i}">{h}</div>')
def carte(il,x,y,w=230,h=190,lignes=3,titre='Agenda du cabinet'):
    il.html(f'<div class="p carte" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>')
    il.texte(titre,x+20,y+18,style='font-size:16px;font-weight:600;color:#1A1A1A')
    for k in range(lignes):
        if y+60+k*38<y+h-20: il.html(f'<div class="p" style="left:{x+20}px;top:{y+60+k*38}px;width:{w-40}px;height:26px;border-radius:8px;background:#F3F0ED"></div>')
    return il
def I(il): return s._illu(il)
T=lambda a,b='':f'<div class="tx"><b>{a}</b><span>{b or "Une phrase qui explique le bénéfice."}</span></div>'
# --- ombres
def cases(g,d,cl_d=''): return f'<div class="duo"><div class="ca">{g}</div><div class="ca {cl_d}">{d}</div></div>'
txt='<div class="vide">'+T('Branchez votre agenda')+'</div>'
def ag(h=360,**k): return I(carte(K(420,h),80,60,260,**k))
bas='<div class="suite"><b>Section suivante</b></div>'
sc('Ombres et cases','ombre-couleur-fermee','Case colorée : l’ombre s’arrête au bord de la case.',cases(txt,ag(h=300,lignes=4,),'col ferme')+bas)
sc('Ombres et cases','ombre-couleur-objet-coupe','Case colorée : l’objet lui-même est coupé par le bas de la case.',cases(txt,I(carte(K(420,300),80,70,260,320,6)),'col ferme')+bas)
sc('Ombres et cases','ombre-meme-fond-libre','Case du même fond que la page : l’ombre passe par-dessus les traits.',cases(ag(h=300),ag(h=300))+bas)
sc('Ombres et cases','ombre-meme-fond-coupee','Case du même fond que la page : l’ombre est coupée au trait.',cases(ag(h=300),ag(h=300),'ferme').replace('class="ca"','class="ca ferme"')+bas)
sc('Ombres et cases','objet-deborde-trait','Case du même fond : l’objet dépasse un peu sur le trait.',cases('<div style="position:relative;z-index:3">'+I(carte(K(420,300),190,60,260))+'</div>','<div class="vide" style="padding-left:70px">'+T('Case voisine')+'</div>')+bas)
sc('Ombres et cases','ombre-sans-case','Pas de case du tout (un hero) : l’ombre est libre et se fond.','<div class="libre">'+I(carte(K(840,360),270,40,300,220,4))+'</div>')
# --- étiquettes + lumières
def appels(n,ok=False):
    il=K(570,395)
    il.html('<div class="p carte" style="left:120px;top:86px;width:330px;height:230px"></div>')
    il.texte('Rien à rappeler' if ok else f'{n} appels à rappeler',146,110,style='font-size:22px;font-weight:600;color:#1A1A1A')
    for k in range(3): 
        il.html(f'<div class="p" style="left:146px;top:{156+k*46}px;width:278px;height:36px;border-radius:10px;background:{"#E9F5FD" if ok else "#F3F0ED"}"></div>')
    return il
def aa(i,g,q,e1,e2,lum=True,et=True,t=('Une pile de messages','Une journée réglée'),ic=None,**k):
    s2=site.Site('x',cta=('a','#')); s2.avant_apres('x','T',dict(etiquette=e1,icone=ic and ic[0],titre=t[0],texte='Une phrase courte qui explique.',illustration=appels(7)),
        dict(etiquette=e2,icone=ic and ic[1] or 'check-circle',titre=t[1],texte='Une phrase courte qui explique.',illustration=appels(0,True)),lumieres=lum,etiquettes=et)
    h=s2.blocs[0][1]; h=re.sub(r'<header.*?</header>','',h,flags=re.S).replace('id="x"','')
    sc(g,i,q,'<div class="large">'+h+'</div>')
E='Étiquettes collées au trait'; L='Lumières'
aa('etiq-sans-avec',E,'Étiquettes « Sans / Avec » dans un avant / après.','Sans Rendo','Avec Rendo',lum=False)
aa('etiq-eux-nous',E,'Étiquettes pour se comparer aux autres outils.','Autres outils','Rendo',lum=False,ic=('x-mark','check-circle'),t=('Plusieurs abonnements','Un seul outil'))
aa('etiq-deux-publics',E,'Étiquettes pour deux choses qui ne s’opposent pas.','Pour vous','Vos patients',lum=False,ic=('user','users'),t=('Moins d’appels','Une réponse rapide'))
def seule(i,q,lab,ic,h):
    sc(E,i,q,f'<div class="duo"><div class="ca aa__case aa__case--apres"><p class="aa__etiquette" style="left:0"><span>{site.icone(ic,18)}{lab}</span></p>{h}</div><div class="ca">{ag(h=300)}</div></div>')
seule('etiq-nouveau','Une étiquette seule, pour dire « Nouveau » sur une case.','Nouveau','sparkles',ag(h=300))
seule('etiq-etape','Une étiquette pour numéroter une étape.','Étape 1','link',ag(h=300))
aa('lum-rouge-bleu',L,'Avant / après : lueur rouge à gauche, bleue à droite.','Sans Rendo','Avec Rendo')
aa('lum-sans-etiquette',L,'Les deux lueurs, sans étiquette.','a','b',et=False)
sc(L,'lum-bleue-seule','Lueur bleue seule, sur la case « après ».',re.sub(r'<img class="aa__lumiere"[^>]*lumiere[^>]*>','',''))
C.pop(); s.blocs.pop()
s3=site.Site('x',cta=('a','#')); s3.avant_apres('x','T',dict(etiquette='Sans Rendo',titre='Une pile de messages',texte='Une phrase courte qui explique.',illustration=appels(7)),dict(etiquette='Avec Rendo',icone='check-circle',titre='Une journée réglée',texte='Une phrase courte qui explique.',illustration=appels(0,True)))
h=re.sub(r'<header.*?</header>','',s3.blocs[0][1],flags=re.S); h=re.sub(r'<img class="aa__lumiere"[^>]*>','',h,count=1).replace('id="x"','')
sc(L,'lum-bleue-seule','Lueur bleue seule, seulement du côté « après ».','<div class="large">'+h+'</div>')
lb=site._data(os.path.join(site.ICI,'assets','lumiere-apres.png'))
sc(L,'lum-bento','Lueur bleue dans une case de bento normale, sans avant / après.',f'<div class="duo"><div class="ca ferme" style="position:relative"><img src="{lb}" style="position:absolute;left:0;top:0;width:190px;height:420px"><div style="position:relative">{ag(h=300)}</div></div><div class="ca">{ag(h=300)}</div></div>')
# --- marque
M='Le rond lumineux (la marque)'
def marque(il,cx,cy,e=1): il.piece('pastille-de-marque',cx-52*e,cy-28*e,echelle=e)
il=K(840,400)
for y in(90,200,310): il.liaison(230,y,190 if y==200 else 1,sens='h',actif=y==200) if y==200 else None
il.liaison(420,200,190,sens='h',actif=True)
for k,(c,co) in enumerate([('phone','#F0803C'),('chat-bubble-left-right','#8B5CF6'),('envelope','#16A37B')]): pass
il.tuile('phone',166,168,64,'#F0803C'); il.tuile('calendar-days',610,168,64,'#8B5CF6'); marque(il,420,200,1.7)
sc(M,'marque-centre','Seul, grand, au centre : tout passe par lui.','<div class="libre">'+I(il)+'</div>')
il=K(840,400); il.html('<div class="p carte" style="left:240px;top:50px;width:360px;height:270px"></div>'); marque(il,420,130,1.1); il.texte('Rien à rappeler',240,200,largeur=360,style='font-size:24px;text-align:center;font-weight:600'); il.texte('Tout a eu sa réponse',240,236,largeur=360,style='font-size:16px;text-align:center;color:#595959')
sc(M,'marque-etat-vide','Au centre d’une carte, pour dire « c’est fait ».','<div class="libre">'+I(il)+'</div>')
il=carte(K(840,400),230,120,380,220,4); il.liaison(420,70,50,actif=True); marque(il,420,44,1)
sc(M,'marque-au-dessus','Posé au-dessus d’un écran, relié par un câble.','<div class="libre">'+I(il)+'</div>')
# --- surlignage
S='Surlignage'
def note(corps,titre='Point hebdo',w=420,h=250,fs=18):
    il=K(840,360); il.html(f'<div class="p carte" style="left:{(840-w)//2}px;top:40px;width:{w}px;height:{h}px"></div>'); il.texte(titre,(840-w)//2+26,62,style='font-size:20px;font-weight:600')
    il.html(f'<div class="p t-liste" style="left:{(840-w)//2+26}px;top:104px;width:{w-52}px;font-size:{fs}px;line-height:{int(fs*1.55)}px">{corps}</div>'); return '<div class="libre">'+I(il)+'</div>'
H=lambda t:f'<span class="surligne-sable" style="line-height:inherit">{t}</span>'
sc(S,'surl-long-texte','Un mot clé dans un long texte (notes, compte rendu).',note(f'Le client valide le planning. Il souhaite décaler la pose {H("au 12 mars")} et garder la même équipe. Le solde sera réglé à la livraison, comme prévu au départ.',h=250))
sc(S,'surl-message-court','Dans un message court, d’une ou deux lignes.',note(f'Votre séance est {H("demain à 9 h 30")}.',titre='Cabinet des Lilas',h=130))
sc(S,'surl-sous-titre','Sur le sous-titre d’une carte.',note(f'Complet, {H("tout est confirmé")}',titre='Demain · mercredi',h=130))
sc(S,'surl-ia-a-trouve','Sur ce que l’IA vient de repérer dans un document.',note(f'Article 4. Le présent contrat est conclu pour douze mois. {H("Il se renouvelle sauf préavis de 60 jours")}, adressé par courrier recommandé au siège.',titre='Contrat de maintenance',h=250))
# --- tuiles et ronds
U='Tuiles et ronds (ta sélection Figma)'
il=K(840,400)
for x in(250,420,590): il.html(f'<div class="p" style="left:{x}px;top:90px;width:1px;height:90px;background:#CECBCA"></div>')
il.html('<div class="p" style="left:250px;top:180px;width:341px;height:1px;background:#CECBCA"></div>'); il.liaison(420,120,100,actif=True)
for x,c,co in((250,'phone','#F0803C'),(420,'calendar-days','#8B5CF6'),(590,'bell','#16A37B')): il.tuile(c,x-32,52,64,co)
carte(il,290,220,260,140,2)
sc(U,'tuile-acteurs','Tuiles en couleur : les fonctions importantes, reliées au résultat.','<div class="libre">'+I(il)+'</div>')
il=K(840,400); il.html('<div class="p carte" style="left:250px;top:40px;width:340px;height:290px"></div>')
for k,(c,t,co) in enumerate([('phone','Répondre aux appels','#F0803C'),('arrows-right-left','Déplacer','#8B5CF6'),('bell','Rappeler','#16A37B')]): il.tuile(c,276,66+k*86,50,co); il.texte(t,346,80+k*86,style='font-size:19px')
sc(U,'tuile-liste','Tuiles en couleur dans une liste de fonctions.','<div class="libre">'+I(il)+'</div>')
il=K(840,300)
for k,c in enumerate(['whatsapp','slack','instagram','facebook','shopify']): il.rond(c,190+k*100,100,60)
sc(U,'rond-integrations','Rangée de ronds : les outils avec lesquels ça marche.','<div class="libre">'+I(il)+'</div>')
il=carte(K(840,400),250,90,340,230,4,titre='Messages'); il.rond('whatsapp',556,62,60)
sc(U,'rond-canal','Un seul rond, posé sur le coin d’une carte : d’où vient l’info.','<div class="libre">'+I(il)+'</div>')
extra='''<style>.sc{overflow:clip;width:1140px;margin:0 auto;padding:40px 0;background:#F7F5F3}.duo{display:grid;grid-template-columns:1fr 1fr;border-block:1px solid #D6D0C8;border-inline:1px solid #D6D0C8}
.ca{position:relative;min-height:380px;display:flex;flex-direction:column;justify-content:center}.ca+.ca{border-left:1px solid #D6D0C8}.ca:has(>div[style*='z-index:3']){z-index:3}.col{background:#EFEAE4}.ferme{overflow:clip}.ca .illu-case{width:100%}
.ca.col.ferme{justify-content:flex-end}.vide{padding:40px}.tx{display:flex;flex-direction:column;gap:6px;font-size:19px;color:#595959}.tx b{font-size:28px;color:#1A1A1A;font-weight:600}.suite{height:90px;display:flex;align-items:center;justify-content:center;font-size:20px;color:#8A847D}.suite b{font-weight:500}
.libre{width:840px;margin:0 auto}.sc:has(>.libre){width:880px}.large .bande{display:none}.large .grille{border:1px solid #D6D0C8;width:1140px}.espace{display:none}</style>'''
s.html(extra); s.pied('x','x',{'a':[('a','#')]},[('a','#')],'x'); open('scenes.html','w',encoding='utf8').write(s.page())
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='chrome'); t=b.new_page(viewport={'width':1300,'height':900},device_scale_factor=1.5); t.emulate_media(reduced_motion='reduce')
    t.goto(pathlib.Path('scenes.html').resolve().as_uri()); t.wait_for_timeout(1200); t.add_style_tag(content='.nav{display:none!important}[data-anim]{opacity:1!important;transform:none!important}')
    for g,i,q in C:
        t.locator('#sc-'+i).screenshot(path=f'img/{i}.png'); Image.open(f'img/{i}.png').convert('RGB').save(f'img/{i}.jpg',quality=88); os.remove(f'img/{i}.png')
    b.close()
json.dump(C,open('cas.json','w',encoding='utf8'),ensure_ascii=False); print(len(C))
th=[]
W=560
o=Image.new('RGB',(W*4,0x1000),'white'); x=y=mh=0
for k,(g,i,q) in enumerate(C):
    im=Image.open(f'img/{i}.jpg'); im=im.resize((W-10,int(im.height*(W-10)/im.width))); 
    if x>=W*4: x=0;y+=mh+10;mh=0
    o.paste(im,(x,y)); x+=W; mh=max(mh,im.height)
o.crop((0,0,W*4,y+mh)).save('./planche.jpg',quality=85)

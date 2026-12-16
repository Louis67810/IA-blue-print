"""Contrôle : la page en mouvement, à plusieurs instants, en vrai défilement."""
import pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
S='captures/_'
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome')
    for nom,l,h in (('d',1440,900),('m',390,844)):
        t=b.new_page(viewport={'width':l,'height':h}); t.on('pageerror',lambda e:print('ERR',e)); t.goto(pathlib.Path('index.html').resolve().as_uri())
        o=Image.new('RGB',(4*720,6*450) if nom=='d' else (8*200,3*433),'#888')
        for r,sel in enumerate(('.hero__illu--mobile' if nom=='m' else '.hero__illu','.relais__mobile' if nom=='m' else '.relais__large','#cle .grille','#fuite .et','#decisions .grille')):
            t.evaluate("s=>{const e=document.querySelector(s).getBoundingClientRect();scrollTo({top:scrollY+e.top-Math.max(20,(innerHeight-e.height)/2),behavior:'instant'})}",sel)
            for k in range(4):
                t.wait_for_timeout(1500 if k else 900); t.screenshot(path=S+'x.png'); i=Image.open(S+'x.png').convert('RGB')
                if nom=='d': o.paste(i.resize((720,450)),(k*720,r*450))
                else: o.paste(i.resize((196,424)),(((r*4+k)%8)*200,(r*4+k)//8*433))
        print(nom,'déborde',t.evaluate('document.documentElement.scrollWidth-innerWidth'))
        if nom=='d':
            t.mouse.move(5,5); t.evaluate("document.querySelector('.et').scrollIntoView({block:'center'})")
            for k in range(4): t.wait_for_timeout(4200); t.screenshot(path=S+'x.png'); o.paste(Image.open(S+'x.png').convert('RGB').resize((720,450)),(k*720,2250))
        o.save(S+f'film-{nom}.png')
    t=b.new_page(viewport={'width':1440,'height':900},reduced_motion='reduce'); t.goto(pathlib.Path('index.html').resolve().as_uri()); t.wait_for_timeout(500)
    print('animations réduites, en cours :',t.evaluate("document.getAnimations().filter(a=>a.playState==='running').length")); b.close()

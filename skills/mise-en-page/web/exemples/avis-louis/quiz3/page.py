"""Monte quiz-3.html : variantes d'animation vivantes, puis les illustrations animées de la page Sillage."""
import sys, os, re, json, pathlib
sys.dont_write_bytecode = True; sys.path.insert(0, '.')
import scenes; from scenes import kit
R = os.path.expanduser('~/.claude/skills/'); sys.path.insert(0, R + 'mise-en-page/web/site'); import site_web as site
SIL = os.path.abspath('../../site-sillage'); sys.path.insert(0, SIL)
def frag(il):
    return re.sub(r'src="((?:pieces|illustrations)/[^"]+)"', lambda m: f'src="{kit._data(os.path.join(kit.ICI, m.group(1)))}"', il.fragment())
Q = [dict(id=i, q=q, p=p, v=[dict(n=n, **(dict(et=v) if isinstance(v, str) else dict(w=v.w, h=v.h, f=frag(v), s=int(i == 'apres' and 'survol' in n)))) for n, v in vs]) for i, q, p, vs in scenes.Q]
ET = ''
if '--sans-page' not in sys.argv:
    import illus_hero, illus_outils, illus_bento, illus_regles
    P = [('hero', 'Page Sillage : le hero', illus_hero.hero), ('outils', 'Page Sillage : les outils se branchent', illus_outils.outils),
         ('suivi', 'Page Sillage : « Une réponse sans attendre »', illus_bento.suivi), ('echange', 'Page Sillage : « Des échanges vite réglés »', illus_bento.echange),
         ('retour', 'Page Sillage : « Des retours sans paperasse »', illus_bento.retour), ('decision-page', 'Page Sillage : « Vous tranchez, c’est tout »', illus_bento.decision),
         ('brancher', 'Page Sillage : onglet Brancher', illus_outils.brancher), ('regler', 'Page Sillage : onglet Régler', illus_regles.regler), ('laisser', 'Page Sillage : onglet Laisser faire', illus_hero.laisser_faire),
         ('avant', 'Page Sillage : le soir, sans Sillage', illus_regles.avant), ('apres-page', 'Page Sillage : le soir, avec Sillage', illus_regles.apres)]
    for i, q, f in P:
        il = f(); Q.append(dict(id='page-' + i, q=q, p='Le dessin et le mouvement ensemble.', v=[dict(n='', w=il.w, h=il.h, f=frag(il), s=0)]))
    A = {'brancher': illus_outils.brancher, 'regler': illus_regles.regler, 'laisser': illus_hero.laisser_faire}
else: A = {}
s = site.Site('T', cta=('Essayer', '#'))
s.etapes('et', 'x', [dict(icone=i, onglet=o, titre=t, texte=x, illustration=A[k]() if k in A else None) for i, o, t, x, k in (
    ('link', 'Brancher', 'Reliez vos comptes', 'Connectez Shopify, Gmail, WhatsApp et Instagram.', 'brancher'), ('adjustments-horizontal', 'Régler', 'Fixez vos règles', 'Délai de retour, échanges acceptés : il s’en tient à vos choix.', 'regler'),
    ('check-circle', 'Laisser faire', 'Retournez à votre boutique', 'Votre téléphone ne vous appelle que pour une décision.', 'laisser'))], auto=5, barre='bas')
s.pied_html = ''
ET = s.page().replace('</style>', '.entete,.espace,.bande{display:none!important}body,.page{background:#F7F5F3;min-height:0}.grille-section{padding:0!important}html{overflow:hidden}.page::before,.page::after{display:none}</style>', 1)
css = kit.css_autonome(open(os.path.join(kit.ICI, 'kit.css'), encoding='utf8').read()); js = open(os.path.join(kit.ICI, 'anim.js'), encoding='utf8').read()
J = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
H = '''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Quiz 3 : les animations</title><style>__CSS__
*{box-sizing:border-box}body{margin:0;background:#F7F5F3;color:#1A1A1A;font:500 16px/1.5 "Inter Tight",Inter,system-ui,sans-serif}
main{width:min(1240px,100%);margin:auto;padding:20px 20px 32px;display:flex;flex-direction:column;gap:18px}
header{display:flex;justify-content:space-between;gap:16px;color:#6B6560;font-size:15px}.barre{height:4px;border-radius:4px;background:#E6DFD8}.barre i{display:block;height:100%;border-radius:4px;background:#1A1A1A;transition:width .2s}
h1{font-size:26px;line-height:1.25;font-weight:600;letter-spacing:-.02em;margin:0;text-wrap:balance}#s{margin:4px 0 0;color:#6B6560}
#v{display:grid;gap:16px;grid-template-columns:repeat(var(--c),minmax(0,1fr))}
.va{display:flex;flex-direction:column;gap:10px;min-width:0}.va h2{font-size:17px;font-weight:600;margin:0;line-height:1.3}
.sc{position:relative;border:1px solid #D6D0C8;border-radius:12px;overflow:hidden;background:#F7F5F3}.sc>.in{position:absolute;left:0;top:0;transform-origin:0 0}.sc iframe{display:block;position:relative;border:0;transform-origin:0 0;width:1200px;height:530px}
.q{font:inherit;cursor:pointer;border-radius:100px;border:1px solid #D6D0C8;background:#fff;color:#1A1A1A;min-height:44px;padding:0 14px;font-size:15px}.q:hover{border-color:#8A847D}.q:focus-visible,textarea:focus-visible{outline:2px solid #2C95DB;outline-offset:2px}.q[aria-pressed=true],.q.noir{background:#1A1A1A;color:#fff;border-color:#1A1A1A}
.rep{display:grid;grid-template-columns:1fr 1.3fr 1fr;gap:8px}.pq{display:flex;flex-wrap:wrap;gap:6px}.pq .q{min-height:34px;font-size:14px;padding:0 12px}
.bas{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap}textarea{font:inherit;width:100%;border:1px solid #D6D0C8;border-radius:12px;padding:12px 14px;background:#fff;color:inherit;resize:vertical;min-height:50px}
#f ul{list-style:none;margin:0;padding:0}#f li{display:grid;grid-template-columns:1fr auto;gap:12px;align-items:center;padding:10px 0;border-top:1px solid #E6DFD8}#sortie{min-height:180px;font-size:14px}[hidden]{display:none!important}
@media(max-width:1000px){#v{grid-template-columns:repeat(min(var(--c),2),minmax(0,1fr))}}@media(max-width:640px){#v{grid-template-columns:minmax(0,1fr)}h1{font-size:21px}}
</style></head><body><main id="q"><header><span id="g">Quiz 3, les animations</span><span id="n"></span></header><div class="barre"><i id="b"></i></div><div><h1 id="t"></h1><p id="s"></p></div>
<div id="v"></div><textarea id="c" rows="1" placeholder="Autre chose ? Une autre idée, un mélange de deux… (facultatif)" aria-label="Précision"></textarea>
<div class="bas"><button class="q" id="av">Précédent</button><button class="q" id="re">Rejouer</button><button class="q noir" id="ap">Suivant</button></div></main>
<main id="f" hidden><h1>Copie tes réponses et colle-les dans la conversation</h1><div><button class="q noir" id="cp">Copier mes réponses</button></div><textarea id="sortie" readonly aria-label="Tes réponses"></textarea><ul id="l"></ul></main>
<script>__JS__</script><script>const D=__D__,ET=__ET__,K='avis-ruff-15-12-quiz3',POUR={oui:['On comprend la cause','Bon rythme','Élégant','Attire l’œil au bon endroit','Donne vie'],non:['Trop lent','Trop rapide','Trop voyant','Trop discret','Gadget','On ne comprend pas','Pas beau']};POUR['ça dépend']=['Seulement pour le moment important','Seulement dans un hero','Pas deux fois par page','À ralentir','À accélérer','Autre couleur'];
let R={};try{R=JSON.parse(localStorage.getItem(K))||{}}catch(e){}const $=i=>document.getElementById(i),garde=()=>{try{localStorage.setItem(K,JSON.stringify(R))}catch(e){}},el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e};
const fait=d=>d.v.every((_,i)=>((R[d.id]||{})[i]||{}).r);let k=D.findIndex(d=>!fait(d));if(k<0)k=D.length;
const tailler=()=>document.querySelectorAll('.sc').forEach(s=>{const i=s.firstElementChild,z=Math.min(s.clientWidth/+s.dataset.w,+s.dataset.m||9);i.style.transform=`scale(${z})`;s.style.height=+s.dataset.h*z+2+'px';if(s.dataset.m)i.style.left=Math.max(0,(s.clientWidth-s.dataset.w*z)/2)+'px'});
function rangee(d,i){const z=el('div','rep'),p=el('div','pq'),maj=()=>{const r=(R[d.id]||{})[i]||{};z.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.r===r.r));p.replaceChildren(...(r.r?POUR[r.r]:[]).map(x=>{const b=el('button','q',x);b.setAttribute('aria-pressed',(r.p||[]).includes(x));b.onclick=()=>{const a=r.p||[];r.p=a.includes(x)?a.filter(y=>y!==x):a.concat(x);garde();maj()};return b}))};
[['oui','Oui'],['ça dépend','Ça dépend'],['non','Non']].forEach(([v,t])=>{const b=el('button','q',t);b.dataset.r=v;b.onclick=()=>{const o=R[d.id]=R[d.id]||{};o[i]={r:v,p:(o[i]||{}).r===v?o[i].p||[]:[]};garde();maj()};z.append(b)});maj();return[z,p]}
function voir(){const fin=k>=D.length;$('q').hidden=fin;$('f').hidden=!fin;if(fin){$('v').replaceChildren();return bilan()}const d=D[k];$('n').textContent=(k+1)+' / '+D.length;$('b').style.width=100*k/D.length+'%';$('t').textContent=d.q;$('s').textContent=d.p;$('s').hidden=!d.p;$('c').value=(R[d.id]||{}).c||'';$('av').disabled=!k;
const seul=d.v.length===1,et='et'in d.v[0];$('v').style.setProperty('--c',seul||et?1:d.v.length===4?2:3);window.Anim.scenes.clear();
$('v').replaceChildren(...d.v.map((v,i)=>{const a=el('section','va'),s=el('div','sc');if(v.n)a.append(el('h2','','ABCD'[i]+'. '+v.n));if(et){const f=el('iframe');f.title=v.n;f.srcdoc=ET.replace('data-barre="bas"><div','data-barre="'+v.et+'"><div');s.dataset.w=1200;s.dataset.h=530;s.dataset.m=.62;s.append(f)}else{const n=el('div','in');const m=seul?20:0;n.innerHTML=v.f;n.style.padding=m+'px';s.dataset.w=v.w+2*m;s.dataset.h=v.h+2*m;if(seul)s.dataset.m=Math.min(1,520/v.h);s.append(n);if(v.s)s.onmouseenter=()=>Anim.rejouer(n.firstElementChild)}a.append(s,...rangee(d,i));return a}));tailler();Anim.init($('v'));scrollTo(0,0)}
function texte(){return 'Mes réponses (quiz 3, animations, 15/12) :\\n'+D.map(d=>{const o=R[d.id]||{};return '- '+d.id+' : '+d.v.map((v,i)=>{const r=o[i]||{};return (v.n?'ABCD'[i]+' ('+v.n+') = ':'')+(r.r||'pas répondu')+((r.p||[]).length?' [pourquoi : '+r.p.join(', ')+']':'')}).join(' ; ')+(o.c?' (note : '+o.c+')':'')}).join('\\n')}
function bilan(){$('sortie').value=texte();$('l').replaceChildren(...D.map((d,i)=>{const li=el('li'),b=el('button','q',fait(d)?'Revoir':'Répondre');b.onclick=()=>{k=i;voir()};li.append(el('span','',d.q),b);return li}))}
$('c').oninput=()=>{const d=D[k];(R[d.id]=R[d.id]||{}).c=$('c').value.trim();garde()};$('av').onclick=()=>{if(k)k--;voir()};$('ap').onclick=()=>{k++;voir()};$('re').onclick=()=>{document.querySelectorAll('#v .illu').forEach(Anim.rejouer);document.querySelectorAll('#v iframe').forEach(f=>f.srcdoc=f.srcdoc)};addEventListener('resize',tailler);
$('cp').onclick=async()=>{const s=$('sortie');let ok=false;try{await navigator.clipboard.writeText(s.value);ok=true}catch(e){s.focus();s.select();try{ok=document.execCommand('copy')}catch(e){}}$('cp').textContent=ok?'Copié':'Sélectionné : fais Ctrl + C'};voir()</script></body></html>'''
# données posées en dernier : leur texte ne doit jamais être relu comme un repère
for a, b in (('__CSS__', css), ('__JS__', js), ('__ET__', J(ET)), ('__D__', J(Q))): H = H.replace(a, b, 1)
open('quiz-3.html', 'w', encoding='utf8').write(H); print(len(H) // 1000, 'ko', len(Q), 'écrans')

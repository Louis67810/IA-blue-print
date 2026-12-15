import json,base64
C=json.load(open('cas.json',encoding='utf8'))
N=len(C)
D=[dict(g=g,id=i,q=q,img='data:image/jpeg;base64,'+base64.b64encode(open(f'img/{i}.jpg','rb').read()).decode()) for g,i,q in C]
h='''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Quiz 2 : héros, couleurs, icônes</title><style>
*{box-sizing:border-box}html,body{height:100%}body{margin:0;background:#F7F5F3;color:#1A1A1A;font:500 16px/1.5 "Inter Tight",Inter,system-ui,sans-serif;display:flex;flex-direction:column;align-items:center}
main{width:min(1000px,100%);padding:20px 20px 28px;flex:1;display:flex;flex-direction:column;gap:16px}
header{display:flex;justify-content:space-between;gap:16px;color:#6B6560;font-size:15px}.barre{height:4px;border-radius:4px;background:#E6DFD8}.barre i{display:block;height:100%;border-radius:4px;background:#1A1A1A;transition:width .2s}
h1{font-size:24px;line-height:1.3;font-weight:600;letter-spacing:-.02em;margin:0;text-wrap:balance}
.vue{background:#F7F5F3;border:1px solid #D6D0C8;border-radius:12px;overflow:hidden;display:flex;justify-content:center;align-items:center}.vue img{display:block;max-width:100%;max-height:50vh}
.rep{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}button{font:inherit;cursor:pointer;border-radius:100px;border:1px solid #D6D0C8;background:#fff;color:#1A1A1A;min-height:52px;padding:0 18px;font-size:17px}
button:hover{border-color:#8A847D}button:focus-visible,textarea:focus-visible{outline:2px solid #2C95DB;outline-offset:2px}button[aria-pressed=true],.noir{background:#1A1A1A;color:#fff;border-color:#1A1A1A}
textarea{font:inherit;width:100%;border:1px solid #D6D0C8;border-radius:12px;padding:12px 14px;background:#fff;color:inherit;resize:vertical;min-height:52px}
.pq{display:flex;flex-wrap:wrap;gap:8px;align-items:center}.pq span{color:#6B6560;font-size:15px;margin-right:4px}.pq button{min-height:38px;font-size:15px;padding:0 14px}nav{display:flex;justify-content:space-between;gap:10px}nav button{min-height:44px;font-size:15px}kbd{font:inherit;color:#8A847D;font-size:13px;margin-left:6px}button[aria-pressed=true] kbd{color:#C9C3BC}
.fin li{display:grid;grid-template-columns:1fr auto;gap:12px;padding:10px 0;border-top:1px solid #E6DFD8}.fin ul{list-style:none;margin:0;padding:0}.fin li button{min-height:34px;font-size:14px;padding:0 14px}#sortie{min-height:150px;font-size:14px}
[hidden]{display:none!important}@media(max-width:600px){kbd{display:none}.vue img{max-height:none;width:100%}h1{font-size:20px}}
</style></head><body><main id="q"><header><span id="g"></span><span id="n"></span></header><div class="barre"><i id="b"></i></div><h1 id="t"></h1><div class="vue"><img id="im" alt=""></div>
<div class="rep"><button data-r="oui">Oui<kbd>O</kbd></button><button data-r="non">Non<kbd>N</kbd></button><button data-r="ça dépend">Ça dépend<kbd>D</kbd></button></div>
<div class="pq" id="pq" hidden></div>
<textarea id="c" rows="1" placeholder="Autre chose ? (facultatif)" aria-label="Précision"></textarea><nav><button id="av">Précédent</button><button id="ap" class="noir">Suivant (Entrée)</button></nav></main>
<main id="f" class="fin" hidden><h1>Copie tes réponses et colle-les dans la conversation</h1><div><button class="noir" id="cp">Copier mes réponses</button></div><textarea id="sortie" readonly aria-label="Tes réponses"></textarea><ul id="l"></ul></main>
<script>const D=__D__,K='avis-ruff-15-12-quiz2',POUR={oui:['Bonne taille','Simple','Les couleurs ont un sens','On comprend tout de suite','L’œil sait où aller','Beau détail'],non:['Trop gros','Trop petit','Trop de couleurs','Trop de choses','Trop vide, trop triste','On ne comprend pas','Pas cohérent','Pas beau']};POUR['ça dépend']=POUR.oui.concat(POUR.non);let R={};try{R=JSON.parse(localStorage.getItem(K))||{}}catch(e){}const $=i=>document.getElementById(i);let k=D.findIndex(d=>!(R[d.id]||{}).r);if(k<0)k=D.length;
const garde=()=>{try{localStorage.setItem(K,JSON.stringify(R))}catch(e){}};
function voir(){const fin=k>=D.length;$('q').hidden=fin;$('f').hidden=!fin;if(fin)return bilan();const d=D[k],r=R[d.id]||{};$('g').textContent=d.g;$('n').textContent=(k+1)+' / '+D.length;$('b').style.width=100*k/D.length+'%';$('t').textContent=d.q+' C’est bon comme ça ?';$('im').src=d.img;$('im').alt=d.q;$('c').value=r.c||'';document.querySelectorAll('[data-r]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.r===r.r));$('av').disabled=!k;const z=$('pq');z.hidden=!r.r;if(r.r){const t=document.createElement('span');t.textContent='Pourquoi ?';z.replaceChildren(t,...POUR[r.r].map(x=>{const b=document.createElement('button');b.textContent=x;const on=(r.p||[]).includes(x);b.setAttribute('aria-pressed',on);b.onclick=()=>{const q=R[d.id],a=q.p||[];q.p=a.includes(x)?a.filter(y=>y!==x):a.concat(x);garde();voir()};return b}))}}
function rep(v){const d=D[k],o=R[d.id]||{};R[d.id]={r:v,c:$('c').value.trim(),p:o.r===v?(o.p||[]):[]};garde();voir();if(document.activeElement)document.activeElement.blur()}
function bilan(){$('sortie').value='Mes réponses (quiz 2 du 15/12) :\\n'+D.map(d=>{const r=R[d.id]||{};return '- '+d.id+' : '+(r.r||'pas répondu')+((r.p||[]).length?' [pourquoi : '+r.p.join(', ')+']':'')+(r.c?' ('+r.c+')':'')}).join('\\n');$('l').replaceChildren(...D.map((d,i)=>{const li=document.createElement('li'),s=document.createElement('span'),b=document.createElement('button');s.textContent=d.q;b.textContent=(R[d.id]||{}).r||'Répondre';b.onclick=()=>{k=i;voir()};li.append(s,b);return li}))}
document.querySelectorAll('[data-r]').forEach(b=>b.onclick=()=>rep(b.dataset.r));$('c').oninput=()=>{const d=D[k];R[d.id]={...R[d.id],c:$('c').value.trim()};garde()};$('av').onclick=()=>{if(k)k--;voir()};$('ap').onclick=()=>{k++;voir()};
$('cp').onclick=async()=>{const s=$('sortie');let ok=false;try{await navigator.clipboard.writeText(s.value);ok=true}catch(e){s.focus();s.select();try{ok=document.execCommand('copy')}catch(e){}}$('cp').textContent=ok?'Copié':'Sélectionné : fais Ctrl + C'};
addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.tagName!=='BUTTON'&&!e.shiftKey&&k<D.length&&(R[D[k].id]||{}).r){e.preventDefault();k++;voir();document.activeElement.blur();return}if(e.target.tagName==='TEXTAREA'||e.ctrlKey||e.metaKey||k>=D.length)return;const v={o:'oui',n:'non',d:'ça dépend'}[e.key.toLowerCase()];if(v){e.preventDefault();rep(v)}});voir()</script></body></html>'''
open('quiz-2.html','w',encoding='utf8').write(h.replace('__D__',json.dumps(D,ensure_ascii=False)))
from playwright.sync_api import sync_playwright; import pathlib
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='chrome'); t=b.new_page(viewport={'width':1200,'height':900}); er=[]; t.on('pageerror',lambda e:er.append(str(e)))
    t.goto(pathlib.Path('quiz-2.html').resolve().as_uri()); S='./'
    t.keyboard.press('n'); t.click('text=Trop gros'); t.click('text=Trop de couleurs'); t.wait_for_timeout(200); t.screenshot(path=S+'quiz.png'); print('haut',t.evaluate('document.documentElement.scrollHeight'))
    t.keyboard.press('Enter'); t.click('#ap') if 'Trop' in t.inner_text('#pq') else None
    t.reload(); print('reprise :',t.inner_text('#n'))
    while t.is_visible('#q'): t.keyboard.press('o'); t.click('#ap')
    print(t.input_value('#sortie')[:330]); print(len(D),er)
    t.set_viewport_size({'width':390,'height':800}); print('mobile',t.evaluate('document.documentElement.scrollWidth-innerWidth')); b.close()

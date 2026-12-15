import pathlib,sys
from playwright.sync_api import sync_playwright
S='./'
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='chrome'); t=b.new_page(viewport={'width':1360,'height':900}); t.on('pageerror',lambda e:print('ERR',e)); t.on('console',lambda m:m.type=='error' and print('console',m.text))
    t.goto(pathlib.Path('quiz-3.html').resolve().as_uri()); n=int(t.inner_text('#n').split('/')[1])
    for k in range(n):
        t.wait_for_timeout(2300); t.screenshot(path=S+f'q{k}.png',full_page=True)
        t.click('[data-r=oui] >> nth=0'); t.click('.pq .q >> nth=1'); t.click('#ap')
    print(t.input_value('#sortie')[:500]); t.reload(); print('reprise', t.inner_text('#n'))
    t.set_viewport_size({'width':390,'height':800}); t.reload(); t.wait_for_timeout(600); print('mobile déborde', t.evaluate('document.documentElement.scrollWidth-innerWidth')); b.close()

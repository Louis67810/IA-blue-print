import sys,pathlib
from playwright.sync_api import sync_playwright
src,pre=sys.argv[1],sys.argv[2]; sel=sys.argv[3:]
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='chrome'); err=[]
    for w in (1440,390):
        t=b.new_page(viewport={'width':w,'height':900}); t.on('pageerror',lambda e:err.append(str(e))); t.emulate_media(reduced_motion='reduce')
        t.goto(pathlib.Path(src).resolve().as_uri()); t.wait_for_timeout(900)
        print(w,'débord',t.evaluate('document.documentElement.scrollWidth-innerWidth'))
        for q in sel: t.locator(q).first.screenshot(path=f"./{pre}-{q.strip('#')}-{w}.png")
    print('erreurs',err); b.close()

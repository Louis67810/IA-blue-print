# Contrôle Playwright (Chrome) : débordement horizontal, erreurs console, captures pleine page
import os
from playwright.sync_api import sync_playwright
ICI = os.path.dirname(os.path.abspath(__file__))
url = 'file:///' + os.path.join(ICI, 'index.html').replace(os.sep, '/')
with sync_playwright() as p:
    nav = p.chromium.launch(channel='chrome')
    for l in (1440, 900, 390):
        pg = nav.new_page(viewport={'width': l, 'height': 900})
        err = []
        pg.on('console', lambda m: err.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: err.append(str(e)))
        pg.goto(url); pg.wait_for_timeout(600)
        # défiler pour déclencher les apparitions, puis revenir en haut
        h = pg.evaluate('document.body.scrollHeight')
        for y in range(0, h, 600): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(120)
        pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(1500)
        deb = pg.evaluate('document.documentElement.scrollWidth - innerWidth')
        large = pg.evaluate('''[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.right>innerWidth+1&&getComputedStyle(e).position!=='fixed'&&!e.closest('.illu')}).slice(0,5).map(e=>e.className)''')
        pg.screenshot(path=os.path.join(ICI, 'captures', f'page-{l}.png'), full_page=True)
        print(l, 'débord', deb, 'px · erreurs console', len(err), err[:3], '· éléments hors cadre', large)
    nav.close()

"""Section 05 entière, système web. python section.py"""
import os, sys, pathlib
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
sys.path.insert(0, os.path.expanduser('~/.claude/skills/mise-en-page/web/site')); import site_web as site
from illu_05A import il as a
from illu_05B import il as b
s = site.Site('Rendo', cta=('Essayer Rendo', '#essai'))
s.avant_apres('journee', 'Le soir, il ne reste rien à rappeler', surtitre='Votre journée',
    texte='Quand vous fermez le cabinet, les demandes de la journée sont déjà réglées.',
    avant=dict(etiquette='Sans Rendo', titre='Une pile de messages', illustration=a,
               texte='Entre deux séances, les appels manqués s’accumulent et se rappellent le soir, un par un.'),
    apres=dict(etiquette='Avec Rendo', icone='check-circle', titre='Une journée déjà réglée', illustration=b,
               texte='Chaque appel a eu sa réponse et demain est prêt : il ne vous reste que vos patients.'),
    lumieres=True, etiquettes=True)
f = os.path.join(ICI, 'section.html'); s.ecrire(f)
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    n = pw.chromium.launch(channel='chrome')
    for w, nom in ((1440, 'section.png'), (390, 'section-390.png')):
        t = n.new_page(viewport={'width': w, 'height': 1000}, device_scale_factor=2 if w == 390 else 1.5); t.emulate_media(reduced_motion='reduce')
        t.goto(pathlib.Path(f).as_uri()); t.wait_for_timeout(900)
        print(w, 'débord', t.evaluate('document.documentElement.scrollWidth-innerWidth'))
        t.screenshot(path=os.path.join(ICI, nom), full_page=True)
    n.close()

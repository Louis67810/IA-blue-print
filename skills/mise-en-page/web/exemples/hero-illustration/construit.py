# Nodal · page « Agent de relances » : hero famille 4 (illustration pure, dessinée par l'illustrateur), voir contenu.md
import os, sys, runpy
sys.path.insert(0, os.path.expanduser('~/.claude/skills/mise-en-page/web/site'))
import site_web as site
ICI = os.path.dirname(os.path.abspath(__file__))
il = runpy.run_path(os.path.join(ICI, 'illu.py'))['il']      # l'illustration 01-A de l'illustrateur

s = site.Site('Nodal', cta=('Créer mon agent de relances', '#'), logo=os.path.join(os.path.dirname(site.__file__), 'assets', 'logo-nodal.svg'),
              titre_page='Nodal · Agent de relances', description='Les factures en retard se relancent seules ; vous ne tranchez que l’exception.')
s.nav([('Produit', '#produit'), ('Agents', '#haut'), ('Intégrations', '#integrations'), ('Tarifs', '#tarifs')],
      lien_discret=('Se connecter', '#connexion'), forme='pastille')
s.hero('Vos factures se relancent sans vous.',
       'L’agent relance chaque client au bon moment, sur le bon ton, et ne vous dérange que pour décider.',
       badge='Agent de relances', secondaire=('Voir un exemple', '#exemple'), illustration=il)
print(s.ecrire(os.path.join(ICI, 'index.html')))

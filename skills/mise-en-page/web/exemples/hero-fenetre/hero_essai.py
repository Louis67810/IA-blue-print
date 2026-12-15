import sys, os
sys.path.insert(0, os.path.expanduser('~/.claude/skills/mise-en-page/web/site'))
import site_web as site
s = site.Site('Nodal', cta=('Créer un agent', '#'))
s.nav([('Produit', '#haut'), ('Agents', '#a'), ('Tarifs', '#t')], lien_discret=('Se connecter', '#'), forme='pastille')
s.hero('Vos tâches répétitives se font sans vous.', 'Nodal crée des agents IA qui exécutent vos tâches de bout en bout.',
       badge='Nouveau', secondaire=('Voir une démo', '#'),
       illustration=site.Fenetre(os.path.expanduser('~/.claude/skills/mise-en-page/web/site/assets/fenetre-exemple.png'), titre='Nodal', hauteur=520))
s.ecrire('hero-fenetre.html')

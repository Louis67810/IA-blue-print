# Nodal · page « Réserver une démo » : le hero seulement (famille 2, voir contenu.md)
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/mise-en-page/web/site'))
import site_web as site
ICI = os.path.dirname(os.path.abspath(__file__))

s = site.Site('Nodal', cta=('Créer un agent', '#'), logo=os.path.join(os.path.dirname(site.__file__), 'assets', 'logo-nodal.svg'), titre_page='Nodal · Réserver une démo',
              description='Réservez 30 minutes : on confie une de vos tâches à un agent, devant vous.')
s.nav([('Produit', '#produit'), ('Agents', '#agents'), ('Tarifs', '#tarifs'), ('Démo', '#haut')],
      lien_discret=('Se connecter', '#connexion'), forme='pastille')
resa = site.Reservation(
    qui='Camille', role='Équipe Nodal', titre='Démo Nodal', duree='30 min', lieu='Visio, lien envoyé par e-mail',
    points=['Une tâche que vous faites chaque semaine', 'L’agent qui la fait devant vous', 'Ce qu’il vous rend, et comment le vérifier'],
    portrait=site.avatars(1)[0])
s.hero('Voyez un agent faire vos tâches.',
       'Choisissez un créneau. On part d’une tâche que vous faites chaque semaine et on la confie à un agent devant vous.',
       badge='Démo de 30 minutes, en visio', illustration=resa, boutons=False)
print(s.ecrire(os.path.join(ICI, 'index.html')))

# Page « Agent de relances » · section 02 bento, posée avec le système web (mise-en-page/web/site)
import os, sys, importlib.util
B = os.path.expanduser('~/.claude/skills/mise-en-page/web/site')
sys.path.insert(0, B); import site_web as site
ICI = os.path.dirname(os.path.abspath(__file__))

def charge(n):   # chaque illu_N.py construit son kit.Illu dans la variable « il »
    sp = importlib.util.spec_from_file_location(f'illu_{n}', os.path.join(ICI, f'illu_{n}.py'))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.il

s = site.Site('Nodal', cta=('Créer mon agent de relances', '#'), titre_page='Nodal · Agent de relances',
              description='L’agent de relances de Nodal relance vos factures impayées au bon moment, sur le bon ton, dans vos outils.',
              logo=os.path.join(B, 'assets', 'logo-nodal.svg'))
s.nav([('L’agent', '#agent'), ('Comment ça marche', '#agent'), ('Questions', '#agent')], lien_discret=('Se connecter', '#'), forme='pastille')
# hero déjà fait (../hero-illustration), repris tel quel pour que la page ait son h1 ; son script n'est pas réécrit
src = open(os.path.join(ICI, '..', 'hero-illustration', 'illu.py'), encoding='utf8').read()
src = '\n'.join(l for l in src.splitlines() if not l.startswith(('il.ecrire', 'il.rendu', "print(")))
ns = {'__file__': os.path.join(ICI, '..', 'hero-illustration', 'illu.py')}; exec(src, ns)
s.hero(badge='Agent de relances', titre='Vos factures se relancent sans vous.',
       texte='L’agent relance chaque client au bon moment, sur le bon ton, et ne vous dérange que pour décider.',
       secondaire=('Voir un exemple', '#agent'), illustration=ns['il'])
s.bento('agent', surtitre='Ce qu’il fait', titre='Ce que l’agent fait pour vous',
        texte='Il relance comme vous le feriez si vous aviez le temps : avec tact, sans oubli et sans gaffe.',
        cases=[
            dict(icone='chat-bubble-left-right', etiquette='Le bon ton', titre='Un ton par client',
                 texte='Un bon payeur en retard reçoit un rappel aimable ; un retard qui se répète, une relance plus ferme.', illustration=charge(1)),
            dict(icone='pause-circle', etiquette='Arrêt net', titre='Il s’arrête à temps',
                 texte='Dès qu’un client paie ou répond, ses relances s’arrêtent. Aucun rappel gênant après paiement.', illustration=charge(2)),
            dict(icone='squares-2x2', etiquette='Vos outils', titre='Rien à changer',
                 texte='Il travaille dans votre logiciel de facturation et votre boîte mail, sans changer vos habitudes.', illustration=charge(3)),
            dict(icone='clock', etiquette='Historique', titre='Tout est tracé',
                 texte='Chaque relance envoyée reste visible, avec sa date et la réponse du client. Rien ne part sans trace.', illustration=charge(4)),
        ])
s.pied(titre='Nodal', description='Des agents IA qui font les tâches répétitives de votre PME.',
       colonnes={'Agents': [('Relances', '#'), ('Devis', '#')], 'Nodal': [('À propos', '#'), ('Contact', '#')]},
       mentions=[('Mentions légales', '#'), ('Confidentialité', '#')], copyright='© 2026 Nodal')
print(s.ecrire(os.path.join(ICI, 'index.html')))

"""Landing Sillage : python construit.py -> index.html + captures/page-*.png"""
import os, sys
sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.expanduser('~/.claude/skills/mise-en-page/web/site')]
import site_web as site, illus_hero as H, illus_outils as O, illus_bento as B, illus_regles as G, illus_mobile as M

s = site.Site('Sillage', cta=('Essayer Sillage', '#essai'), titre_page='Sillage · l’agent IA qui répond aux clients de votre boutique',
              description='Sillage suit les commandes, gère les retours et les échanges de votre boutique en ligne, et ne vous demande que ce qui mérite votre avis.')
s.nav([('Vos outils', '#outils'), ('Ce qu’il fait', '#ce-quil-fait'), ('Mise en route', '#mise-en-route'), ('Vos soirées', '#soirees'), ('Questions', '#faq')],
      lien_discret=('Se connecter', '#connexion'), forme='pastille')
s.hero('Vos clients ont leur réponse, vous gardez vos soirées.', 'Sillage suit les commandes, gère les retours et les échanges, et ne vous demande que ce qui mérite votre avis.',
       badge='Agent IA pour boutiques en ligne', secondaire=('Voir les étapes', '#mise-en-route'), illustration=H.hero(), illustration_mobile=M.hero())
# 03 : une seule grande illustration entre deux traits (pas de méthode dans le système)
s.html('<section class="grille-section" id="outils" style="overflow-x:clip">' + s._entete('Vos outils', 'Gardez vos outils, Sillage s’y branche',
       'Les commandes viennent de Shopify, les messages de Gmail, WhatsApp et Instagram. Sillage relie tout, vous ne déménagez rien.')
       + '<div class="bande" aria-hidden="true"></div><div class="c" style="padding:56px clamp(0px,3vw,44px)" data-anim>' + s._illu(O.outils(), kmin=.62, foyer=570) + '</div><div class="bande" aria-hidden="true"></div></section>')
s.bento('ce-quil-fait', surtitre='Ce qu’il fait', titre='L’après-vente avance sans vous attendre', texte='Suivi, échange, retour : chaque demande avance. Vous n’intervenez que pour trancher.', cases=[
    dict(icone='truck', etiquette='Suivi', titre='Une réponse sans attendre', texte='Un client demande où est sa commande ? Sillage lit le suivi et lui donne la date prévue.', illustration=B.suivi()),
    dict(icone='arrows-right-left', etiquette='Échanges', titre='Des échanges vite réglés', texte='La taille ne va pas ? Sillage vérifie votre stock et prépare l’échange avec votre client.', illustration=B.echange()),
    dict(icone='arrow-uturn-left', etiquette='Retours', titre='Des retours sans paperasse', texte='Sillage vérifie que la demande suit vos règles, puis envoie l’étiquette de retour au client.', illustration=B.retour()),
    dict(icone='hand-raised', etiquette='Décisions', titre='Vous tranchez, c’est tout', texte='Une demande sort de vos règles ? Elle vous arrive résumée, avec les choix possibles.', illustration=B.decision())])
s.etapes('mise-en-route', 'En place sans changer vos habitudes', [
    dict(icone='link', onglet='Brancher', titre='Reliez vos comptes', texte='Connectez Shopify, Gmail, WhatsApp et Instagram. Vos messages et vos commandes restent où ils sont.', illustration=O.brancher()),
    dict(icone='adjustments-horizontal', onglet='Régler', titre='Fixez vos règles', texte='Délai de retour, échanges acceptés, cas à vous remonter : Sillage s’en tient à vos choix.', illustration=G.regler()),
    dict(icone='check-circle', onglet='Laisser faire', titre='Retournez à votre boutique', texte='Sillage répond à vos clients. Votre téléphone ne vous appelle que pour une décision.', illustration=H.laisser_faire())],
    surtitre='Mise en route', texte='Vous reliez vos comptes, vous fixez vos règles, et Sillage prend les messages.', auto=7, barre='bas')
s.avant_apres('soirees', 'Le soir, la boutique est vraiment fermée',
    avant=dict(etiquette='Sans Sillage', titre='La deuxième journée commence', texte='Les messages de la journée vous attendent, et il faut rouvrir chaque commande pour répondre.', illustration=G.avant()),
    apres=dict(etiquette='Avec Sillage', icone='check-circle', titre='Plus rien ne vous attend', texte='Vos clients ont eu leur réponse dans la journée. Votre soirée commence quand vous fermez.', illustration=G.apres()),
    surtitre='Vos soirées', texte='Les mêmes messages, la même journée. Ce qui change, c’est ce qu’il en reste à 21 h.')
# trois questions attendent une réponse du client (IA annoncée ou non, données, essai) : voir contenu.md, non publiées
s.faq('faq', titre='Avant de lui confier vos clients', texte='Ce qu’il faut savoir avant de brancher votre boutique.', questions=[
    ('Dois-je changer d’outils ?', 'Non. Sillage se branche sur Shopify, Gmail, WhatsApp et Instagram. Vous continuez à les utiliser comme aujourd’hui.'),
    ('Que se passe-t-il quand il ne sait pas répondre ?', 'Il n’invente pas de réponse. La demande vous est transmise avec le message du client et les informations de sa commande.'),
    ('Peut-il rembourser un client sans mon accord ?', 'Il suit les règles que vous avez fixées. Tout ce qui en sort attend votre décision.'),
    ('Puis-je reprendre une conversation ?', 'Oui, depuis votre messagerie habituelle, comme avant.')],
    contact='Une question sur votre boutique ?', contact_bouton=('Nous écrire', '#contact'))
s.appel('Ce soir, laissez Sillage répondre', texte='Branchez vos outils, fixez vos règles, et gardez votre soirée pour autre chose.', surtitre='À vous', secondaire=('Lire les questions', '#faq'))
s.pied(titre='Vos clients ont leur réponse. Bonne soirée.', description='L’agent IA qui s’occupe de l’après-vente des petites boutiques en ligne.',
       colonnes={'Produit': [('Vos outils', '#outils'), ('Ce qu’il fait', '#ce-quil-fait'), ('Mise en route', '#mise-en-route'), ('Vos soirées', '#soirees')],
                 'Sillage': [('Questions', '#faq'), ('Nous écrire', '#contact'), ('Se connecter', '#connexion')]},
       mentions=[('Mentions légales', '#'), ('Confidentialité', '#')], copyright='© 2026 Sillage')
print(s.verifier()); s.ecrire(os.path.join(ICI, 'index.html')); s.captures(os.path.join(ICI, 'captures'))

# Nodal · blog : article SEO « Relancer une facture impayée » (hero famille 5 « spécial », voir mise-en-page/references/heros.md)
# Chaîne : copy (ce fichier + contenu.md) -> brief-illustration (briefs.md) -> illustrateur (illu.py) -> système web (site.article)
import os, sys, runpy
sys.path.insert(0, os.path.expanduser('~/.claude/skills/mise-en-page/web/site'))
import site_web as site
ICI = os.path.dirname(os.path.abspath(__file__))
figure = runpy.run_path(os.path.join(ICI, 'illu.py'))['il']

URL = 'https://nodal.example/blog/relancer-facture-impayee'
s = site.Site('Nodal', cta=('Créer mon agent de relances', '#'), logo=os.path.join(os.path.dirname(site.__file__), 'assets', 'logo-nodal.svg'),
              titre_page='Relancer une facture impayée : calendrier et modèles · Nodal',
              description='Quand et comment relancer une facture impayée : le calendrier J-3 à J+21, les mentions obligatoires, '
                          'des modèles de messages et que faire si le client conteste.')
s.nav([('Produit', '#produit'), ('Agents', '#agents'), ('Blog', '#blog'), ('Tarifs', '#tarifs')],
      lien_discret=('Se connecter', '#connexion'), forme='pastille', actif='Blog')

C = [
 ('h2', 'pourquoi', 'Pourquoi relancer tôt change tout'),
 ('p', 'Une facture en retard n’est presque jamais un refus de payer. Le plus souvent, elle est restée dans une boîte mail, '
       'attend une validation interne ou n’a pas été rapprochée du bon de commande. <strong>Plus la relance arrive tôt, plus elle reste '
       'un simple rappel</strong> : le client corrige un oubli, sans que la relation en souffre.'),
 ('p', 'À l’inverse, une facture qu’on laisse vieillir devient un sujet : il faut retrouver l’historique, justifier le montant, '
       'parfois menacer. Le but d’un bon calendrier de relance est donc simple : que chaque facture reçoive <em>le bon message au bon moment</em>, '
       'sans que vous ayez à y penser.'),
 ('h2', 'avant', 'Avant l’échéance : une facture qui se relance bien'),
 ('p', 'Une relance efficace commence sur la facture elle-même. Entre professionnels, certaines mentions sont obligatoires et '
       'vous serviront si le retard dure :'),
 ('liste', ['<strong>La date d’échéance</strong>, écrite en clair (pas seulement « 30 jours »).',
            '<strong>Le taux des pénalités de retard</strong> : au moins trois fois le taux d’intérêt légal ; à défaut d’accord, '
            'le taux de la BCE majoré de 10 points.',
            '<strong>L’indemnité forfaitaire de 40 €</strong> pour frais de recouvrement, due dès le premier jour de retard.',
            '<strong>Le bon contact</strong> : envoyez la facture à la comptabilité fournisseurs, pas seulement à votre interlocuteur.']),
 ('encadre', 'Délais de paiement', 'Sauf accord contraire, le délai est de 30 jours après la livraison ou la prestation. '
            'Convenu entre les parties, il ne peut pas dépasser 60 jours après la date de la facture, ou 45 jours fin de mois.'),
 ('h2', 'calendrier', 'Le calendrier de relance, étape par étape'),
 ('p', 'Quatre étapes suffisent dans la grande majorité des cas. Chacune a son ton et son canal : on monte en fermeté seulement si le silence dure.'),
 ('etapes', [('J-3 · Rappel amical', 'Un court message avant l’échéance : la facture, le montant, la date. Pas de reproche, c’est un service.'),
             ('J+3 · Relance courtoise', 'La date est passée : on demande simplement quand le règlement est prévu, facture jointe.'),
             ('J+10 · Relance ferme', 'Un ton plus net, par e-mail puis par téléphone, avec le rappel des pénalités prévues.'),
             ('J+21 · Mise en demeure', 'Un courrier recommandé avec accusé de réception, qui fixe un dernier délai avant recours.')]),
 ('figure', figure, 'Chaque étape a son message prêt ; une fois activée, la relance part seule le jour prévu.'),
 ('tableau', ['Étape', 'Canal', 'Ton', 'Ce qu’on demande'],
  [['J-3', 'E-mail', 'Amical', 'Rien : on informe'],
   ['J+3', 'E-mail', 'Courtois', 'Une date de règlement'],
   ['J+10', 'E-mail + appel', 'Ferme', 'Le paiement sous 8 jours'],
   ['J+21', 'Recommandé', 'Formel', 'Le paiement avant recours']]),
 ('h2', 'modeles', 'Trois modèles de messages à reprendre'),
 ('h3', 'Relance courtoise (J+3)'),
 ('encadre', 'Objet : Facture F-2291 · petit rappel', 'Bonjour Claire, la facture F-2291 de 4 800 € est arrivée à échéance le 2 décembre. '
            'Pouvez-vous nous indiquer la date de règlement prévue ? Je vous la remets en pièce jointe. Merci et bonne journée !'),
 ('h3', 'Relance ferme (J+10)'),
 ('encadre', 'Objet : Facture F-2291 · règlement en attente', 'Bonjour Claire, malgré notre message du 5 décembre, la facture F-2291 '
            'reste impayée. Merci de procéder au règlement sous 8 jours. Passé ce délai, les pénalités de retard et l’indemnité de 40 € '
            'prévues à nos conditions s’appliqueront.'),
 ('h3', 'Mise en demeure (J+21)'),
 ('p', 'Le courrier rappelle la facture, le montant, l’échéance, les relances déjà faites, et fixe un dernier délai (souvent 8 jours). '
       'Il doit contenir les mots « mise en demeure » : c’est lui qui fait courir les intérêts et ouvre la voie aux recours.'),
 ('appel', 'Laissez l’agent tenir ce calendrier', 'L’agent de relances de Nodal envoie chaque message au bon jour, sur le bon ton, '
           'et ne vous dérange que lorsqu’un client conteste.'),
 ('h2', 'contestation', 'Quand le client conteste'),
 ('p', 'Une contestation n’est pas un refus : c’est une information. Arrêtez les relances automatiques sur cette facture, '
       'répondez sur le fond (bon de livraison, devis signé, échange), et proposez une solution si elle a du sens : '
       'un avoir partiel, un échéancier, un geste. <strong>C’est la seule étape qui demande vraiment votre jugement.</strong>'),
 ('h2', 'recours', 'Après la mise en demeure : les recours'),
 ('p', 'Si rien ne bouge, deux voies existent. L’<strong>injonction de payer</strong>, demandée au tribunal de commerce entre professionnels, '
       'est rapide et ne demande pas d’audience si le client ne s’y oppose pas. Le <strong>recouvrement par un tiers</strong> (société spécialisée '
       'ou commissaire de justice) convient quand vous voulez déléguer. Dans les deux cas, les traces de vos relances seront vos meilleures pièces.'),
]
s.article('Relancer une facture impayée : le calendrier et les modèles qui marchent',
          'Quand relancer, sur quel ton, avec quelles mentions : la méthode en quatre étapes pour être payé sans abîmer la relation client.',
          'Gestion & trésorerie', ('Camille Bernard', 'Équipe Nodal', site.avatars(1)[0]),
          '2026-12-10', '10 décembre 2026', '7 min', C, fil=(('Accueil', '#'), ('Blog', '#blog')), url=URL)
s.faq('faq', 'Questions fréquentes sur les relances', [
  ('À partir de quand peut-on relancer une facture ?', 'Dès le lendemain de l’échéance pour une relance ; un rappel amical quelques jours avant l’échéance est aussi bien reçu.'),
  ('Les pénalités de retard sont-elles automatiques ?', 'Entre professionnels, elles sont dues dès le premier jour de retard, sans rappel préalable, à condition d’être prévues dans vos conditions et sur la facture.'),
  ('Combien de relances avant la mise en demeure ?', 'En général deux ou trois : une courtoise, une ferme avec appel, puis la mise en demeure par recommandé.'),
  ('Que faire si le client conteste la facture ?', 'Suspendre les relances sur cette facture, répondre sur le fond avec les pièces, et proposer une solution adaptée : avoir, échéancier ou geste commercial.'),
], surtitre='FAQ')
s.appel('Ne courez plus après vos paiements.', 'Créez votre agent de relances en quelques minutes : il suit le calendrier, vous gardez la décision.',
        surtitre='Agent de relances', secondaire=('Voir un exemple', '#exemple'))
s.pied('Des agents qui font le travail.', 'Nodal crée des agents IA qui exécutent les tâches répétitives des PME.',
       {'Produit': [('Agents', '#'), ('Intégrations', '#'), ('Tarifs', '#')], 'Ressources': [('Blog', '#blog'), ('Guides', '#'), ('Aide', '#')],
        'Entreprise': [('À propos', '#'), ('Contact', '#'), ('Carrières', '#')]},
       [('Mentions légales', '#'), ('Confidentialité', '#')], '© 2026 Nodal', actif='Blog', lettre=('La lettre de Nodal', 'Un conseil de gestion par mois, rien d’autre.'))
print(s.ecrire(os.path.join(ICI, 'index.html')))

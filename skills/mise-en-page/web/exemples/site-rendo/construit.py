import os, sys, runpy
B = os.path.expanduser('~/.claude/skills/mise-en-page/web/site')
sys.path.insert(0, B); import site_web as site
ICI = os.path.dirname(os.path.abspath(__file__))
TEL = 'telephone' in sys.argv            # python construit.py telephone -> index-telephone.html
LOT = {'02-A': 'v3/hero-tel' if TEL else 'v3/hero-carte', '04-A': 'v2/a', '03-A': 'v3/a', '03-C-tel': 'v3/a', '05-A': 'v2/c', '05-B': 'v2/c', '03-B': 'v3/b', '03-D': 'v3/b'}
_cache = {}
def illu(code):          # 02-A, 03-A … 05-B : variable `il` du script de l'illustrateur, lancé dans son dossier
    if code not in _cache:
        d = os.path.join(ICI, LOT.get(code, 'lot1')); f = os.path.join(d, f"illu_{code.replace('-', '')}.py")
        old = os.getcwd(); os.chdir(d)
        try: _cache[code] = (sys.path.insert(0, d), runpy.run_path(f, run_name='illu'))[1]['il']
        finally: os.chdir(old)
    return _cache[code]

s = site.Site('Rendo', cta=('Essayer Rendo', '#essai'),        # lien de l'essai à fournir par le client
              titre_page='Rendo · l’agent IA qui tient l’agenda de votre cabinet',   # 53 car.
              description='Rendo répond aux appels et messages de vos patients, pose, déplace et rappelle les '
                          'rendez-vous dans votre agenda, et remplit les annulations avec la liste d’attente.',  # ≈ 160 car.
              logo=None)                                          # logo à fournir ; sinon pastille bleue du système


s.nav([('Ce qu’il fait', '#ce-quil-fait'), ('Mise en route', '#mise-en-route'),
       ('Votre journée', '#journee'), ('Questions', '#faq')],
      lien_discret=('Se connecter', '#connexion'),               # à retirer si Rendo n'a pas d'espace client
      forme='pastille')


s.hero('Votre agenda se tient pendant que vous soignez.',
       'Rendo répond à vos patients, tient votre agenda et ne vous dérange que pour ce qui demande votre avis.',
       badge='Agent IA pour cabinets de santé',
       secondaire=('Voir une démo', '#demo'),                    # lien de la démo à fournir (vidéo ou prise de rendez-vous)
       illustration=illu('02-A'),                                 # 946 × 440, posée à sa largeur réelle
       decor=True,                                                # un seul arrière-plan : tuiles + lumières
       echelle_mini=.85 if TEL else .72, foyer=473 if TEL else 480)                               # foyer : x (px) donné par l'illustrateur (Rendo ou la carte « votre avis »)


s.bento('ce-quil-fait', surtitre='Ce qu’il fait', titre='Ce que Rendo fait à votre place',
        texte='Les appels, les déplacements, les rappels et les trous du planning : il s’en occupe, dans votre agenda.',
        cases=[
          dict(icone='phone', etiquette='Appels', titre='Il répond à chaque appel',
               texte='Au téléphone ou par message, le patient obtient un créneau, même quand vous êtes en séance.',
               illustration=illu('03-A')),
          dict(icone='arrows-right-left', etiquette='Déplacements', titre='Déplacer sans aller-retour',
               texte='Un patient veut changer d’heure ? Rendo lui propose une autre place et met l’agenda à jour.',
               illustration=illu('03-B')),
          dict(icone='bell', etiquette='Rappels', titre='Les rappels partent seuls',
               texte='Chaque patient reçoit un rappel avant sa séance, sans que personne au cabinet n’y pense.',
               illustration=illu('03-C-tel')),
          dict(icone='queue-list', etiquette='Liste d’attente', titre='Les trous se remplissent',
               texte='Une annulation libère une place ? Rendo la propose aux patients qui attendent un créneau.',
               illustration=illu('03-D')),
        ])
# 569 × 597 affichées ≈ 379 × 398 dans .case__illu (voir emplacements.md)


ETAPES = [('link', 'Brancher', 'Étape 01', 'Branchez votre agenda',
           'Rendo se connecte à l’agenda du cabinet. Vos rendez-vous restent où ils sont.'),
          ('adjustments-horizontal', 'Régler', 'Étape 02', 'Donnez-lui vos règles',
           'Durée des séances, jours d’ouverture, ce qui doit vous remonter : il suit vos choix.'),
          ('phone', 'Laisser faire', 'Étape 03', 'Retournez à vos patients',
           'Il répond aux appels et aux messages. Vous ne voyez que ce qui demande votre avis.')]
s.etapes('mise-en-route', 'Il s’installe dans votre agenda',
         [dict(icone=ic, onglet=o, titre=ti, texte=x) for ic, o, _n, ti, x in ETAPES], illustration=illu('04-A'),
         surtitre='Mise en route', texte='Pas de nouveau logiciel à apprendre : Rendo travaille dans l’agenda que le cabinet utilise déjà.')

s.avant_apres('journee', 'Le soir, il ne reste rien à rappeler',
              avant=dict(etiquette='Sans Rendo', titre='Une pile de messages', illustration=illu('05-A'),
                         texte='Entre deux séances, les appels manqués s’accumulent et se rappellent le soir, un par un.'),
              apres=dict(etiquette='Avec Rendo', titre='Une journée déjà réglée', icone='check-circle', illustration=illu('05-B'),
                         texte='Chaque appel a eu sa réponse et demain est prêt : il ne vous reste que vos patients.'),
              surtitre='Votre journée', texte='Quand vous fermez le cabinet, les demandes de la journée sont déjà réglées.')

s.faq('faq', titre='Vos questions avant d’essayer',
      texte='Ce qu’il faut savoir avant de brancher l’agenda de votre cabinet.',
      questions=[
        ('Faut-il changer d’agenda ?',
         'Non. Rendo se branche sur l’agenda que le cabinet utilise déjà. Vos rendez-vous restent où ils sont.'),   # + liste des agendas compatibles (à fournir)
        ('Que fait Rendo quand un patient pose une question médicale ?',
         'Il ne répond pas à votre place. Tout ce qui demande votre avis vous est transmis ; Rendo s’occupe des rendez-vous.'),
        ('Et si un patient annule au dernier moment ?',
         'Rendo libère le créneau et le propose aux patients de votre liste d’attente. Le premier qui l’accepte est posé dans l’agenda.'),
        ('Quand les patients reçoivent-ils leur rappel ?',
         'Avant chaque rendez-vous, sans que vous ayez rien à envoyer.'),                                           # + délai et canal (à fournir)
        ('Je suis secrétaire de cabinet : Rendo me remplace-t-il ?',
         'Il prend les demandes qui se répètent toute la journée : prise de rendez-vous, déplacement, annulation, rappels. '
         'Vous gardez l’accueil et tout ce qui demande un jugement.'),
        ('Où vont les données de mes patients ?', '<À FOURNIR PAR LE CLIENT : hébergement, conformité données de santé>'),
        ('Comment se passe l’essai ?',
         '<À FOURNIR : durée, engagement, carte ou non.> Vous branchez votre agenda et Rendo commence à répondre à vos patients.'),
      ],
      contact='Une question sur votre cabinet ?',
      contact_bouton=('Écrire à l’équipe', 'mailto:<à fournir>'),
      avatars=site.avatars(),             # portraits de la fiche : à remplacer par la vraie équipe ou à retirer (avatars=())
      appel=True)


s.appel('Laissez sonner, Rendo répond.',
        texte='Branchez votre agenda et laissez Rendo prendre les rendez-vous de vos patients.',
        surtitre='Essai', secondaire=('Lire les questions', '#faq'), decor=True)


s.pied(titre='Le téléphone sonne, Rendo répond.',
       description='L’agent IA qui tient l’agenda des cabinets de santé indépendants.',
       colonnes={'Produit': [('Ce qu’il fait', '#ce-quil-fait'), ('Mise en route', '#mise-en-route'),
                             ('Votre journée', '#journee'), ('Questions', '#faq')],
                 'Rendo': [('Contact', 'mailto:<à fournir>'), ('Se connecter', '#connexion')]},
       mentions=[('Mentions légales', '#'), ('Confidentialité', '#')],
       copyright='© 2026 Rendo', statut=None, lettre=None, bouton=True)

print(s.verifier())     # attendu : [] — appel principal 5 fois (nav, hero, FAQ, appel, pied) ; secondaires tous différents :
                        # « Voir une démo », « Écrire à l’équipe », « Lire les questions »
s.ecrire(os.path.join(ICI, 'index-telephone.html' if TEL else 'index.html'))
s.captures(os.path.join(ICI, 'captures-telephone' if TEL else 'captures'))   # 1440, 900, 390 : rien ne déborde, menu mobile, FAQ, onglets de 04

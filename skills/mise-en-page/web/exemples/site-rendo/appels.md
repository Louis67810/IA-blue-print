# Appels : landing Rendo avec `site_web.py` (14/12/2026)

Tout ce que l'assembleur écrit, section par section. Les textes sont ceux de `contenu.md` (recopiés ici à l'identique). Les illustrations sont les `kit.Illu` livrés par les illustrateurs (variable `il` de chaque `illu_<code>.py`, comme dans `web/exemples/bento-relances/page.py`).

Ce que le système sait poser seul : nav, hero, bento (03), faq, appel, pied.
**Ce qu'il ne sait pas poser** (à faire en `s.html`) : la section 04 (L20, onglets d'étapes + carte coupée) et la section 05 (L24, avant / après centré avec pilules). Les deux fragments sont écrits plus bas, en flux normal, avec les classes du système ; leur petit CSS et le JS des onglets voyagent dans le fragment (les fichiers du skill ne sont pas modifiés). Si ces sections doivent resservir, en faire des méthodes `etapes()` et `avant_apres()` de `site_web.py` (à décider par Louis).

```python
import os, sys, runpy
B = os.path.expanduser('~/.claude/skills/mise-en-page/web/site')
sys.path.insert(0, B); import site_web as site
ICI = os.path.dirname(os.path.abspath(__file__))
illu = lambda code: runpy.run_path(os.path.join(ICI, f'illu_{code}.py'))['il']     # 02-A, 03-A … 05-B

s = site.Site('Rendo', cta=('Essayer Rendo', '#essai'),        # lien de l'essai à fournir par le client
              titre_page='Rendo · l’agent IA qui tient l’agenda de votre cabinet',   # 53 car.
              description='Rendo répond aux appels et messages de vos patients, pose, déplace et rappelle les '
                          'rendez-vous dans votre agenda, et remplit les annulations avec la liste d’attente.',  # ≈ 160 car.
              logo=None)                                          # logo à fournir ; sinon pastille bleue du système
```

## 01 · Navigation (R1, forme pastille)
```python
s.nav([('Ce qu’il fait', '#ce-quil-fait'), ('Mise en route', '#mise-en-route'),
       ('Votre journée', '#journee'), ('Questions', '#faq')],
      lien_discret=('Se connecter', '#connexion'),               # à retirer si Rendo n'a pas d'espace client
      forme='pastille')
```

## 02 · Hero (R2, famille 4, décor DA)
```python
s.hero('Votre agenda se tient pendant que vous soignez.',
       'Rendo répond à vos patients, tient votre agenda et ne vous dérange que pour ce qui demande votre avis.',
       badge='Agent IA pour cabinets de santé',
       secondaire=('Voir une démo', '#demo'),                    # lien de la démo à fournir (vidéo ou prise de rendez-vous)
       illustration=illu('02-A'),                                 # 960 × 440, posée à sa largeur réelle
       decor=True,                                                # un seul arrière-plan : tuiles + lumières
       echelle_mini=.6, foyer=None)                               # foyer : x (px) donné par l'illustrateur (Rendo ou la carte « votre avis »)
```

## 03 · Ce qu'il fait (L10, bento 2 × 2)
```python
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
               illustration=illu('03-C')),
          dict(icone='queue-list', etiquette='Liste d’attente', titre='Les trous se remplissent',
               texte='Une annulation libère une place ? Rendo la propose aux patients qui attendent un créneau.',
               illustration=illu('03-D')),
        ])
# 569 × 597 affichées ≈ 379 × 398 dans .case__illu (voir emplacements.md)
```

## 04 · Mise en route (L20) : `s.html`, non prévu par le système
Structure de la fiche L20 (`web/sections/L20.png`) : en-tête centré → bande → barre d'onglets (3 au lieu de 4) → carte coupée en 2 : texte à gauche (étiquette mono « Étape 01 », h3, texte), illustration à droite dans une case sable → bande. Onglet actif sur fond `#4FB4F2` à 5 % (jamais indigo), icône bleue. Jointures où le trait vertical du milieu touche les bandes. Pas de bouton dans la carte (le secondaire « Voir une démo » est déjà pris par le hero). Seuls les textes changent d'un onglet à l'autre ; 04-A reste.
```python
ETAPES = [('link', 'Brancher', 'Étape 01', 'Branchez votre agenda',
           'Rendo se connecte à l’agenda du cabinet. Vos rendez-vous restent où ils sont.'),
          ('adjustments-horizontal', 'Régler', 'Étape 02', 'Donnez-lui vos règles',
           'Durée des séances, jours d’ouverture, ce qui doit vous remonter : il suit vos choix.'),
          ('phone', 'Laisser faire', 'Étape 03', 'Retournez à vos patients',
           'Il répond aux appels et aux messages. Vous ne voyez que ce qui demande votre avis.')]
onglets = ''.join(
    f'<button class="et__onglet" role="tab" id="et-o{i}" aria-controls="et-p{i}" aria-selected="{str(i == 0).lower()}">'
    f'{site.icone(ic, 18)}{site.e(lib)}</button>' for i, (ic, lib, *_r) in enumerate(ETAPES))
panneaux = ''.join(
    f'<div class="et__panneau" role="tabpanel" id="et-p{i}" aria-labelledby="et-o{i}"{"" if i == 0 else " hidden"}>'
    f'<p class="etiquette">{site.e(n)}</p><h3 class="h3 et__titre">{site.e(t)}</h3><p class="texte">{site.e(x)}</p></div>'
    for i, (_ic, _l, n, t, x) in enumerate(ETAPES))
s.html(f'''
<section class="grille-section etapes" id="mise-en-route">
  <header class="entete" data-anim><p class="surtitre">Mise en route</p>
    <h2 class="h2">Il s’installe dans votre agenda</h2>
    <p class="chapo">Pas de nouveau logiciel à apprendre : Rendo travaille dans l’agenda que le cabinet utilise déjà.</p></header>
  <div class="bande" aria-hidden="true"></div>
  <div class="c et" data-anim>
    <div class="et__onglets" role="tablist" aria-label="Étapes de mise en route">{onglets}</div>
    <div class="et__carte">
      <div class="et__texte">{panneaux}</div>
      <div class="et__illu">{s._illu(illu('04-A'))}</div>
    </div>
    <i class="jointure" style="left:50%;top:0"></i><i class="jointure" style="left:50%;top:100%"></i>
  </div>
  <div class="bande" aria-hidden="true"></div>
  <style>
    .et{{display:flex;flex-direction:column}}
    .et__onglets{{display:grid;grid-template-columns:repeat(3,1fr);border-bottom:1px solid var(--trait)}}
    .et__onglet{{display:flex;align-items:center;gap:8px;height:70px;padding:0 28px;border:0;background:none;cursor:pointer;
      font:500 18px/1.2 var(--police);letter-spacing:-.02em;color:var(--texte)}}
    .et__onglet+.et__onglet{{border-left:1px solid var(--trait)}}
    .et__onglet svg{{color:var(--bleu)}}
    .et__onglet[aria-selected=true]{{background:rgba(79,180,242,.05);color:var(--encre)}}
    .et__carte{{display:grid;grid-template-columns:1fr 1fr}}
    .et__texte{{padding:60px 40px}}
    .et__titre{{margin-top:14px;font-size:28px}} .et__panneau .texte{{margin-top:12px;max-width:420px}}
    .et__illu{{border-left:1px solid var(--trait);background:var(--sable-creux)}}
    @media (max-width:760px){{.et__onglets,.et__carte{{grid-template-columns:1fr}} .et__onglet+.et__onglet{{border-left:0;border-top:1px solid var(--trait)}}
      .et__illu{{border-left:0;border-top:1px solid var(--trait)}} .et>.jointure{{display:none}}}}
  </style>
  <script>
    document.querySelectorAll('.et__onglet').forEach(function(b){{ b.addEventListener('click', function(){{
      document.querySelectorAll('.et__onglet').forEach(function(o){{ o.setAttribute('aria-selected', o === b) }});
      document.querySelectorAll('.et__panneau').forEach(function(p){{ p.hidden = p.id !== b.getAttribute('aria-controls') }});
    }}) }});
  </script>
</section>''')
```
À vérifier à la construction : la taille du titre de carte (28 px ici) contre la fiche L20 (relever la valeur exacte dans `web/sections/L20.html`, jamais à l'œil), la couleur exacte de la case sable, et la place des jointures. Sans JS, la première étape reste lisible (les autres sont `hidden`) : acceptable, ou retirer `hidden` côté serveur si Louis préfère tout montrer.

## 05 · Votre journée (L24) : `s.html`, non prévu par le système
Structure de la fiche L24 (`web/sections/L24.png`) : en-tête centré → bande → 2 cases de 570 séparées par un trait vertical, les deux pilules « Sans Rendo » / « Avec Rendo » de part et d'autre du trait en haut, illustration 570 × 395 puis titre 20 + texte 17 **centrés** → bande. Reprend le balisage de grille du système (`.grille.grille--2`) pour avoir traits et jointures justes ; ajoute seulement le centrage et les pilules.
```python
def case(cote, pilule, titre, texte, code):
    return (f'<article class="case aa__case aa__case--{cote}" data-anim>'
            f'<div class="case__illu">{s._illu(illu(code))}</div>'
            f'<div class="case__texte"><h3 class="h3">{site.e(titre)}</h3><p class="texte">{site.e(texte)}</p></div></article>')
s.html(f'''
<section class="grille-section aa" id="journee">
  <header class="entete" data-anim><p class="surtitre">Votre journée</p>
    <h2 class="h2">Le soir, il ne reste rien à rappeler</h2>
    <p class="chapo">Quand vous fermez le cabinet, les demandes de la journée sont déjà réglées.</p></header>
  <div class="bande" aria-hidden="true"></div>
  <div class="grille grille--2" style="--col:2">
    <div class="aa__pilules" aria-hidden="true"><span class="aa__pilule">Sans Rendo</span><span class="aa__pilule aa__pilule--apres">Avec Rendo</span></div>
    <div class="grille__cases">
      {case('avant', 'Sans Rendo', 'Une pile de messages',
            'Entre deux séances, les appels manqués s’accumulent et se rappellent le soir, un par un.', '05-A')}
      {case('apres', 'Avec Rendo', 'Une journée déjà réglée',
            'Chaque appel a eu sa réponse et demain est prêt : il ne vous reste que vos patients.', '05-B')}
    </div>
    <div class="grille__joints" aria-hidden="true"><i class="jointure" style="left:50%;top:0"></i><i class="jointure" style="left:50%;top:100%"></i></div>
  </div>
  <div class="bande" aria-hidden="true"></div>
  <style>
    .aa .grille{{position:relative}}
    .aa__pilules{{position:absolute;left:50%;top:24px;transform:translateX(-50%);display:flex;z-index:2}}
    .aa__pilule{{display:inline-flex;align-items:center;height:36px;padding:0 16px;border-radius:100px 0 0 100px;background:var(--blanc);
      font:500 13px/1 var(--police-mono);text-transform:uppercase;color:var(--texte-2);box-shadow:0 1px 1px rgba(0,0,0,.08)}}
    .aa__pilule--apres{{border-radius:0 100px 100px 0;color:var(--bleu);border-left:1px solid var(--trait)}}
    .aa__case .case__texte{{align-items:center;text-align:center}}
    .aa__case .case__illu{{height:auto;padding:76px 0 0}}         /* l'image commence sous les pilules, 570 × 395 à 100 % */
    .aa__case .case__illu .illu-case{{width:100%}}
    .aa__case--avant .case__illu{{opacity:.85}}                    /* l'avant n'est pas mis en valeur (R8) ; l'illustrateur l'éteint déjà */
    @media (max-width:760px){{.aa__pilules{{display:none}} .aa .jointure{{display:none}}}}
  </style>
</section>''')
```
Note : sous 760 px les pilules disparaissent ; mettre alors la pilule dans chaque case si Louis le veut (`<p class="etiquette">Sans Rendo</p>` au-dessus du titre). Mêmes vérifications que 04 contre `web/sections/L24.html` (taille des titres 20, textes 17).

## 06 · FAQ (R7)
```python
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
```
**Ne pas publier** tant que les deux réponses `<À FOURNIR…>` ne sont pas remplies (sinon retirer ces deux questions). La FAQ alimente aussi le JSON-LD `FAQPage` (seulement sur un article dans la version actuelle de `_schema`).

## 07 · Appel final (R8)
```python
s.appel('Laissez sonner, Rendo répond.',
        texte='Branchez votre agenda et laissez Rendo prendre les rendez-vous de vos patients.',
        surtitre='Essai', secondaire=('Lire les questions', '#faq'), decor=True)
```
Note : `appel()` pose `id="appel"` ; l'appel principal pointe vers `#essai` (lien d'essai du client), pas vers cette section.

## 08 · Pied (R9)
```python
s.pied(titre='Le téléphone sonne, Rendo répond.',
       description='L’agent IA qui tient l’agenda des cabinets de santé indépendants.',
       colonnes={'Produit': [('Ce qu’il fait', '#ce-quil-fait'), ('Mise en route', '#mise-en-route'),
                             ('Votre journée', '#journee'), ('Questions', '#faq')],
                 'Rendo': [('Contact', 'mailto:<à fournir>'), ('Se connecter', '#connexion')]},
       mentions=[('Mentions légales', '#'), ('Confidentialité', '#')],
       copyright='© 2026 Rendo', statut=None, lettre=None, bouton=True)

print(s.verifier())     # attendu : [] — appel principal 5 fois (nav, hero, FAQ, appel, pied) ; secondaires tous différents :
                        # « Voir une démo », « Écrire à l’équipe », « Lire les questions »
s.ecrire(os.path.join(ICI, 'index.html'))
s.captures(os.path.join(ICI, 'captures'))   # 1440, 900, 390 : rien ne déborde, menu mobile, FAQ, onglets de 04
```

## Points d'attention pour l'assembleur
- `s._illu()` est une méthode interne : c'est la seule façon de poser un `kit.Illu` dans un `s.html` aujourd'hui (même traitement que le bento : images en data URI, mise à l'échelle par `site.js`).
- Les `<style>` et `<script>` des fragments 04 et 05 sont dans le `<body>` : valide, mais à déplacer dans `site.css` / `site.js` si ces sections deviennent des méthodes.
- Les variables CSS utilisées (`--trait`, `--bleu`, `--texte`, `--texte-2`, `--encre`, `--blanc`, `--police`, `--police-mono`) existent dans `site.css` ; la case sable utilise `--sable-creux` (#F3F0ED) : vérifier contre `web/sections/L20.html`.
- Aucune bande hachurée ajoutée hors des fiches : 03 (par le système), 04 et 05 (les fiches L20 et L24 en ont en haut et en bas). Rien entre les sections : le vide de 120 px est posé par `corps()`.

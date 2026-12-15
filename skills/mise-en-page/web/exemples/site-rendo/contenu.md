# Contenu : landing Rendo (14/12/2026)

Phase A de `mise-en-page`. Page web, construite ensuite avec `web/site/site_web.py` (voir `appels.md`).

## Fiche de la demande
- **Produit** : Rendo, un agent IA qui gère l'agenda et les rendez-vous des cabinets de santé indépendants (kinés, ostéos, dentistes, orthophonistes). Il répond aux appels et aux messages des patients, propose un créneau, déplace ou annule, envoie les rappels, remplit les trous laissés par les annulations avec la liste d'attente, et ne dérange le praticien que pour ce qui demande son avis. Il se branche sur l'agenda que le cabinet utilise déjà.
- **Cible** : praticien libéral, ou secrétaire de cabinet.
- **Problème du lecteur** : le téléphone sonne pendant les séances ; les appels manqués s'empilent et se rappellent le soir ; une annulation de dernière minute laisse un trou dans la journée.
- **Action voulue** : « Essayer Rendo » (essai). **Action secondaire** : « Voir une démo ».
- **Preuves réelles** : aucune (ni chiffre, ni client, ni témoignage). Rien n'est inventé dans la copie.
- **Ce qui manque** (rien ne bloque la page, tout est marqué « à fournir » là où ça sert) :
  1. la liste des agendas compatibles (la page dit seulement « l'agenda que vous utilisez déjà ») ;
  2. la réponse sur les données de santé (hébergement, conformité) : question de FAQ laissée en « à fournir » ;
  3. les conditions de l'essai (durée, carte demandée ou non, engagement) ;
  4. le lien de « Voir une démo » (vidéo ou prise de rendez-vous), l'adresse de contact, le logo.
- **Questions qui changent la page** (deux au plus) : Rendo dit-il au patient qu'il est un assistant IA ? (change une réponse de FAQ) · Existe-t-il une vraie vidéo du produit ? (si oui, le hero passe en famille 1, vidéo dans la fenêtre).
- **Ton** : vouvoiement, phrases courtes, vocabulaire du cabinet (séance, patient, créneau, agenda), jamais de jargon IA.

## Plan de page
| # | Section | Idée (le lecteur retient…) | Forme | Layout | Densité |
|---|---|---|---|---|---|
| 01 | Navigation | – | – | R1 / L80, forme `pastille` | – |
| 02 | Hero | Mon agenda se tient sans moi ; on ne me dérange que pour mon avis. | promesse + action | R2 | riche |
| 03 | Ce qu'il fait | Rendo prend en charge les quatre tâches qui font sonner le téléphone. | 4 bénéfices de même poids | L10 · bento 2 × 2 | riche |
| 04 | Mise en route | Je ne change pas d'agenda : il s'installe dans le mien. | un processus en étapes | L20 · onglets d'étapes + carte coupée en 2 | moyenne |
| 05 | Votre journée | Le soir, il ne reste plus rien à rappeler. | un avant / après | L24 · avant / après sur une ligne | moyenne |
| 06 | FAQ | Mes doutes (données, questions médicales, essai) ont une réponse. | des doutes à lever | R7 / L51 | moyenne |
| 07 | Appel final | J'essaie maintenant. | relancer / conclure | R8 / L62 | légère |
| 08 | Pied de page | – | – | R9 / L81 | – |

Progression : promesse (02) → ce qu'il fait (03) → comment il s'installe (04) → ce que ça change dans la journée (05) → doutes (06) → action (07).
Rythme : centré riche → grille riche → onglets + carte scindée → deux cases centrées → colonne de FAQ → boîte sable centrée. Jamais deux formes pareilles à la suite. 8 layouts différents.

**Laissé de côté exprès** :
- **Témoignage** (L33, une voix de praticien) : à ajouter entre 05 et 06 dès que le client fournit une vraie citation (nom, métier, ville, accord écrit). Aucun faux témoignage en attendant.
- **Bandeau de logos / chiffres** (L30, L35) : aucune preuve chiffrée, aucun client nommé.
- **Intégrations** (L40) : on ne connaît pas les agendas compatibles ; à ajouter quand la liste existe (elle répondrait aussi à la première question de FAQ).
- **Bannière bleue L61** (le bloc saturé du milieu) : pas posée, pour tenir la page à 8 sections. Si Louis la veut, entre 04 et 05 : « Le téléphone sonne. Rendo répond. » + « Essayer Rendo » (il faudra alors passer la FAQ en `appel=False` pour rester à 5 appels principaux).

---

## 01 · Navigation
**Layout** : R1 (fiche 6182:26), en web `s.nav(..., forme='pastille')` : marque produit sobre, 4 liens courts.
**Textes exacts**
- Marque : Rendo (logo à fournir ; en attendant la pastille bleue générique du système)
- Liens : Ce qu'il fait (`#ce-quil-fait`) · Mise en route (`#mise-en-route`) · Votre journée (`#journee`) · Questions (`#faq`)
- Lien discret : Se connecter (à confirmer : n'existe que si Rendo a un espace client)
- Appel principal : Essayer Rendo

## 02 · Hero
**Le lecteur retient** : mon agenda se tient pendant que je soigne ; Rendo ne me dérange que pour ce qui demande mon avis.
**Layout** : R2 (fiche 6182:27, image `web/sections/R2.png`), hero centré, illustration à cheval sur le trait du décor. Comparé à L03 (formulaire court : rien du produit ne se voit, et l'essai demande de brancher un agenda, pas seulement un e-mail) et L02 (bandeau de preuve : aucun vrai client). R2 est le seul qui montre le résultat sans rien inventer.
**Textes exacts**
- Badge : Agent IA pour cabinets de santé
- Titre : Votre agenda se tient / pendant que vous soignez.
- Intro : Rendo répond à vos patients, tient votre agenda et ne vous dérange que pour ce qui demande votre avis.
- Bouton principal : Essayer Rendo · Bouton secondaire : Voir une démo (lien à fournir)

**Ce que le hero montre** (`references/heros.md`)
- **Famille : 4 · illustration pure**, parce que la page vend un résultat (ne plus courir après le téléphone et l'agenda), pas un objet qu'on utilise sur place : on ne peut rien essayer sans brancher son agenda, et une fausse conversation serait une démo, qui est justement l'action secondaire. Si le client a une vraie vidéo d'usage, passer en famille 1 (`site.Fenetre`, vidéo muette en boucle, 20 à 40 s, qui montre un appel → un créneau posé dans l'agenda ; image d'attente = la première image).
- **On montre** : Rendo au centre ; à gauche, les demandes des patients qui arrivent (un appel, un SMS, un message) ; à droite, elles repartent en rendez-vous posés, déplacés, rappelés ; une seule demande monte vers le praticien, marquée « votre avis ».
- **Ce qui marche** : rien dans l'image ; les deux boutons font l'action.
- **Arrière-plan** : décor DA (tuiles bleues + lumières, `site.textures_hero`). L'illustration se pose dessus, sans fond à elle. Jamais les deux.
- **Référence** : `hero-6359-50` (Brandwise, `references/heros/img/hero-6359-50.jpg`), on lui prend la structure « l'agent au centre, les demandes arrivent d'un côté et repartent traitées de l'autre ». Pas son style (violet, points), pas sa barre de logos. Non retirée sur la plateforme (vérifié le 14/12 : seules figma-05-03 et figma-06-05 le sont).
- **Pour l'illustrateur** : bénéfice « les demandes des patients se règlent sans moi, je ne donne que mon avis » · Le lecteur se projette : « je finis ma séance sans avoir décroché, et une seule question m'attend » · référence `mise-en-page/references/heros/img/hero-6359-50.jpg`.

**Emplacements d'illustration**
- 02-A · 960 × 440 · bénéfice : les demandes se règlent sans moi, je ne donne que mon avis · Le lecteur se projette : je finis ma séance sans avoir décroché, une seule question m'attend · référence : `mise-en-page/references/heros/img/hero-6359-50.jpg`

## 03 · Ce qu'il fait
**Le lecteur retient** : Rendo prend en charge les quatre tâches qui font sonner le téléphone du cabinet.
**Forme de l'idée** : plusieurs bénéfices de même poids → L10, L11, L12, L14.
**Layout** : **L10 · bento 2 × 2 à traits** (fiche 6182:NN, `web/sections/L10.png`). Pour : quatre bénéfices de même poids, chacun se comprend mieux vu que lu ; densité riche qui suit bien le hero centré. Contre : long (≈ 1 300 px) et plat si les 4 images se ressemblent → mécaniques imposées toutes différentes (voir `emplacements.md`). L11 demanderait 5 bénéfices ; L14 n'a pas d'image, or « un trou qui se remplit » se voit mieux qu'il ne se lit.
**Textes exacts**
- Surtitre : Ce qu'il fait
- Titre : Ce que Rendo / fait à votre place
- Intro : Les appels, les déplacements, les rappels et les trous du planning : il s'en occupe, dans votre agenda.

| Case | Étiquette (icône Heroicons) | Titre | Texte |
|---|---|---|---|
| 1 | Appels (`phone`) | Il répond à chaque appel | Au téléphone ou par message, le patient obtient un créneau, même quand vous êtes en séance. |
| 2 | Déplacements (`arrows-right-left`) | Déplacer sans aller-retour | Un patient veut changer d'heure ? Rendo lui propose une autre place et met l'agenda à jour. |
| 3 | Rappels (`bell`) | Les rappels partent seuls | Chaque patient reçoit un rappel avant sa séance, sans que personne au cabinet n'y pense. |
| 4 | Liste d'attente (`queue-list`) | Les trous se remplissent | Une annulation libère une place ? Rendo la propose aux patients qui attendent un créneau. |

Titres de 4 / 3 / 4 / 4 mots ; textes d'une phrase, 86 à 92 caractères.

**Emplacements d'illustration** (4 × 569 × 597, cases sable de la grille)
- 03-A · bénéfice : aucun patient ne tombe sur le répondeur · Le lecteur se projette : « le téléphone sonne pendant que je soigne, et je n'ai pas à lâcher mon patient ».
- 03-B · bénéfice : un changement d'heure se règle sans échange de messages · Le lecteur se projette : « le rendez-vous a bougé tout seul dans mon agenda, je n'ai rien eu à recopier ».
- 03-C · bénéfice : les patients n'oublient plus leur séance · Le lecteur se projette : « mon patient arrive à l'heure, il a eu son rappel la veille ».
- 03-D · bénéfice : une annulation ne laisse plus de trou · Le lecteur se projette : « le créneau de 16 h annulé ce matin est déjà repris par quelqu'un de la liste d'attente ».

## 04 · Mise en route
**Le lecteur retient** : je ne change pas d'agenda ni d'habitudes ; Rendo s'installe dans ce que le cabinet utilise déjà.
**Forme de l'idée** : un processus en étapes → L20, L70, L16.
**Layout** : **L20 · onglets d'étapes + carte coupée en 2** (`web/sections/L20.png`), avec 3 onglets au lieu de 4. Pour : très clair, une étape à la fois, forme scindée qui casse la suite de grilles (après le bento). Contre : une seule image visible → on dessine l'image commune aux trois étapes (l'agenda du cabinet, inchangé, où Rendo écrit), et seuls les textes changent d'un onglet à l'autre. L70 (frise) serait trop « histoire » ; L16 (liste numérotée) n'a pas d'image et ferait une page trop sage à cet endroit.
**Textes exacts**
- Surtitre : Mise en route
- Titre : Il s'installe / dans votre agenda
- Intro : Pas de nouveau logiciel à apprendre : Rendo travaille dans l'agenda que le cabinet utilise déjà.
- Onglets (icône + libellé) : Brancher (`link`) · Régler (`adjustments-horizontal`) · Laisser faire (`phone`)

| Onglet | Étiquette | Titre | Texte |
|---|---|---|---|
| 1 | Étape 01 | Branchez votre agenda | Rendo se connecte à l'agenda du cabinet. Vos rendez-vous restent où ils sont. |
| 2 | Étape 02 | Donnez-lui vos règles | Durée des séances, jours d'ouverture, ce qui doit vous remonter : il suit vos choix. |
| 3 | Étape 03 | Retournez à vos patients | Il répond aux appels et aux messages. Vous ne voyez que ce qui demande votre avis. |

À confirmer par le client : la liste exacte des réglages de l'étape 02 (durée, jours, ce qui remonte sont proposés d'après le brief, pas des fonctions garanties). Pas de durée de mise en route dans les textes (aucune donnée).
Pas de bouton dans la carte (la fiche en a un, mais « Voir une démo » est déjà dans le hero et un secondaire ne se répète pas).

**Emplacements d'illustration**
- 04-A · 569 × 442 · bénéfice : rien à changer, Rendo écrit dans l'agenda que j'ai déjà · Le lecteur se projette : « j'ouvre mon agenda habituel et les rendez-vous de Rendo y sont, comme si ma secrétaire les avait notés ».

## 05 · Votre journée
**Le lecteur retient** : le soir, il ne reste plus rien à rappeler.
**Forme de l'idée** : un avant / après → L24 (et R8 de `brief-illustration`).
**Layout** : **L24 · avant / après sur une même ligne** (`web/sections/L24.png`). Pour : le contraste dit tout seul ce que Rendo change dans une journée ; deux cases centrées, forme différente de la carte scindée de 04 et de la colonne de FAQ. Contre : à n'utiliser qu'une fois ; l'« avant » ne doit pas être mis en valeur (tons éteints, plus petit, moins de détails). Comparé à L33/L36 (pas de client réel) et à « visitors-before-after » (curseur à glisser : à faire entièrement à la main, pour une seule idée).
**Textes exacts**
- Surtitre : Votre journée
- Titre : Le soir, il ne reste / rien à rappeler
- Intro : Quand vous fermez le cabinet, les demandes de la journée sont déjà réglées.

| Case | Étiquette (pilule de la fiche) | Titre | Texte |
|---|---|---|---|
| Avant | Sans Rendo | Une pile de messages | Entre deux séances, les appels manqués s'accumulent et se rappellent le soir, un par un. |
| Après | Avec Rendo | Une journée déjà réglée | Chaque appel a eu sa réponse et demain est prêt : il ne vous reste que vos patients. |

**Emplacements d'illustration**
- 05-A · 570 × 395 · « avant », à ne pas mettre en valeur · bénéfice (en creux) : la soirée passée à rappeler · Le lecteur se reconnaît : « 18 h 30, je rappelle encore des patients au lieu de rentrer ».
- 05-B · 570 × 395 · « après » · bénéfice : je pars à l'heure, demain est déjà prêt · Le lecteur se projette : « je ferme la porte du cabinet, la journée de demain est pleine et confirmée ».

## 06 · FAQ
**Le lecteur retient** : mes doutes (agenda, données, questions médicales, essai) ont une réponse claire.
**Layout** : R7 / L51 (`web/sections/R7.png`), seule FAQ du système, à sa place juste avant l'appel final.
**Textes exacts**
- Surtitre : Questions fréquentes
- Titre : Vos questions / avant d'essayer
- Intro : Ce qu'il faut savoir avant de brancher l'agenda de votre cabinet.
- Questions (la première ouverte) :
  1. **Faut-il changer d'agenda ?** — Non. Rendo se branche sur l'agenda que le cabinet utilise déjà. Vos rendez-vous restent où ils sont. *(À compléter par le client : la liste des agendas compatibles.)*
  2. **Que fait Rendo quand un patient pose une question médicale ?** — Il ne répond pas à votre place. Tout ce qui demande votre avis vous est transmis ; Rendo s'occupe des rendez-vous.
  3. **Et si un patient annule au dernier moment ?** — Rendo libère le créneau et le propose aux patients de votre liste d'attente. Le premier qui l'accepte est posé dans l'agenda.
  4. **Quand les patients reçoivent-ils leur rappel ?** — Avant chaque rendez-vous, sans que vous ayez rien à envoyer. *(À fournir : le délai et le canal, SMS ou e-mail.)*
  5. **Je suis secrétaire de cabinet : Rendo me remplace-t-il ?** — Il prend les demandes qui se répètent toute la journée : prise de rendez-vous, déplacement, annulation, rappels. Vous gardez l'accueil et tout ce qui demande un jugement.
  6. **Où vont les données de mes patients ?** — *(Réponse à fournir par le client : hébergement, conformité aux règles sur les données de santé. Ne pas publier la page sans elle.)*
  7. **Comment se passe l'essai ?** — *(À fournir : durée, engagement, carte bancaire ou non.)* Vous branchez votre agenda et Rendo commence à répondre à vos patients.
- Rangée de contact : « Une question sur votre cabinet ? » · secondaire : Écrire à l'équipe (adresse à fournir) · appel principal : Essayer Rendo.
- Avatars : les 4 portraits de la fiche (`site.avatars()`) : ce sont des visages d'illustration de l'équipe, pas des clients. À remplacer par la vraie équipe si le client les fournit, sinon les retirer.

## 07 · Appel final
**Le lecteur retient** : j'essaie maintenant, rien à perdre.
**Layout** : R8 / L62 (`web/sections/R8.png`), boîte sable avec tuiles et lumières. Pour : sobre, la seule poussée finale ; L64 (aperçu produit) répéterait le hero.
**Textes exacts**
- Surtitre : Essai
- Titre : Laissez sonner, / Rendo répond.
- Texte : Branchez votre agenda et laissez Rendo prendre les rendez-vous de vos patients.
- Bouton secondaire (blanc) : Lire les questions (`#faq`) · Bouton principal : Essayer Rendo

## 08 · Pied de page
**Layout** : R9 / L81 (`web/sections/R9.png`), seule section sombre.
**Textes exacts**
- Titre : Le téléphone sonne, Rendo répond.
- Description : L'agent IA qui tient l'agenda des cabinets de santé indépendants.
- Colonnes : **Produit** : Ce qu'il fait · Mise en route · Votre journée · Questions — **Rendo** : Contact · Se connecter (à confirmer)
- Mentions : Mentions légales · Confidentialité
- Copyright : © 2026 Rendo
- Pas de phrase de statut, pas de lettre d'information (non fournies).

---

## Relecture (grille `references/contenu.md` §6)
- [x] Hero : famille 4 justifiée par ce que la page sert à faire, un seul arrière-plan (décor DA), référence `hero-6359-50` non retirée, chemin de l'image donné à l'illustrateur.
- [x] Une idée par section, écrite (« Le lecteur retient »).
- [x] Chaque layout justifié par son idée, avec 2 ou 3 fiches comparées.
- [x] Progression promesse → ce qu'il fait → mise en route → journée changée → doutes → action.
- [x] Longueurs : surtitres 5 à 22 car. (« Questions fréquentes » vient du système) ; titres de section 26 à 33 car. sur 2 lignes ; cases du bento de 3-4 mots et 86-92 car. ; boutons de 2 à 3 mots.
- [x] Aucune preuve inventée : ni chiffre, ni client, ni témoignage, ni liste d'agendas, ni durée d'installation, ni promesse de conformité. Les trous sont marqués « à fournir ».
- [x] Chaque emplacement a un bénéfice et une projection ; aucun ne répète l'idée d'un autre (détail et mécaniques à éviter : `emplacements.md`).
- [x] Page pas plate : 8 layouts, alternance riche / moyenne / légère, centré / scindé.
- [x] Aucune section gardée par habitude (témoignage, logos, intégrations, tarifs laissés de côté, avec ce qui permettrait de les ajouter).
- [ ] Pas de bloc saturé (bannière bleue L61) : choix assumé pour tenir 8 sections ; à ajouter si Louis le veut (voir plus haut).

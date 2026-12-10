# Contenu : Tacito, landing web (10/12/2026)

Phase A seulement. Page construite ensuite **en web** avec `web/page.py` : chaque section vient de `web/sections.json`, chaque texte remplace un texte d'origine, chaque illustration remplace un calque.

> Emplacement prévu : `~/.claude/skills/mise-en-page/sorties/landing-web-10-12/contenu.md`. La session qui l'a écrit n'avait pas le droit d'écrire dans `~/.claude` : le fichier est ici, à copier tel quel.

**Comment lire ce fichier (pour la phase B web)**
- Dans les tableaux de textes, la colonne « Calque » donne l'id Figma du texte d'origine (`data-figma` dans `sections/<code>.html`). **Passer l'id à `textes=`**, pas l'ancien texte : beaucoup de textes s'appellent « Description », et certains anciens textes reviennent deux fois (« Inès », « Hello »).
- Dans les emplacements, le calque se passe à `illustrations={'<id>': 'sortie/<n°>.html'}`. Le contenu du calque est vidé : les textes et dessins d'origine qui sont dedans disparaissent (c'est voulu, ils sont listés à chaque fois).
- « Masquer » = `masquer=['<id>']`.
- Tout ce qui décrit le produit est **proposition** : Tacito n'existe pas, ses fonctions sont inventées pour le test. Aucune preuve (chiffre client, logo, témoignage) n'est affichée.

## Fiche de la demande
- Produit (proposition) : **Tacito**, un registre des contrats fournisseurs qui lit les dates clés de chaque contrat et prévient la bonne personne avant la date limite de préavis. Le nom vient de « tacite reconduction » (disponibilité du nom et du domaine non vérifiée).
- Cible : la personne qui suit les contrats dans une PME de 20 à 250 salariés (responsable administratif et financier, office manager, DAF à temps partagé). Contrats suivis : logiciels, assurances, location de matériel, maintenance, téléphonie, énergie, baux.
- Problème du lecteur : ces contrats se renouvellent seuls si on ne résilie pas avant une date limite (souvent un à trois mois avant l'échéance). Les PDF dorment dans des mails ou des dossiers, la personne qui a signé est partie, et on découvre la reconduction en recevant la facture d'une nouvelle année, parfois plus chère.
- Action voulue : ajouter ses contrats (bouton principal) ; voir une démo (bouton secondaire).
- Fonctions (toutes **proposition**) : dépôt des PDF ou transfert par e-mail ; lecture des dates, du montant, du fournisseur et du préavis, puis validation par une personne ; alerte avant la date limite ; un responsable par contrat, avec passation si cette personne part ; montants annuels par fournisseur et par équipe ; lettre de résiliation préremplie ; filtres par échéance ; accès réglé par équipe.
- Preuves réelles (chiffres, clients, témoignages) : **aucune**. La page n'en affiche aucune.
- Ce qui manque (à demander) : fonctions vraiment livrées, prix, outils connectés, hébergement des données, adresse de contact, pages légales, logo.
- Ton : vouvoiement, phrases courtes, vocabulaire de gestion simple (pas de jargon juridique).

## Plan de page
| # | Section | Idée (le lecteur retient…) | Forme | Layout | Densité |
|---|---|---|---|---|---|
| 01 | Navigation | – | – | R1 | – |
| 02 | Hero | Plus aucun contrat ne se renouvelle sans mon accord | promesse + action | R2 | riche |
| 03 | Avant / après | Aujourd'hui mes dates sont éparpillées ; avec Tacito elles sont suivies | avant / après | L24 | riche |
| 04 | Bénéfices | Je suis prévenu, je vois mes coûts, chaque contrat a un responsable, j'ai le temps de renégocier | 4 bénéfices de même poids | L10 | riche |
| 05 | Méthode | Je dépose, je vérifie, j'assigne, je décide | processus en étapes | L20 | moyenne |
| 06 | Bannière | Je peux essayer avec mes propres contrats | relancer | L61 | légère, saturée (bleu) |
| 07 | Registre | Tous mes contrats sont dans une seule liste, rangée et protégée | un ensemble cohérent | L15 | moyenne |
| 08 | Questions | Mes doutes (lecture, données, outils) ont une réponse | doutes à lever | R7 | moyenne |
| 09 | Appel final | Je commence avant le prochain préavis | conclure | R8 | légère |
| 10 | Pied de page | – | – | R9 | – (seule section sombre) |

Huit layouts de contenu, tous différents (R2, L24, L10, L20, L61, L15, R7, R8). Alternance : centré riche (R2) → scindé (L24) → grille (L10) → onglets + case scindée (L20) → bande saturée (L61) → case scindée (L15) → liste (R7) → centré léger (R8). L20 et L15 sont toutes les deux scindées, mais la bannière L61 les sépare.

**Laissé de côté, faute de matière réelle**
- Chiffres (L30, L31) et témoignages (L33, L34) : aucun client. À ajouter quand Tacito aura des utilisateurs.
- Intégrations (L40 à L43) : outils connectés inconnus.
- Tarifs (L60) : pas de prix.
- Comparatif (L32) : écarté **pour le web** : les noms et logos des concurrents (Framex, Webora, Nexora, Botwise) sont des dessins, pas des textes ; `page.py` ne peut pas les changer. Il faudrait les reconvertir depuis Figma.
- Démo avec formulaire (R6) : la fiche demande une preuve à côté du formulaire ; nous n'en avons pas.

## 01 · Navigation
**Layout** : R1 (fiche 6182:26, image `web/sections/R1.png`), parce que c'est la navigation de la landing corrigée par Louis, à la même grille que R2. L80 est l'autre possibilité, mais R1 a déjà le bleu de marque et les mêmes boutons que R2.

**Textes exacts**
| Calque | Ancien texte | Nouveau texte |
|---|---|---|
| 6182:223 | Escale | Tacito |
| 6182:224 | Produit | Produit |
| 6182:225 | Parcours | Méthode |
| 6182:226 | Tarifs | Registre |
| 6182:227 | Clients | Questions |
| 6182:228 | Ressources | Contact |
| 6182:229 | Se connecter | Se connecter |
| 6182:230 | Essayer gratuitement | Demander une démo |

À la phase B : le logo « Logo Escale » (6182:213) est un dessin ; Tacito n'a pas de logo. Garder la forme bleue sans changement ou la masquer (à décider en phase B ; ne pas inventer de logo).

**Emplacements d'illustration** : aucun.

## 02 · Hero
**Le lecteur retient** : plus aucun contrat ne se renouvelle sans mon accord.
**Layout** : R2 (fiche 6182:27, image `web/sections/R2.png`), parce que c'est le hero de référence de Louis : promesse centrée, deux boutons, une grande illustration en dessous, tuiles et lumière déjà posées. Écartés : L03 (formulaire e-mail : l'action ici est d'ajouter ses contrats, pas de s'inscrire à une liste) et L04 (grande photo : nous n'en avons pas).

**Textes exacts**
| Calque | Ancien texte | Nouveau texte |
|---|---|---|
| 6182:306 | Nouveau : le parcours des 30 premiers jours | Nouveau : la lettre de résiliation préremplie |
| 6182:298 | Le premier jour se prépare tout seul, la veille. | Plus aucun contrat ne se renouvelle sans vous. |
| 6182:299 | Escale ouvre les comptes, fait livrer l'ordinateur, prévient le parrain et cale la première semaine. Votre équipe RH n'a plus qu'à dire bonjour. | Tacito lit vos contrats, repère chaque date de préavis et prévient la bonne personne à temps. Vous choisissez : garder, renégocier ou résilier. |
| 6182:300 | Voir une démo | Voir une démo |
| 6182:301 | Préparer une arrivée | Ajouter mes contrats |
| 6182:337 | Inès (curseur de gauche) | Léa |
| 6182:342 | Inès (curseur de droite) | Hugo |

Le titre fait 46 signes (48 à l'origine) et doit tenir sur 2 lignes. L'intro fait 141 signes (142 à l'origine), 3 lignes comme la fiche.

**Emplacements d'illustration**
- **02-A** · calque `Group 1597880889` (**6182:309**) · **754 × 612** (754 × 611,6), posé à x 343, y 463 de la section · bénéfice : vous êtes prévenu avant la date limite, et c'est vous qui décidez · Le lecteur se projette : il reçoit, 45 jours avant la date limite, la carte « Assurance flotte : préavis à envoyer avant le 30 juin », avec le montant annuel, le prénom de la responsable et trois choix (Garder, Renégocier, Résilier).
  - Ce calque est **la fenêtre de navigateur** de la fiche. Mettre l'illustration dedans la vide : la fenêtre (points rouge, jaune, vert et onglet « Botwise ») disparaît. C'est voulu : l'illustration est une interface métier (une carte d'alerte), pas un site ouvert (règle du 08/12).
  - Pas de fond derrière l'illustration : elle se pose sur la section, comme un calque.
  - Les deux curseurs nommés (6182:334 « Léa » à gauche, 6182:339 « Hugo » à droite) restent hors du calque, aux bords de l'illustration, comme dans la fiche. L'illustrateur laisse de la place près de ces deux coins (en coordonnées de section : vers x 306–400, y 721–790 à gauche ; vers x 1038–1134, y 862–930 à droite).
  - Le rectangle `Rectangle 34625301` (6182:307, 666 × 161) reste ; vérifier en phase B qu'il ne se voit pas comme un fond.

## 03 · Avant / après
**Le lecteur retient** : aujourd'hui mes dates de préavis sont éparpillées et personne ne les suit ; avec Tacito, chacune a son rappel et son responsable.
**Layout** : L24 (fiche 6182:52, « Avant / après sur une même ligne », image `web/sections/L24.png`), parce que l'idée est exactement un avant / après, côte à côte, avec un titre et une phrase sous chaque moitié. Écartés : L15 (une seule image pour tout, pas de contraste) et L10 (quatre cases de même poids, alors qu'ici il y a deux états opposés).

**Textes exacts**
| Calque | Ancien texte | Nouveau texte |
|---|---|---|
| 6182:6284 | System | Constat |
| 6182:6285 | Your support systems / aren’t unified | Vos contrats vivent / un peu partout |
| 6182:6392 | Problem | Avant |
| 6182:6486 | SOLUTION | Après |
| 6182:6382 | Too Many Disconnected Tools | Des dates que personne ne voit |
| 6182:6383 | You manage multiple disconnected tools that / constantly break workflows. | Les PDF dorment dans les mails, et le contrat / repart pour un an au même prix. |
| 6182:6474 | One Intelligent Unified Platform | Un registre qui prévient à temps |
| 6182:6475 | Unify conversations, automation, and actions into / one intelligent system. | Chaque contrat a sa date limite, son responsable / et son rappel, au même endroit. |

Le « / » marque le retour à la ligne (`\n`) de la fiche. Les textes « Unread », « 12+ », « Avg Reply », « 2h delay », « Resolved », « 12+ cleared », « 0.3 Sec » sont **dans** les emplacements : ils disparaissent avec eux. Ne pas les garder ni les traduire (ce seraient des chiffres inventés).

**Emplacements d'illustration**
- **03-A** · calque `Frame 2147240182` (**6182:6294**) · **570 × 395** (569,5 × 395), moitié gauche · bénéfice (côté avant) : la reconduction arrive sans prévenir · Le lecteur se projette : sa boîte mail, où le PDF du contrat est enfoui sous d'autres messages, et la facture « Renouvellement 2027 » qui arrive alors que la date limite est passée depuis trois semaines.
- **03-B** · calque `Frame 2147261125` (**6182:6399**) · **570 × 395** (569,5 × 395), moitié droite · bénéfice (côté après) : la même date est vue à temps · Le lecteur se projette : le même contrat rangé sur une ligne de temps, avec la date limite marquée, le rappel prévu 45 jours avant et le prénom de la personne qui s'en occupe.
  - Les deux moitiés montrent **le même contrat**, pour que la différence se lise d'un coup (format avant / après de `brief-illustration` R8).
  - Restent par-dessus, comme dans la fiche : les deux bandes de couleur du centre (6182:6370 rouge, 6182:6462 bleue, 225 × 551) et les étiquettes « Avant » / « Après ». L'illustrateur garde calme la partie de chaque moitié que couvre sa bande (vers x 344–569 à gauche, x 0–226 à droite). Si elles gênent, la phase B peut les masquer et le noter.

## 04 · Bénéfices
**Le lecteur retient** : je suis prévenu à temps, je vois ce que je paie, chaque contrat a un responsable, et j'ai le temps de renégocier.
**Layout** : L10 (fiche 6182:40, « Bento 2 × 2 à traits », image `web/sections/L10.png`), parce que les quatre bénéfices ont le même poids et que chacun mérite sa propre image. Écartés : L12 (trois cartes, puis une démo et des chiffres que nous n'avons pas) et L15 (une seule image pour tout, gardée pour la section 07).

**Textes exacts**
| Calque | Ancien texte | Nouveau texte |
|---|---|---|
| 6182:1411 | Benefits | Bénéfices |
| 6182:1412 | Advanced AI / Driven Support Hub | Fini les renouvellements / surprises |

| Case | Calque | Ancien texte | Nouveau texte |
|---|---|---|---|
| haut gauche (04-A) | 6182:1475 | Insight | Alertes |
| | 6182:1477 | Conversation Intelligence | Prévenu avant la date limite |
| | 6182:1478 | Botwise analyzes customer intent and context to deliver accurate responses and smarter automated conversations. | Tacito calcule la date de préavis de chaque contrat et vous prévient assez tôt pour avoir le choix. |
| haut droite (04-B) | 6182:1798 | Security | Dépenses |
| | 6182:1800 | AI Fraud Prevention | Chaque euro à sa place |
| | 6182:1801 | Detect suspicious activity instantly and prevent fraudulent actions across all customer interactions. | Le montant annuel de chaque contrat s'affiche par fournisseur, par équipe et par date d'échéance. |
| bas gauche (04-C) | 6182:5106 | Global | Équipe |
| | 6182:5108 | Understand Every Language | Un responsable par contrat |
| | 6182:5109 | Automatically detect, translate, and respond to customer queries across multiple languages instantly. | Chaque contrat a son responsable. S'il quitte l'entreprise, ses contrats passent à quelqu'un d'autre. |
| bas droite (04-D) | 6182:5220 | Support | Décision |
| | 6182:5222 | Publish Across Channels | Le temps de renégocier |
| | 6182:5223 | Publish your AI agent to multiple platforms quickly without complex integrations or delays. | Prévenu tôt, vous comparez les offres et appelez le fournisseur avant qu'il soit trop tard. |

Longueurs : titres de case 22 à 28 signes (19 à 25 à l'origine), textes 91 à 101 signes (91 à 113 à l'origine), 2 lignes à 488 de large.
À la phase B : les petites icônes devant les surtitres (graphique, bouclier, globe, poignée de main) sont des dessins. Les remplacer par des Heroicons au trait en `#4FB4F2` : `bell`, `banknotes`, `user-group`, `scale` (via `../illustrateur/references/heroicons/`).

**Emplacements d'illustration** (les quatre gardent le fond sable de case de la fiche)
- **04-A** · calque `Frame 2147240233` (**6182:1416**) · **568 × 398** · bénéfice : prévenu avant la date limite · Le lecteur se projette : un compte à rebours sur un calendrier, « J-45 avant la date limite », avec le rappel déjà parti vers la boîte de la responsable. *Disparaissent avec le calque* : la courbe « Conversation Trends », « +18% », la bulle « Jan 5, 18:42 », les mois Sep à Feb.
- **04-B** · calque `Frame 2147240232` (**6182:1481**) · **568 × 398** · bénéfice : chaque euro à sa place · Le lecteur se projette : ses fournisseurs rangés en barres par montant annuel, la plus grosse ligne (le logiciel de paie, par exemple) qui ressort, et la date d'échéance à côté de chacune. *Disparaissent* : la carte du monde, « Fraud Detected », « Cancel Order », « High Risk ».
- **04-C** · calque `Frame 2147240235` (**6182:1805**) · **568 × 398** · bénéfice : un responsable par contrat, même quand quelqu'un part · Le lecteur se projette : trois contrats qui passent d'un prénom à un autre au départ d'un collègue, sans qu'aucun reste sans nom. Personnages dessinés ou initiales, jamais de photos. *Disparaissent* : la carte à points et les bulles « Hello », « Hola », « Привет »…
- **04-D** · calque `Frame 2147240232` (**6182:5112**) · **568 × 398** · bénéfice : le temps de renégocier · Le lecteur se projette : deux offres posées côte à côte (l'actuelle et une nouvelle), avec une note « appeler le fournisseur avant le 30 juin » encore largement dans les temps. *Disparaissent* : la carte « Botwise · Your AI Agent » et les interrupteurs Email, Live Chat, CRM.
- Attention : deux calques s'appellent `Frame 2147240232` (04-B et 04-D). Toujours passer l'id.
- Quatre mécaniques différentes : compte à rebours, barres de montants, passation de prénoms, comparaison de deux offres.

## 05 · Méthode
**Le lecteur retient** : je dépose mes contrats, je vérifie ce que Tacito a lu, j'assigne un responsable, puis je décide à chaque alerte.
**Layout** : L20 (fiche 6182:48, « Onglets d'étapes + carte coupée en 2 », image `web/sections/L20.png`), parce que la méthode a quatre étapes nommées par un seul verbe, et que la carte montre la première en détail avec une image. Écartés : L70 (frise verticale de 1658 de haut, trop longue pour quatre gestes simples) et L10 (déjà utilisé juste avant).

**Textes exacts**
| Calque | Ancien texte | Nouveau texte |
|---|---|---|
| 6182:6126 | How it works | En 4 étapes |
| 6182:6127 | How Botwise Automates Support | Du PDF oublié à l'alerte utile |
| 6182:6128 | AI understands customer questions, finds answers instantly, / and replies across channels. | Vous déposez vos contrats, Tacito lit les dates, / vous validez, et les rappels partent seuls. |
| 6182:6138 | Connect | Déposer |
| 6182:6145 | Capture | Vérifier |
| 6182:6157 | Respond | Assigner |
| 6182:6166 | Action | Décider |
| 6182:6172 | step 01 | étape 01 |
| 6182:6174 | Connect / Every Platform | Déposez / vos contrats |
| 6182:6175 | Integrate WhatsApp, Instagram, email, and other platforms / into one unified workspace. | Glissez vos PDF ou transférez-les par e-mail : / Tacito relève dates, montant et fournisseur. |
| 6182:6177 | Book a demo | Voir une démo |

Les textes « WhatsApp » et « Connect to Botwise » (6182:6227, 6182:6229) sont **dans** l'emplacement : ils disparaissent avec lui.
À la phase B : les icônes des onglets (lien, caméra, robot, étincelles) sont des dessins ; les remplacer par des Heroicons au trait : `arrow-up-tray`, `check-badge`, `user-plus`, `scale`. L'onglet actif reste en `#4FB4F2`, comme la fiche.

**Emplacements d'illustration**
- **05-A** · calque `Frame 2147240089` (**6182:6182**) · **569 × 442** · bénéfice : déposer suffit, les dates sortent toutes seules · Le lecteur se projette : il glisse trois PDF, et la fiche du premier contrat se remplit sous ses yeux : fournisseur, échéance, préavis de trois mois, montant annuel, chaque ligne avec une coche « à vérifier ». *Disparaissent* : le logo central et les quatre cartes Slack, WhatsApp, LinkedIn, Shopify (logos de marques, à ne pas reprendre).
- Mécanique différente de 03-B (ligne de temps) et de 07-A (liste) : ici, un document qui devient une fiche.

## 06 · Bannière
**Le lecteur retient** : je peux essayer tout de suite, avec mes propres contrats.
**Layout** : L61 (fiche 6182:70, image `web/sections/L61.png`), parce qu'il faut un bloc saturé vers le milieu de la page pour relancer après la méthode. La fiche est déjà en bleu `#4FB4F2` ; aucun indigo. Écartés : R8 (gardé pour la fin) et L62 (même forme que R8).

**Textes exacts**
| Calque | Ancien texte | Nouveau texte |
|---|---|---|
| 6182:9338 | Upgrade Support With AI | Retrouvez vos dates cachées |
| 6182:9339 | Start automating conversations and scale customer support faster with Botwise AI. | Déposez dix contrats et voyez tout de suite lesquels arrivent bientôt à échéance. |
| 6182:9341 | Get Started | Commencer |

« Dix contrats » est une proposition d'usage, pas une offre : à retirer si Louis préfère.

**Emplacements d'illustration** : aucun.

## 07 · Registre
**Le lecteur retient** : tous mes contrats tiennent dans une seule liste, rangée, filtrée et protégée.
**Layout** : L15 (fiche 6182:45, « Liste d'avantages à gauche + illustration à droite (dans une case) », image `web/sections/L15.png`), parce que l'idée est un ensemble (le registre) avec trois points forts courts et une image d'ensemble. Écartés : L10 (déjà pris) et L12 (trois cartes, puis démo et chiffres).

**Textes exacts**
| Calque | Ancien texte | Nouveau texte |
|---|---|---|
| 6182:5951 | Platform | Registre |
| 6182:5953 | Unify Your Entire Support Stack | Tous vos contrats, une seule liste |
| 6182:5954 | Automate conversations and manage customer messages / across all channels effortlessly. | Logiciels, assurances, locations, maintenance : / chaque engagement est rangé et suivi. |
| 6182:5956 | Get Started | Voir un exemple |
| 6182:5974 | Seamless Integration | Import sans ressaisie |
| 6182:5976 | Connect all tools without workflow interruptions | Vos PDF et vos tableurs actuels entrent tels quels |
| 6182:5983 | Privacy first architecture | Accès réglé équipe par équipe |
| 6182:5989 | Advanced Filters | Filtres par échéance |

Les icônes de la fiche vont déjà avec ces textes (pièce de puzzle, bouclier, entonnoir) ; en phase B, prendre les mêmes en Heroicons si elles ne le sont pas : `puzzle-piece`, `shield-check`, `funnel`.

**Masquer** : la rangée de chiffres `Frame 2147239880` (**6182:6091** : « 3M+ », « 150+ », « 90% », « 10K+ » ; ce seraient des preuves inventées) et la bande hachurée qui la sépare du haut (**6182:6084**), qui n'a plus rien à séparer. La section ne garde que sa partie haute (1140 × 597) : la phase B règle l'espace qui reste en dessous (le masquage ne réduit pas la hauteur de 744).

**Emplacements d'illustration**
- **07-A** · calque `Frame 2147260987` (**6182:5991**) · **569 × 597** · bénéfice : tout est au même endroit, et on trouve tout de suite ce qui compte · Le lecteur se projette : sa liste de contrats rangée par date de préavis, avec trois lignes marquées « ce trimestre » en haut et une rangée de filtres (Assurances, Logiciels, Locations). *Disparaissent* : le nuage et les logos Notion, Instagram, Slack, Gmail.
- Mécanique différente de 04-B (barres de montants) et de 03-B (ligne de temps) : ici, une liste triée et filtrée.

## 08 · Questions
**Le lecteur retient** : mes doutes (ce que Tacito lit, mes données, mes outils) ont une réponse courte.
**Layout** : R7 (fiche 6182:32, image `web/sections/R7.png`), parce que c'est la FAQ de la landing corrigée par Louis, déjà en français, avec le bleu de marque. Écarté : L51 (même rôle, textes anglais et police Switzer qui n'est pas sur ce PC).

**Textes exacts**
| Calque | Ancien texte | Nouveau texte |
|---|---|---|
| 6182:724 | QUESTIONS FRÉQUENTES | QUESTIONS FRÉQUENTES |
| 6182:725 | Ce qu'on nous demande / avant de commencer | Ce que vous vous demandez / sans doute déjà |
| 6182:726 | Le temps d'installation, les données, le rôle du parrain : / les réponses courtes aux questions qu'on entend le plus. | La lecture des dates, les alertes, les données : / les réponses courtes avant de vous lancer. |
| 6182:731 | Combien de temps faut-il pour démarrer ? | Tacito lit-il vraiment tous mes contrats ? |
| 6182:732 | Une demi-journée. On relie vos outils (Google, Slack, la paie), on importe vos modèles / de parcours, et votre première arrivée est prête le soir même, sans formation. | Il propose les dates, le montant et le préavis qu'il trouve dans chaque PDF. Une personne / les relit et les valide avant le premier rappel : rien ne part sans vérification. |
| 6182:735 | Faut-il changer nos outils RH ? | Faut-il changer nos outils ? |
| 6182:738 | Qui voit les informations d'une nouvelle recrue ? | Qui voit le montant de nos contrats ? |
| 6182:741 | Comment le parrain est-il choisi ? | Comment le responsable est-il choisi ? |
| 6182:744 | Et si l'arrivée est décalée ou annulée ? | Et si la date de préavis est déjà passée ? |
| 6182:747 | Escale convient-il aux alternants et aux stagiaires ? | Tacito convient-il aux baux et à l'énergie ? |
| 6182:750 | Où sont hébergées nos données ? | Où sont hébergées nos données ? |
| 6182:753 | Une question ? Inès répond en moins de deux heures. | Une autre question ? Écrivez-nous, on vous répond. |
| 6182:756 | Lire le guide | Voir une démo |
| 6182:761 | Écrire à l'équipe | Nous écrire |

Seule la première réponse est affichée (question ouverte de la fiche). Les réponses des autres questions ne sont pas dans la section ; elles attendent les vraies informations (outils, hébergement, droits d'accès).
**Masquer** : les quatre avatars du pied de FAQ (**6182:764, 6182:765, 6182:766, 6182:767**) : ce sont des visages, ils feraient croire à une équipe réelle. Le délai de réponse « en moins de deux heures » est aussi retiré (promesse non donnée). En phase B, vérifier que la phrase du pied ne laisse pas un vide gênant à gauche une fois les avatars masqués.

**Emplacements d'illustration** : aucun.

## 09 · Appel final
**Le lecteur retient** : je commence avant que le prochain préavis passe.
**Layout** : R8 (fiche 6182:33, image `web/sections/R8.png`), parce que c'est l'appel final refait par Louis (tuiles et lumière), centré et léger, qui ferme la page sans répéter la bannière bleue. Écartés : L62 (même forme, sans tuiles) et L63 (formulaire avec preuve).

**Textes exacts**
| Calque | Ancien texte | Nouveau texte |
|---|---|---|
| 6194:1531 | Start Today | Premier pas |
| 6194:1533 | Upgrade Customer / Support Today Now | Le prochain préavis / ne passera pas |
| 6194:1534 | Automate customer conversations instantly and deliver / faster support across every channel. | Déposez vos contrats en cours : Tacito vous montre / les prochaines dates limites à surveiller. |
| 6194:1537 | Book a demo | Voir une démo |
| 6194:1539 | Contact us | Commencer |

**Emplacements d'illustration** : aucun (tuiles et lumière sont des décors de la fiche, déjà en place).

## 10 · Pied de page
**Layout** : R9 (fiche 6182:34, image `web/sections/R9.png`), la seule section sombre, avec la marque bleue (règle du 08/12).

**Textes exacts**
| Calque | Ancien texte | Nouveau texte |
|---|---|---|
| 6182:830 | Le prochain lundi / commence ce soir. | Vos échéances, / enfin sous les yeux. |
| 6182:831 | La lettre RH du jeudi | Le mémo des échéances |
| 6182:832 | Un conseil d'accueil par semaine, lu en cinq minutes. | Un conseil achats par mois, pour mieux renégocier. |
| 6182:835 | Votre e-mail professionnel | Votre e-mail professionnel |
| 6182:838 | S'abonner | S'abonner |
| 6182:845 | Escale | Tacito |
| 6182:846 | L'accueil des nouvelles recrues, / préparé la veille au soir. | Le registre des contrats qui / prévient avant le préavis. |
| 6182:856 | Essayer gratuitement | Demander une démo |
| 6182:857 | Produit | Produit |
| 6182:858 | Parcours | Alertes |
| 6182:859 | Accès et comptes | Registre des contrats |
| 6182:860 | Matériel | Dépenses |
| 6182:861 | Parrainage | Responsables |
| 6182:862 | Bilans à 30 jours | Lettres de résiliation |
| 6182:863 | Intégrations | Import des contrats |
| 6182:864 | Tarifs | Méthode |
| 6182:865 | Ressources | Ressources |
| 6182:866 | Guide de l'accueil | Guide des préavis |
| 6182:867 | Modèles de parcours | Modèles de lettres |
| 6182:868 | Blog | Blog |
| 6182:869 | Webinaires | Questions fréquentes |
| 6182:870 | Centre d'aide | Centre d'aide |
| 6182:871 | Liste d'attente | Nous écrire |
| 6182:872 | Entreprise | Entreprise |
| 6182:873 | À propos | À propos |
| 6182:874 | Clients | Équipe |
| 6182:875 | Carrières | Carrières |
| 6182:876 | Sécurité | Sécurité |
| 6182:877 | Contact | Contact |
| 6182:882 | © 2026 Escale SAS, Lyon | © 2026 Tacito |
| 6182:883 à 6182:886 | Mentions légales · Confidentialité · CGU · Cookies | inchangés |

**Masquer** : « Tous les services fonctionnent » (**6182:850**) avec sa pastille verte `État des services` (**6182:847**), et « Hébergé en France, conforme RGPD » (**6182:851**) : le client ne les a pas donnés (règle du 08/12). « Clients » devient « Équipe » pour ne pas laisser croire à des références. « Le mémo des échéances » est une proposition de lettre d'information.

**Emplacements d'illustration** : aucun.

## Les 9 emplacements d'illustration (récapitulatif)
| N° | Section · layout | Calque (id) | Taille | Bénéfice | Mécanique |
|---|---|---|---|---|---|
| 02-A | Hero · R2 | Group 1597880889 (6182:309) | 754 × 612 | Prévenu avant la date limite, et c'est vous qui décidez | carte d'alerte avec trois choix |
| 03-A | Avant / après · L24 | Frame 2147240182 (6182:6294) | 570 × 395 | (avant) la reconduction arrive sans prévenir | mails en vrac, facture trop tardive |
| 03-B | Avant / après · L24 | Frame 2147261125 (6182:6399) | 570 × 395 | (après) la même date vue à temps | ligne de temps avec rappel |
| 04-A | Bénéfices · L10 | Frame 2147240233 (6182:1416) | 568 × 398 | Prévenu avant la date limite | compte à rebours |
| 04-B | Bénéfices · L10 | Frame 2147240232 (6182:1481) | 568 × 398 | Chaque euro à sa place | barres de montants |
| 04-C | Bénéfices · L10 | Frame 2147240235 (6182:1805) | 568 × 398 | Un responsable par contrat | passation de prénoms |
| 04-D | Bénéfices · L10 | Frame 2147240232 (6182:5112) | 568 × 398 | Le temps de renégocier | deux offres côte à côte |
| 05-A | Méthode · L20 | Frame 2147240089 (6182:6182) | 569 × 442 | Déposer suffit, les dates sortent seules | PDF qui devient une fiche |
| 07-A | Registre · L15 | Frame 2147260987 (6182:5991) | 569 × 597 | Tout au même endroit, trouvé tout de suite | liste triée et filtrée |

02-A et 04-A disent presque la même chose (être prévenu). Le hero montre **la décision** (trois choix sur une alerte), 04-A montre **le temps qui reste** (compte à rebours) : à garder distincts dans les briefs.

## Relecture (grille de `references/contenu.md` §6)
- [x] Une idée par section, écrite.
- [x] Chaque layout est choisi pour son idée, avec deux écartés.
- [x] Progression : promesse → problème → bénéfices → méthode → relance → ensemble → doutes → action.
- [x] Textes à la longueur des textes d'origine ; mêmes longueurs dans les quatre cases de L10.
- [x] Aucune preuve inventée : chiffres de L15 masqués, avatars de R7 masqués, statut et hébergement de R9 masqués, chiffres dans les emplacements remplacés.
- [x] Chaque emplacement a un calque, une taille exacte, un bénéfice et une projection du lecteur.
- [x] 8 layouts de contenu différents, un bloc saturé bleu au milieu, seul le pied de page sombre.
- [x] Fonctions et promesses marquées « proposition » ; aucune durée chiffrée dans un titre.

## À confirmer avec Louis (rien de bloquant)
- Le nom Tacito et le bouton principal « Ajouter mes contrats ».
- « Dix contrats » dans la bannière (proposition d'usage).
- Le logo de la navigation (garder la forme de la fiche ou la masquer).

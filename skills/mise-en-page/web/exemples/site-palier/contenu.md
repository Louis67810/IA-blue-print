# Palier · Contenu de la page web

## À qui on parle

Le gérant d’une petite agence de gestion locative, ou le propriétaire qui gère lui-même plusieurs logements. Il connaît ses artisans. Ce qui lui prend du temps, c’est de faire l’intermédiaire. Entre deux visites, il doit demander où ça fuit, prévenir le plombier, puis répondre au locataire qui veut des nouvelles. S’il délègue ces échanges, il veut savoir qui décidera de la dépense.

Palier est l’agent IA qui suit les demandes reçues par e-mail et sur WhatsApp. La page propose de prendre contact. Les scènes sont des exemples écrits pour la page. Aucun avis, client, tarif, résultat ou délai fourni.

**Titre de page** · Palier | Agent IA pour la gestion locative

**Description** · Palier reçoit les demandes de vos locataires par e-mail et sur WhatsApp, contacte vos artisans et vous demande votre accord si un devis dépasse votre limite.

## Plan

| Section | Le lecteur retient | Forme et référence | Densité |
|---|---|---|---|
| 01 · Navigation | Je peux aller directement aux devis. | R1, liens soulignés | Légère |
| 02 · Accueil | Mes locataires savent où en est leur demande. | R2, échange sur téléphone | Calme |
| 02 bis · Le relais | Les messages arrivent à Palier, qui prévient mon artisan. | Section libre, une grande illustration | Détaillée |
| 03 · Clé perdue | Je peux déléguer les échanges avec mon serrurier. | L24, même incident vu des deux côtés | Contrastée |
| 04 · Fuite | Je vois comment Palier passe du signalement à une proposition de passage. | L20, étapes à onglets | Détaillée |
| 05 · Décisions | Je distingue la réponse que Palier prépare du devis que je dois examiner. | L10, une rangée de deux cases | Moyenne |
| 06 · Questions | Je sais jusqu’où va le rôle de Palier. | R7, questions dépliantes | Légère |
| 07 · Contact | Je peux parler de mon cas. | R8, appel centré | Légère |
| 08 · Pied | Je retrouve les exemples par sujet. | R9, index sombre | Compacte |

## Textes à intégrer

Les indications de montage et les codes restent hors page. Les textes en gras des tableaux sont les titres. Les références visuelles sont dans `mise-en-page/web/sections/<code>.png`.

### 01 · Navigation

`s.nav`, forme `souligne`. Les sujets se lisent à la suite de la marque. Un seul bouton à droite.

- Palier → `#haut`
- Clé perdue → `#cle`
- Fuite d’eau → `#fuite`
- Quittances et devis → `#decisions`
- Questions → `#questions`
- **Contacter Palier** → lien de contact à fournir, identique en 02 et 07.

### 02 · Accueil · `#haut`

`s.hero` · R2. La conversation donne à voir le suivi dès l’arrivée. L02 demanderait des preuves clients et L03 un formulaire d’inscription.

- Badge · Agent IA de gestion locative
- H1 · Vos locataires savent où en est leur demande.
- Intro · Par e-mail ou sur WhatsApp, Palier pose les questions utiles, contacte votre artisan et tient le locataire au courant.
- Secondaire · Voir un exemple → `#fuite`
- Principal · Contacter Palier

**02-A · 946 × 440 px** · Famille 4, illustration pure. Le lecteur voit ce que reçoit le locataire quand la chaudière tombe en panne. Seuls les boutons sont cliquables. Vrai iPhone au centre entre les téléphones pâles, sur le seul décor de `site.textures_hero()`. Garder l’échange central lisible sur mobile. Référence de structure `mise-en-page/references/heros/img/hero-6359-53.jpg`.

Échange d’exemple à l’écran, dans cet ordre, sans noms propres ni heures ajoutées.

1. Locataire · Ma chaudière ne démarre plus.
2. Palier · Avez-vous encore de l’eau chaude ?
3. Locataire · Non, plus du tout.
4. Palier · J’ai contacté le chauffagiste.

### 02 bis · Le relais · `#relais` (ajout du chef de projet)

Section libre `s.html` avec l'en-tête du système, comme `#outils` dans `site-sillage/construit.py` : une seule grande illustration entre deux bandes. Pas dans la navigation.

- Surtitre · DU LOCATAIRE À L’ARTISAN
- H2 · Vous n’êtes plus au milieu
- Intro · Vos locataires écrivent par e-mail ou sur WhatsApp. Palier pose les questions utiles, puis contacte l’artisan que vous avez choisi.

**02-B · 1140 × 420 px**

### 03 · Clé perdue · `#cle`

`s.avant_apres` · L24. Voir les mêmes interlocuteurs côte à côte permet de repérer qui fait le lien. Une liste d’avantages L15 ferait perdre la comparaison. Garder les étiquettes et les lumières du séparateur.

- Surtitre · CLÉ PERDUE
- H2 · Qui prévient le serrurier ?
- Intro · Votre locataire a perdu sa clé et ne peut plus rentrer.

| Côté | Étiquette | Titre | Texte |
|---|---|---|---|
| 03-A · gauche | Sans Palier | **Le locataire vous relance** | Vous venez d’écrire au serrurier. Le locataire vous demande si vous avez pu le joindre. |
| 03-B · droite | Avec Palier | **Le locataire est informé** | Palier contacte le serrurier que vous avez choisi et le fait savoir au locataire. |

Icônes des étiquettes · `chat-bubble-left-right` et `key`. Chaque côté mesure 570 × 395 px.

### 04 · Fuite · `#fuite`

`s.etapes` · L20. Le gérant peut aller droit au passage qui l’intéresse. Une frise L70 allongerait la lecture pour une seule fuite. Activer le premier onglet à l’ouverture, progression en bas, sélection manuelle possible. Les libellés d’étape viennent du composant.

- Surtitre · FUITE D’EAU
- H2 · « Ça coule sous l’évier. »
- Intro · Voici comment Palier passe de ce premier e-mail à une proposition de passage.

| Image | Onglet | Icône | Titre | Texte |
|---|---|---|---|---|
| 04-A | E-mail | `envelope` | **Le premier message** | Le locataire signale une fuite dans la cuisine. Palier reçoit son e-mail. |
| 04-B | Précisions | `chat-bubble-left-right` | **D’où vient l’eau ?** | Palier demande à quel endroit l’eau coule. Le locataire précise que le siphon goutte. |
| 04-C | Plombier | `wrench` | **Votre plombier est prévenu** | Palier contacte le plombier que vous avez choisi et lui indique où se trouve la fuite. |
| 04-D | Créneau | `calendar-days` | **Un créneau proposé** | Palier propose un créneau au locataire pour le passage du plombier. |

Une illustration de 569 × 442 px par onglet. La scène s’arrête à la proposition.

### 05 · Décisions · `#decisions`

`s.bento` · L10 réduit à une rangée. Le lecteur voit ensemble ce que Palier rédige et ce qui lui revient. Des onglets masqueraient la différence. Les deux exemples sont indépendants.

- Surtitre · VOTRE RÔLE
- H2 · Quand faut-il votre accord ?

| Image | Étiquette | Icône | Titre | Texte |
|---|---|---|---|---|
| 05-A | QUITTANCE | `document-text` | **Une réponse préparée** | Un locataire demande sa quittance de loyer par e-mail. Palier prépare votre réponse. |
| 05-B | DEVIS | `document-currency-euro` | **À vous de décider** | Si le devis dépasse le montant que vous avez fixé, Palier vous demande votre accord. |

Deux illustrations de 568 × 398 px. Garder la condition du devis visible même sans animation.

### 06 · Questions · `#questions`

`s.faq` · R7. La première réponse s’affiche d’emblée. Les autres restent accessibles par sujet, sans grille de garanties ni rangée de contact.

- Surtitre · EN PRATIQUE
- H2 · Vos questions sur Palier

**Je gère mes logements sans agence. Puis-je utiliser Palier ?**  
Oui. Palier s’adresse aux propriétaires qui gèrent plusieurs logements et aux petites agences de gestion locative.

**Comment mes locataires peuvent-ils écrire à Palier ?**  
Ils peuvent envoyer un e-mail ou un message sur WhatsApp.

**Et si le locataire dit juste « ça ne marche plus » ?**  
Palier lui demande ce qui ne fonctionne plus. Pour une chaudière, il peut par exemple demander si le locataire a encore de l’eau chaude.

**Puis-je garder mes artisans habituels ?**  
Oui. C’est vous qui choisissez l’artisan que Palier contacte.

**Que reçoit le locataire après la prise de contact ?**  
Palier le tient au courant des démarches et lui propose un créneau de passage.

**Qui fixe le montant au-delà duquel mon accord est nécessaire ?**  
Vous fixez ce montant. Si un devis le dépasse, Palier vous le soumet pour accord.

### 07 · Contact · `#appel`

`s.appel` · R8. Un seul bouton sur le décor clair. La bannière L61 au milieu aurait interrompu l’exemple avant la question des dépenses.

- Surtitre · CONTACT
- H2 · Quelle demande revient le plus ?
- Texte · Parlez-nous des messages que vous recevez de vos locataires et des échanges que vous aimeriez déléguer.
- Principal · Contacter Palier

### 08 · Pied de page

`s.pied` · R9. Les liens reprennent les sujets de la page. Garder la respiration avant le pied, sans lettre d’information, statut ni bouton supplémentaire (`bouton=False`).

- Titre · Vos artisans, vos décisions.
- Marque · Palier → `#haut`
- Description · L’agent IA des petites agences de gestion locative et des propriétaires de plusieurs logements.
- Colonne « Incidents » · Clé perdue → `#cle` · Fuite d’eau → `#fuite`
- Colonne « Gestion » · Quittances et devis → `#decisions` · Questions → `#questions`
- Colonne « Palier » · Accueil → `#haut` · Contact → `#appel`
- Bande basse · © Palier

## À valider avec le client

- Le contact direct est une proposition. Adresse ou URL à fournir pour « Contacter Palier ». Ne pas simuler un envoi ou renvoyer le bouton final vers lui-même.
- Les formulations des échanges et les détails de situation (eau chaude, porte inaccessible, siphon) sont des exemples fictifs à valider. Aucun diagnostic, dépannage réalisé ou rendez-vous confirmé.
- Logo, identité de l’éditeur, mentions légales et lien de confidentialité à fournir avant publication. Garder les liens absents tant que leurs destinations manquent.
- Le brief ne précise ni l’envoi des quittances ni le traitement des devis sous la limite. La page s’arrête à la réponse préparée et à la demande d’accord au-dessus de la limite.

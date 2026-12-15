# Contenu : landing Sillage (15/12/2026)

Phase A de `mise-en-page` : les textes, sans dessin ni page. Les illustrations sont décrites dans `emplacements.md`.

## Fiche de la demande
- **Produit** (fictif) : Sillage, un agent IA pour petites boutiques en ligne. Il répond aux clients qui demandent où est leur commande, gère les retours et les échanges, et ne remonte au commerçant que ce qui demande une décision. Il se branche sur Shopify, Gmail, WhatsApp et Instagram.
- **Lecteur** : un commerçant seul, ou à deux ou trois.
- **Son problème** : les mêmes messages arrivent de partout et se traitent le soir.
- **Promesse** : les messages d'après-vente se règlent sans y passer ses soirées.
- **Action voulue** : « Essayer Sillage ». **Action secondaire** : « Voir les étapes » (ancre, rien à fournir).
- **Preuves réelles** : aucune. La page n'affiche ni chiffre de résultat, ni client, ni avis.
- **Ton** : vouvoiement, phrases courtes, mots de la boutique (commande, colis, retour, client), pas de jargon IA.

**À fournir par le client**
1. Logo, adresse de contact, pages légales.
2. Conditions de l'essai : durée, carte bancaire ou non, engagement.
3. Données des clients : hébergement, accès, durée de conservation.
4. Confirmation de quatre fonctions écrites d'après le brief : lecture du suivi de livraison, vérification du stock, envoi de l'étiquette de retour, choix du délai de retour.
5. Existence d'un espace client (sinon, retirer « Se connecter »).

**Une question change la page** : Sillage dit-il au client qu'il est un assistant IA ? (réponse 3 de la FAQ)

## Plan de page
| # | Section | Le lecteur retient… | Layout | En web | Densité |
|---|---|---|---|---|---|
| 01 | Navigation | – | R1 / L80 | `s.nav(forme='pastille')` | – |
| 02 | Hero | Mes clients ont leur réponse, je garde mes soirées. | R2 | `s.hero` | riche |
| 03 | Outils branchés | Je garde mes outils, Sillage vient dedans. | variante de L26 : en-tête centré + une grande illustration, sans annotations | à écrire avec `s.html` (pas de méthode) | moyenne |
| 04 | Ce qu'il fait | Les quatre demandes d'après-vente ont une suite. | L10, bento 2 × 2 | `s.bento` | riche |
| 05 | Mise en route | Je branche, je règle, je laisse faire. | L20, onglets | `s.etapes`, une `illustration` par étape | moyenne |
| 06 | Vos soirées | Le soir, plus rien ne m'attend. | L24, avant / après | `s.avant_apres` | moyenne |
| 07 | FAQ | Mes doutes ont une réponse claire. | R7 / L51 | `s.faq` | moyenne |
| 08 | Appel final | J'essaie maintenant. | R8 / L62 | `s.appel` | légère |
| 09 | Pied | – | R9 / L81 | `s.pied` | – |

Progression : promesse → compatible avec mes outils → ce qu'il fait → comment il s'installe → ce que ça change le soir → doutes → action.

---

## 01 · Navigation
- Marque : Sillage (logo à fournir par le client)
- Liens : Vos outils (`#outils`) · Ce qu'il fait (`#ce-quil-fait`) · Mise en route (`#mise-en-route`) · Vos soirées (`#soirees`) · Questions (`#faq`)
- Lien discret : Se connecter (à confirmer)
- Bouton principal : Essayer Sillage

## 02 · Hero
- Badge : Agent IA pour boutiques en ligne
- Titre : Vos clients ont leur réponse, / vous gardez vos soirées.
- Intro : Sillage suit les commandes, gère les retours et les échanges, et ne vous demande que ce qui mérite votre avis.
- Bouton principal : Essayer Sillage · Bouton secondaire : Voir les étapes (`#mise-en-route`)

**Ce que le hero montre**
- **Famille 4, illustration pure** : la page vend un résultat, des messages réglés. On ne peut rien essayer sur place sans brancher sa boutique, et aucune vidéo n'est fournie.
- **On montre** : une grande carte calme avec quatre demandes du jour. Trois sont réglées, une attend le commerçant.
- **Ce qui marche** : rien dans l'image. Les deux boutons font l'action.
- **Arrière-plan** : le décor de la DA (tuiles bleues et lumières), rien d'autre.
- **Référence** : `hero-6359-21` (`mise-en-page/references/heros/img/hero-6359-21.jpg`). On lui prend l'idée « des actions préparées, une seule attend un feu vert ». On laisse le fond sombre, le menu et la bulle posée devant (refusée par R48).
- **Textes dans l'image** :

| Personne | Demande | État |
|---|---|---|
| Camille Roux | Où est mon plaid ? | Réglé |
| Hugo Martin | Échanger une chemise, M contre L | Réglé |
| Mehdi Benali | Renvoyer un tablier | Réglé |
| Jeanne Morel | Retour demandé après 35 jours | À vous de décider |

## 03 · Outils branchés
**Pourquoi ce layout** : L40 (grille de tuiles) demande plus de quatre outils, et L41 ou L42 montrent des logos sans dire ce qui passe entre eux. Une seule grande image montre que tout arrive au même endroit.
- Surtitre : Vos outils
- Titre : Gardez vos outils, / Sillage s'y branche
- Intro : Les commandes viennent de Shopify, les messages de Gmail, WhatsApp et Instagram. Sillage relie tout, vous ne déménagez rien.
- Pas de bouton.
- Textes dans l'image : Shopify, « Commande 1482 expédiée » · WhatsApp, « Où est mon plaid ? » · Instagram, « Je peux échanger ma chemise ? » · Gmail, « Je voudrais renvoyer le tablier »

## 04 · Ce qu'il fait
**Pourquoi ce layout** : quatre bénéfices de même poids, qui se comprennent mieux vus que lus. L11 en demande cinq, L14 n'a pas d'image.
- Surtitre : Ce qu'il fait
- Titre : L'après-vente avance / sans vous attendre
- Intro : Suivi, échange, retour : chaque demande avance. Vous n'intervenez que pour trancher.

| Case | Étiquette (icône) | Titre | Texte |
|---|---|---|---|
| 04-A | Suivi (`truck`) | Une réponse sans attendre | Un client demande où est sa commande ? Sillage lit le suivi et lui donne la date prévue. |
| 04-B | Échanges (`arrows-right-left`) | Des échanges vite réglés | La taille ne va pas ? Sillage vérifie votre stock et prépare l'échange avec votre client. |
| 04-C | Retours (`arrow-uturn-left`) | Des retours sans paperasse | Sillage vérifie que la demande suit vos règles, puis envoie l'étiquette de retour au client. |
| 04-D | Décisions (`hand-raised`) | Vous tranchez, c'est tout | Une demande sort de vos règles ? Elle vous arrive résumée, avec les choix possibles. |

## 05 · Mise en route
**Pourquoi ce layout** : un processus en trois temps, lu une étape à la fois. Ici, l'image change avec l'onglet.
- Surtitre : Mise en route
- Titre : En place sans changer / vos habitudes
- Intro : Vous reliez vos comptes, vous fixez vos règles, et Sillage prend les messages.
- Onglets (icône) : Brancher (`link`) · Régler (`adjustments-horizontal`) · Laisser faire (`check-circle`)

| Onglet | Étiquette | Titre | Texte |
|---|---|---|---|
| 05-A | Étape 01 | Reliez vos comptes | Connectez Shopify, Gmail, WhatsApp et Instagram. Vos messages et vos commandes restent où ils sont. |
| 05-B | Étape 02 | Fixez vos règles | Délai de retour, échanges acceptés, cas à vous remonter : Sillage s'en tient à vos choix. |
| 05-C | Étape 03 | Retournez à votre boutique | Sillage répond à vos clients. Votre téléphone ne vous appelle que pour une décision. |

Pas de bouton dans la carte : « Voir les étapes » est déjà dans le hero.

## 06 · Vos soirées
**Pourquoi ce layout** : le contraste montre le changement d'un coup d'œil. Étiquettes et lueurs activées : les deux côtés s'opposent vraiment (R50).
- Surtitre : Vos soirées
- Titre : Le soir, la boutique / est vraiment fermée
- Intro : Les mêmes messages, la même journée. Ce qui change, c'est ce qu'il en reste à 21 h.

| Case | Étiquette | Titre | Texte |
|---|---|---|---|
| 06-A avant | Sans Sillage | La deuxième journée commence | Les messages de la journée vous attendent, et il faut rouvrir chaque commande pour répondre. |
| 06-B après | Avec Sillage | Plus rien ne vous attend | Vos clients ont eu leur réponse dans la journée. Votre soirée commence quand vous fermez. |

## 07 · FAQ
- Surtitre : Questions fréquentes
- Titre : Avant de lui confier / vos clients
- Intro : Ce qu'il faut savoir avant de brancher votre boutique.

1. **Dois-je changer d'outils ?** (ouverte)
   Non. Sillage se branche sur Shopify, Gmail, WhatsApp et Instagram. Vous continuez à les utiliser comme aujourd'hui.
2. **Que se passe-t-il quand il ne sait pas répondre ?**
   Il n'invente pas de réponse. La demande vous est transmise avec le message du client et les informations de sa commande.
3. **Mes clients sauront-ils qu'ils parlent à une IA ?**
   À fournir par le client.
4. **Peut-il rembourser un client sans mon accord ?**
   Il suit les règles que vous avez fixées. Tout ce qui en sort attend votre décision. *(À confirmer par le client : un remboursement demande-t-il toujours un accord ?)*
5. **Puis-je reprendre une conversation ?**
   Oui, depuis votre messagerie habituelle, comme avant. *(À confirmer par le client.)*
6. **Que deviennent les données de mes clients ?**
   À fournir par le client : hébergement, accès, durée de conservation.
7. **Comment se passe l'essai ?**
   À fournir par le client : durée, carte bancaire ou non, engagement.

Les questions 3, 6 et 7 ne se publient pas sans leur réponse.

- Rangée de contact : Une question sur votre boutique ? · Bouton secondaire : Nous écrire (adresse à fournir par le client) · Bouton principal : Essayer Sillage
- Sans les portraits de la fiche : ces quatre visages sont déjà les clients des illustrations.

## 08 · Appel final
- Surtitre : À vous
- Titre : Ce soir, laissez / Sillage répondre
- Texte : Branchez vos outils, fixez vos règles, et gardez votre soirée pour autre chose.
- Bouton secondaire : Lire les questions (`#faq`) · Bouton principal : Essayer Sillage

## 09 · Pied de page
- Titre : Vos clients ont leur réponse. Bonne soirée.
- Description : L'agent IA qui s'occupe de l'après-vente des petites boutiques en ligne.
- Colonne **Produit** : Vos outils · Ce qu'il fait · Mise en route · Vos soirées
- Colonne **Sillage** : Questions · Nous écrire · Se connecter (à confirmer)
- Mentions : Mentions légales · Confidentialité (pages à fournir par le client)
- Copyright : © 2026 Sillage
- Ni phrase de statut, ni lettre d'information : rien n'a été fourni.

---

**Laissés de côté** : avis clients, logos de clients, chiffres et tarifs. À ajouter quand le client fournit de vrais éléments. Pas de bannière bleue L61 non plus : l'ordre des sections est imposé.

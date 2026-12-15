# Le hero : quoi montrer (règle de Louis, 13/12/2026)

Le hero ne se tire pas au hasard. Ce qu'on y montre dépend de **ce que la page sert à faire**. Avant de choisir un layout, la phase A se demande : *qu'est-ce que le visiteur vient faire ici, et quelle est la chose fondamentale de cette page ?* La réponse donne la famille ci-dessous. La copy décide la famille, écrit ce qu'on montre et les vrais textes de ce qui marche. Le dessin d'une illustration part chez `brief-illustration` puis `illustrateur`.

Les familles ne sont pas une liste fermée. Une autre forme est bonne si elle répond mieux à la même question ; le dire et dire pourquoi.

**Références** (images exportées de la sélection Figma de Louis, page « Règles de design ») : `heros/img/hero-<nœud>.jpg`, fiches dans `heros/heros.json`. Les mêmes sont sur la page « Références · Ruff », catégorie **Heros**, rangées par famille avec la note de Louis. **C'est la structure qu'on reprend, pas le style ni les détails.** Avant de prendre une référence : lire les images retirées et noter l'utilisation (voir `../../brief-illustration/references/plateforme-references.md`).

## Les familles

### 1. Vidéo dans le navigateur
Quand il existe une vraie vidéo (démo, usage du produit, motion). **Toujours dans la fenêtre de navigateur** de la DA : en web `site.Fenetre('video.mp4', titre=…, hauteur=…)` (Figma 6360:4795). La fenêtre respecte la DA ; **le contenu de la vidéo, non** : il vient du client. Le dire dans `contenu.md` (« vidéo à fournir : … », ce qu'elle doit montrer, durée, sans son) et prévoir une image d'attente.
Référence : `hero-6359-24` (Limova : barre de prompt au-dessus, vidéo dans la fenêtre dessous).

### 2. Le fondamental, montré tel quel
Pour les pages qui ont un objet précis, on met directement l'objet, **et il marche** :
- page **Offre / Tarifs** → le tableau des offres lui-même ;
- page **Réserver un appel** → le calendrier de réservation ;
- page **Devis** → le formulaire de devis ;
- page **Outil** (calculateur, simulateur, recherche) → l'outil qu'on peut utiliser ;
- produit dont l'action est d'écrire, chercher ou s'inscrire → le champ lui-même.
La copy écrit les vrais libellés : champs, onglets, offres, créneaux, texte d'exemple dans la barre.
En web, **Réserver un appel** a son composant : `site.Reservation(...)` posé par `hero(..., illustration=resa, boutons=False)` (pas de boutons dans le hero : l'action est la carte). Exemple complet : la page « Réserver une démo » de Nodal du 13/12. Les autres objets (tableau d'offres, devis, outil) s'écrivent encore en `s.html(...)` tant qu'ils n'ont pas leur composant.
Références : `hero-6359-72` (Seamless : la recherche est le produit, « directement test de produit ») · `hero-6359-70` (s'inscrire, puis des fiches qui défilent) · `hero-6359-27` (Copernic : **onglets + carte qui montre la fonction** ; note de Louis : *pas* de photo en arrière-plan comme ici) · `hero-6359-21` (le tableau des actions + l'agent qui demande le feu vert) · `hero-6359-39` (interface + curseurs nommés : seulement si le produit parle d'agents autonomes ou de travail à plusieurs).

### 3. Mi-illustration, mi-démo
Un élément qui marche (barre de recherche, prompt, filtre, sélecteur) posé avec une illustration qui lui donne son sens. **Une barre de recherche seule serait moche** : l'illustration dit de quoi on parle, l'élément invite à agir. Exemples :
- **blog** : une illustration d'onglet de navigateur, avec une barre où l'on tape pour chercher les articles ;
- **comparateur d'offres** : une recherche ou un sélecteur sur une illustration du domaine (pas seulement une barre de recherche) ;
- **international** : une carte du monde, avec une barre de recherche par-dessus où l'on peut taper.
La partie qui marche est écrite par la copy (texte d'exemple, suggestions) ; la partie illustration part chez l'illustrateur.
Références : `hero-6360-4826` (Nodal : carte du monde en pixels + barre blanche) · `hero-6359-19` (Aurentia : prompt avec onglets sur une illustration chaude, une carte d'agent dépasse).

### 4. Illustration pure
**Emplacement : 946 px de large (10 colonnes), environ 440 de haut.** Une grande carte calme aux textes d'interface, avec 3 à 6 vraies infos ; ou un vrai iPhone entre des emplacements de téléphone pâles (Louis, quiz 2 du 15/12 ; R48 de `brief-illustration`). Refusés : l'objet énorme, le schéma à trois icônes, l'écran complet avec une carte devant, la carte à une seule info. Une référence dense se simplifie sans se vider.
Le bénéfice en image, rien à utiliser. **Tout ce qui est illustration est fait par l'illustrateur**, jamais par la copy ni par la mise en page : la copy donne le bénéfice, « le lecteur se projette : … », la famille et la référence ; `brief-illustration` cherche l'idée, `illustrateur` dessine.
Exemple : une offre qui insiste sur l'international → une carte du monde avec des traits qui relient les pays.
Références : `hero-6359-50` (Brandwise : l'agent au centre, les tâches arrivent et repartent traitées) · `hero-6359-47` (Monochrome : les canaux reliés par des traits) · `hero-6359-53` (SMSVirtual : téléphone avec un défilement **derrière**, note de Louis) · `hero-6359-17` (Dishop : téléphone au centre, cartes de chaque côté, annotations à la main).

### 5. Hero spécial (pas de visuel)
Les pages dont le contenu est le sujet : **article de blog** (pas de hero : titre, méta, puis le contenu), **étude de cas**, mentions légales, page de contact simple. Toujours **centré**. Formes possibles :
- titre + chapeau + méta (auteur, date, temps de lecture), puis le contenu directement ;
- étude de cas : titre + **le résultat en grand** (un chiffre réel) + logo du client ;
- guide long : titre + **sommaire** cliquable ;
- liste (articles, clients, ressources) : titre + filtres, la liste commence tout de suite.

En web, l'**article de blog SEO** a son gabarit : `s.article(...)` (voir `../web/site/LISEZ-MOI.md`). Exemple complet du 13/12 : article Nodal « Relancer une facture impayée » (copy → brief → illustrateur → page).

## Quelle famille pour quelle page
| Page | Famille par défaut | Aussi possible |
|---|---|---|
| Landing produit / SaaS | 3 ou 4 | 1 si une vraie vidéo existe ; 2 si le produit tient en une action |
| Offre / Tarifs | 2 (le tableau) | 3 (sélecteur + illustration) |
| Réserver un appel, Devis, Contact | 2 (le calendrier, le formulaire) | 5 pour un contact simple |
| Outil, calculateur, recherche | 2 (l'outil qui marche) | 3 |
| Comparateur d'offres | 3 | 2 |
| Blog (accueil) | 3 (onglet illustré + recherche des articles) | 5 (titre + filtres) |
| Article, étude de cas, page légale | 5 | — |
| Page « international », réseau, partenaires | 4 (carte reliée) | 3 (carte + recherche) |

## Un seul arrière-plan
Le hero a **un seul arrière-plan** : soit le décor de la DA (tuiles bleues + lumières), soit une illustration qui prend tout le fond (carte du monde, barres de lumière, dégradé illustré). **Jamais les deux** : sur la landing Nodal, la carte du monde remplace les tuiles. Par-dessus l'un ou l'autre, on peut poser un objet de premier plan (une interface, une barre de recherche, une fenêtre). Pas de photo en fond derrière une interface (note de Louis sur Copernic).

## Ce que la phase A écrit pour le hero (dans `contenu.md`)
- **Famille** (1 à 5) et pourquoi, en une phrase liée à ce que la page sert à faire.
- **Ce qu'on montre**, en une phrase.
- **Ce qui marche** et ses vrais textes : libellés, placeholder, onglets, offres, créneaux. Ce qui se passe quand on clique ou tape.
- **Arrière-plan** : décor DA ou illustration de fond, jamais les deux.
- **Référence** : l'id `hero-…`, avec ce qu'on lui prend (la structure).
- **Pour l'illustrateur** (familles 3 et 4) : le bénéfice, « Le lecteur se projette : … », et le chemin de l'image de référence, recopié tel quel dans `emplacements.md`, pour que `brief-illustration` et `illustrateur` l'ouvrent.

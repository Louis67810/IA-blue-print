# Le vocabulaire de la DA (pour écrire un brief qui parle la langue de la marque)

Écrit le 06/12/2026 à la demande de Louis : le rédacteur de briefs doit **connaître toutes les pièces de base de la DA**, savoir **quand** chacune sert et **quelle importance** elle donne, pour écrire des briefs qui **mélangent bien les éléments** au lieu de tout faire avec des cartes et des pastilles grises.

**Le bon niveau de précision.** Le brief nomme la pièce (son nom et son id), son rôle, son état, sa couleur de rôle (« icône orange », « tag gris qui tourne », « segment actif »). Il ne dicte **pas** les ombres, les rayons, les dégradés ni le nombre de couches : l'illustrateur prend la pièce telle qu'elle est dans la banque. Écrire « tuile d'icône (6110:778), icône calculatrice verte » ; ne jamais écrire « carré blanc rayon 12, deux ombres intérieures… ».

La liste complète (ids, tailles, pièges Figma) est dans `../../illustrateur/references/banque.md`. Ici : à quoi sert chaque pièce, et comment choisir.

---

## 1. La base : les cartes (on s'en sert presque tout le temps)
La DA, c'est d'abord **des cartes blanches épaisses posées sur le sable**. La plupart des illustrations en ont une ou plusieurs : c'est le support naturel d'un document, d'une étape, d'un message, d'une ligne de liste.
| Pièce | Quand |
|---|---|
| **Carte blanche flottante** (fabriquée, style DA/Ombre · carte flottante) | l'objet principal : un devis, une fiche, un menu, un écran simplifié |
| **Rangée carte blanche** (6110:757) | une ligne de liste en relief ; plusieurs = une liste, une seule sortie en avant (R7) |
| **Rangée active en creux sable** (6110:758), **rangée bordée** (6110:759) | la ligne sélectionnée, et ses voisines discrètes |
| **Pile de cartes en cascade** | « il y en a plusieurs » : décalage régulier, opacité par paliers (≈ 100, 60, 30) |
| **Rangée squelette, ligne forte, ligne grise** (6110:781 à 783) | tout ce qu'on n'a pas besoin de lire |

Ne pas oublier que **les cartes suffisent souvent** : une bonne carte riche (une douzaine de détails) vaut mieux que cinq objets.

## 2. Donner du volume à l'objet qui compte
| Pièce | Quand |
|---|---|
| **Cadre double** (6110:754) | l'objet principal « posé » sur quelque chose : une fenêtre, un document maître. **Ou seul, en double bordure**, sur l'élément où se passe l'action (souvent celui sous le curseur, R39) |
| **Socle / patte** (6110:755) | sous un cadre double, pour l'ancrer au sol. Facultatif (R34) |
| **Fond d'appli flouté** (6110:756) | le contexte derrière, sans le détail |
| **Objet en relief** (bouclier 6110:768, nuage 6110:769, pastille de marque 6110:767) | rare : seulement quand l'objet est le produit ou un contenant réel, jamais un symbole (R9) |

Un seul objet mis en volume par illustration.

## 3. Les icônes : une échelle d'importance
Toujours se demander : **cette icône est-elle un détail, un acteur, ou un vrai outil ?**
| Niveau | Pièce | Quand | Couleur |
|---|---|---|---|
| **Par défaut (R56)** | **petit carré blanc** (6245:466) ; web `il.carre(...)` | icône d'une carte, d'une rangée, d'une liste, d'un écran ; le même partout dans l'image | gris foncé, ou l'accent de l'illustration |
| **Détail** | pastille plate (6264:409, modèle vide 6267:724) | ligne d'un menu, d'une liste, d'un document, d'un calcul | icône grise #333, la même pour toutes (R31) |
| **Objet posé seul sur le fond** (rare) | tuile à plaque (6110:778) ; web `il.tuile(contenu, x, y, taille, couleur)` | un seul objet important hors de toute carte | l'accent de l'illustration (R55) |
| **Vrai outil connu, protagoniste** | tuile de logo en relief (6110:771) | Gmail, Slack, l'agenda… quand l'outil est au cœur de l'idée ; les secondaires à 30 % | couleurs du vrai logo |
| **Vrai outil, simple mention** | pastilles de logo 18 px (6175:436), ou le logo dans une pastille plate | une source citée dans une ligne, un « via Gmail » | couleurs du vrai logo, en petit |
| **« Branché à tout », un canal, un élément séparé** | ronds bombés (6175:437), en rangée ou un seul ; web `il.rond(contenu, x, y)` | l'éventail des intégrations, d'où vient une demande (WhatsApp, mail) | couleurs des logos, ou icône |
| **Le produit lui-même** | pastille de marque (6110:767), marque seule (6175:441) | le produit **est le sujet** de l'image : au centre, grand, tout passe par lui (R47). Jamais en petit repère « fait par l'IA » : écrire le nom | DA/Bleu |

Jamais une icône nue (R21). Jamais d'avatar inventé (rond pastel + logo, E45). Un numéro **ou** une icône, pas les deux (R6).

## 4. Les liens
| Pièce | Quand |
|---|---|
| **Câble droit / coudé / courbe** (6110:764 à 766) avec **rond blanc au bout** | le lien par défaut : « c'est connecté » |
| **Câble avec segment actif** (6175:443) | le flux **en cours** sur un lien précis ; il peut aussi avoir le rond blanc au bout (R35). Un ou deux par illustration |
| **Connexion active verte** (6175:444) + arc vert sur la tuile | **très rare** : une connexion très forte (tout passe par ton Gmail). Toujours en **option à faire valider par Louis**, une seule (R36) |
| **Orbites** (6110:763), **lignes en éventail** (6110:760), **faisceau d'arcs** (6175:442) | décor d'ancrage ou « ça se diffuse partout » ; rare, pas à chaque fois (R23) |

Les liens et leurs ronds passent **toujours sous** les cartes et les tuiles (R26, R38). Jamais de pointe de flèche (R15).

## 5. Les états et les résultats
| Pièce | Quand |
|---|---|
| **Tags** (section 6264:216) | tout état écrit dans une interface. **Gris** par défaut (rond qui tourne = en cours, en attente, relancé ; coche grise = fait). **Bleu** seulement si validé (payé, signé). Vert, violet, orange très rares (R30) |
| **Pilule blanche à pastille** (6245:461) | un état ou résultat posé **à côté** d'un objet, hors interface |
| **Pilule de statut IA** (6110:773, sans marque 6175:428) | « l'agent prépare… » : un travail en cours |
| **Anneau de pourcentage** (6110:779) | une progression précise (86 %, pas 100 %) |
| **Surlignage pastel** de quelques mots | seulement dans un vrai texte à lire, où ces mots se perdraient (R46) ; pas dans un message d'une ligne |

## 5 bis. Les étiquettes du trait et les lueurs (sections)
Étiquette d'état (6110:774) et lueurs rouge / bleue de la section L24 (6182:52) : autour d'un même trait, étiquettes toujours par deux, lueurs seulement si les deux côtés s'opposent. Quand et pourquoi : R50.

## 6. Les contrôles : l'utilisateur garde la main
| Pièce | Quand |
|---|---|
| **Interrupteur** (6175:417, variante `Activé` verte ou `Désactivé` grise) | **à utiliser** : activer, couper, choisir ce qu'un agent a le droit de faire. Un interrupteur qu'on vient de basculer est un très bon moment-preuve |
| **Liste à interrupteurs** (6175:424) | réglages, permissions, agents actifs ; la dernière ligne s'estompe |
| **Bouton noir à chevron** (6245:425), **bouton noir** (6245:423), **bouton sable** (6245:421) | l'action à faire, et l'autre choix à côté |
| **Bouton bleu à menu** (6110:777) | l'action principale avec options |
| **Curseur nommé** (6110:786), **flèche seule** (6175:475) | quelqu'un agit : posé sur le coin bas-droit de sa cible, la cible passe à l'état actif (R17) |
| **Menu d'actions** (fabriqué : carte + pastilles plates + ligne survolée) | choisir une action ; la ligne survolée en creux sable |

## 7. Notifications et messages
Notification d'alerte (6175:418, une seule, rouge), message de canal (6175:419, bordé 6175:420, en cascade = plusieurs canaux), message en creux sable (6175:421), pile de messages estompée (6175:422), grille d'assistance humaine (6175:423 : le relais vers un humain).

## 8. Appareils et documents
- **Téléphone DA** (6110:784) dès qu'une autre illustration est visible à l'écran ; **iPhone réaliste** (6251:386) seulement s'il est seul à l'écran (R33). Dans le téléphone DA, le cadre blanc intérieur n'est là que pour poser une interface (R40).
- **Fenêtre de navigateur** (6110:785) : un outil web.
- **Page à coin corné** (4001:1503, 6244:309, 6244:113) : tout vrai document (devis, facture, contrat). Jamais un ticket de caisse (R24).

## 9. Données
Courbe montante bleue hachurée (6175:433), courbe et zone (6110:780) avec infobulle sombre accrochée à un point (6110:775, R16), cadran chronomètre (6175:429 : la vitesse), carte du monde (6175:431, en points 6175:432 : « partout »), repères et trajet d'alerte (6175:434, 6175:435).

## 10. Les humains
Avatars photo fond sable (6175:438, discrets) ou fond couleur (6175:439, mis en avant), plateau d'avatars (6110:770, ancre en bas). Seules les **vraies personnes** sont des photos ; un agent est une tuile d'icône ou une pastille, jamais un visage.

---

## 11. La couleur : où, combien
- **Les grandes surfaces restent neutres** : sable, blanc, beige (R29).
- **La couleur vit dans les petites pièces** : les icônes (l'accent de l'illustration, R55), les logos d'outils, un tag, le curseur (vert DA, ou orange, rose), le segment actif bleu, un surlignage pastel.
- **Un seul accent « allumé »** : la chose qui prouve le bénéfice. Le reste de la couleur est de la micro-couleur qui donne de la vie, pas un deuxième point focal.
- Le **bleu** est pour la marque, l'action principale et ce qui est validé. Le **vert** pour le curseur, l'interrupteur activé et la connexion verte (rare). Le **rouge** pour une alerte réelle, une seule.

## 12. Bien mélanger
Une illustration réussie mélange **trois à cinq familles** de pièces, pas une seule, et pas toutes :
- une **base** (carte, document, téléphone, liste) ;
- des **acteurs** (tuiles d'icône en couleur, logos, avatars) ;
- des **liens** (câbles, un segment actif) ;
- un **état ou une action** (tag, interrupteur, curseur, bouton) ;
- éventuellement du **volume** (cadre double ou socle) sur l'objet principal.

Exemples de mélanges qui marchent :
- *Agents qui coopèrent* : un document en cadre double + trois tuiles d'icône de couleurs différentes reliées par des câbles (dont un actif) + des tags gris.
- *Garder le contrôle* : une liste à interrupteurs + le curseur qui en bascule un + la tuile de l'agent concerné.
- *Un outil branché* : la tuile de logo de l'outil (Gmail) + un câble vers la carte du résultat + un tag ; la connexion verte seulement en option.
- *Une alerte au bon moment* : le téléphone DA + une notification + la tuile d'icône de l'agent qui l'envoie.

À éviter : tout en cartes grises sans acteur ni couleur (pauvre) ; ou toutes les familles à la fois (bruyant).

## 13. Dans la fiche de construction du brief
La dernière colonne « Matériau de la DA » nomme **la pièce de cette liste** (nom + id) et son rôle : « tuile d'icône 6110:778, icône calendrier violette », « câble avec segment actif 6175:443, rond blanc à chaque bout », « interrupteur 6175:417 Activé », « tag gris rond qui tourne 6264:241 ». Ce qui n'existe pas dans la banque est dit comme tel (« carte fabriquée avec DA/Ombre · carte flottante »).

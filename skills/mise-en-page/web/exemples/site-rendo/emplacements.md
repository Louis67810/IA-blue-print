# Emplacements d'illustration : landing Rendo (14/12/2026)

Sortie de la phase A (page web, pas de nœud Figma : chaque emplacement devient un `kit.Illu` de l'illustrateur, posé par `site_web.py`, voir `appels.md`). Entrée de `brief-illustration`, puis d'`illustrateur` (kit web `../illustrateur/web/`).
**8 illustrations.** Le format est imposé par l'emplacement ; une illustration n'apparaît qu'une fois ; deux voisines n'ont pas la même mécanique.

## Tableau
| Code | Section (layout) | Taille | Bénéfice | Le lecteur se projette | Mécanique proposée (à affiner par le brief) | À éviter (pour ne pas ressembler à un voisin) |
|---|---|---|---|---|---|---|
| 02-A | 02 Hero (R2), à cheval sur le trait du décor, sans fond | 960 × 440 | Les demandes des patients se règlent sans moi, je ne donne que mon avis | « Je finis ma séance sans avoir décroché, et une seule question m'attend. » | **Flux autour d'un centre** : Rendo au centre ; à gauche, des demandes qui arrivent (appel, SMS, message) ; à droite, elles repartent en rendez-vous posés ; une seule carte monte vers le praticien, « votre avis ». Réf. `mise-en-page/references/heros/img/hero-6359-50.jpg` (structure seulement) | Pas de fenêtre de navigateur, pas de grille d'agenda (réservée à 04-A), pas de bulles de conversation détaillées (réservées à 03-A) |
| 03-A | 03 Ce qu'il fait (L10), case 1/4 « Il répond à chaque appel » | 569 × 597 | Aucun patient ne tombe sur le répondeur | « Le téléphone sonne pendant que je soigne, et je n'ai pas à lâcher mon patient. » | **Un échange** : un appel entrant décroché par Rendo, sa transcription courte en bulles, et la réponse qui propose deux créneaux | Pas de flux autour d'un centre (hero) ; pas de notification d'écran verrouillé (03-C) |
| 03-B | 03 (L10), case 2/4 « Déplacer sans aller-retour » | 569 × 597 | Un changement d'heure se règle sans échange de messages | « Le rendez-vous a bougé tout seul dans mon agenda, je n'ai rien eu à recopier. » | **Un déplacement** : un bloc de rendez-vous qui glisse d'un créneau à un autre (deux jours voisins, flèche ou trace du trajet), l'ancien créneau redevient libre | Pas de bulles (03-A) ; pas de liste de noms (03-D) ; ne montrer que 2 jours, jamais la semaine entière (04-A) |
| 03-C | 03 (L10), case 3/4 « Les rappels partent seuls » | 569 × 597 | Les patients n'oublient plus leur séance | « Mon patient arrive à l'heure, il a eu son rappel la veille. » | **Le côté patient** : la notification de rappel sur le téléphone du patient (la veille, heure, adresse du cabinet) avec une réponse « Je confirme » qui revient au cabinet | Seule image vue du côté patient : ne pas reprendre la mise en bulles de 03-A (une notification, pas une conversation) |
| 03-D | 03 (L10), case 4/4 « Les trous se remplissent » | 569 × 597 | Une annulation ne laisse plus de trou | « Le créneau de 16 h annulé ce matin est déjà repris par quelqu'un de la liste d'attente. » | **Une file qui monte** : un créneau barré « annulé », la liste d'attente (3 ou 4 prénoms), le premier qui remonte dans la case vide, marquée « repris » | Pas de bloc qui glisse entre deux jours (03-B) ; pas d'appel ni de bulle |
| 04-A | 04 Mise en route (L20), moitié droite de la carte | 569 × 442 | Rien à changer : Rendo écrit dans l'agenda que j'ai déjà | « J'ouvre mon agenda habituel et les rendez-vous de Rendo y sont, comme si ma secrétaire les avait notés. » | **Un branchement** : l'agenda du cabinet (vue semaine générique, sans marque réelle) relié à Rendo par un seul lien ; quelques rendez-vous portent une petite marque « posé par Rendo ». Image commune aux 3 onglets | Pas de logos d'agendas du marché (liste inconnue, rien d'inventé) ; pas de bloc qui glisse (03-B) ; pas de réglages détaillés (l'étape 02 n'est pas confirmée) |
| 05-A | 05 Votre journée (L24), case gauche « Sans Rendo » | 570 × 395 | (en creux) la soirée passée à rappeler | « 18 h 30, je rappelle encore des patients au lieu de rentrer. » | **L'avant, éteint** : une pile de messages vocaux / appels manqués et une liste « à rappeler » qui déborde ; tons gris, peu de détails, jamais plus attirante que 05-B (R8) | Pas de rouge criard, pas de personnage stressé ; ne pas reprendre le flux du hero |
| 05-B | 05 (L24), case droite « Avec Rendo » | 570 × 395 | Je pars à l'heure, demain est déjà prêt | « Je ferme la porte du cabinet, la journée de demain est pleine et confirmée. » | **L'après** : la journée du lendemain remplie et confirmée (coches discrètes), une liste « à rappeler » vide ; même cadrage que 05-A pour que la comparaison se lise d'un coup | Pas de carte unique qui « monte vers le praticien » (hero) ; pas de liste d'attente (03-D) |

### Tailles dans le système web (à savoir avant de dessiner)
- **02-A** : `hero(...)` pose l'illustration à sa largeur réelle (960) jusqu'au cadre de 1140 ; sur téléphone, échelle mini 0,6 recadrée sur le foyer (`foyer=` à donner par l'illustrateur : la carte « votre avis » ou Rendo).
- **03-A à 03-D** : la case du bento (`.case__illu`) fait **398 px de haut** ; une illustration 569 × 597 y est mise à l'échelle **≈ 0,67 (≈ 379 × 398)**, comme dans l'exemple `bento-relances`. Les textes dans l'image doivent rester lisibles à cette échelle (≥ 18 px dessinés). Si l'on veut l'image à 100 %, le format de la fiche L10 est 568 × 398 : à trancher par Louis, sinon on garde 569 × 597.
- **04-A** : carte L20 en `s.html`, moitié droite de 569 px, illustration à 100 %.
- **05-A / 05-B** : posées dans des cases de 570 de large avec la hauteur de case 398 : à 100 % (ou ≈ 0,92 si l'on garde le retrait de 24 px de `.case__illu`).

### Vocabulaire commun (pour que 3 illustrateurs donnent une seule page)
- **Rendo** : la pastille de marque bleue `#4FB4F2` du système (pas de logo client pour l'instant), toujours la même pièce.
- **Rendez-vous** : un seul style de bloc d'agenda (heure + prénom + type de séance : « Séance kiné », « Bilan ortho », « Détartrage »), repris par 03-B, 03-D, 04-A, 05-B.
- **Prénoms des patients** fictifs, jamais deux fois le même nom d'une image à l'autre : 02-A (Claire, Hugo, Mme Petit), 03-A (Julien), 03-B (Sarah), 03-C (M. Roux), 03-D (Léa, Karim, Anne), 04-A (pas de prénom lisible), 05-B (pas de prénom lisible).
- Pas de chiffre de résultat dans aucune image (« 40 % d'absences en moins » interdit) : seulement des heures, des dates, des prénoms.
- Métiers variés d'une image à l'autre (kiné, ostéo, dentiste, orthophoniste) pour que chacun se reconnaisse.

## Découpage en lots (illustrateurs en parallèle)
Trois lots, chacun une série cohérente, par section ; poids à peu près égal (le hero compte double : grand format, première impression).

| Lot | Emplacements | Pourquoi ensemble | Poids |
|---|---|---|---|
| **Lot 1 · Bento** | 03-A, 03-B, 03-C, 03-D | Même taille, même section : une série de quatre à mécaniques imposées différentes (échange, déplacement, côté patient, file qui monte). Un seul illustrateur garde l'unité de la grille. | 4 |
| **Lot 2 · Le système** | 02-A, 04-A | Les deux images « vue d'ensemble » : Rendo au centre des demandes (hero), Rendo branché sur l'agenda (mise en route). Le même illustrateur fixe la pièce « Rendo » et le style du bloc de rendez-vous, que les deux autres lots reprennent. | 2 + hero ≈ 3,5 |
| **Lot 3 · La journée** | 05-A, 05-B | Une paire avant / après : même cadrage, l'une éteinte, l'autre nette ; à dessiner ensemble sinon la comparaison ne se lit pas. | 2,5 |

Ordre conseillé : lancer le lot 2 en premier (ou lui faire livrer d'abord la pièce « Rendo » et le bloc de rendez-vous), puis les lots 1 et 3 en parallèle, qui reprennent ces deux pièces. Si l'on préfère deux lots seulement : lot 1 inchangé, lots 2 et 3 réunis (02-A, 04-A, 05-A, 05-B).

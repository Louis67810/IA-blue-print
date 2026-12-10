# Emplacements d'illustration : Tacito (10/12/2026)

Sortie de la phase B **en page web**. Entrée du skill `brief-illustration`, puis de `illustrateur` (kit web).
Page : `page.html` (1440 × 8129, fond `#F7F5F3`), capture `page.png`, construite par `construire.py`.

**Comment poser une illustration** : l'illustrateur écrit `illustrations/<n°>.html` (une `kit.Illu` à la taille exacte ci-dessous), puis `python construire.py`. Le script la met dans le calque de l'emplacement dès que le fichier existe. Sans fichier, l'emplacement reste un aplat gris nommé (`--vide` pour ne rien afficher).
Le calque est **vidé** : tout ce que la fiche y avait dessiné disparaît (liste dans `contenu.md`). Ce qui est hors du calque reste par-dessus (curseurs du hero, bandes et étiquettes de L24).

Position = coin haut gauche dans la page (x, y en px, page de 1440 de large), mesurée dans le navigateur.

| Emplacement | Calque (id) | Taille exacte | Position dans la page | Section (layout) | Bénéfice | Le lecteur se projette | Voisins dans la page |
|---|---|---|---|---|---|---|---|
| 02-A | Group 1597880889 (6182:309) | 754 × 611,6 | x 343, y 550 | Hero (R2) | Prévenu avant la date limite, et c'est vous qui décidez | La carte « Assurance flotte : préavis à envoyer avant le 30 juin », montant, responsable, trois choix (Garder, Renégocier, Résilier) | 03-A / 03-B en dessous |
| 03-A | Frame 2147240182 (6182:6294) | 569,5 × 395 | x 150, y 1525 | Avant / après (L24), moitié gauche | (avant) la reconduction arrive sans prévenir | Le PDF enfoui dans la boîte mail, la facture « Renouvellement 2027 » arrivée trop tard | 03-B (même contrat, autre état) |
| 03-B | Frame 2147261125 (6182:6399) | 569,5 × 395 | x 720, y 1525 | Avant / après (L24), moitié droite | (après) la même date vue à temps | Le même contrat sur une ligne de temps : date limite, rappel 45 jours avant, prénom du responsable | 03-A ; 05-A, 07-A (pas de ligne de temps ailleurs) |
| 04-A | Frame 2147240233 (6182:1416) | 568 × 398 | x 150,5, y 2363 | Bénéfices (L10), case 1/4 | Prévenu avant la date limite | Compte à rebours « J-45 avant la date limite », rappel parti vers la responsable | 04-B, 04-C, 04-D ; 02-A (garder distinct : ici le temps qui reste, là la décision) |
| 04-B | Frame 2147240232 (6182:1481) | 568 × 398 | x 721,5, y 2363 | Bénéfices (L10), case 2/4 | Chaque euro à sa place | Fournisseurs en barres par montant annuel, la plus grosse ligne qui ressort, échéance à côté | 04-A, 04-C, 04-D ; 07-A (liste, pas barres) |
| 04-C | Frame 2147240235 (6182:1805) | 568 × 398 | x 150,5, y 2917 | Bénéfices (L10), case 3/4 | Un responsable par contrat | Trois contrats qui passent d'un prénom à un autre au départ d'un collègue (personnages dessinés ou initiales) | 04-A, 04-B, 04-D |
| 04-D | Frame 2147240232 (6182:5112) | 568 × 398 | x 721,5, y 2917 | Bénéfices (L10), case 4/4 | Le temps de renégocier | Deux offres côte à côte, note « appeler le fournisseur avant le 30 juin » | 04-A, 04-B, 04-C |
| 05-A | Frame 2147240089 (6182:6182) | 569 × 442 | x 721, y 3908 | Méthode (L20), case droite | Déposer suffit, les dates sortent seules | Trois PDF glissés, la fiche du premier qui se remplit (fournisseur, échéance, préavis, montant, coches « à vérifier ») | 03-B, 07-A (mécaniques différentes) |
| 07-A | Frame 2147260987 (6182:5991) | 569 × 597 | x 721, y 4886 | Registre (L15), case droite | Tout au même endroit, trouvé tout de suite | La liste des contrats triée par préavis, trois lignes « ce trimestre » en haut, filtres Assurances / Logiciels / Locations | 04-B, 05-A |

Attention : deux calques s'appellent `Frame 2147240232` (04-B et 04-D) : toujours passer l'id.

## Ce qui reste par-dessus les emplacements (l'illustrateur laisse la place)
- **02-A** : pas de fond derrière l'illustration (la fenêtre de navigateur de la fiche est vidée avec le calque, règle du 08/12). Les curseurs « Léa » (vers x 306–400, y 808–877 en page) et « Hugo » (vers x 1038–1134, y 949–1017) restent aux deux bords. Le bas de l'illustration descend sous la zone à tuiles du hero (la tuile s'arrête vers y 860), comme dans la fiche.
- **03-A / 03-B** : les deux bandes rouge et bleue du centre (225 × 551) et les étiquettes « Avant » / « Après » restent par-dessus. Garder calmes les zones x 494–720 (03-A) et x 720–946 (03-B), et le haut du centre (étiquettes, y 1525–1560).
- **04-A à 04-D, 05-A** : gardent le fond sable de leur case (fond du calque, pas de l'illustration).
- **07-A** : pas de fond de case dans la fiche ; la case est délimitée par les traits.
